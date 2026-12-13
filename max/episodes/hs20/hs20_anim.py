import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs20"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

# guéridon + vase de Mamie (entier ou cassé)
def vase(casse=False, x=930):
    s = f'<rect x="{x-70}" y="1060" width="140" height="22" rx="8" fill="#7A4E2E" stroke="#111" stroke-width="7"/><rect x="{x-12}" y="1080" width="24" height="230" fill="#7A4E2E" stroke="#111" stroke-width="6"/><rect x="{x-60}" y="1300" width="120" height="20" rx="8" fill="#7A4E2E" stroke="#111" stroke-width="6"/>'
    if not casse:
        s += f'<path d="M{x-35},1060 Q{x-75},990 {x-40},930 Q{x-20},900 {x-28},870 L{x+28},870 Q{x+20},900 {x+40},930 Q{x+75},990 {x+35},1060 Z" fill="#3A7BD5" stroke="#111" stroke-width="7"/>'
        s += f'<path d="M{x-50},975 Q{x},1000 {x+50},975" stroke="#F2C230" stroke-width="9" fill="none"/><circle cx="{x}" cy="940" r="12" fill="#F2C230" stroke="#111" stroke-width="4"/>'
        s += f'<path d="M{x-10},870 q-30,-60 -10,-100 M{x+8},870 q25,-50 40,-80" stroke="#3E8A4E" stroke-width="8" fill="none"/><circle cx="{x-20}" cy="765" r="20" fill="#E85D7A" stroke="#111" stroke-width="5"/><circle cx="{x+48}" cy="785" r="18" fill="#F2C230" stroke="#111" stroke-width="5"/>'
    else:
        for (dx, dy, r) in ((-120, 1450, 15), (-40, 1480, -25), (40, 1440, 35), (110, 1490, -10), (-180, 1500, 50)):
            s += f'<path d="M{x+dx},{dy} l40,-14 l18,30 l-46,12 Z" fill="#3A7BD5" stroke="#111" stroke-width="5" transform="rotate({r} {x+dx} {dy})"/>'
        s += f'<path d="M{x-200},1420 l60,-8 M{x+90},1400 l50,20" stroke="#F2C230" stroke-width="8"/>'
    return s

# planche à repasser sous les pieds de Max (premier plan)
PLANCHE = ('<path d="M40,1560 Q30,1500 120,1490 L620,1470 Q700,1480 690,1530 L660,1560 Z" fill="#E9EEF5" stroke="#111" stroke-width="9"/>'
           '<path d="M90,1520 L640,1500" stroke="#5BB8E8" stroke-width="10" stroke-dasharray="30 18"/>'
           '<path d="M200,1560 L420,1920 M520,1560 L300,1920" stroke="#9AA3AE" stroke-width="16"/>')

PISTE = pancarte("⚫ PISTE NOIRE : LA PLANCHE À REPASSER", "#1b1b1f", "#fff", -3, taille=54)
TIRELIRE = pancarte("🐷 TIRELIRE : 13 € · SKIS À LOUER : 12 €", "#F7C52B", "#1b1b1f", 3, top=780, taille=52)
CRAC = pancarte("💥 CRAC !", "#E8343A", "#fff", -6, top=430, taille=110)
VASE1964 = pancarte("🏺 LE VASE DE 1964 DE MAMIE", "#3A7BD5", "#fff", 3, top=620, taille=54)
BROC = pancarte("🛍️ VASE À LA BROCANTE : 5 €", "#2BA84A", "#fff", -2, top=420, taille=60)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DU SKI DE SALON</div>'
         '<div style="font-family:Anton;font-size:56px">💰 −5 € · TIRELIRE : 8 €</div>'
         '<div style="font-family:Anton;font-size:50px;color:#E8343A">IL MANQUE 4 € POUR LES SKIS 🎿</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 21 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 👵 cours de ski avec Mamie<br>B 🎿 louer des skis 12 €<br>C ✂️ job chez Momo (gain)</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Et toi, tu t\'entraînes où avant le ski ? ⛷️</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
SALON = lambda: salon2() + vase()
SALON_CASSE = lambda: salon2() + vase(casse=True)
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E6A9A", "#1F4A6C"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAX APPREND À<br><span class="r">SKIER</span> DANS LE SALON', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Inès a invité Max au ski, mais Max n'a jamais mis les pieds sur une piste.", {"nosub": True, "ov": [TIRELIRE]}),
                 ("max", "Pas de panique, je vais m'entraîner en secret dans le salon de Mamie !", {"ov": [TIRELIRE], "expr": {"max": "joie"}, "geste": {"max": "explique"}})]),
    # 2. la planche à repasser
    dict(bg=SALON, fg=PLANCHE, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=340, y=1000, s=0.95, expr="joie", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="choc", regard=-12)},
         lignes=[("mamie", "Mon petit, pourquoi tu es debout sur ma planche à repasser ?", {"move": {"mamie": (760, 1000, 1.2)}, "ov": [PISTE]}),
                 ("max", "C'est ma piste noire, Mamie, regarde mon virage de champion olympique !", {"ov": [PISTE], "geste": {"max": "toupie"}}),
                 ("narr", "La planche glisse sur le parquet ciré, tout droit vers le guéridon de Mamie.", {"expr": {"max": "peur", "mamie": "choc"}, "geste": {"max": None}})]),
    # 3. crac
    dict(bg=SALON_CASSE, cam=(1.05, 1.2, 700, 1000),
         persos={"max": dict(MS, x=640, y=1000, s=0.95, expr="choc", regard=10),
                 "mamie": dict(MA, x=300, y=1000, s=0.9, expr="choc", regard=12)},
         lignes=[("narr", "Crac, le vase préféré de Mamie finit en mille morceaux sur le tapis.", {"ov": [CRAC]}),
                 ("mamie", "Mon vase de mille neuf cent soixante-quatre, celui que ton grand-père m'avait gagné à la fête foraine !", {"ov": [VASE1964], "expr": {"max": "triste"}}),
                 ("max", "Pardon Mamie, je te rembourse tout de suite avec ma tirelire.", {"ov": [VASE1964], "expr": {"max": "triste"}, "float": "−5 € (VASE CASSÉ)", "hud": (8, 100)})]),
    # 4. brocante
    dict(bg=SALON_CASSE, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "mamie": dict(MA, x=790, y=1000, s=0.9, expr="joie", regard=-10)},
         lignes=[("mamie", "Cinq euros pour un vase à la brocante, et la prochaine fois, tu skies dehors.", {"ov": [BROC]}),
                 ("max", "Huit euros, et les skis coûtent douze, Inès va me voir descendre la piste sur une luge !", {"expr": {"max": "choc", "mamie": "joie"}, "geste": {"max": "explique"}})]),
    # 5. bilan
    dict(bg=lambda: rayons2("#7A5C2E", "#5C441F"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, un vase cassé, cinq euros en moins, la tirelire tombe à huit euros.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt et un est encore ouvert, A cours de ski avec Mamie, B louer des skis, C un job chez Momo, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs20.mp4"), hud0=(21, 13, 100), pill="HORS-SÉRIE · LE SKI DE SALON", travail=TRAVAIL)
