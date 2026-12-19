import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from decors import rayons2, _defs

def kylian_fluo(cx, cy, **kw):
    """Kylian dans la combinaison vert fluo (perdant de la course, Jour 25)."""
    s = persos.kylian(cx, cy, **kw)
    for a, b in (("#26262C", "#B8F51F"), ("#33333B", "#8FCC10"), ("#5A5A66", "#E9FF8A"), ("#FAFAF7", "#C9FF3A"), ("#E9E2D4", "#A6E01A")):
        s = s.replace(a, b)
    return s
persos.kylian_fluo = kylian_fluo

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs26"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def car(nuit=False):
    """Intérieur du car du retour : fenêtres avec montagnes, porte-bagages, allée."""
    s = _defs('<linearGradient id="murC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9DCC0"/><stop offset="1" stop-color="#C9B590"/></linearGradient>'
              '<linearGradient id="vitreC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FA8E8"/><stop offset="1" stop-color="#DCEBFF"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murC)"/>'
    # plafond + porte-bagages
    s += '<rect x="0" y="0" width="1080" height="330" fill="#8C7A5B" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<rect x="-10" y="300" width="1100" height="60" fill="#5A5A66" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<rect x="80" y="230" width="170" height="70" rx="10" fill="#E8343A" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect x="640" y="215" width="260" height="85" rx="12" fill="#3E7BD6" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<path d="M700,215 l0,-30 l140,0 l0,30" fill="none" stroke="#1b1b1f" stroke-width="6"/>'
    # deux grandes fenêtres
    for x0 in (60, 580):
        s += f'<rect x="{x0}" y="420" width="440" height="520" rx="40" fill="url(#vitreC)" stroke="#1b1b1f" stroke-width="9"/>'
        s += f'<path d="M{x0+10},840 L{x0+130},600 L{x0+220},720 L{x0+330},560 L{x0+430},800 L{x0+430},930 L{x0+10},930 Z" fill="#9DB4CF" stroke="#1b1b1f" stroke-width="5"/>'
        s += f'<path d="M{x0+300},610 L{x0+330},560 L{x0+360},610 Z M{x0+105},650 L{x0+130},600 L{x0+155},650 Z" fill="#fff" stroke="#1b1b1f" stroke-width="3"/>'
        s += f'<path d="M{x0+10},880 Q{x0+220},840 {x0+430},890 L{x0+430},930 L{x0+10},930 Z" fill="#fff"/>'
        s += f'<path d="M{x0+40},470 L{x0+140},470" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".7"/>'
    # rideaux
    s += '<path d="M30,410 q40,260 0,540 l60,0 q-30,-270 0,-540 Z M1050,410 q-40,260 0,540 l-60,0 q30,-270 0,-540 Z" fill="#B23A3A" stroke="#1b1b1f" stroke-width="5"/>'
    s += '<rect x="0" y="960" width="1080" height="40" fill="#6B5A40" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<text x="540" y="400" text-anchor="middle" font-family="Anton" font-size="40" fill="#fff" stroke="#1b1b1f" stroke-width="3">CAR DU RETOUR · LA STATION ➜ LA VILLE</text>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def sieges():
    """Premier plan : dossiers de sièges bleus (cachent le bas des persos = assis)."""
    s = ''
    for x0 in (-30, 560):
        s += f'<rect x="{x0}" y="1450" width="550" height="520" rx="60" fill="#2F5DA8" stroke="#1b1b1f" stroke-width="9"/>'
        s += f'<rect x="{x0+30}" y="1480" width="490" height="90" rx="30" fill="#4C7FD1" stroke="#1b1b1f" stroke-width="5"/>'
        for k in range(6):
            s += f'<circle cx="{x0+70+k*80}" cy="{1650+(k%2)*60}" r="10" fill="#F7C52B" opacity=".8"/>'
    return s


def sms(txt, top=520):
    return (f'<div style="position:absolute;left:120px;right:120px;top:{top}px;background:#fff;border:7px solid #1b1b1f;border-radius:34px;padding:22px 30px;box-shadow:0 12px 0 #1b1b1f">'
            f'<div style="font-family:Anton;font-size:40px;color:#E8343A">💬 INÈS</div>'
            f'<div style="font-family:Nunito;font-weight:900;font-size:50px;color:#1b1b1f">{txt}</div></div>')


PARI = tampon("🤐 PARI : 10 MIN SANS PARLER = 5 €", "#E8343A", 330, -3, 56)
CHRONO = tampon("⏱️ 9:30… 9:40… 9:50…", "#1b1b1f", 330, 3, 70)
PERDU = tampon("❌ PERDU À 9:59 !", "#E8343A", 330, -4, 80)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#FF7A7A">💰 16 € − 5 € = 11 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 27 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px">A 👔 cravate du dimanche 8 €<br>B 🎂 gâteau de Mamie Jo 0 €<br>C 🎩 cours de politesse Momo 5 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Toi, tu aurais tenu 10 minutes ? 🤐</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="fluo", brille=True)
KF = dict(type="kylian_fluo")
MO = dict(type="momo")
plans = [
    dict(bg=lambda: rayons2("#C23B3B", "#7A1F1F"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('IL PERD 5 €<br>EN <span class="r">UN MOT</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="joie")},
         lignes=[("narr", "Dans le car du retour, Max parle d'Inès depuis deux heures sans respirer.", {"nosub": True}),
                 ("max", "Et son sourire, et son bracelet, et sa façon de dire bonjour, c'est magique !", {"geste": {"max": "explique"}})]),
    dict(bg=lambda: car(), fg=sieges(), sub_y=860, cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=300, y=1200, s=0.7, expr="joie", regard=12),
                 "kylian": dict(KF, x=800, y=1200, s=0.7, expr="frime", regard=-12)},
         lignes=[("kylian", "Je te parie cinq euros que tu ne tiens pas dix minutes sans dire un mot.", {"ov": [PARI], "geste": {"kylian": "explique"}}),
                 ("max", "Pari tenu, champion, à partir de maintenant, je suis une tombe !", {"ov": [PARI], "expr": {"max": "fier"}, "geste": {"max": "pouce", "kylian": None}})]),
    dict(bg=lambda: car(), fg=sieges(), sub_y=860, cam=(1.04, 1.12, 540, 1150),
         persos={"max": dict(MS, x=300, y=1200, s=0.7, expr="gene", regard=12),
                 "momo": dict(MO, x=800, y=1200, s=0.7, expr="joie", regard=-12)},
         lignes=[("narr", "Neuf minutes de silence total, Max tient bon, même quand le car saute sur un nid de poule.", {"ov": [CHRONO]}),
                 ("momo", "Bravo Max, plus que dix secondes, tu vas gagner le pari !", {"ov": [CHRONO], "geste": {"momo": "pouce"}})]),
    dict(bg=lambda: car(), fg=sieges(), sub_y=860, cam=(1.0, 1.14, 540, 1100),
         persos={"max": dict(MS, x=300, y=1200, s=0.7, expr="gene", regard=12),
                 "kylian": dict(KF, x=800, y=1200, s=0.7, expr="frime", regard=-12)},
         lignes=[("kylian", "Oh, regarde, Inès vient de t'envoyer un petit cœur.", {"geste": {"kylian": "explique"}}),
                 ("max", "Quoi, un cœur d'Inès, montre-moi ça tout de suite !", {"ov": [PERDU], "expr": {"max": "choc", "kylian": "joie"}, "geste": {"max": "explique", "kylian": None},
                                                                             "float": "−5 €", "hud": (11, 100)})]),
    dict(bg=lambda: car(), fg=sieges(), sub_y=860, cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=300, y=1200, s=0.7, expr="choc", regard=12),
                 "momo": dict(MO, x=800, y=1200, s=0.7, expr="gene", regard=-12)},
         lignes=[("momo", "Désolé Max, tu as parlé à neuf minutes cinquante-neuf, Kylian gagne.", {"ov": [PERDU], "geste": {"momo": "explique"}}),
                 ("narr", "Et le pire, c'est que le message est vrai.", {"ov": [sms("Papa t'attend demain 18h. Sois parfait. ❤️")], "expr": {"max": "gene", "momo": "choc"}, "geste": {"momo": None}}),
                 ("max", "Parfait devant le directeur, avec onze euros, je suis mal.", {"ov": [sms("Papa t'attend demain 18h. Sois parfait. ❤️")], "expr": {"max": "peur"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, cinq euros perdus, la tirelire tombe à onze euros, mais la cravate reste possible.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-sept est encore ouvert, A la cravate, B le gâteau de Mamie Jo, C le cours de politesse avec Momo, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs26.mp4"), hud0=(27, 16, 100), pill="HORS-SÉRIE · LE PARI DU SILENCE", travail=TRAVAIL)
