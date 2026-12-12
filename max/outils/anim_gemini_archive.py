# Moteur d'animation de « 30 jours pour Max ».
# Un épisode = liste de plans ; chaque plan a un décor, des personnages, des répliques (voix edge-tts),
# des incrustations. Les bouches bougent sur la voix, les persos respirent, clignent, marchent, font des gestes.
# Rendu : chaque image = HTML (SVG + texte) capturé par Chromium (render_frames.js), puis ffmpeg.
import asyncio, hashlib, json, math, os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import persos, decors

FPS = 30
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "..", "cache_voix")
SR = 44100

VOIX = {   # id -> (voix edge, débit, hauteur, nom affiché, couleur)  — 04/12 : Henri/Remy/Vivienne/Denise n'existent plus chez Edge
    "narr": ("fr-BE-GerardNeural", "+4%", "+0Hz", None, None),
    "max": ("fr-FR-YvesNeural", "+6%", "+22Hz", "MAX", "#F7C52B"),
    "ines": ("fr-FR-YvetteNeural", "+4%", "+6Hz", "INÈS", "#FF8FA3"),
    "mamie": ("fr-CH-ArianeNeural", "-12%", "-14Hz", "MAMIE JO", "#B9A6FF"),
    "momo": ("fr-CA-AntoineNeural", "+0%", "-8Hz", "MOMO", "#7FD1B9"),
    "kylian": ("fr-CA-ThierryNeural", "+6%", "+0Hz", "KYLIAN", "#5FA8FF"),
}

# ---------------------------------------------------------------- voix
def _tts(voice, rate, pitch, text, out):
    import edge_tts
    async def run():
        c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, boundary="WordBoundary", proxy=os.environ.get("HTTPS_PROXY"))
        words = []
        with open(out + ".mp3", "wb") as f:
            async for ch in c.stream():
                if ch["type"] == "audio": f.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    words.append({"t": ch["offset"] / 1e7, "d": ch["duration"] / 1e7, "w": ch["text"]})
        json.dump(words, open(out + ".json", "w"), ensure_ascii=False)
    for essai in range(3):
        try:
            asyncio.run(run()); return
        except Exception as e:
            print("tts erreur", e, file=sys.stderr)
    raise RuntimeError("edge-tts indisponible")

GEMINI = {   # id -> (voix Gemini, style ANGLAIS — jamais de consigne en français : elle serait lue à voix haute)
    "narr": ("Sadachbia", "a young, funny, playful narrator of a comedy cartoon on TikTok, energetic and expressive, with comic timing, a smile in the voice, slightly mocking"),
    "max": ("Fenrir", "a shy, awkward and clumsy 16-year-old French teenage boy, young slightly high-pitched voice, very expressive, funny cartoon character"),
    "ines": ("Leda", "a confident, cool 16-year-old French high-school girl, natural and expressive, cartoon character"),
    "mamie": ("Gacrux", "a sweet, enthusiastic and funny French grandmother in her seventies, warm and lively, cartoon character"),
    "momo": ("Algenib", "a jovial, chatty French barber in his fifties, warm slightly gravelly voice, very expressive, funny cartoon character"),
}
TTS_MODELS = os.environ.get("TTS_MODEL", "gemini-3.1-flash-tts-preview,gemini-3.8-flash-lite-tts")

def _decode(path):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(pcm, np.int16).astype(np.float32) / 32768

def _env(a):
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) if len(a[i:i + hop]) else 0 for i in range(0, len(a), hop)])
    return np.clip(env / (np.percentile(env, 90) + 1e-6), 0, 1.2)

def _mots_approx(texte, a):
    """Horodatage approximatif des mots : répartis sur les parties parlées, au prorata des lettres."""
    mots = texte.split()
    hop = SR // 100
    vol = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, max(1, len(a) - hop), hop)])
    parle = np.nonzero(vol > 0.02)[0]
    if not len(parle): return [{"t": 0, "d": len(a) / SR, "w": w} for w in mots]
    debut, fin = parle[0] / 100, parle[-1] / 100
    poids = np.array([len(w) + 2 for w in mots], float); cum = np.concatenate([[0], np.cumsum(poids)]) / poids.sum()
    return [{"t": debut + cum[i] * (fin - debut), "d": (cum[i + 1] - cum[i]) * (fin - debut), "w": w} for i, w in enumerate(mots)]

