# SAISON 2 · JOUR 4 (26/12) : vote C (@truck_spott30) → inviter Robert à goûter la soupe de Mamie (2 €)
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j04"
shutil.rmtree(TRAVAIL, ignore_errors=True)

_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')
anim.VOIX["robert"] = ("fr-FR-YvesNeural", "-10%", "-20Hz", "ROBERT", "#E8524A")


def robert(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Robert, 81 ans : béret rouge brodé « R. », grosse moustache blanche, gilet marron, nœud papillon rouge."""
    by = cy + 190
    d = (f'M{cx-300},{by+1100} L{cx-288},{by+130} Q{cx-278},{by+40} {cx-170},{by+10} L{cx+170},{by+10} '
         f'Q{cx+278},{by+40} {cx+288},{by+130} L{cx+300},{by+1100} Z')
    s = f'<path d="{d}" fill="#8A5A34" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_de(s, "#8A5A34", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', 0.22)
    for i in range(0, 8):   # mailles du gilet
        s += f'<path d="M{cx-250},{by+120+i*110} Q{cx-150},{by+150+i*110} {cx-60},{by+120+i*110} M{cx+60},{by+120+i*110} Q{cx+150},{by+150+i*110} {cx+250},{by+120+i*110}" stroke="#6E4524" stroke-width="5" fill="none"/>'
    s += f'<path d="M{cx-80},{by+8} L{cx+80},{by+8} L{cx+20},{by+800} L{cx-20},{by+800} Z" fill="#F4EEE0" stroke="{K}" stroke-width="6"/>'
    for i in range(4):
        s += f'<circle cx="{cx+40}" cy="{by+200+i*130}" r="12" fill="#3A2412" stroke="{K}" stroke-width="3"/>'
    s += (f'<path d="M{cx},{by+40} L{cx-60},{by+10} L{cx-60},{by+75} Z M{cx},{by+40} L{cx+60},{by+10} L{cx+60},{by+75} Z" fill="#D2232E" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
          f'<circle cx="{cx}" cy="{by+42}" r="14" fill="#B01A24" stroke="{K}" stroke-width="4"/>')
    s += f'<path d="M{cx-58},{cy+120} L{cx-58},{cy+200} Q{cx},{cy+225} {cx+58},{cy+200} L{cx+58},{cy+120} Z" fill="#E0A982" stroke="{K}" stroke-width="{SW}"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*152}" cy="{cy+18}" rx="30" ry="44" fill="#E6B08A" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+5}" rx="150" ry="168" fill="#EDBC96" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 150, 168)
    s += f'<ellipse cx="{cx-98}" cy="{cy+62}" rx="30" ry="17" fill="#F08A80" opacity=".6"/><ellipse cx="{cx+98}" cy="{cy+62}" rx="30" ry="17" fill="#F08A80" opacity=".6"/>'
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*120},{cy-10} q{sx*14},12 {sx*4},26 M{cx+sx*112},{cy+20} q{sx*12},10 {sx*4},22" fill="none" stroke="#C08A66" stroke-width="4"/>'
    s += f'<path d="M{cx-70},{cy-120} q35,-10 70,0 q35,-10 70,0" stroke="#C08A66" stroke-width="4" fill="none" opacity=".7"/>'
    e = {"joie": "joie", "rire": "joie", "choc": "choc", "triste": "triste", "peur": "choc"}.get(expr, "normal")
    s += _eyes(cx, cy, e, cligne=cligne, regard=regard, iris="#3E6E5A")
    for sx in (-1, 1):   # gros sourcils blancs broussailleux
        lift = -14 if expr in ("choc", "joie", "rire") else (10 if expr == "triste" else 0)
        s += f'<path d="M{cx+sx*25},{cy-70+lift} Q{cx+sx*70},{cy-98+lift} {cx+sx*118},{cy-74+lift}" fill="none" stroke="#F2F2F2" stroke-width="22" stroke-linecap="round"/>'
        s += f'<path d="M{cx+sx*25},{cy-70+lift} Q{cx+sx*70},{cy-98+lift} {cx+sx*118},{cy-74+lift}" fill="none" stroke="#B9B9C2" stroke-width="4" stroke-dasharray="8 10"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+42}" rx="30" ry="26" fill="#E09A78" stroke="{K}" stroke-width="6"/>'
    # bouche
    if parle > 0.12:
        s += f'<ellipse cx="{cx}" cy="{cy+128}" rx="{30+parle*10:.0f}" ry="{8+parle*20:.0f}" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+128}" rx="22" ry="28" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr in ("joie", "rire"):
        s += f'<path d="M{cx-50},{cy+112} Q{cx},{cy+168} {cx+50},{cy+112} Z" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    else:
        s += f'<path d="M{cx-36},{cy+126} Q{cx},{cy+138} {cx+36},{cy+126}" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # grosse moustache blanche en guidon
    s += (f'<path d="M{cx},{cy+78} Q{cx-60},{cy+62} {cx-105},{cy+90} Q{cx-130},{cy+100} {cx-128},{cy+72} Q{cx-140},{cy+118} {cx-95},{cy+118} '
          f'Q{cx-45},{cy+112} {cx},{cy+98} Q{cx+45},{cy+112} {cx+95},{cy+118} Q{cx+140},{cy+118} {cx+128},{cy+72} Q{cx+130},{cy+100} {cx+105},{cy+90} Q{cx+60},{cy+62} {cx},{cy+78} Z" '
          f'fill="#FAFAFA" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    # touffes blanches sur les côtés
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*150},{cy+30} Q{cx+sx*178},{cy-40} {cx+sx*140},{cy-90} Q{cx+sx*120},{cy-30} {cx+sx*132},{cy+30} Z" fill="#F2F2F2" stroke="{K}" stroke-width="5"/>'
    # béret rouge
    s += (f'<path d="M{cx-175},{cy-95} Q{cx-200},{cy-230} {cx-20},{cy-245} Q{cx+170},{cy-250} {cx+200},{cy-150} Q{cx+205},{cy-100} {cx+150},{cy-100} '
          f'Q{cx},{cy-125} {cx-150},{cy-80} Q{cx-180},{cy-75} {cx-175},{cy-95} Z" fill="#D2232E" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    s += f'<path d="M{cx-150},{cy-130} Q{cx},{cy-160} {cx+170},{cy-140}" stroke="#A3161F" stroke-width="10" fill="none" opacity=".7"/>'
    s += f'<path d="M{cx+10},{cy-248} q6,-26 22,-20" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M{cx-80},{cy-215} Q{cx},{cy-235} {cx+80},{cy-220}" stroke="#F05A60" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
    s += f'<text x="{cx+120}" y="{cy-150}" font-family="Anton" font-size="48" fill="#F7C52B" stroke="{K}" stroke-width="2" text-anchor="middle">R.</text>'
    return f'<g>{s}</g>'


persos.robert = robert


def soupe(x=540, y=1500, s=1.0, vapeur=True):
    """Grosse soupière de Mamie Jo (motifs fleuris) sur une nappe, vapeur en cœurs."""
    o = f'<rect x="0" y="{y+40}" width="1080" height="{1920-y}" fill="#F3E3C3" stroke="{K}" stroke-width="8"/>'
    for k in range(0, 1080, 90):
        o += f'<rect x="{k}" y="{y+40}" width="45" height="{1920-y}" fill="#E8524A" opacity=".35"/>'
    o += f'<ellipse cx="{x}" cy="{y+30}" rx="{230*s:.0f}" ry="{40*s:.0f}" fill="#fff" stroke="{K}" stroke-width="7"/>'
    o += (f'<path d="M{x-200*s:.0f},{y-130*s:.0f} Q{x-210*s:.0f},{y+20*s:.0f} {x},{y+30*s:.0f} Q{x+210*s:.0f},{y+20*s:.0f} {x+200*s:.0f},{y-130*s:.0f} Z" '
          f'fill="#FFFDF6" stroke="{K}" stroke-width="7"/>')
    for k in (-120, 0, 120):
        o += f'<circle cx="{x+k*s:.0f}" cy="{y-50*s:.0f}" r="{22*s:.0f}" fill="#7FB0E8" stroke="{K}" stroke-width="3"/><circle cx="{x+k*s:.0f}" cy="{y-50*s:.0f}" r="{8*s:.0f}" fill="#F7C52B"/>'
    o += f'<ellipse cx="{x}" cy="{y-130*s:.0f}" rx="{200*s:.0f}" ry="{36*s:.0f}" fill="#9CBF4A" stroke="{K}" stroke-width="7"/>'
    o += f'<ellipse cx="{x-40*s:.0f}" cy="{y-135*s:.0f}" rx="{40*s:.0f}" ry="{10*s:.0f}" fill="#C9E07A" opacity=".8"/>'
    for sx in (-1, 1):
        o += f'<path d="M{x+sx*200*s:.0f},{y-110*s:.0f} q{sx*50*s:.0f},10 {sx*30*s:.0f},60" stroke="{K}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M{x+60*s:.0f},{y-140*s:.0f} L{x+150*s:.0f},{y-330*s:.0f}" stroke="#B9B9C2" stroke-width="{18*s:.0f}" stroke-linecap="round"/><path d="M{x+60*s:.0f},{y-140*s:.0f} L{x+150*s:.0f},{y-330*s:.0f}" stroke="{K}" stroke-width="4" fill="none" opacity=".4"/>'
    if vapeur:
        for k, (dx, dy) in enumerate(((-90, -230), (10, -300), (-30, -400))):
            cx_, cy_ = x + dx * s, y + dy * s
            o += (f'<path d="M{cx_:.0f},{cy_+20:.0f} C{cx_-40:.0f},{cy_-10:.0f} {cx_-30:.0f},{cy_-40:.0f} {cx_:.0f},{cy_-20:.0f} C{cx_+30:.0f},{cy_-40:.0f} {cx_+40:.0f},{cy_-10:.0f} {cx_:.0f},{cy_+20:.0f} Z" '
                  f'fill="#FF8FA3" opacity="{0.85-k*0.2:.2f}" stroke="#fff" stroke-width="3"/>')
    return o


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=320, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')


CHOIX = tampon("C 🍲 INVITER ROBERT À GOÛTER LA SOUPE · 2 €", "#1b1b1f", 330, -3, 50)
AUTEUR = tampon("MERCI @TRUCK_SPOTT30 !", "#2E7D32", 450, 3, 56)
INVIT = carte("💌", "CARTON D'INVITATION · −2 €", "« SOUPE CHEZ MAMIE JO, MIDI »")
SONNE = tampon("🔔 DING DONG !", "#F7A21B", 330, 3, 80)
BERET = carte("🧢", "R. COMME…", "ROBERT !", rot=2)
GOUTE = tampon("🥄 1 CUILLÈRE… 2… 3…", "#1F4E8C", 330, -3, 66)
BAL64 = carte("🕺💃", "BAL DE 1964 :", "C'ÉTAIT DÉJÀ EUX !", rot=-2)
COEUR = tampon("❤️ CŒUR DE MAMIE : 24 → 38/100", "#E8343A", 330, 3, 60)
SMS = ('<div style="position:absolute;left:120px;right:120px;top:320px;background:#fff;border:7px solid #1b1b1f;border-radius:34px;padding:18px 30px;transform:rotate(-2deg)">'
       '<div style="font-family:Anton;font-size:44px;color:#C8202A">📱 GINETTE 😈</div>'
       '<div style="font-family:Nunito;font-weight:900;font-size:46px;color:#1b1b1f">Robert, où es-tu ?! Répétition du bal à 15h. AVEC MOI.</div></div>')


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 5 · 💰 7 €</div>'
        + opt("A", "🕵️ ESPIONNER LA RÉPÉTITION DE GINETTE · 0 €") + opt("B", "🎲 DÉFIER GINETTE AU LOTO · 2 €") + opt("C", "💌 RENDRE LE BÉRET AVEC UN MOT DOUX · 0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
RO = dict(type="robert")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 4", intro=0.2,
         titre=('ROBERT VA-T-IL<br>AIMER LA <span class="r">SOUPE</span> ?', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Saison deux, jour quatre, vous avez choisi C : on invite Robert à goûter la soupe de Mamie !", {"nosub": True, "ov": [CHOIX, AUTEUR]})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="determine", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Avec deux euros, Max achète un carton d'invitation, et le glisse sous la porte de Robert.", {"ov": [INVIT], "float": "−2 €", "hud": (7, 24)}),
                 ("mamie", "Ma soupe de soixante-quatre est prête, poireaux, patates, et beaucoup d'amour !", {"geste": {"mamie": "explique"}}),
                 ("max", "Mamie, il arrive à midi, range ton dentier de rechange !", {"geste": {"mamie": None, "max": "explique"}, "expr": {"mamie": "choc"}})]),
    dict(bg=salon2, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=200, y=1080, s=0.8, expr="choc", regard=14),
                 "robert": dict(RO, x=1500, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Ding dong ! Un papi entre, avec des chaussures de danse toutes vernies.", {"ov": [SONNE], "move": {"robert": (850, 1080, 0.8)}}),
                 ("max", "Monsieur, c'est vous le mystérieux R. du béret rouge ?", {"geste": {"max": "explique"}}),
                 ("robert", "R comme Robert, mon garçon, et je cherche ce béret depuis Noël !", {"ov": [BERET], "geste": {"max": None}, "expr": {"max": "joie"}})]),
    dict(bg=salon2, cam=(1.0, 1.14, 540, 1050), fg=soupe(540, 1520, 0.9),
         persos={"robert": dict(RO, x=200, y=1080, s=0.8, expr="neutre", regard=14),
                 "mamie": dict(MA, x=880, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Moment de vérité, Robert goûte la soupe, une cuillère, puis deux, puis trois.", {"ov": [GOUTE]}),
                 ("robert", "Cette soupe, c'est celle du bal de soixante-quatre, Josette, c'était toi ?", {"ov": [BAL64], "expr": {"robert": "choc"}}),
                 ("mamie", "Oui Robert, et tu m'avais marché sur les pieds toute la soirée !", {"ov": [BAL64], "geste": {"mamie": "hourra"}, "expr": {"mamie": "joie", "robert": "joie"}})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("max", "Mamie, ton cœur grimpe à trente-huit, c'est le grand amour !", {"ov": [COEUR], "float": "❤️ +14", "hud": (7, 38), "geste": {"max": "hourra", "mamie": "danse"}})]),
    dict(bg=salon2, cam=(1.04, 1.14, 540, 1050),
         persos={"robert": dict(RO, x=200, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=880, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Mais soudain, le téléphone de Robert sonne, c'est Ginette.", {"ov": [SMS]}),
                 ("robert", "Ginette m'a inscrit au bal sans me demander, je n'ose pas lui dire non.", {"ov": [SMS], "expr": {"robert": "triste"}}),
                 ("mamie", "Laisse-moi faire, Ginette, je la connais depuis le loto !", {"geste": {"mamie": "explique"}, "expr": {"mamie": "colere"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="colere")},
         lignes=[("narr", "Demain, à vous de choisir : A, espionner la répétition de Ginette. B, défier Ginette au loto. C, rendre le béret avec un mot doux.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour04.mp4"), hud0=(4, 9, 24), pill="SAISON 2 · JOUR 4 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
