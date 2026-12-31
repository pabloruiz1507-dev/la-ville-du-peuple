# SAISON 2 · JOUR 9 (31/12) : 0 commentaire → B relooking de Mamie chez Momo (−10 €), choisi par Claude
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2, coiffeur2, cape
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j09"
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

CHOIX = tampon("B 💇 RELOOKING CHEZ MOMO · −10 €", "#1b1b1f", 330, -3, 56)
AUTEUR = tampon("0 COMMENTAIRE… J'AI CHOISI !", "#2E7D32", 450, 3, 56)
MODELE = carte("📸", "MODÈLE DEMANDÉ :", "LA CHOUCROUTE DE 1964", top=330, rot=2)
LAQUE = tampon("🧴 LAQUE DE LA BANANE × 3", "#F2A20C", 700, -3, 62)
TADAM = tampon("✨ TADAAAM ✨", "#E0457B", 330, 3, 80)
TOUR = carte("🗼", "HAUTEUR :", "62 CM DE CHEVEUX", top=620, rot=-2)
ROBERT_V = tampon("👀 ROBERT PASSE DEVANT LA VITRINE", "#B01A24", 330, -2, 52)
COEUR = tampon("❤️ CŒUR DE MAMIE : 93 → 96/100", "#E8343A", 620, 3, 58)
ARME = carte("😈", "L'ARME DE GINETTE :", "UN CONCOURS DE ROCK", top=420, rot=2)


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 10 · 💰 5 €</div>'
        + opt("A", "🕺 COURS DE ROCK AVEC INÈS · 0 €") + opt("B", "👗 ROBE DE BAL DE 1964 · 12 €") + opt("C", "💼 PETIT BOULOT CHEZ MOMO · GAIN")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
MJ = dict(type="mamie_star")
MO = dict(type="momo")
RO = dict(type="robert")
FG = cape(1230)
plans = [
    dict(bg=coiffeur2, cam=(1.0, 1.12, 540, 1000), fg=FG, bandeau="SAISON 2 · JOUR 9", intro=0.2,
         titre=('MAMIE SE FAIT<br><span class="r">RELOOKER</span>', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=0.9, expr="joie")},
         lignes=[("narr", "Saison deux, jour neuf, personne n'a commenté, alors j'ai choisi B, le relooking de Mamie chez Momo !", {"nosub": True, "ov": [CHOIX, AUTEUR], "float": "−10 €", "hud": (5, 93)})]),
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000), fg=FG,
         persos={"max": dict(MS, x=170, y=1040, s=0.72, expr="joie", regard=14),
                 "mamie": dict(MA, x=540, y=1000, s=0.9, expr="joie"),
                 "momo": dict(MO, x=1450, y=960, s=0.8, expr="joie", regard=-12)},
         lignes=[("momo", "Bienvenue Josette, assieds-toi, Momo va te rendre belle comme une star de cinéma !", {"move": {"momo": (900, 960, 1.0)}}),
                 ("mamie", "Je veux la choucroute de mille neuf cent soixante-quatre, comme au premier bal avec Robert !", {"ov": [MODELE], "expr": {"momo": "choc"}}),
                 ("max", "Et pour qu'elle tienne toute la nuit, on met la laque de ma banane, trois fois !", {"ov": [LAQUE], "geste": {"max": "pouce"}})]),
    dict(bg=coiffeur2, cam=(1.03, 1.14, 540, 980), fg=FG,
         persos={"max": dict(MS, x=170, y=1040, s=0.72, expr="choc", regard=14),
                 "mamie": dict(MJ, x=540, y=1060, s=0.84, expr="joie"),
                 "momo": dict(MO, x=900, y=960, s=0.8, expr="joie", regard=-12)},
         lignes=[("narr", "Une heure, quatre bombes de laque, et soixante-deux centimètres de cheveux plus tard.", {"ov": [TADAM, TOUR]}),
                 ("momo", "Mon chef-d'œuvre, même une tempête ne la décoiffe pas, c'est du béton !", {"geste": {"momo": "explique"}, "expr": {"max": "joie"}}),
                 ("mamie", "Oh là là, je me reconnais, j'ai vingt ans dans ce miroir !", {"geste": {"momo": None}, "float": "❤️ +3", "hud": (5, 96), "ov": [COEUR]})]),
    dict(bg=coiffeur2, cam=(1.02, 1.12, 540, 1000),
         persos={"mamie": dict(MJ, x=250, y=1060, s=0.8, expr="joie", regard=14),
                 "robert": dict(RO, x=1450, y=1000, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Et là, devinez qui passe devant la vitrine, Robert !", {"ov": [ROBERT_V], "move": {"robert": (830, 1000, 1.1)}}),
                 ("robert", "Josette, c'est toi, la même coiffure qu'au bal de soixante-quatre, j'en perds mon béret !", {"expr": {"robert": "joie", "mamie": "joie"}}),
                 ("mamie", "Alors Robert, tu me la gardes, ta première danse ?", {"expr": {"robert": "joie"}}),
                 ("robert", "Oui, mais attention, Ginette organise un concours de rock au bal, et elle prend des cours avec un champion !", {"ov": [ARME], "expr": {"robert": "choc", "mamie": "choc"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MJ, x=540, y=1500, s=0.45, expr="joie")},
         lignes=[("narr", "Un concours de rock, il faut s'entraîner, à vous de choisir : A, un cours de rock avec Inès. B, une robe de bal de mille neuf cent soixante-quatre. C, un petit boulot chez Momo pour la tirelire.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour09.mp4"), hud0=(9, 15, 93), pill="SAISON 2 · JOUR 9 · VOUS AVEZ CHOISI B", travail=TRAVAIL)