def _nettoyer(a):
    """Gemini ajoute parfois un « crac » (salve de bruit) au début/à la fin du fichier : on supprime
    les îlots sonores de moins de 0,4 s isolés par au moins 0,12 s de silence aux deux extrémités."""
    hop = SR // 100
    vol = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    on = vol > 0.02
    runs = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and (on[j] or (j + 12 < len(on) and on[j:j + 12].any())): j += 1
            runs.append([i, j]); i = j
        else: i += 1
    def crac(r):   # court, tout au bord du fichier, et très fort (la parole reste sous ~0,25)
        return r[1] - r[0] < 30 and float(np.mean(vol[r[0]:r[1]])) > 0.3
    while len(runs) > 1 and runs[-1][0] > len(on) - 60 and crac(runs[-1]):
        a = a.copy(); a[runs[-1][0] * hop:] = 0; runs.pop()
    while len(runs) > 1 and runs[0][1] < 60 and crac(runs[0]):
        a = a.copy(); a[: runs[0][1] * hop] = 0; runs.pop(0)
    return a

def voix_gemini_lot(qui, textes):
    """Une seule requête Gemini pour toutes les répliques d'un personnage, puis découpage sur les silences."""
    v, style = GEMINI[qui]
    os.makedirs(CACHE, exist_ok=True)
    h = hashlib.md5(json.dumps([v, style, textes]).encode()).hexdigest()[:16]
    mp3 = os.path.join(CACHE, f"g_{qui}_{h}.mp3")
    if not os.path.exists(mp3):
        src = mp3 + ".txt"
        open(src, "w").write("\n\n".join(textes))
        env = dict(os.environ, TTS_STYLE=f"Read the following French text aloud as a native speaker from France, with a natural accent. You are {style}. "
                                         + ("Leave a long pause of about two seconds between each paragraph" if len(textes) > 1 else "Say only this one short line, nothing else"))
        subprocess.run(["python3", "/mnt/project-files/outils/gemini_tts.py", v, src, mp3, TTS_MODELS], check=True, env=env)
        # garde-fou : la consigne de style ne doit pas être lue à voix haute
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-t", "7", mp3 + ".debut.mp3"], check=True)
        r = subprocess.run(["python3", f"{HERE}/transcrire.py", mp3 + ".debut.mp3"], capture_output=True, text=True)
        if r.returncode != 0:
            os.rename(mp3, mp3 + ".non_verifie")
            raise RuntimeError(f"{qui}: impossible de vérifier la voix (transcription : {r.stderr.strip()[-120:]})")
        tr = r.stdout.lower()
        norm = lambda s: "".join(c for c in s.lower() if c.isalnum() or c == " ").split()
        if any(w in tr for w in ("read the following", "native speaker", "french text", "cartoon", "grandmother", "narrator", "teenage", "you are")):
            os.rename(mp3, mp3 + ".rejete")
            raise RuntimeError(f"{qui}: transcription suspecte : {tr[:200]}")
    a = _nettoyer(_decode(mp3))
    n = len(textes)
    # silences : fenêtres de 10 ms sous le seuil
    hop = SR // 100
    vol = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) for i in range(0, len(a) - hop, hop)])
    calme = vol < 0.012
    sil = []; i = 0
    while i < len(calme):
        if calme[i]:
            j = i
            while j < len(calme) and calme[j]: j += 1
            sil.append((i, j)); i = j
        else: i += 1
    voix_on = np.nonzero(~calme)[0]
    if not len(voix_on): raise RuntimeError("audio vide")
    d0, d1 = voix_on[0], voix_on[-1]
    interne = [s for s in sil if s[0] > d0 and s[1] < d1]
    # choix des coupures : silences longs ET proches de la position attendue (prorata du nombre de lettres)
    cand = [s for s in interne if s[1] - s[0] >= 8]
    if len(cand) < n - 1: raise RuntimeError(f"{qui}: {len(cand)+1} segments au lieu de {n}")
    poids = np.array([len(t) + 6 for t in textes], float)
    attendu = [d0 + (d1 - d0) * x for x in np.cumsum(poids)[:-1] / poids.sum()]
    span = d1 - d0
    def cout(k, c):
        mid = (c[0] + c[1]) / 2
        return 12 * abs(mid - attendu[k]) / span - 3 * min((c[1] - c[0]) / 100, 1.0)
    m = len(cand); INF = 1e18
    best = [[INF] * m for _ in range(n - 1)]; prev = [[-1] * m for _ in range(n - 1)]
    for j in range(m): best[0][j] = cout(0, cand[j])
    for k in range(1, n - 1):
        for j in range(m):
            for i in range(j):
                v = best[k - 1][i] + cout(k, cand[j])
                if v < best[k][j]: best[k][j] = v; prev[k][j] = i
    j = min(range(m), key=lambda x: best[n - 2][x]) if n > 1 else None
    coupes = []
    for k in range(n - 2, -1, -1):
        coupes.append(cand[j]); j = prev[k][j]
    coupes = coupes[::-1]
    bornes = [max(0, d0 - 5)] + [((s[0] + s[1]) // 2) for s in coupes] + [d1 + 8]
    out = []
    for k in range(n):
        seg = a[bornes[k] * hop: bornes[k + 1] * hop]
        sv = np.array([np.sqrt(np.mean(seg[i:i + hop] ** 2)) for i in range(0, max(1, len(seg) - hop), hop)])
        on = np.nonzero(sv > 0.02)[0]
        if len(on): seg = seg[max(0, (on[0] - 3) * hop): (on[-1] + 10) * hop]
        seg = seg.copy(); fl = int(0.025 * SR)
        if len(seg) > 2 * fl:
            seg[:fl] *= np.linspace(0, 1, fl); seg[-fl:] *= np.linspace(1, 0, fl)
        out.append((seg, _env(seg), _mots_approx(textes[k], seg)))
    for k, o in enumerate(out):   # garde-fou : une réplique trop longue = voix hallucinée
        attendu = len(textes[k]) / 13 + 0.8
        if len(o[0]) / SR > 2.2 * attendu:
            os.rename(mp3, mp3 + ".rejete")
            raise RuntimeError(f"{qui}: réplique {k} trop longue ({len(o[0])/SR:.1f}s pour ~{attendu:.1f}s), relancer")
    print(qui, "segments", [round(len(o[0]) / SR, 1) for o in out], file=sys.stderr)
    return out

def voix(qui, texte):
    os.makedirs(CACHE, exist_ok=True)
    v, r, p = VOIX[qui][:3]
    h = hashlib.md5(f"{v}|{r}|{p}|{texte}".encode()).hexdigest()[:16]
    base = os.path.join(CACHE, h)
    if not os.path.exists(base + ".json"):
        _tts(v, r, p, texte, base)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", base + ".mp3", "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    # couper le silence de fin
    nz = np.nonzero(np.abs(a) > 0.01)[0]
    a = a[: (nz[-1] + int(0.08 * SR)) if len(nz) else len(a)]
    hop = SR // FPS
    env = np.array([np.sqrt(np.mean(a[i:i + hop] ** 2)) if len(a[i:i + hop]) else 0 for i in range(0, len(a), hop)])
    env = np.clip(env / (np.percentile(env, 90) + 1e-6), 0, 1.2)
    return a, env, json.load(open(base + ".json"))

# ---------------------------------------------------------------- outils
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0, min(1, x)); c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def chunks(words, maxw=3):
    """Regroupe les mots en petits blocs de sous-titres."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(i)
        fin = w["w"][-1:] in ".,!?…:" or (i + 1 < len(words) and words[i + 1]["w"][:1] in ".,!?…")
        if len(cur) >= maxw or fin:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ---------------------------------------------------------------- construction
def construire(plans, sortie, hud0=(1, 20, 3), pill="", musique_seed=1, travail=None):
    travail = travail or os.path.join("/tmp", "max_rendu")
    os.makedirs(travail, exist_ok=True)
    # 1) voix et chronologie
    T = 0.0; tl = []
    lots = {}
    if os.environ.get("MOTEUR_VOIX", "edge") == "gemini":
        par_qui = {}
        for sh in plans:
            for ln in sh["lignes"]: par_qui.setdefault(ln[0], []).append(ln[1])
        for qui, textes in par_qui.items():
            if qui in GEMINI:
                for txt, res in zip(textes, voix_gemini_lot(qui, textes)): lots[(qui, txt)] = res
    for sh in plans:
        sh["t0"] = T; cur = sh.get("intro", 0.35)
        for ln in sh["lignes"]:
            qui, texte = ln[0], ln[1]; opt = ln[2] if len(ln) > 2 else {}
            a, env, words = lots[(qui, texte)] if (qui, texte) in lots else voix(qui, texte)
            d = len(a) / SR
            tl.append(dict(qui=qui, texte=texte, opt=opt, a=a, env=env, words=words, t0=T + cur, d=d, plan=sh))
            cur += d + opt.get("pause", 0.22)
        sh["d"] = cur + sh.get("fin", 0.25)
        T += sh["d"]
    total = T
    print(f"durée totale {total:.1f}s, {len(tl)} répliques")
    # 2) audio
    n = int((total + 0.5) * SR)
    vx = np.zeros(n, np.float32)
    for ln in tl:
        i0 = int(ln["t0"] * SR); vx[i0:i0 + len(ln["a"])] += ln["a"][: n - i0]
    fx = np.zeros(n, np.float32)
    for sh in (plans if os.environ.get("WHOOSH") else []):   # « whoosh » (désactivé : grésillement)
        i0 = int(sh["t0"] * SR); L = int(0.18 * SR); tt = np.arange(L) / SR
        w = np.random.default_rng(1).uniform(-1, 1, L) * np.exp(-((tt - 0.07) / 0.05) ** 2) * 0.25
        w += np.sin(2 * np.pi * (250 + 900 * tt / 0.18) * tt) * np.exp(-tt * 18) * 0.25
        fx[i0:i0 + L] += w[: max(0, min(L, n - i0))]
    for ln in tl:
        if ln["opt"].get("float"):   # « ding » d'argent
            i0 = int(ln["t0"] * SR); L = int(0.5 * SR); tt = np.arange(L) / SR
            w = (np.sin(2 * np.pi * 1320 * tt) + 0.6 * np.sin(2 * np.pi * 1980 * tt)) * np.exp(-tt * 8) * 0.18
            fx[i0:i0 + L] += w[: max(0, min(L, n - i0))]
    subprocess.run(["python3", f"{HERE}/musique.py", f"{travail}/musique.wav", str(total + 0.5), str(musique_seed), "108"], check=True,
                   stdout=subprocess.DEVNULL)
    with wave.open(f"{travail}/musique.wav") as w:
        mus = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
    # ducking : musique plus basse quand on parle
    parole = np.zeros(n, np.float32)
    for ln in tl:
        i0 = int(ln["t0"] * SR); parole[i0:i0 + len(ln["a"])] = 1
    k = int(0.25 * SR); parole = np.convolve(parole, np.ones(k) / k, mode="same")
    vol_mus = float(os.environ.get("MUSIQUE", "0"))   # musique désactivée par défaut (demande de l'utilisateur)
    mix = vx * 1.0 + fx + mus * vol_mus * (1 - 0.5 * parole)
    mix = mix / max(1e-6, np.max(np.abs(mix))) * 0.92
    with wave.open(f"{travail}/audio.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    # 3) images
    nf = int(total * FPS)
    hud = list(hud0); flottants = []
    with open(f"{travail}/frames.jsonl", "w") as fo:
        for f in range(nf):
            t = f / FPS
            fo.write(json.dumps(image(t, plans, tl, hud0, pill)) + "\n")
    print("images", nf)
    open(f"{travail}/base.html", "w").write('<!doctype html><html><head><meta charset="utf-8"><style>' + CSS_ANIM +
        '</style></head><body><div style="font-family:Anton">a</div><div style="font-family:Nunito;font-weight:900">a 💰✨</div></body></html>')
    subprocess.run(["node", f"{HERE}/render_frames.js", f"{travail}/frames.jsonl", f"{travail}/img"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{travail}/img/%05d.jpg", "-i", f"{travail}/audio.wav",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", sortie], check=True)
    # vérification OBLIGATOIRE de toute la durée de la voix (consigne lue à voix haute, mots en trop/manquants)
    script = os.path.splitext(sortie)[0] + "_script.txt"
    open(script, "w").write("\n".join(l["texte"] for l in tl))
    if os.environ.get("MOTEUR_VOIX", "edge") != "gemini":   # 04/12 : Edge lit exactement le texte, la vérif Gemini n'est plus possible
        print("ok", sortie, f"{total:.1f}s (voix Edge, vérification Gemini sautée)"); return
    r = subprocess.run(["python3", "/mnt/project-files/france/outils/verifier_voix.py", sortie, script], capture_output=True, text=True)
    print(r.stdout[-600:])
    if r.returncode != 0:
        os.replace(sortie, sortie + ".REJETE")
        raise RuntimeError("VOIX NON CONFORME, ne pas publier : " + (r.stderr or r.stdout)[-300:])
    print("ok", sortie, f"{total:.1f}s")

# ---------------------------------------------------------------- une image
def etat_plan(sh, lt, tl_sh):
    """Applique les options des répliques déjà commencées (expressions, déplacements, gestes...)."""
    st = {k: dict(v) for k, v in sh.get("persos", {}).items()}
    for ln in tl_sh:
        if lt < ln["t0"] - sh["t0"]: break
        o = ln["opt"]; since = lt - (ln["t0"] - sh["t0"])
        for k, e in o.get("expr", {}).items():
            st[k]["expr"] = e; st[k]["_chg"] = since
        for k, g in o.get("geste", {}).items(): st[k]["geste"] = g
        for k, mv in o.get("move", {}).items():
            x2, y2, du = mv; p = ease(since / du)
            st[k]["_walk"] = 0 < since < du
            st[k]["x"] = st[k]["x"] + (x2 - st[k]["x"]) * p; st[k]["y"] = st[k]["y"] + (y2 - st[k]["y"]) * p
        for k, kw in o.get("set", {}).items(): st[k].update(kw)
    return st

def image(t, plans, tl, hud0, pill):
    sh = next(s for s in reversed(plans) if s["t0"] <= t)
    lt = t - sh["t0"]
    tl_sh = [l for l in tl if l["plan"] is sh]
    st = etat_plan(sh, lt, tl_sh)
    parlant = next((l for l in tl_sh if l["t0"] <= t < l["t0"] + l["d"]), None)
    # caméra
    z0, z1, fx, fy = sh.get("cam", (1.0, 1.06, 540, 900))
    z = z0 + (z1 - z0) * ease(lt / sh["d"])
    bg = sh["_bg"] if "_bg" in sh else sh.setdefault("_bg", sh["bg"]() if callable(sh["bg"]) else sh["bg"])
    g = ""
    for i, (k, p) in enumerate(st.items()):
        if p.get("cache"): continue
        ph = i * 1.7
        x, y, s = p["x"], p["y"], p.get("s", 1.0)
        y += 7 * math.sin(2 * math.pi * 0.7 * t + ph)               # respiration
        rot = 0
        parle = 0.0
        if parlant and parlant["qui"] == p.get("voix", k):
            fi = int((t - parlant["t0"]) * FPS)
            parle = float(parlant["env"][min(fi, len(parlant["env"]) - 1)])
            y -= 6 * parle; rot = 2.0 * math.sin(t * 7)
        if p.get("_walk"):
            y -= abs(math.sin(t * 9)) * 22; rot = 4 * math.sin(t * 9)
        chg = p.get("_chg", 9)
        if p.get("expr") in ("choc", "peur") and chg < 0.35:
            x += 14 * math.sin(chg * 70) * (1 - chg / 0.35)
        apparition = p.get("pop", 0)
        if lt - apparition < 0.3 and lt >= apparition:
            s *= 0.6 + 0.4 * back((lt - apparition) / 0.3)
        elif lt < apparition:
            continue
        cligne = ((t + ph) % 3.4) < 0.11
        geste = p.get("geste")
        if geste == "danse":   # danse (rock) : balancement + petits pas
            rot = 9 * math.sin(t * 8 + ph); x += 28 * math.sin(t * 4 + ph); y -= abs(math.sin(t * 8 + ph)) * 16
        kw = dict(expr=p.get("expr", "gene"), parle=parle, cligne=cligne, regard=p.get("regard", 0))
        if p.get("type", "max") == "max":
            if geste == "coucou": kw.update(bras_d=35 + 28 * math.sin(t * 11))
            elif geste == "pouce": kw.update(bras_d=25, geste="pouce")
            elif geste == "hourra": kw.update(bras_d=20 + 10 * math.sin(t * 12), bras_g=20 + 10 * math.sin(t * 12 + 1))
            elif geste == "explique": kw.update(bras_d=60 + 15 * math.sin(t * 4))
            elif geste == "danse": kw.update(bras_d=45 + 40 * math.sin(t * 8), bras_g=45 + 40 * math.sin(t * 8 + math.pi))
            for opt in ("cheveux", "boutons", "appareil", "monosourcil", "tenue", "odeur", "sueur", "larme", "rouge", "etiquette", "brille"):
                if opt in p: kw[opt] = p[opt]
            corps = persos.max_(540, 500, t=t, **kw)
        elif p["type"] == "ines":
            corps = persos.ines(540, 500, **{k2: kw[k2] for k2 in ("expr", "parle", "cligne", "regard")})
        else:
            corps = getattr(persos, p["type"])(540, 500, **{k2: kw[k2] for k2 in ("expr", "parle", "cligne", "regard")})
        flip = -1 if p.get("flip") else 1
        if geste == "toupie":   # tourne sur lui-même (battle de danse)
            flip = math.cos(t * 9) or 0.01
        g += f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({s*flip:.3f},{s:.3f}) translate(-540,-500)">{corps}</g>'
    svg = f'<g transform="translate({fx},{fy}) scale({z:.4f}) translate({-fx},{-fy})">{bg}{g}{sh.get("fg", "")}</g>'
    # HUD (valeurs à l'instant t)
    hud = list(hud0); flots = []
    for l in tl:
        if l["t0"] > t: break
        if "hud" in l["opt"]: hud = [hud0[0]] + list(l["opt"]["hud"])
        if l["opt"].get("float") and t - l["t0"] < 1.6:
            flots.append((l["opt"]["float"], t - l["t0"]))
    html = f'<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920">{svg}</svg>'
    # incrustations du plan
    for l in tl_sh:
        if l["t0"] > t: break
        for ov in l["opt"].get("ov", []):
            age = t - l["t0"]
            sc = back(age / 0.25) if age < 0.25 else 1
            html += f'<div style="transform-origin:center;transform:scale({sc:.3f})" class="ov">{ov}</div>'
        for frac, ov in l["opt"].get("ov_at", []):
            ta = l["t0"] + frac * l["d"]
            if t >= ta:
                age = t - ta; sc = back(age / 0.25) if age < 0.25 else 1
                html += f'<div class="ov" style="transform:scale({sc:.3f});transform-origin:{ov[0]}">{ov[1]}</div>'
    if sh.get("titre"):
        ttl, a, b = sh["titre"]
        if a <= lt < b:
            sc = back((lt - a) / 0.3) if lt - a < 0.3 else 1
            html += f'<div class="titre" style="transform:scale({sc:.3f})">{ttl}</div>'
    if sh.get("bandeau"): html += f'<div class="bandeau">★ {sh["bandeau"]} ★</div>'
    # sous-titres
    if parlant and not parlant["opt"].get("nosub"):
        ws = parlant["words"]; tt = t - parlant["t0"]
        for ch in chunks(ws):
            a = ws[ch[0]]["t"]; b = ws[ch[-1]]["t"] + ws[ch[-1]]["d"] + 0.15
            nxt = next((ws[c2[0]]["t"] for c2 in chunks(ws) if ws[c2[0]]["t"] > a), 1e9)
            if a - 0.05 <= tt < max(b, min(nxt, b + 0.5)):
                mots = "".join(f'<span class="{"on" if ws[i]["t"] <= tt else ""}">{esc(ws[i]["w"])}</span> ' for i in ch)
                nom, col = VOIX[parlant["qui"]][3:5]
                tag = f'<div class="qui" style="background:{col}">{nom}</div>' if nom else ""
                y = sh.get("sub_y", 1185)
                html += f'<div class="sub" style="top:{y}px">{tag}<div class="mots">{mots}</div></div>'
                break
    if sh.get("hud", True):
        html += (f'<div class="hud"><div class="chip j">J-{30-hud[0]+1}</div><div class="chip argent">💰 {hud[1]} €</div>'
                 f'<div class="chip beaute">✨ {hud[2]}/100</div></div>')
        for txt, age in flots:
            op = 1 if age < 1.1 else max(0, 1 - (age - 1.1) / 0.5)
            html += f'<div class="flot" style="bottom:{860 + age*120:.0f}px;opacity:{op:.2f}">{txt}</div>'
    if pill and sh.get("pill", True): html += f'<div class="pill">{pill}</div>'
    return html

CSS_ANIM = decors.CSS + """
.ov{position:absolute;left:0;top:0;width:1080px;height:1920px}
.sub{position:absolute;left:30px;right:30px;text-align:center;display:flex;flex-direction:column;align-items:center}
.qui{font-family:Anton;font-size:40px;color:#1b1b1f;border:5px solid #1b1b1f;border-radius:12px;padding:0 16px;margin-bottom:6px}
.mots{font-family:Anton;font-size:94px;line-height:1.05;color:#fff;-webkit-text-stroke:15px #1b1b1f;paint-order:stroke fill;text-transform:uppercase}
.mots .on{color:#F7C52B}
.flot{position:absolute;left:0;right:0;text-align:center;font-family:Anton;font-size:96px;color:#7CD67A;-webkit-text-stroke:14px #1b1b1f;paint-order:stroke fill}
"""
