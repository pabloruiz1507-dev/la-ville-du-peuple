import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2, parc2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs21"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

# parc sous la neige
def neige():
    s = '<rect x="0" y="900" width="1080" height="1020" fill="#F4F8FF" opacity=".72"/>'
    s += '<path d="M470,900 L610,900 L1000,1920 L80,1920 Z" fill="#E6EEF8" opacity=".55"/>'
    for i in range(70):
        x = (i * 151) % 1080; y = (i * 263) % 1500 + 40; r = 5 + (i * 7) % 9
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#1b1b1f" stroke-width="2" opacity=".9"/>'
    s += '<path d="M760,1000 L1020,1000 L1020,988 Q890,972 760,988 Z" fill="#fff" stroke="#1b1b1f" stroke-width="4"/>'
    return s

PARC = lambda: parc2() + neige()

# stand de chocolat chaud (premier plan, en bas)
def stand(tasses=True):
    s = ('<rect x="40" y="1420" width="1000" height="70" rx="14" fill="#B5652E" stroke="#111" stroke-width="8"/>'
         '<rect x="70" y="1490" width="940" height="430" fill="#D9473F" stroke="#111" stroke-width="8"/>')
    for i in range(6):
        s += f'<rect x="{70+i*157}" y="1490" width="78" height="430" fill="#fff" opacity=".85"/>'
    s += ('<rect x="250" y="1560" width="580" height="120" rx="20" fill="#FFF4DC" stroke="#111" stroke-width="7"/>'
          '<text x="540" y="1645" text-anchor="middle" font-family="Anton" font-size="70" fill="#7A3E1E">CHOCOLAT CHAUD 1 €</text>')
    # marmite
    s += ('<rect x="800" y="1330" width="170" height="100" rx="16" fill="#5A6470" stroke="#111" stroke-width="7"/>'
          '<path d="M830,1320 q10,-40 0,-80 M885,1320 q12,-45 0,-90 M940,1320 q10,-40 0,-80" stroke="#fff" stroke-width="8" fill="none" opacity=".8"/>')
    if tasses:
        for x in (120, 210, 300):
            s += (f'<rect x="{x}" y="1360" width="62" height="62" rx="10" fill="#fff" stroke="#111" stroke-width="6"/>'
                  f'<path d="M{x+62},1375 q24,0 24,18 q0,18 -24,18" stroke="#111" stroke-width="6" fill="none"/>'
                  f'<rect x="{x+6}" y="1366" width="50" height="12" fill="#6B3A1E"/>')
    return s

TIRELIRE = pancarte("🐷 TIRELIRE : 24 € · SKIS 12 € + COMBI FLUO 10 €", "#F7C52B", "#1b1b1f", 3, top=780, taille=46)
RECETTE = pancarte("☕ RECETTE SECRÈTE DE MAMIE (1964)", "#7A3E1E", "#fff", -3, top=420, taille=54)
FROID = pancarte("🥶 −5 °C AU PARC", "#3A7BD5", "#fff", -4, top=420, taille=80)
QUEUE = pancarte("👵👵👵 LA QUEUE DU CLUB DU LOTO", "#E85D7A", "#fff", 3, top=420, taille=56)
RUPTURE = pancarte("🚫 RUPTURE DE STOCK : 14 TASSES VENDUES", "#1b1b1f", "#fff", -2, top=600, taille=48)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DU CHOCOLAT CHAUD</div>'
         '<div style="font-family:Anton;font-size:56px">💰 +12 € · TIRELIRE : 36 €</div>'
         '<div style="font-family:Anton;font-size:46px;color:#2BA84A">14 TASSES − 2 € POUR MAMIE</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 22 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 🎿 louer des skis 12 €<br>B 👵 cours de ski avec Mamie<br>C 🟢 combinaison fluo 10 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Tu aurais payé combien la tasse ? ☕</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
MO = dict(type="momo")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#7A3E1E", "#5A2C14"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAX VEND LE<br><span class="r">CHOCOLAT</span> DE MAMIE', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Pour battre Kylian au ski, Max rêve de skis et d'une combinaison fluo, mais ça coûte cher.", {"nosub": True, "ov": [TIRELIRE]}),
                 ("max", "Vingt-quatre euros, ce n'est pas assez pour tout acheter, il me faut un plan !", {"ov": [TIRELIRE], "expr": {"max": "gene"}, "geste": {"max": "explique"}})]),
    # 2. la recette de Mamie
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("mamie", "Mon petit, mon chocolat chaud a fait fondre ton grand-père en mille neuf cent soixante-quatre.", {"move": {"mamie": (780, 1000, 1.2)}, "ov": [RECETTE]}),
                 ("max", "On le vend au parc, un euro la tasse, et on devient riches avant les vacances !", {"ov": [RECETTE], "expr": {"max": "joie"}, "geste": {"max": "explique"}}),
                 ("mamie", "D'accord, mais je garde deux euros pour le lait et le chocolat.", {"expr": {"mamie": "joie", "max": "joie"}})]),
    # 3. le stand dans le froid
    dict(bg=PARC, fg=stand(), cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=400, y=1000, s=0.9, expr="triste", regard=10),
                 "momo": dict(MO, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("narr", "Au parc, il fait moins cinq, et personne ne s'arrête devant le stand.", {"ov": [FROID]}),
                 ("max", "Chocolat chaud de Mamie, un euro, il réchauffe même les cœurs brisés !", {"expr": {"max": "joie"}, "geste": {"max": "explique"}}),
                 ("momo", "Max, ton chocolat sent bon jusque dans mon salon, j'en prends cinq pour mes clientes !", {"move": {"momo": (780, 1000, 1.2)}, "expr": {"max": "joie"}, "geste": {"max": None}, "float": "+5 € (MOMO)", "hud": (29, 100)})]),
    # 4. la queue des mamies
    dict(bg=PARC, fg=stand(tasses=False), cam=(1.05, 1.18, 540, 1000),
         persos={"max": dict(MS, x=200, y=1000, s=0.85, expr="choc", regard=10),
                 "mamie": dict(MA, x=540, y=1000, s=0.85, expr="joie", regard=-10),
                 "momo": dict(MO, x=880, y=1000, s=0.85, expr="choc", regard=-10)},
         lignes=[("narr", "Derrière Momo, toutes les mamies du loto font la queue avec leur porte-monnaie.", {"ov": [QUEUE], "float": "+9 € (9 TASSES)", "hud": (38, 100)}),
                 ("momo", "Attention Max, si elles goûtent une fois, elles ne te lâcheront plus jamais !", {"ov": [QUEUE]}),
                 ("max", "Plus de lait, plus de chocolat, mais la tirelire déborde !", {"ov": [RUPTURE], "expr": {"max": "joie", "momo": "joie"}, "geste": {"max": "danse"}}),
                 ("mamie", "Mes deux euros, mon petit, une recette de mille neuf cent soixante-quatre, ça se paye.", {"ov": [RUPTURE], "geste": {"max": None}, "expr": {"max": "gene"}, "float": "−2 € (MAMIE)", "hud": (36, 100)})]),
    # 5. bilan
    dict(bg=lambda: rayons2("#7A3E1E", "#5A2C14"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quatorze tasses vendues, douze euros gagnés, la tirelire monte à trente-six euros.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-deux est encore ouvert, A louer des skis, B cours de ski avec Mamie, C la combinaison fluo, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs21.mp4"), hud0=(22, 24, 100), pill="HORS-SÉRIE · LE CHOCOLAT DE MAMIE", travail=TRAVAIL)
