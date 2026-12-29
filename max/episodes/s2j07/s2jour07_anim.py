# SAISON 2 · JOUR 7 (29/12) : 0 commentaire → C chaussures de bal pour Mamie (15 €), choisi par Claude
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j07"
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




def boutique():
    """Magasin de chaussures « LE BAL » : étagères de boîtes + escarpins, sol damier, enseigne."""
    o = rayons2("#B83A5A", "#7A1E3A")
    o += '<rect x="0" y="1380" width="1080" height="540" fill="#F4EEE0"/>'
    for i in range(0, 1080, 90):
        for j in range(1380, 1920, 90):
            if ((i // 90) + (j // 90)) % 2:
                o += f'<rect x="{i}" y="{j}" width="90" height="90" fill="#1b1b1f" opacity=".85"/>'
    o += '<path d="M0 1380 L1080 1380" stroke="#1b1b1f" stroke-width="8"/>'
    cols = ["#E8343A", "#F7C52B", "#5BB8E8", "#2BA84A", "#E0457B", "#F4EEE0"]
    for k, y in enumerate((620, 860, 1100)):
        o += f'<rect x="20" y="{y+150}" width="1040" height="22" fill="#7A3E1E" stroke="#1b1b1f" stroke-width="6"/>'
        for i in range(9):
            x = 40 + i * 114; c = cols[(i + k) % 6]
            o += f'<rect x="{x}" y="{y+60}" width="96" height="90" fill="{c}" stroke="#1b1b1f" stroke-width="5"/><rect x="{x}" y="{y+60}" width="96" height="22" fill="#1b1b1f" opacity=".25"/>'
    o += ('<g><rect x="230" y="380" width="620" height="110" rx="18" fill="#1b1b1f" stroke="#F7C52B" stroke-width="8"/>'
          '<text x="540" y="458" font-family="Anton" font-size="64" fill="#F7C52B" text-anchor="middle">👠 CHAUSSURES DU BAL</text></g>')
    return o


def escarpin(x, y, rot=0, c="#D2232E"):
    return (f'<g transform="rotate({rot} {x} {y})"><path d="M{x-110},{y+20} Q{x-90},{y-40} {x-20},{y-30} Q{x+40},{y-20} {x+80},{y-70} L{x+105},{y-70} L{x+100},{y+30} Z" '
            f'fill="{c}" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><path d="M{x+80},{y+30} L{x+92},{y+110} L{x+106},{y+110} L{x+100},{y+30} Z" fill="{c}" stroke="{K}" stroke-width="6"/>'
            f'<path d="M{x-80},{y} Q{x-20},{y-15} {x+40},{y-40}" stroke="#FFD0D0" stroke-width="8" fill="none" opacity=".7"/>'
            f'<circle cx="{x-40}" cy="{y-20}" r="9" fill="#F7C52B" stroke="{K}" stroke-width="3"/></g>')


def comptoir():
    return (f'<g><rect x="330" y="1360" width="420" height="560" fill="#7A3E1E" stroke="{K}" stroke-width="8"/>'
            f'<rect x="310" y="1330" width="460" height="50" rx="10" fill="#A6743F" stroke="{K}" stroke-width="8"/>'
            + escarpin(465, 1272, -4) + escarpin(615, 1272, 4) + '</g>')


CHOIX = tampon("C 👠 CHAUSSURES DE BAL · 15 €", "#1b1b1f", 330, -3, 56)
AUTEUR = tampon("0 COMMENTAIRE… J'AI CHOISI !", "#2E7D32", 450, 3, 56)
DERNIERE = carte("👠", "DERNIÈRE PAIRE ROUGE", "POINTURE 38 · 15 €", top=560, rot=2)
MAIN = tampon("😱 UNE MAIN FUCHSIA !", "#E0457B", 560, -3, 66)
P42 = carte("🦶", "GINETTE CHAUSSE", "DU 42 !", top=560, rot=-2)
PAYE = tampon("💸 PAYÉ : −15 € (DONT 8 € DE ROBERT)", "#2E7D32", 560, 2, 50)
DJ = carte("🎧", "LE DJ DU BAL :", "KYLIAN, SON NEVEU !", top=560, rot=3)
COEUR = tampon("❤️ CŒUR DE MAMIE : 74 → 82/100", "#E8343A", 560, 3, 58)


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 8 · 💰 13 €</div>'
        + opt("A", "🕵️ ESPIONNER KYLIAN LE DJ · 0 €") + opt("B", "💇 RELOOKING DE MAMIE CHEZ MOMO · 10 €") + opt("C", "💿 DISQUE DE ROCK 1964 POUR LE BAL · 8 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
GI = dict(type="ginette")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 7", intro=0.2,
         titre=('BAGARRE POUR<br>UNE <span class="r">CHAUSSURE</span>', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=1.0, expr="choc")},
         lignes=[("narr", "Saison deux, jour sept, personne n'a commenté, alors j'ai choisi C, des chaussures de bal pour Mamie !", {"nosub": True, "ov": [CHOIX, AUTEUR]})]),
    dict(bg=boutique, cam=(1.0, 1.1, 540, 1050), fg=comptoir(),
         persos={"max": dict(MS, x=200, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=880, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("max", "Mamie, regarde, la dernière paire de chaussures de bal rouges, pointure trente-huit !", {"ov": [DERNIERE], "geste": {"max": "explique"}}),
                 ("mamie", "Les mêmes qu'en mille neuf cent soixante-quatre, Robert va tomber à la renverse !", {"geste": {"max": None, "mamie": "hourra"}})]),
    dict(bg=boutique, cam=(1.02, 1.14, 540, 1050), fg=comptoir(),
         persos={"mamie": dict(MA, x=200, y=1080, s=0.8, expr="choc", regard=14),
                 "ginette": dict(GI, x=1500, y=1080, s=0.8, expr="colere", regard=-14)},
         lignes=[("narr", "Mais une main fuchsia attrape l'autre chaussure, c'est Ginette !", {"ov": [MAIN], "move": {"ginette": (880, 1080, 0.8)}}),
                 ("ginette", "Lâche ça, Josette, ces chaussures sont à moi, je les ai réservées !", {"expr": {"ginette": "colere"}}),
                 ("mamie", "Réservées, toi, mais tu chausses du quarante-deux, Ginette !", {"ov": [P42], "expr": {"mamie": "joie", "ginette": "choc"}})]),
    dict(bg=boutique, cam=(1.04, 1.16, 540, 1050), fg=comptoir(),
         persos={"max": dict(MS, x=200, y=1080, s=0.8, expr="joie", regard=14),
                 "ginette": dict(GI, x=880, y=1080, s=0.8, expr="colere", regard=-14)},
         lignes=[("max", "Trop tard, Ginette, j'ai payé quinze euros, voici le ticket de caisse !", {"ov": [PAYE], "float": "−15 €", "hud": (13, 74), "geste": {"max": "pouce"}}),
                 ("ginette", "Garde-les, mon vrai plan, c'est le DJ du bal, et le DJ, c'est mon neveu Kylian !", {"ov": [DJ], "geste": {"max": None}, "expr": {"max": "choc", "ginette": "joie"}})]),
    dict(bg=boutique, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=200, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=880, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Mamie essaie les chaussures, trois pas de rock, et des étincelles sur le carrelage !", {"geste": {"mamie": "danse"}}),
                 ("mamie", "Max, elles dansent toutes seules, mon cœur monte à quatre-vingt-deux !", {"ov": [COEUR], "float": "❤️ +8", "hud": (13, 82), "geste": {"mamie": "hourra"}, "expr": {"max": "joie"}}),
                 ("max", "Mais si Kylian est le DJ, qu'est-ce qu'il va passer au bal, de la techno ?", {"geste": {"mamie": None, "max": "explique"}, "expr": {"max": "choc", "mamie": "choc"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="joie")},
         lignes=[("narr", "Kylian aux platines, danger, à vous de choisir : A, espionner Kylian le DJ. B, le relooking de Mamie chez Momo. C, un disque de rock de mille neuf cent soixante-quatre pour le bal.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour07.mp4"), hud0=(7, 28, 74), pill="SAISON 2 · JOUR 7 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
