import sys, os, shutil, math
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from persos import K
from decors import rayons2, salon2, _defs

# directeur(), maison() et gateau() viennent du Jour 28 (copie locale à côté de ce script)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from j28_lib import directeur, maison

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j30"
shutil.rmtree(TRAVAIL, ignore_errors=True)

anim.VOIX["directeur"] = ("fr-CH-FabriceNeural", "-6%", "-12Hz", "LE DIRECTEUR", "#C0C6D0")
persos.directeur = directeur

_max_orig = persos.max_


def _pull(cx, cy, t):
    """Motif du pull de Noël : bande zigzag, sapin, guirlande qui clignote (couleurs qui tournent avec t)."""
    by = cy + 190
    s = ''
    for yy in (by + 120, by + 730):
        pts = " ".join(f"{cx-285+i*30},{yy + (18 if i % 2 else -18)}" for i in range(20))
        s += f'<polyline points="{pts}" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linejoin="round"/>'
    s += f'<path d="M{cx},{by+200} L{cx+110},{by+470} L{cx-110},{by+470} Z" fill="#1E9E4A" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<rect x="{cx-22}" y="{by+470}" width="44" height="40" fill="#7A4A22" stroke="{K}" stroke-width="5"/>'
    s += f'<path d="M{cx},{by+165} l10,20 22,3 -16,15 4,22 -20,-10 -20,10 4,-22 -16,-15 22,-3 Z" fill="#F7C52B" stroke="{K}" stroke-width="4"/>'
    cols = ["#FF3B3B", "#FFE14D", "#4DD0FF", "#7CFF6B"]
    k = int(t * 4)
    lum = [(cx - 60, by + 300), (cx + 45, by + 340), (cx - 30, by + 410), (cx + 70, by + 440), (cx - 80, by + 455), (cx + 5, by + 260)]
    for i, (x, y) in enumerate(lum):
        c = cols[(i + k) % 4]
        s += f'<circle cx="{x}" cy="{y}" r="26" fill="{c}" opacity=".45"/><circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="{K}" stroke-width="3"/>'
    return s


_hoodie_orig = persos._hoodie
_PULL = {"on": False, "t": 0.0}


def _hoodie(cx, cy, tenue):
    h = _hoodie_orig(cx, cy, tenue)
    return h + _pull(cx, cy, _PULL["t"]) if _PULL["on"] else h
persos._hoodie = _hoodie


def max_(cx, cy, tenue="sweat_tache", t=0.0, **kw):
    if tenue != "pull_noel":
        return _max_orig(cx, cy, tenue=tenue, t=t, **kw)
    _PULL.update(on=True, t=t)
    try:
        s = _max_orig(cx, cy, tenue="sweat_bleu", t=t, **kw)
    finally:
        _PULL["on"] = False
    return s.replace("#2A9D8F", "#C8202A").replace("#1F7A70", "#8E1620")
persos.max_ = max_


def gui():
    return ('<path d="M540,0 L540,250" stroke="#1b1b1f" stroke-width="6"/>'
            '<path d="M540,250 q-90,-20 -120,40 q70,30 120,-40 Z M540,250 q90,-20 120,40 q-70,30 -120,-40 Z" fill="#3E8A4E" stroke="#111" stroke-width="5"/>'
            '<circle cx="528" cy="268" r="14" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="552" cy="272" r="14" fill="#fff" stroke="#111" stroke-width="4"/>'
            '<path d="M515,245 q25,-30 50,0" fill="none" stroke="#C8202A" stroke-width="12"/>')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')



CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">A 💍 COLLIER BANANE EN OR<br>+ B 💌 DÉCLARATION SOUS LE GUI</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">choix de @truck_spott30 et @roma.nvr_08 🏆</div></div>')
MANQUE = tampon("💰 12 € … IL MANQUE 3 € !", "#E8343A", 700, 3, 62)
KYL = tampon("🤝 KYLIAN REND LES 4 € !", "#2E7D32", 330, -3, 62)
CAISSE = tampon("💰 12 € + 4 € − 15 € = 1 €", "#2E7D32", 330, 3, 60)
GUI = tampon("🌿 SOUS LE GUI…", "#1E7A3E", 330, -3, 66)
COLLIER = ('<div style="position:absolute;left:0;right:0;top:420px;text-align:center"><span style="display:inline-block;background:radial-gradient(#FFE88A,#D4A017);'
           'border:8px solid #1b1b1f;border-radius:50%;width:190px;height:190px;line-height:190px;font-size:120px">🍌</span>'
           '<div style="font-family:Anton;font-size:56px;color:#F7C52B;-webkit-text-stroke:3px #1b1b1f">COLLIER BANANE EN OR</div></div>')
OUI = tampon("❤️ ELLE A DIT OUI !", "#E8343A", 330, 3, 84)
FIN = tampon("✨ 100/100 · 30 JOURS · MISSION RÉUSSIE", "#7A3EA0", 330, -3, 50)


