# SAISON 2 · JOUR 3 (25/12) : enquête sur le papi au béret « R. » (vote A, aucun commentaire → choix du narrateur)
import sys, os, shutil, random
sys.path.insert(0, "/tmp/maxw/outils")
import anim
from decors import rayons2, parc2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j03"
shutil.rmtree(TRAVAIL, ignore_errors=True)

_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def neige():
    r = random.Random(25)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".35"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(120):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def traces():
    s = ""
    for k in range(9):
        x = 160 + k * 95; y = 1600 - k * 14 + (18 if k % 2 else 0)
        s += f'<ellipse cx="{x}" cy="{y}" rx="30" ry="14" fill="#9DB3D1" opacity=".8"/>'
    return s


def parc_neige():
    return parc2() + neige() + traces()


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=320, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')


CHOIX = tampon("A 🕵️ ENQUÊTE SUR LE PAPI « R. » · 0 €", "#1b1b1f", 330, -3, 54)
LOUPE = carte("🔍🧢", "INDICE N°1 : LE BÉRET", "ÉTIQUETTE « CLUB DES AÎNÉS »")
TRACES = tampon("👣 INDICE N°2 : DES TRACES DANS LA NEIGE", "#1F4E8C", 330, 3, 52)
CADEAU = carte("🎁💿", "INDICE N°3 : UN VINYLE DE ROCK 1964", "« POUR LA REINE DU ROCK. R. »", rot=2)
COEUR = tampon("❤️ CŒUR DE MAMIE : 15 → 24/100", "#E8343A", 330, 3, 62)
AFFICHE = ('<div style="position:absolute;left:150px;right:150px;top:300px;background:#FFF3E0;border:7px solid #1b1b1f;border-radius:26px;padding:18px 30px;transform:rotate(-2deg);'
           'text-align:center;font-family:Anton;color:#1b1b1f"><div style="font-size:50px;color:#7A3B12">CLUB DES AÎNÉS · GRAND BAL</div>'
           '<div style="font-size:44px;margin-top:8px">INSCRITS :</div><div style="font-size:52px">ROBERT, 81 ANS 🧢</div>'
           '<div style="font-size:52px;color:#C8202A">+ SA CAVALIÈRE : GINETTE 😈</div></div>')


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 4 · 💰 15 €</div>'
        + opt("A", "💌 LETTRE D'AMOUR À ROBERT · 0 €") + opt("B", "✂️ RELOOKING CHEZ MOMO · 10 €") + opt("C", "🍲 INVITER ROBERT À GOÛTER LA SOUPE · 2 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
IN = dict(type="ines")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 3", intro=0.2,
         titre=('QUI EST LE PAPI<br>AU <span class="r">BÉRET</span> ROUGE ?', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Saison deux, jour trois, c'est Noël, personne n'a voté, alors on mène l'enquête sur le papi mystère !", {"nosub": True, "ov": [CHOIX]})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="determine", regard=14),
                 "ines": dict(IN, x=860, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("max", "Inès, sors la loupe de Mamie, on commence par le béret !", {"geste": {"max": "explique"}}),
                 ("ines", "Regarde l'étiquette à l'intérieur, c'est écrit club des aînés !", {"ov": [LOUPE], "geste": {"max": None, "ines": "explique"}, "expr": {"max": "choc"}})]),
    dict(bg=parc_neige, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "ines": dict(IN, x=860, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Dans la neige du marché, des traces de pas partent vers la rue de Mamie Jo.", {"ov": [TRACES]}),
                 ("ines", "Des chaussures de danse dans la neige, ce papi est un vrai rockeur !", {"ov": [TRACES], "geste": {"ines": "explique"}}),
                 ("max", "Et ces traces, elles s'arrêtent pile devant la porte de Mamie !", {"geste": {"ines": None, "max": "explique"}, "expr": {"ines": "joie"}})]),
    dict(bg=salon2, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Sur le paillasson, un cadeau de Noël, avec un vinyle de rock de soixante-quatre.", {"ov": [CADEAU]}),
                 ("mamie", "Pour la reine du rock, signé R, oh mon Dieu, j'en perds mon dentier !", {"ov": [CADEAU], "geste": {"mamie": "hourra"}, "expr": {"mamie": "joie"}}),
                 ("max", "Mamie, ton cœur grimpe à vingt-quatre, ça devient sérieux !", {"ov": [COEUR], "float": "❤️ +9", "hud": (15, 24), "geste": {"mamie": None, "max": "hourra"}, "expr": {"max": "joie"}}),
                 ("mamie", "Vite, on file au club des aînés, je veux savoir comment il s'appelle !", {"geste": {"max": None, "mamie": "danse"}})]),
    dict(bg=lambda: rayons2("#6B5B2E", "#3E3418"), cam=(1.04, 1.14, 540, 1050),
         persos={"ines": dict(IN, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Au club, l'affiche du grand bal : Robert, quatre-vingt-un ans, et sa cavalière, Ginette !", {"ov": [AFFICHE]}),
                 ("ines", "Ginette du loto, elle a piqué le cavalier de Mamie avant nous !", {"ov": [AFFICHE], "geste": {"ines": "explique"}}),
                 ("mamie", "Ginette, tu m'as volé mon gros lot, tu ne me voleras pas mon Robert !", {"geste": {"ines": None, "mamie": "explique"}, "expr": {"mamie": "colere", "ines": "joie"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="joie")},
         lignes=[("narr", "Demain, à vous de choisir : A, une lettre d'amour à Robert. B, le relooking chez Momo. C, inviter Robert à goûter la soupe.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "s2jour03.mp4"), hud0=(3, 15, 15), pill="SAISON 2 · JOUR 3 · VOUS AVEZ CHOISI A", travail=TRAVAIL)
