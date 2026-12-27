# SAISON 2 · JOUR 5 (27/12) : 0 commentaire → B défier Ginette au loto (2 €), choisi par Claude
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j05"
shutil.rmtree(TRAVAIL, ignore_errors=True)

_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')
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


def tables(y=1560):
    """Premier plan : table du loto avec cartons et jetons."""
    o = f'<rect x="0" y="{y}" width="1080" height="{1920-y}" fill="#8C5A2B" stroke="{K}" stroke-width="8"/>'
    o += f'<rect x="0" y="{y}" width="1080" height="26" fill="#A8743F"/>'
    for i, x in enumerate((60, 400, 740)):
        o += f'<rect x="{x}" y="{y+60}" width="280" height="170" rx="10" fill="#FFF8E1" stroke="{K}" stroke-width="6" transform="rotate({(-3,2,-2)[i]} {x+140} {y+145})"/>'
        for r in range(3):
            for c in range(5):
                n = (7 + i * 17 + r * 23 + c * 11) % 89 + 1
                o += f'<text x="{x+30+c*55}" y="{y+110+r*52}" font-family="Anton" font-size="34" fill="#1b1b1f" text-anchor="middle">{n}</text>'
                if (r + c + i) % 3 == 0:
                    o += f'<circle cx="{x+30+c*55}" cy="{y+98+r*52}" r="20" fill="#E8343A" opacity=".75"/>'
    return o


SALLE = lambda: rayons2("#2E5C7A", "#1F445C")


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=320, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')


CHOIX = tampon("B 🎲 DÉFIER GINETTE AU LOTO · 2 €", "#1b1b1f", 330, -3, 56)
AUTEUR = tampon("0 COMMENTAIRE… J'AI CHOISI !", "#2E7D32", 450, 3, 56)
ENJEU = carte("🕺", "SI MAMIE GAGNE :", "ELLE DANSE AVEC ROBERT !", rot=2)
CARTON = tampon("🎟️ CARTON · −2 €", "#F7C52B", 330, -3, 70)
DUEL = tampon("⚔️ JOSETTE VS GINETTE", "#E8343A", 330, 3, 76)
B64 = tampon("🎱 64 · L'ANNÉE DU BAL", "#5BB8E8", 330, -2, 70)
UN_SEUL = tampon("😱 IL MANQUE 1 NUMÉRO AUX DEUX !", "#B01A24", 330, 2, 56)
BANANE = carte("🎱🍌", "LA BOULE S'ENVOLE…", "ET ATTERRIT DANS LA BANANE !")
B13 = tampon("✅ LE 13 · CARTON PLEIN MAMIE !", "#2BA84A", 330, -3, 60)
GAIN = tampon("🏆 GROS LOT : +10 €", "#2BA84A", 450, 3, 64)
COEUR = tampon("❤️ CŒUR DE MAMIE : 46 → 55/100", "#E8343A", 330, 3, 60)


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 6 · 💰 26 €</div>'
        + opt("A", "🕺 LEÇON DE ROCK POUR ROBERT · 0 €") + opt("B", "💇 RELOOKING DE MAMIE CHEZ MOMO · 10 €") + opt("C", "👠 CHAUSSURES DE BAL POUR MAMIE · 15 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
MO = dict(type="momo")
GI = dict(type="ginette")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 5", intro=0.2,
         titre=('MAMIE DÉFIE<br>GINETTE AU <span class="r">LOTO</span>', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Saison deux, jour cinq, personne n'a commenté, alors j'ai choisi B, Mamie défie Ginette au loto !", {"nosub": True, "ov": [CHOIX, AUTEUR]})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("mamie", "Si je gagne, c'est moi qui danse avec Robert à la répétition du bal !", {"ov": [ENJEU], "geste": {"mamie": "explique"}}),
                 ("max", "Mamie, Ginette a gagné le loto quatre fois, c'est une machine !", {"ov": [CARTON], "float": "−2 €", "hud": (16, 46), "geste": {"mamie": None, "max": "explique"}})]),
    dict(bg=SALLE, cam=(1.0, 1.12, 540, 1050), fg=tables(),
         persos={"mamie": dict(MA, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "ginette": dict(GI, x=1500, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Au club des aînés, soixante mamies, et Ginette fait son entrée.", {"ov": [DUEL], "move": {"ginette": (850, 1080, 0.9)}}),
                 ("ginette", "Josette, au loto comme au bal, la reine, c'est moi, prépare ton mouchoir !", {"ov": [DUEL], "expr": {"mamie": "choc"}}),
                 ("mamie", "Serre bien ton dentier, Ginette, ça va secouer !", {"geste": {"mamie": "explique"}, "expr": {"mamie": "colere", "ginette": "choc"}})]),
    dict(bg=SALLE, cam=(1.02, 1.14, 540, 1050), fg=tables(),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="peur", regard=14),
                 "momo": dict(MO, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("momo", "Bonsoir les championnes, ce soir, duel au sommet, Josette contre Ginette !", {"geste": {"momo": "danse"}}),
                 ("momo", "Premier numéro, le soixante-quatre, comme l'année du fameux bal !", {"ov": [B64], "geste": {"momo": None}, "expr": {"max": "choc"}}),
                 ("narr", "Les deux mamies n'attendent plus qu'un seul numéro, toute la salle retient son souffle.", {"ov": [UN_SEUL], "expr": {"momo": "choc"}})]),
    dict(bg=SALLE, cam=(1.06, 1.2, 540, 950),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="choc")},
         lignes=[("narr", "Momo tourne la boule trop fort, une boule s'envole, et atterrit pile dans la banane de Max !", {"ov": [BANANE]}),
                 ("max", "C'est le treize, Mamie, le treize, c'est ton numéro !", {"ov": [B13], "expr": {"max": "joie"}, "geste": {"max": "hourra"}})]),
    dict(bg=SALLE, cam=(1.0, 1.12, 540, 1050), fg=tables(),
         persos={"mamie": dict(MA, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "ginette": dict(GI, x=850, y=1080, s=0.8, expr="colere", regard=-14)},
         lignes=[("mamie", "Carton plein, à moi le gros lot, et la première danse avec Robert !", {"ov": [B13, GAIN], "float": "+10 €", "hud": (26, 46), "geste": {"mamie": "hourra"}}),
                 ("ginette", "Tricherie, la banane de ton petit-fils est truquée, on se revoit au bal !", {"expr": {"mamie": "choc"}}),
                 ("max", "Mamie, ton cœur monte à cinquante-cinq, Robert va adorer !", {"ov": [COEUR], "float": "❤️ +9", "hud": (26, 55), "expr": {"mamie": "joie"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="joie")},
         lignes=[("narr", "Demain, la répétition du bal, à vous de choisir : A, une leçon de rock pour Robert. B, le relooking de Mamie chez Momo. C, des chaussures de bal pour Mamie.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour05.mp4"), hud0=(5, 18, 46), pill="SAISON 2 · JOUR 5 · VOUS AVEZ CHOISI B", travail=TRAVAIL)