def opt(e, t, prix=""):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">FIN DE LA SAISON 1 · ET APRÈS ?</div>'
        + opt("A", "❤️ SAISON 2 : MAX ET INÈS") + opt("B", "😎 30 JOURS POUR KYLIAN") + opt("C", "👵 30 JOURS POUR MAMIE JO")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MP = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="chemise", brille=True)
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 30", intro=0.2,
         titre=('LE <span class="r">DERNIER</span><br>JOUR', 0.0, 3.0),
         persos={"max": dict(MP, x=540, y=1000, s=1.0, expr="peur")},
         lignes=[("narr", "Jour trente, le dernier jour, et aujourd'hui Max se déclare à Inès !", {"nosub": True}),
                 ("max", "Trente jours que j'attends ce moment, je tremble de partout !", {"geste": {"max": "explique"}})]),
    dict(bg=lambda: rayons2("#1E7A3E", "#0F4A24"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MP, x=540, y=1000, s=1.0, expr="fier")},
         lignes=[("narr", "Vous avez choisi A et B, merci truck spotte et Roma ! Le collier banane en or, et la déclaration sous le gui !", {"ov": [CHOIX]}),
                 ("max", "Le collier coûte quinze euros, et moi, j'en ai douze !", {"ov": [CHOIX, MANQUE], "expr": {"max": "choc"}})]),
    dict(bg=lambda: rayons2("#2E5AA8", "#1A3366"), cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MP, x=250, y=1060, s=0.8, expr="triste", regard=12),
                 "kylian": dict(type="kylian", x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("kylian", "Tiens, champion, les quatre euros de ma photo avec le Père Noël, je te les rends.", {"move": {"kylian": (820, 1060, 0.8)}, "ov": [KYL]}),
                 ("max", "Kylian, tu m'aides, toi ?", {"ov": [KYL], "expr": {"max": "choc"}}),
                 ("kylian", "Ton lutin banane m'a fait rire, on est quittes, va la chercher !", {"ov": [CAISSE], "hud": (1, 100), "float": "+4 € −15 €", "expr": {"kylian": "joie", "max": "joie"}})]),
    dict(bg=maison, fg=gui(), cam=(1.0, 1.12, 540, 900),
         persos={"max": dict(MP, x=330, y=1060, s=0.82, expr="gene", regard=12),
                 "ines": dict(type="ines", x=750, y=1080, s=0.78, expr="joie", regard=-12)},
         lignes=[("ines", "Ma surprise, Max, c'est juste au-dessus de ta tête, regarde.", {"ov": [GUI], "geste": {"ines": "explique"}}),
                 ("max", "Il y a trente jours je sentais le fromage, aujourd'hui je t'offre ce collier.", {"ov": [COLLIER], "expr": {"max": "fier"}}),
                 ("max", "Inès, est-ce que tu veux sortir avec moi ?", {"ov": [GUI], "expr": {"max": "peur"}})]),
    dict(bg=maison, fg=gui(), cam=(1.05, 1.2, 540, 900),
         persos={"max": dict(MP, x=330, y=1060, s=0.82, expr="choc", regard=12),
                 "ines": dict(type="ines", x=750, y=1080, s=0.78, expr="rire", regard=-12)},
         lignes=[("ines", "Oui ! Et tu sais quoi, tu me plaisais déjà avec ton mono-sourcil !", {"ov": [OUI], "geste": {"ines": "hourra"}})]),
    dict(bg=maison, cam=(1.0, 1.15, 540, 1000),
         persos={"max": dict(MP, x=200, y=1070, s=0.74, expr="joie", regard=12),
                 "ines": dict(type="ines", x=540, y=1090, s=0.7, expr="rire", regard=12),
                 "mamie": dict(type="mamie", x=1500, y=1060, s=0.8, expr="joie", regard=-12)},
         lignes=[("mamie", "Je le savais, j'ai tout entendu derrière la porte !", {"move": {"mamie": (860, 1060, 0.8)}, "geste": {"mamie": "danse"}}),
                 ("mamie", "Trente jours, trente défis, et c'est vous, les abonnés, qui avez tout choisi !", {"ov": [FIN], "geste": {"max": "danse", "mamie": "danse", "ines": "hourra"}})]),
    dict(bg=lambda: rayons2("#7A3EA0", "#4A2266"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MP, x=540, y=1380, s=0.5, expr="joie")},
         lignes=[("narr", "Fin de la saison un ! Et maintenant, on fait quoi ? Commente A, B ou C !", {"ov": [VOTE]}),
                 ("narr", "Abonne-toi pour la suite, et merci d'avoir tout choisi avec Max !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour30.mp4"), hud0=(30, 12, 100), pill="JOUR 30 · VOUS AVEZ CHOISI A + B", travail=TRAVAIL)
