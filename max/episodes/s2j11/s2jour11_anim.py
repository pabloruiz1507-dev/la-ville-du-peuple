# SAISON 2 · JOUR 11 (02/01) : vote B petit boulot chez Momo (@theod1912, 6 × B)
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2, coiffeur2, cape
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j11"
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


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=420, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')







CHOIX = tampon("B 💼 PETIT BOULOT CHEZ MOMO", "#1b1b1f", 330, -3, 58)
AUTEUR = tampon("MERCI @THEOD1912 (6 × B !)", "#2E7D32", 450, 3, 56)
PAIE = carte("💶", "SALAIRE DU JOUR :", "8 € + POURBOIRES", top=330, rot=2, c2="#2E7D32")
CLIENTE = tampon("😱 1re CLIENTE : GINETTE", "#B01A24", 330, -2, 62)
SILENCE = tampon("🤫 +2 € POUR SON SILENCE", "#F2A20C", 620, 3, 58)
CHAMP = tampon("🏆 LE CHAMPION ENTRE…", "#E0457B", 330, -3, 66)
MEDAILLE = carte("🥇", "CHAMPION DE ROCK 2016 :", "CATÉGORIE MOINS DE 12 ANS", top=330, rot=2)
NEVEU = tampon("😈 C'EST SON NEVEU !", "#B01A24", 700, -3, 60)
TIRE = carte("🐷", "TIRELIRE :", "16 € → 26 €", top=330, rot=-2, c2="#2E7D32")

def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 12 · 💰 26 €</div>'
        + opt("A", "👗 ROBE DE BAL DE 1964 · 12 €") + opt("B", "🕵️ ESPIONNER GINETTE ET KYLIAN · 0 €") + opt("C", "🎩 RÉPÉTITION SECRÈTE AVEC ROBERT · 0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MO = dict(type="momo")
GI = dict(type="ginette")
KY = dict(type="kylian")
FG = cape(1230)
plans = [
    dict(bg=coiffeur2, cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 11", intro=0.2,
         titre=('MAX DÉCOUVRE<br>LE <span class="r">CHAMPION</span><br>DE GINETTE', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1040, s=0.8, expr="joie")},
         lignes=[("narr", "Saison deux, jour onze, Théo a voté B six fois, alors Max part en petit boulot chez Momo !", {"nosub": True, "ov": [CHOIX, AUTEUR], "hud": (16, 99)})]),
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=200, y=1040, s=0.72, expr="joie", regard=14),
                 "momo": dict(MO, x=1450, y=960, s=0.8, expr="joie", regard=-12)},
         lignes=[("momo", "Max, aujourd'hui tu fais les shampoings, huit euros la journée, et tu ne racontes rien sur les clientes !", {"move": {"momo": (880, 960, 1.0)}, "ov": [PAIE]}),
                 ("max", "Huit euros, génial, avec ça Mamie Jo aura enfin sa robe de bal !", {"geste": {"max": "pouce"}})]),
    dict(bg=coiffeur2, cam=(1.03, 1.14, 540, 980), fg=FG,
         persos={"max": dict(MS, x=170, y=1040, s=0.7, expr="choc", regard=14),
                 "ginette": dict(GI, x=540, y=1000, s=0.9, expr="colere")},
         lignes=[("narr", "Première cliente, devinez qui, Ginette, pour une permanente de concours !", {"ov": [CLIENTE], "geste": {"max": None}}),
                 ("ginette", "Fais-moi belle, petit, ce soir je m'entraîne avec mon champion, et pas un mot à Josette !", {}),
                 ("max", "Promis, bouche cousue, mais c'est qui, ce fameux champion ?", {"expr": {"max": "gene"}}),
                 ("ginette", "Tiens, deux euros de pourboire, et tu oublies que tu m'as vue !", {"expr": {"ginette": "joie", "max": "joie"}, "float": "+2 €", "hud": (18, 99), "ov": [SILENCE]})]),
    dict(bg=coiffeur2, cam=(1.02, 1.12, 540, 1000),
         persos={"max": dict(MS, x=200, y=1040, s=0.72, expr="choc", regard=14),
                 "momo": dict(MO, x=540, y=960, s=0.74, expr="joie", regard=14),
                 "kylian": dict(KY, x=1450, y=980, s=0.78, expr="frime", regard=-14)},
         lignes=[("narr", "Et là, la porte s'ouvre, et le champion entre pour son brushing !", {"ov": [CHAMP], "move": {"kylian": (880, 980, 1.0)}}),
                 ("kylian", "Salut Momo, un brushing de champion, ce soir je fais tourner tata Ginette !", {"geste": {"kylian": "toupie"}}),
                 ("kylian", "Champion de rock, catégorie moins de douze ans, j'ai encore la médaille !", {"geste": {"kylian": None}, "ov": [MEDAILLE, NEVEU], "expr": {"max": "choc"}}),
                 ("momo", "Moins de douze ans, c'était il y a dix ans, mon grand, ça ne compte plus !", {"expr": {"momo": "joie", "kylian": "choc", "max": "joie"}})]),
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=540, y=1040, s=0.8, expr="joie")},
         lignes=[("narr", "Fin de journée, Momo paie ses huit euros, la tirelire passe à vingt-six euros !", {"ov": [TIRE], "float": "+8 €", "hud": (26, 99), "geste": {"max": "danse"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"max": dict(MS, x=540, y=1500, s=0.45, expr="joie")},
         lignes=[("narr", "Alors, à vous de choisir : A, la robe de bal de mille neuf cent soixante-quatre. B, espionner l'entraînement de Ginette et Kylian. C, une répétition secrète avec Robert.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

if __name__ == "__main__":
    anim.construire(plans, os.path.join(ICI, "s2jour11.mp4"), hud0=(11, 16, 99), pill="SAISON 2 · JOUR 11 · VOUS AVEZ CHOISI B", travail=TRAVAIL)
