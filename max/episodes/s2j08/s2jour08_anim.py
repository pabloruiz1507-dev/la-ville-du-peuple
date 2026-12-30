# SAISON 2 · JOUR 8 (30/12) : 0 commentaire → A espionner Kylian le DJ (0 €), choisi par Claude
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j08"
shutil.rmtree(TRAVAIL, ignore_errors=True)

_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')
anim.VOIX["robert"] = ("fr-FR-YvesNeural", "-10%", "-20Hz", "ROBERT", "#E8524A")

anim.VOIX["ginette"] = ("fr-BE-CharlineNeural", "+2%", "-12Hz", "GINETTE", "#E0457B")


def ginette(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Ginette, la rivale du loto : permanente violette, gilet fuchsia, grandes créoles dorées, grain de beauté."""
    e = {"colere": "normal", "frime": "joie"}.get(expr, expr)
    s = persos.mamie(cx, cy, e, parle, cligne, regard)
    s = s.replace("#8E5CC2", "#E0457B").replace("#D8D8DC", "#A77BE0").replace("#A9A9B0", "#7E55B8").replace("#F2C230", "#1b1b1f")
    s = s.replace("#9C9C9C", "#5A3A8A")   # sourcil foncé
    extra = ""
    for sx in (-1, 1):   # grandes créoles dorées
        extra += f'<circle cx="{cx+sx*152}" cy="{cy+95}" r="34" fill="none" stroke="{K}" stroke-width="13"/><circle cx="{cx+sx*152}" cy="{cy+95}" r="34" fill="none" stroke="#F2C230" stroke-width="7"/>'
    extra += f'<circle cx="{cx+70}" cy="{cy+90}" r="8" fill="#5A3A2A"/>'   # grain de beauté
    if expr == "colere":   # sourcils froncés
        extra += f'<path d="M{cx-110},{cy-95} L{cx-30},{cy-60} M{cx+110},{cy-95} L{cx+30},{cy-60}" stroke="#5A3A8A" stroke-width="18" stroke-linecap="round"/>'
        if parle <= 0.12:   # bouche boudeuse
            extra += f'<ellipse cx="{cx}" cy="{cy+118}" rx="60" ry="36" fill="#F8D4B2"/><path d="M{cx-40},{cy+125} Q{cx},{cy+98} {cx+40},{cy+125}" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return s[:-4] + extra + "</g>"


persos.ginette = ginette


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


def neige():
    r = random.Random(34)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".3"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(110):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def club():
    """Parc enneigé devant le club des aînés (enseigne)."""
    return parc2() + neige() + ('<g><rect x="250" y="250" width="580" height="110" rx="20" fill="#7A3E1E" stroke="#1b1b1f" stroke-width="8"/>'
                                '<text x="540" y="328" font-family="Anton" font-size="62" fill="#F7C52B" text-anchor="middle">CLUB DES AÎNÉS</text></g>')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=420, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')





def salle_dj():
    """Salle du club des aînés préparée pour le bal : guirlandes, banderole, rideaux rouges, spots."""
    o = rayons2("#3A2A6A", "#22184A")
    o += '<rect x="0" y="1380" width="1080" height="540" fill="#B8864E"/>'
    for i in range(0, 1080, 120):
        o += f'<rect x="{i}" y="1380" width="60" height="540" fill="#A6743F" opacity=".6"/>'
    o += '<path d="M0 1380 L1080 1380" stroke="#1b1b1f" stroke-width="8"/>'
    for x0, x1, sens in ((0, 150, 1), (1080, 930, -1)):   # rideaux rouges
        o += f'<path d="M{x0},0 L{x1},0 Q{x1-sens*30},700 {x1+sens*20},1380 L{x0},1380 Z" fill="#B01A24" stroke="#1b1b1f" stroke-width="8"/>'
        for k in range(1, 4):
            xx = x0 + (x1 - x0) * k / 4
            o += f'<path d="M{xx},0 Q{xx-sens*15},700 {xx+sens*10},1380" stroke="#7A0E16" stroke-width="10" fill="none" opacity=".7"/>'
    o += '<path d="M150 200 Q345 300 540 200 T930 200" stroke="#1b1b1f" stroke-width="5" fill="none"/>'
    cols = ["#E8343A", "#F7C52B", "#2BA84A", "#5BB8E8", "#E0457B"]
    for i in range(10):
        x = 190 + i * 78; y = 200 + 55 * abs(__import__("math").sin(((x - 150) / 390) * 3.1416))
        o += f'<path d="M{x-22},{y} L{x+22},{y} L{x},{y+48} Z" fill="{cols[i%5]}" stroke="#1b1b1f" stroke-width="4"/>'
    for x, c in ((300, "#F7C52B"), (780, "#5BB8E8")):   # faisceaux de spots
        o += f'<path d="M{x},120 L{x-160},1380 L{x+160},1380 Z" fill="{c}" opacity=".13"/>'
        o += f'<rect x="{x-35}" y="90" width="70" height="60" rx="12" fill="#1b1b1f"/><circle cx="{x}" cy="150" r="22" fill="{c}"/>'
    o += ('<g><rect x="230" y="380" width="620" height="100" rx="18" fill="#7A3E1E" stroke="#1b1b1f" stroke-width="8"/>'
          '<text x="540" y="452" font-family="Anton" font-size="58" fill="#F7C52B" text-anchor="middle">GRAND BAL DES AÎNÉS</text></g>')
    return o


def platines(x=880, y=1270):
    """Table de DJ avec deux platines et une enceinte, à droite (Kylian derrière)."""
    s = f'<g><rect x="{x-200}" y="{y}" width="400" height="650" fill="#1b1b1f" stroke="{K}" stroke-width="8"/>'
    s += f'<rect x="{x-215}" y="{y-30}" width="430" height="44" rx="8" fill="#3A3A44" stroke="{K}" stroke-width="8"/>'
    for dx in (-100, 100):
        s += f'<ellipse cx="{x+dx}" cy="{y-30}" rx="78" ry="20" fill="#2A2A30" stroke="#5BB8E8" stroke-width="5"/><ellipse cx="{x+dx}" cy="{y-32}" rx="18" ry="6" fill="#E8343A"/>'
    s += f'<text x="{x}" y="{y+140}" font-family="Anton" font-size="70" fill="#E0457B" text-anchor="middle">DJ KYKY</text>'
    s += f'<circle cx="{x}" cy="{y+300}" r="90" fill="#2A2A30" stroke="#5BB8E8" stroke-width="8"/><circle cx="{x}" cy="{y+300}" r="34" fill="#16161c" stroke="#5BB8E8" stroke-width="5"/>'
    return s + '</g>'


CHOIX = tampon("A 🕵️ ESPIONNER KYLIAN LE DJ · 0 €", "#1b1b1f", 330, -3, 54)
AUTEUR = tampon("0 COMMENTAIRE… J'AI CHOISI !", "#2E7D32", 450, 3, 56)
CACHES = tampon("🕵️ CACHÉS DERRIÈRE LE RIDEAU", "#B01A24", 560, -2, 58)
PLAYLIST = carte("🎧", "PLAYLIST DU BAL :", "0 ROCK · 100 % TECHNO", top=560, rot=2)
BANANE = tampon("🍌 LA BANANE DÉPASSE !", "#F2A20C", 560, 3, 66)
DEFI = carte("🔊", "DÉFI DE KYLIAN :", "UNE MAMIE SUR LA TECHNO", top=560, rot=-2)
BOUM = tampon("🔊 BOUM BOUM BOUM", "#1b1b1f", 560, -3, 70)
UNE = carte("🎸", "1 CHANSON ROCK AU BAL", "PROMIS !", top=560, rot=2, c2="#2E7D32")
ARME = tampon("😈 L'ARME SECRÈTE DE GINETTE…", "#E0457B", 420, -2, 56)
COEUR = tampon("❤️ CŒUR DE MAMIE : 85 → 90/100", "#E8343A", 560, 3, 58)


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 9 · 💰 8 €</div>'
        + opt("A", "💿 DISQUE DE ROCK 1964 POUR LE BAL · 8 €") + opt("B", "💇 RELOOKING DE MAMIE CHEZ MOMO · 10 €") + opt("C", "💼 PETIT BOULOT CHEZ MOMO · GAIN")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
KY = dict(type="kylian")
FG = platines()
plans = [
    dict(bg=salle_dj, cam=(1.0, 1.12, 540, 1000), fg=FG, bandeau="SAISON 2 · JOUR 8", intro=0.2,
         titre=('ON ESPIONNE<br>LE <span class="r">DJ</span> DU BAL', 0.0, 3.0),
         persos={"kylian": dict(KY, x=880, y=1060, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Saison deux, jour huit, personne n'a commenté, alors j'ai choisi A, on espionne Kylian le DJ !", {"nosub": True, "ov": [CHOIX, AUTEUR]})]),
    dict(bg=salle_dj, cam=(1.0, 1.1, 540, 1050), fg=FG,
         persos={"max": dict(MS, x=170, y=1080, s=0.72, expr="peur", regard=14),
                 "mamie": dict(MA, x=430, y=1110, s=0.68, expr="choc", regard=14),
                 "kylian": dict(KY, x=880, y=1060, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Salle du club des aînés, Max et Mamie se cachent derrière le grand rideau rouge.", {"ov": [CACHES]}),
                 ("max", "Chut Mamie, Kylian installe ses platines, écoute bien son plan.", {"expr": {"max": "normal"}}),
                 ("kylian", "Tata Ginette me paie vingt euros, au bal, zéro rock, que de la techno !", {"ov": [PLAYLIST], "expr": {"kylian": "joie"}}),
                 ("mamie", "De la techno, mais Robert a quatre-vingt-un ans, il va perdre son béret !", {"expr": {"mamie": "choc", "max": "choc"}})]),
    dict(bg=salle_dj, cam=(1.02, 1.14, 540, 1050), fg=FG,
         persos={"max": dict(MS, x=200, y=1080, s=0.8, expr="choc", regard=14),
                 "kylian": dict(KY, x=880, y=1060, s=0.8, expr="colere", regard=-14)},
         lignes=[("narr", "Problème, la banane de Max dépasse du rideau, et elle brille sous les spots.", {"ov": [BANANE], "expr": {"kylian": "choc"}}),
                 ("kylian", "Je te vois, Max, ta banane dépasse du rideau, sors de là !", {"expr": {"kylian": "colere"}}),
                 ("max", "Kylian, si tu passes de la techno, tu gâches le bal de Mamie et Robert !", {"geste": {"max": "explique"}, "expr": {"max": "normal"}}),
                 ("kylian", "Prouve-moi qu'une mamie danse sur ma techno, et je change d'avis !", {"ov": [DEFI], "geste": {"max": None}, "expr": {"kylian": "frime"}})]),
    dict(bg=salle_dj, cam=(1.04, 1.16, 540, 1050), fg=FG,
         persos={"mamie": dict(MA, x=220, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=880, y=1060, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Kylian met le son à fond, boum boum boum, et Mamie se met à danser.", {"ov": [BOUM], "geste": {"mamie": "danse"}}),
                 ("mamie", "Le rock de mille neuf cent soixante-quatre marche sur tout, même sur ta machine à boum !", {"geste": {"mamie": "hourra"}, "expr": {"kylian": "choc"}, "float": "❤️ +5", "hud": (8, 90)}),
                 ("kylian", "Bon d'accord, une chanson de rock au bal, une seule, mais tata Ginette a une arme secrète !", {"ov": [UNE, ARME], "geste": {"mamie": None}, "expr": {"kylian": "joie", "mamie": "choc"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="joie")},
         lignes=[("narr", "Une seule chanson rock, il faut la parfaite, à vous de choisir : A, un disque de rock de mille neuf cent soixante-quatre. B, le relooking de Mamie chez Momo. C, un petit boulot chez Momo pour la tirelire.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour08.mp4"), hud0=(8, 8, 85), pill="SAISON 2 · JOUR 8 · VOUS AVEZ CHOISI A", travail=TRAVAIL)
