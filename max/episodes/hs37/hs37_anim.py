# HORS-SÉRIE 37 (gain) : « Le béret envolé » — tempête, le béret de Robert coincé en haut du lampadaire, Kylian glisse, la banane de Max le récupère, +7 €
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs37"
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
    r = random.Random(35)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".3"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(110):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def lampadaire(beret=True):
    """Lampadaire du club (fond, au centre) avec le béret rouge accroché en haut."""
    s = ('<rect x="522" y="560" width="36" height="1000" fill="#2E3440" stroke="#1b1b1f" stroke-width="8"/>'
         '<path d="M470 560 L610 560 L585 500 L495 500 Z" fill="#3B4252" stroke="#1b1b1f" stroke-width="8"/>'
         '<ellipse cx="540" cy="575" rx="70" ry="18" fill="#FFE9A0" opacity=".8"/><circle cx="540" cy="600" r="120" fill="#FFE9A0" opacity=".18"/>')
    if beret:
        s += ('<g transform="rotate(-14 545 485)"><path d="M470 500 Q462 440 545 432 Q630 430 640 478 Q642 500 610 498 Q545 488 490 510 Q470 515 470 500 Z" fill="#D2232E" stroke="#1b1b1f" stroke-width="8"/>'
              '<text x="590" y="478" font-family="Anton" font-size="34" fill="#F7C52B">R.</text></g>')
    return s


def club_lampe(beret=True):
    return club() + lampadaire(beret)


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






RECOMP = tampon("🎁 RÉCOMPENSE : 7 EUROS", "#2E9E4F", 620, -3, 70)
RATE = tampon("KYLIAN : RATÉ 😂", "#E8343A", 620, 3, 76)
BANANE = tampon("BANANE ANTI-TEMPÊTE 💪", "#F2A10F", 620, -2, 70)
GAGNE = carte("💶", "ROBERT PAIE :", "+7 EUROS", top=380, rot=2, c2="#1E8A3E")
COEUR = tampon("❤️ CŒUR DE MAMIE : 90 → 93/100", "#E8343A", 620, -2, 58)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#7CF29A">💰 8 € + 7 € = 15 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 9 est ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 💿 Disque de rock 1964 · 8 €<br>B 💇 Relooking de Mamie chez Momo · 10 €<br>C ✂️ Petit boulot chez Momo · gain</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
RO = dict(type="robert")
KY = dict(type="kylian")
plans = [
    dict(bg=lambda: rayons2("#1E5A7A", "#0A1E2A"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('LE BÉRET DE<br>ROBERT <span class="r">S\'ENVOLE</span><br>DANS LA TEMPÊTE', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Ce soir, une tempête de neige souffle devant le club des aînés, et le béret de Robert s'envole.", {"nosub": True}),
                 ("max", "Il est coincé tout en haut du lampadaire, je m'en occupe !", {"geste": {"max": "explique"}, "expr": {"max": "fier"}})]),
    dict(bg=club_lampe, cam=(1.0, 1.08, 540, 980),
         persos={"max": dict(MS, x=200, y=1120, s=0.75, expr="choc", regard=14),
                 "robert": dict(RO, x=1500, y=1120, s=0.75, expr="triste", regard=-14)},
         lignes=[("robert", "Mon béret de mille neuf cent soixante-quatre, je donne sept euros à celui qui me le rapporte !", {"move": {"robert": (880, 1120, 0.75)}, "ov": [RECOMP], "expr": {"max": "joie"}})]),
    dict(bg=club_lampe, cam=(1.0, 1.1, 540, 980),
         persos={"max": dict(MS, x=200, y=1120, s=0.75, expr="joie", regard=14),
                 "kylian": dict(KY, x=1500, y=1120, s=0.75, expr="frime", regard=-14)},
         lignes=[("kylian", "Laisse faire le champion, je grimpe en deux secondes, regarde mes muscles !", {"move": {"kylian": (880, 1120, 0.75)}, "geste": {"kylian": "hourra"}}),
                 ("kylian", "Oh non, je glisse, il est complètement gelé ce lampadaire !", {"ov": [RATE], "expr": {"kylian": "peur", "max": "joie"}, "geste": {"kylian": "toupie"}})]),
    dict(bg=club_lampe, cam=(1.04, 1.16, 540, 900),
         persos={"max": dict(MS, x=540, y=1150, s=0.8, expr="fier")},
         lignes=[("max", "Pas besoin de grimper, je saute, et ma banane laquée attrape le béret !", {"ov": [BANANE], "geste": {"max": "hourra"}, "expr": {"max": "joie"}})]),
    dict(bg=lambda: club_lampe(False), cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=200, y=1120, s=0.75, expr="joie", regard=14),
                 "robert": dict(RO, x=880, y=1120, s=0.75, expr="joie", regard=-14)},
         lignes=[("robert", "Bravo petit, voilà tes sept euros, et dis à Josette que je l'attends au bal !", {"ov": [GAGNE], "float": "+7 €", "hud": (15, 90), "expr": {"max": "joie"}}),
                 ("max", "Promis Robert, et avec ça, Mamie peut enfin se faire relooker chez Momo !", {"geste": {"max": "pouce"}})]),
    dict(bg=lambda: club_lampe(False), cam=(1.04, 1.14, 540, 1000),
         persos={"max": dict(MS, x=200, y=1120, s=0.75, expr="joie", regard=14),
                 "kylian": dict(KY, x=880, y=1120, s=0.75, expr="choc", regard=-14)},
         lignes=[("narr", "Et Kylian, lui, reste collé au lampadaire jusqu'à l'arrivée des pompiers.", {"ov": [COEUR], "hud": (15, 93), "expr": {"kylian": "peur"}})]),
    dict(bg=lambda: rayons2("#1F5E3A", "#0A2414"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, sept euros gagnés, la tirelire remonte à quinze euros, et le cœur de Mamie grimpe à quatre-vingt-treize.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour neuf est ouvert, A disque de rock, B relooking chez Momo, C petit boulot chez Momo, commente une lettre, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs37.mp4"), hud0=(8, 8, 90), pill="HORS-SÉRIE · LE BÉRET ENVOLÉ", travail=TRAVAIL)
