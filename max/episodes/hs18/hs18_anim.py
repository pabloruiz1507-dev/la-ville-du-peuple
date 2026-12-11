import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs18"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

FRIGO = pancarte("🧊 BOUQUET CACHÉ DANS LE FRIGO", "#5BB8E8", "#1b1b1f", 3, top=600)
SOUPE = pancarte("🍲 SOUPE À LA « SALADE ROSE »", "#E8343A", "#fff", -3)
ROSE = pancarte("🌹 1 ROSE SURVIVANTE · ODEUR : POIREAU", "#B9A6FF", "#1b1b1f", 2, taille=54)
PRIX = pancarte("🌹 FLEURISTE : 1 ROSE = 3 €", "#2BA84A", "#fff", -3)
PORTEMONNAIE = pancarte("👛 MAMIE : 3 BOUTONS + 1 TICKET DE BUS DE 1964", "#F7C52B", "#1b1b1f", 2, top=560, taille=48)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DE LA SOUPE</div>'
         '<div style="font-family:Anton;font-size:56px">💰 −3 € · TIRELIRE : 1 €</div>'
         '<div style="font-family:Anton;font-size:50px;color:#2BA84A">1 ROSE TOUTE NEUVE POUR INÈS 🌹</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 19 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 🎀 nœud papillon 4 €<br>B 💃 répétition rock avec Mamie 0 €<br>C 📝 un poème pour Inès 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Et toi, tu aurais goûté la soupe ? 🍲</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#7A2E4A", "#5C1F36"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAMIE A MANGÉ<br>LE <span class="r">BOUQUET</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Le bouquet pour Inès était caché dans le frigo de Mamie Jo, très mauvaise idée.", {"nosub": True, "ov": [FRIGO]}),
                 ("max", "Mamie, tu n'as pas touché au frigo aujourd'hui, j'espère ?", {"ov": [FRIGO], "expr": {"max": "gene"}, "geste": {"max": "explique"}})]),
    # 2. la soupe
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("mamie", "J'ai trouvé une drôle de salade rouge et rose, alors j'en ai fait une bonne soupe !", {"move": {"mamie": (790, 1000, 1.2)}, "ov": [SOUPE]}),
                 ("max", "Mamie, c'était le bouquet pour Inès, il m'a coûté cinq euros !", {"ov": [SOUPE], "expr": {"max": "choc"}, "geste": {"max": "explique"}}),
                 ("mamie", "Elle était délicieuse, juste un peu piquante sur les tiges.", {"expr": {"mamie": "joie", "max": "triste"}, "geste": {"max": None}})]),
    # 3. la rose survivante
    dict(bg=salon2, cam=(1.04, 1.16, 540, 950),
         persos={"max": dict(MS, x=540, y=1000, s=1.05, expr="triste")},
         lignes=[("narr", "Une seule rose a survécu à la casserole, toute molle, et elle sent le poireau.", {"ov": [ROSE]}),
                 ("max", "Je ne peux pas offrir une rose au poireau à la fille de mes rêves !", {"ov": [ROSE], "expr": {"max": "gene"}})]),
    # 4. Mamie veut rembourser
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="triste", regard=10),
                 "mamie": dict(MA, x=790, y=1000, s=0.9, expr="triste", regard=-12)},
         lignes=[("mamie", "Pardon mon petit, je te rembourse, attends, je cherche mon porte-monnaie.", {"ov": [PRIX]}),
                 ("narr", "Dans le porte-monnaie de Mamie, trois boutons et un ticket de bus de mille neuf cent soixante-quatre.", {"ov": [PRIX, PORTEMONNAIE], "expr": {"max": "choc"}}),
                 ("max", "Laisse Mamie, je casse ma tirelire, une rose à trois euros, c'est pour Inès.", {"expr": {"max": "determine"}, "float": "−3 € (UNE ROSE NEUVE)", "hud": (1, 96)})]),
    # 5. fin
    dict(bg=salon2, cam=(1.03, 1.12, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="joie", regard=10),
                 "mamie": dict(MA, x=790, y=1000, s=0.9, expr="joie", regard=-10)},
         lignes=[("max", "Il me reste un euro, mais cette rose est parfaite, et elle ne va pas au frigo.", {"geste": {"max": "pouce"}}),
                 ("mamie", "Parfait, et ce soir, soupe à la rose pour tout le monde !", {"geste": {"mamie": "danse"}, "expr": {"max": "choc"}})]),
    # 6. bilan
    dict(bg=lambda: rayons2("#7A5C2E", "#5C441F"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, moins trois euros, la tirelire passe de quatre à un euro, mais Inès aura sa rose.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour dix-neuf est encore ouvert, A le nœud papillon, B la répétition de rock avec Mamie, C un poème pour Inès, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs18.mp4"), hud0=(19, 4, 96), pill="HORS-SÉRIE · LA SOUPE À LA ROSE", travail=TRAVAIL)
