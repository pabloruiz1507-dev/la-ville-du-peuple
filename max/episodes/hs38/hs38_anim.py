# HORS-SÉRIE 38 (perte) : « La fusée de Kylian » — réveillon au club des aînés, Kylian vend à Max une fausse fusée 4 €, pschitt, Mamie lui fait rendre 1 €, −3 €
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs38"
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


def mamie_star(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Mamie Jo relookée : choucroute 1964 géante + ruban rouge à pois + rouge à lèvres."""
    s = persos.mamie(cx, cy, expr, parle, cligne, regard)
    col = "#E4E4EA"
    x = (f'<path d="M{cx-160},{cy-120} C{cx-210},{cy-330} {cx-120},{cy-470} {cx},{cy-475} C{cx+120},{cy-470} {cx+210},{cy-330} {cx+160},{cy-120} '
         f'Q{cx+90},{cy-150} {cx},{cy-140} Q{cx-90},{cy-150} {cx-160},{cy-120} Z" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
    for yy in (-400, -330, -260, -190):
        x += f'<path d="M{cx-120},{cy+yy} Q{cx},{cy+yy-30} {cx+120},{cy+yy}" fill="none" stroke="#B4B4BE" stroke-width="5"/>'
    x += f'<path d="M{cx-165},{cy-150} Q{cx},{cy-200} {cx+165},{cy-150} L{cx+160},{cy-120} Q{cx},{cy-165} {cx-160},{cy-120} Z" fill="#E8343A" stroke="{K}" stroke-width="6"/>'
    for k in range(-3, 4):
        x += f'<circle cx="{cx+k*42}" cy="{cy-158+abs(k)*4}" r="7" fill="#fff"/>'
    x += (f'<path d="M{cx+140},{cy-160} l70,-50 l10,70 Z M{cx+140},{cy-160} l80,20 l-50,55 Z" fill="#E8343A" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    x += '<g opacity=".9">' + ''.join(f'<path d="M{cx+dx},{cy+dy} l8,-22 l8,22 l22,8 l-22,8 l-8,22 l-8,-22 l-22,-8 Z" fill="#FFF4C2"/>' for dx, dy in ((-200, -420), (190, -360), (-150, -250))) + '</g>'
    return s[:-4] + x + "</g>"


persos.mamie_star = mamie_star

def neige():
    r = random.Random(35)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".3"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(110):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=420, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')







def reveillon():
    """Parc enneigé de nuit devant le club des aînés, guirlandes et banderole BONNE ANNÉE."""
    r = random.Random(38)
    s = parc2() + '<rect width="1080" height="1920" fill="#0A1030" opacity=".55"/>' + neige()
    for _ in range(40):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,420)}" r="{r.randint(2,4)}" fill="#FFF7C8" opacity=".9"/>'
    s += ('<g><rect x="250" y="440" width="580" height="100" rx="20" fill="#7A3E1E" stroke="#1b1b1f" stroke-width="8"/>'
          '<text x="540" y="512" font-family="Anton" font-size="58" fill="#F7C52B" text-anchor="middle">CLUB DES AÎNÉS</text></g>')
    s += '<path d="M0 600 Q270 680 540 610 T1080 620" stroke="#1b1b1f" stroke-width="6" fill="none"/>'
    cols = ["#E8343A", "#F7C52B", "#2E9E4F", "#3A7BE0", "#E0457B"]
    for i in range(18):
        x = 30 + i * 60; y = 600 + 50 * abs(((x % 540) / 270) - 1) * -1 + 50
        s += f'<circle cx="{x}" cy="{y:.0f}" r="13" fill="{cols[i%5]}" stroke="#1b1b1f" stroke-width="4"/><circle cx="{x}" cy="{y:.0f}" r="26" fill="{cols[i%5]}" opacity=".25"/>'
    return s


def fusee(etat="neuve"):
    """Fusée de Kylian posée dans la neige (premier plan, centre)."""
    s = ('<g><path d="M540 860 L585 950 L585 1230 L495 1230 L495 950 Z" fill="#E8343A" stroke="#1b1b1f" stroke-width="9" stroke-linejoin="round"/>'
         '<path d="M495 1130 L450 1250 L495 1230 Z M585 1130 L630 1250 L585 1230 Z" fill="#F7C52B" stroke="#1b1b1f" stroke-width="8" stroke-linejoin="round"/>'
         '<rect x="502" y="1010" width="76" height="90" fill="#fff" stroke="#1b1b1f" stroke-width="5"/>'
         '<text x="540" y="1048" font-family="Anton" font-size="26" fill="#1b1b1f" text-anchor="middle">SUPER</text>'
         '<text x="540" y="1084" font-family="Anton" font-size="26" fill="#E8343A" text-anchor="middle">FUSÉE</text>'
         '<path d="M540 1230 q-14 30 6 60" stroke="#1b1b1f" stroke-width="6" fill="none"/></g>')
    if etat == "pschitt":
        s += ('<g opacity=".85"><circle cx="520" cy="820" r="40" fill="#C9C9D2"/><circle cx="575" cy="780" r="30" fill="#DADAE2"/><circle cx="540" cy="735" r="22" fill="#E6E6EC"/></g>'
              '<path d="M540 860 Q600 800 660 830 L820 760 L840 820 L680 880 Q620 900 560 880 Z" fill="#FAFAF5" stroke="#1b1b1f" stroke-width="6"/>'
              '<text x="745" y="828" font-family="Anton" font-size="28" fill="#1b1b1f" text-anchor="middle" transform="rotate(-22 745 828)">MADE IN KYLIAN</text>')
    return s


def feu():
    """Vrai feu d'artifice dans le ciel (gerbes colorées)."""
    s = ""
    for cx, cy, c in ((260, 250, "#F7C52B"), (800, 200, "#E0457B"), (540, 120, "#7CF29A")):
        for k in range(16):
            import math
            a = k * math.pi / 8
            s += f'<line x1="{cx}" y1="{cy}" x2="{cx+110*math.cos(a):.0f}" y2="{cy+110*math.sin(a):.0f}" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'
        s += f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fff"/>'
    return s


PRIX = carte("🚀", "FUSÉE MAGIQUE :", "4 EUROS", top=330, rot=2)
PAYE = tampon("💸 MAX PAIE : −4 EUROS", "#E8343A", 620, -3, 66)
PETIT = tampon("🔎 LIRE EN PETIT…", "#1b1b1f", 620, 3, 66)
PSCHITT = tampon("PSCHIIITT… 😂", "#E8343A", 640, -4, 90)
PQ = carte("🧻", "LA FUSÉE =", "UN ROULEAU DE PAPIER TOILETTE", top=330, rot=-2)
ROCK = tampon("🕺 LE VRAI FEU D'ARTIFICE : LE ROCK", "#E0457B", 620, 2, 54)
REND = carte("💶", "KYLIAN REND :", "+1 EURO", top=330, rot=2, c2="#1E8A3E")
COEUR = tampon("❤️ CŒUR DE MAMIE : 96 → 98/100", "#E8343A", 620, -2, 58)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#FF8A8A">💰 5 € − 4 € + 1 € = 2 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 10 est ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 🕺 Cours de rock avec Inès · 0 €<br>B 👗 Robe de bal de 1964 · 12 €<br>C 💼 Petit boulot chez Momo · gain</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MJ = dict(type="mamie_star")
KY = dict(type="kylian")
plans = [
    dict(bg=lambda: rayons2("#3A1A6C", "#0A0A2A"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('LA FUSÉE DE<br>KYLIAN FAIT <span class="r">PSCHITT</span><br>À MINUIT', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "C'est le réveillon au club des aînés, et Max veut offrir un feu d'artifice à Mamie Jo.", {"nosub": True})]),
    dict(bg=lambda: reveillon() + fusee(), cam=(1.0, 1.08, 540, 980),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="joie", regard=14),
                 "kylian": dict(KY, x=1500, y=1120, s=0.72, expr="frime", regard=-14)},
         lignes=[("kylian", "Super fusée magique, quatre euros seulement, elle écrit ton nom dans le ciel !", {"move": {"kylian": (890, 1120, 0.72)}, "ov": [PRIX], "geste": {"kylian": "explique"}}),
                 ("max", "Vendu, Mamie va adorer, tiens, voilà mes quatre euros !", {"ov": [PAYE], "float": "−4 €", "hud": (1, 96), "geste": {"max": "pouce"}}),
                 ("kylian", "Merci, et surtout, ne lis pas ce qui est écrit en tout petit.", {"ov": [PETIT], "expr": {"kylian": "joie", "max": "choc"}})]),
    dict(bg=lambda: reveillon() + fusee(), cam=(1.04, 1.18, 540, 900),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="joie", regard=14)},
         lignes=[("max", "Trois, deux, un, bonne année Mamie !", {"geste": {"max": "hourra"}})]),
    dict(bg=lambda: reveillon() + fusee("pschitt"), cam=(1.0, 1.1, 540, 980),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="choc", regard=14),
                 "kylian": dict(KY, x=890, y=1120, s=0.72, expr="peur", regard=-14)},
         lignes=[("narr", "La fusée fait pschitt, c'est un rouleau de papier toilette peint en rouge.", {"ov": [PSCHITT, PQ]})]),
    dict(bg=lambda: reveillon() + feu(), cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="joie", regard=14),
                 "mamie": dict(MJ, x=890, y=1120, s=0.72, expr="joie", regard=-14)},
         lignes=[("mamie", "Ce n'est pas grave mon chéri, le vrai feu d'artifice, c'est le rock de mille neuf cent soixante-quatre !", {"ov": [ROCK], "geste": {"mamie": "danse", "max": "danse"}})]),
    dict(bg=lambda: reveillon() + feu(), cam=(1.04, 1.14, 540, 1000),
         persos={"kylian": dict(KY, x=190, y=1120, s=0.72, expr="peur", regard=14),
                 "mamie": dict(MJ, x=890, y=1120, s=0.72, expr="colere", regard=-14)},
         lignes=[("mamie", "Et toi Kylian, rends-lui un euro, ou je te fais danser jusqu'à l'année prochaine !", {"geste": {"mamie": "explique"}}),
                 ("kylian", "D'accord, d'accord, voilà un euro, mais pas la danse, pitié !", {"ov": [REND, COEUR], "float": "+1 €", "hud": (2, 98), "expr": {"mamie": "joie"}})]),
    dict(bg=lambda: rayons2("#1F5E3A", "#0A2414"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quatre euros perdus, un euro rendu, la tirelire tombe à deux euros, mais le cœur de Mamie monte à quatre-vingt-dix-huit.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour dix est ouvert, A cours de rock avec Inès, B robe de bal, C petit boulot chez Momo, commente une lettre, abonne-toi, et bonne année !", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs38.mp4"), hud0=(9, 5, 96), pill="HORS-SÉRIE · LA FUSÉE DE KYLIAN", travail=TRAVAIL)
