import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, coiffeur2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs17"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

CINQ = pancarte("💰 TIRELIRE : 5 €", "#555", "#fff", 3, top=600)
OFFRE = pancarte("🗿 1 H SANS BOUGER = 6 €", "#2BA84A", "#fff", -3)
STATUE = pancarte("🚫 MANNEQUIN VIVANT · NE PAS TOUCHER", "#F7C52B", "#1b1b1f", -2, taille=56)
GRIMACE = pancarte("🐟 LA GRIMACE DU POISSON", "#B9A6FF", "#1b1b1f", 3, top=560)
CLIENTS = pancarte("💇 3 CLIENTS : « LA MÊME BANANE ! »", "#E8343A", "#fff", -3, taille=58)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DE LA VITRINE</div>'
         '<div style="font-family:Anton;font-size:56px">💰 +8 € · TIRELIRE : 13 €</div>'
         '<div style="font-family:Anton;font-size:50px;color:#2BA84A">LAQUE + BOUQUET POSSIBLES</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 18 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 💨 laque anti-tempête 4 €<br>B 🔌 débrancher le ventilo en secret 0 €<br>C 💐 bouquet pour Inès 5 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Et toi, tu tiendrais 1 h sans bouger ? 🗿</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MOMO = dict(type="momo")
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E7A5C", "#1F5C44"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAX DEVIENT<br>UNE <span class="r">STATUE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="triste")},
         lignes=[("narr", "Il ne reste que cinq euros dans la tirelire de Max, et Momo a une idée bizarre.", {"nosub": True, "ov": [CINQ]}),
                 ("max", "Cinq euros, avec ça je n'achète même pas une fleur pour Inès !", {"ov": [CINQ], "geste": {"max": "explique"}})]),
    # 2. l'offre de Momo
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "momo": dict(MOMO, x=1450, y=930, s=0.95, expr="joie", regard=-12)},
         lignes=[("momo", "Je te paie six euros pour rester une heure dans ma vitrine, sans bouger.", {"move": {"momo": (790, 930, 1.2)}, "ov": [OFFRE], "expr": {"max": "choc"}}),
                 ("momo", "Ta banane, c'est la meilleure publicité du quartier, mon grand.", {"ov": [OFFRE]}),
                 ("max", "Une heure sans bouger, facile, je suis champion de la sieste !", {"expr": {"max": "joie"}, "geste": {"max": "pouce"}})]),
    # 3. la statue
    dict(bg=coiffeur2, cam=(1.04, 1.16, 540, 950),
         persos={"max": dict(MS, x=540, y=1000, s=1.05, expr="determine")},
         lignes=[("narr", "Max devient une statue, mais au bout de deux minutes, son nez le gratte.", {"ov": [STATUE]}),
                 ("max", "Ne pas bouger, ne pas éternuer, penser aux six euros.", {"ov": [STATUE], "expr": {"max": "gene"}})]),
    # 4. Mamie fait des grimaces
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="determine", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("mamie", "Coucou mon petit, regarde, je fais la grimace du poisson !", {"move": {"mamie": (790, 1000, 1.2)}, "ov": [GRIMACE]}),
                 ("mamie", "Allez, souris, juste un petit peu, pour ta Mamie !", {"ov": [GRIMACE], "geste": {"mamie": "danse"}}),
                 ("max", "Mamie, s'il te plaît, je suis une statue professionnelle !", {"expr": {"max": "gene"}, "geste": {"mamie": None}})]),
    # 5. les clients
    dict(bg=coiffeur2, cam=(1.03, 1.12, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="choc", regard=10),
                 "momo": dict(MOMO, x=790, y=930, s=0.95, expr="joie", regard=-10)},
         lignes=[("narr", "Dehors, les passants s'arrêtent devant la vitrine, et tout le monde veut la même banane.", {"ov": [CLIENTS]}),
                 ("momo", "Trois clients en une heure, tous veulent la coupe de star, tu es un génie !", {"ov": [CLIENTS], "expr": {"max": "joie"}})]),
    # 6. la paie
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=200, y=1000, s=0.85, expr="joie", regard=12),
                 "momo": dict(MOMO, x=540, y=940, s=0.85, expr="joie", regard=0),
                 "mamie": dict(MA, x=880, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("momo", "Voilà tes six euros, plus deux euros de prime de statue.", {"float": "+8 € (MANNEQUIN CHEZ MOMO)", "hud": (13, 94)}),
                 ("max", "Treize euros, la laque et le bouquet pour Inès, c'est possible !", {"geste": {"max": "hourra"}}),
                 ("mamie", "Et moi, je n'ai rien gagné pour ma grimace du poisson ?", {"expr": {"mamie": "triste", "max": "gene"}})]),
    # 7. bilan
    dict(bg=lambda: rayons2("#7A5C2E", "#5C441F"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, plus huit euros, la tirelire passe de cinq à treize euros, assez pour la laque et le bouquet.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour dix-huit est encore ouvert, A la laque, B débrancher le ventilo, C le bouquet pour Inès, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs17.mp4"), hud0=(18, 5, 94), pill="HORS-SÉRIE · LA STATUE DE MOMO", travail=TRAVAIL)
