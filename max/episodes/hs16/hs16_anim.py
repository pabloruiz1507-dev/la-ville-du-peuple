import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, lycee2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs16"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:66px;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, rot, txt))

CANTINE = pancarte("🍟 CANTINE · FILE D'ATTENTE", "#F7C52B", "#1b1b1f", -3)
DIT = pancarte("🤥 « INÈS M'A DIT… »", "#F28DB2", "#1b1b1f", 3, top=560)
PLATEAU = pancarte("🧾 PLATEAU DE KYLIAN = 5 €", "#E8343A", "#fff", -3)
MENSONGE = pancarte("😡 ELLE N'A JAMAIS DIT ÇA", "#16161c", "#fff", 2, top=420)
GATEAU = pancarte("🍰 LA MOITIÉ DU GÂTEAU D'INÈS", "#3FA9F5", "#fff", -3)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DE LA CANTINE</div>'
         '<div style="font-family:Anton;font-size:56px">💸 −5 € · TIRELIRE : 10 €</div>'
         '<div style="font-family:Anton;font-size:50px;color:#E8343A">IL MANQUE 2 € POUR LES CHAUSSURES</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 17 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 👞 chaussures de soirée 12 €<br>B 🤸 rock acrobatique avec Mamie 0 €<br>C 🕵️ espionner le plan de Kylian 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Et toi, tu aurais payé le plateau ? 🍟</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
IN = dict(type="ines")
P2 = lambda mx="gene", ky="frime", **k: {"max": dict(MS, x=300, y=1000, s=0.95, expr=mx, regard=10, **k),
                                         "kylian": dict(KY, x=790, y=960, s=0.95, expr=ky, regard=-10)}
plans = [
    # 1. accroche
    dict(bg=lycee2, cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('KYLIAN A<br>UN <span class="r">PLAN</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=470, y=1000, s=1.1, expr="joie")},
         lignes=[("narr", "Midi à la cantine, Max attend son tour depuis vingt minutes, le ventre qui gargouille.", {"nosub": True, "ov": [CANTINE]}),
                 ("max", "Plus que trois personnes, et c'est enfin mon tour de manger des frites !", {"ov": [CANTINE], "geste": {"max": "pouce"}})]),
    # 2. Kylian double
    dict(bg=lycee2, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="joie", regard=10),
                 "kylian": dict(KY, x=1450, y=960, s=0.95, expr="frime", regard=-10)},
         lignes=[("kylian", "Salut champion, Inès m'a dit que tu étais le garçon le plus généreux du lycée.", {"move": {"kylian": (790, 960, 1.2)}, "ov": [DIT], "expr": {"max": "choc"}}),
                 ("kylian", "Alors tu m'offres mon plateau, sinon je lui raconte que tu es radin.", {"ov": [DIT], "geste": {"kylian": None}}),
                 ("max", "Si Inès l'a dit, je ne peux pas passer pour un radin devant elle !", {"expr": {"max": "gene"}, "geste": {"max": "explique"}})]),
    # 3. il paie
    dict(bg=lycee2, cam=(1.04, 1.14, 540, 1000), persos=P2("gene", "joie"),
         lignes=[("narr", "Max paie cinq euros, frites, steak, et même deux desserts pour Kylian.", {"ov": [PLATEAU], "float": "−5 € (PLATEAU DE KYLIAN)", "hud": (10, 90)}),
                 ("kylian", "Merci champion, moi j'ai le dessert, et toi tu as la honte !", {"ov": [PLATEAU], "expr": {"max": "choc"}, "geste": {"kylian": "toupie"}})]),
    # 4. Inès arrive
    dict(bg=lycee2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=200, y=1000, s=0.85, expr="choc", regard=12),
                 "kylian": dict(KY, x=540, y=960, s=0.85, expr="joie", regard=0),
                 "ines": dict(IN, x=1450, y=980, s=0.85, expr="neutre", regard=-12)},
         lignes=[("ines", "Max, pourquoi tu paies le repas de Kylian, tu es devenu son serveur ?", {"move": {"ines": (880, 980, 1.2)}}),
                 ("max", "Mais il m'a dit que tu me trouvais super généreux !", {"geste": {"max": "explique"}, "expr": {"kylian": "peur"}}),
                 ("ines", "Je n'ai jamais dit ça, je ne lui parle même pas à la cantine !", {"ov": [MENSONGE], "expr": {"ines": "degout", "kylian": "choc"}}),
                 ("kylian", "Oups, bon appétit tout le monde, à la soirée de Noël !", {"ov": [MENSONGE], "move": {"kylian": (1500, 960, 1.0)}, "expr": {"kylian": "peur"}})]),
    # 5. le gâteau
    dict(bg=lycee2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="triste", regard=10),
                 "ines": dict(IN, x=790, y=980, s=0.95, expr="joie", regard=-10)},
         lignes=[("ines", "Allez, viens, je te donne la moitié de mon gâteau, c'est moi qui t'invite.", {"ov": [GATEAU], "expr": {"max": "joie"}}),
                 ("max", "Cinq euros perdus, mais un gâteau avec Inès, franchement, j'ai gagné !", {"ov": [GATEAU], "geste": {"max": "hourra"}})]),
    # 6. bilan
    dict(bg=lambda: rayons2("#7A2E2E", "#5C1F1F"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, moins cinq euros, la tirelire passe de quinze à dix euros, et il manque deux euros pour les chaussures de soirée.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour dix-sept est encore ouvert, A les chaussures, B le rock acrobatique avec Mamie, C espionner Kylian, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs16.mp4"), hud0=(17, 15, 90), pill="HORS-SÉRIE · LA CANTINE DE KYLIAN", travail=TRAVAIL)
