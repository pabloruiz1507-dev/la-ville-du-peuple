import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs19"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

TIRELIRE = pancarte("🐷 TIRELIRE : 2 € · SOIRÉE : DEMAIN", "#E8343A", "#fff", 3, top=600)
CARTON = pancarte("🎟️ LOTO DU CLUB DES SENIORS · CARTON 2 €", "#F7C52B", "#1b1b1f", -3, taille=54)
GROS_LOT = pancarte("🏆 GROS LOT : 15 €", "#2BA84A", "#fff", 2, top=560)
B22 = pancarte("🎱 22 · LES DEUX PETITS CANARDS", "#5BB8E8", "#1b1b1f", -2)
B13 = pancarte("🎱 13 · COMME LE 13 DÉCEMBRE", "#B9A6FF", "#1b1b1f", 3)
PLEIN = pancarte("✅ CARTON PLEIN !", "#2BA84A", "#fff", -4, top=560, taille=80)
GINETTE = pancarte("👵 GINETTE, 4 FOIS CHAMPIONNE, N'EST PAS CONTENTE", "#E8343A", "#fff", 2, top=420, taille=46)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DU LOTO</div>'
         '<div style="font-family:Anton;font-size:56px">💰 −2 € +15 € · TIRELIRE : 15 €</div>'
         '<div style="font-family:Anton;font-size:50px;color:#2BA84A">PRÊT POUR LA SOIRÉE DE DEMAIN 🕺</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 20 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 🔌 Mamie débranche le ventilo<br>B 💃 danser dos au ventilo<br>C 🍫 un chocolat pour Kylian 2 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Et toi, tu aurais joué tes 2 derniers euros ? 🎱</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
MO = dict(type="momo")
FOND = lambda: rayons2("#2E5C7A", "#1F445C")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#7A2E4A", "#5C1F36"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAX JOUE AU<br><span class="r">LOTO</span> DES MAMIES', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Il reste deux euros à Max, et la soirée de Noël, c'est demain soir.", {"nosub": True, "ov": [TIRELIRE]}),
                 ("max", "Deux euros, je ne peux même pas m'acheter un nœud papillon !", {"ov": [TIRELIRE], "expr": {"max": "triste"}, "geste": {"max": "explique"}})]),
    # 2. Mamie propose le loto
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="triste", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("mamie", "Ce soir, c'est le loto du club des seniors, et le carton coûte deux euros !", {"move": {"mamie": (790, 1000, 1.2)}, "ov": [CARTON]}),
                 ("max", "Je vais jouer mes deux derniers euros contre soixante grands-mères ?", {"ov": [CARTON, GROS_LOT], "expr": {"max": "choc"}, "geste": {"max": "explique"}, "float": "−2 € (UN CARTON)", "hud": (0, 98)}),
                 ("mamie", "Mon petit, au loto, les mamies ne font pas de cadeaux, prépare tes jetons.", {"ov": [CARTON, GROS_LOT], "expr": {"mamie": "joie", "max": "gene"}, "geste": {"max": None}})]),
    # 3. Momo au micro
    dict(bg=FOND, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "momo": dict(MO, x=790, y=1000, s=0.9, expr="joie", regard=-10)},
         lignes=[("momo", "Bonsoir les champions, ce soir, c'est moi qui tire les boules !", {"geste": {"momo": "danse"}}),
                 ("narr", "Soixante grands-mères tapent sur la table en même temps, Max tremble.", {"expr": {"max": "peur"}, "geste": {"momo": None}}),
                 ("momo", "Le vingt-deux, les deux petits canards !", {"ov": [B22], "expr": {"max": "choc"}}),
                 ("max", "J'ai le vingt-deux, il ne me manque plus qu'un seul numéro !", {"ov": [B22], "expr": {"max": "joie"}, "geste": {"max": "hourra"}})]),
    # 4. le dernier numéro
    dict(bg=FOND, cam=(1.04, 1.18, 540, 950),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="peur", regard=10),
                 "momo": dict(MO, x=790, y=1000, s=0.9, expr="choc", regard=-10)},
         lignes=[("momo", "Et le numéro suivant, c'est le treize, comme le treize décembre !", {"ov": [B13]}),
                 ("max", "Carton plein, carton plein, c'est moi, j'ai gagné !", {"ov": [PLEIN], "expr": {"max": "joie", "momo": "joie"}, "geste": {"max": "hourra"}, "float": "+15 € (GROS LOT)", "hud": (15, 98)})]),
    # 5. Ginette
    dict(bg=salon2, cam=(1.03, 1.12, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="joie", regard=10),
                 "mamie": dict(MA, x=790, y=1000, s=0.9, expr="choc", regard=-10)},
         lignes=[("mamie", "Bravo mon petit, mais tu as battu Ginette, et Ginette est très rancunière.", {"ov": [GINETTE], "expr": {"max": "choc"}}),
                 ("max", "Quinze euros pour la soirée, Ginette, je t'inviterai à danser !", {"geste": {"max": "pouce"}, "expr": {"max": "joie", "mamie": "joie"}})]),
    # 6. bilan
    dict(bg=lambda: rayons2("#7A5C2E", "#5C441F"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, deux euros joués, quinze euros gagnés, la tirelire passe à quinze euros pour la grande soirée.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt est encore ouvert, A Mamie débranche le ventilo, B danser dos au ventilo, C un chocolat pour Kylian, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs19.mp4"), hud0=(20, 2, 98), pill="HORS-SÉRIE · LE LOTO DES MAMIES", travail=TRAVAIL)
