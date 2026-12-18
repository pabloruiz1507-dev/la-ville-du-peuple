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
TRAVAIL = "/tmp/max_rendu_hs25"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def sapin(x, y, h):
    w = h * 0.55
    s = f'<rect x="{x-12}" y="{y}" width="24" height="{h*0.18:.0f}" fill="#6B4226" stroke="#1b1b1f" stroke-width="5"/>'
    for k in range(3):
        yy = y - k * h * 0.28; ww = w * (1 - k * 0.25)
        s += f'<path d="M{x-ww/2:.0f},{yy:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/2:.0f},{yy:.0f} Z" fill="#2F6B45" stroke="#1b1b1f" stroke-width="6"/>'
        s += f'<path d="M{x-ww/4:.0f},{yy-h*0.2:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/4:.0f},{yy-h*0.2:.0f} Q{x:.0f},{yy-h*0.15:.0f} {x-ww/4:.0f},{yy-h*0.2:.0f} Z" fill="#fff"/>'
    return s


def chalet(x, y):
    s = (f'<rect x="{x}" y="{y}" width="300" height="230" fill="#8A5A34" stroke="#1b1b1f" stroke-width="7"/>'
         f'<path d="M{x-40},{y+10} L{x+150},{y-140} L{x+340},{y+10} Z" fill="#5A3A22" stroke="#1b1b1f" stroke-width="7"/>'
         f'<path d="M{x-30},{y} L{x+150},{y-128} L{x+330},{y} L{x+300},{y-8} L{x+150},{y-100} L{x},{y-8} Z" fill="#fff"/>'
         f'<rect x="{x+40}" y="{y+60}" width="80" height="70" fill="#FFD66B" stroke="#1b1b1f" stroke-width="6"/>'
         f'<rect x="{x+180}" y="{y+90}" width="80" height="140" fill="#5A3A22" stroke="#1b1b1f" stroke-width="6"/>')
    for i in range(6):
        s += f'<path d="M{x},{y+30+i*35} L{x+300},{y+30+i*35}" stroke="#6B4226" stroke-width="3" opacity=".6"/>'
    return s


def station(car=False, helico=False):
    """Station de ski : montagnes, télésiège, chalet, piste noire (rendu v2)."""
    s = _defs('<linearGradient id="cielS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FA8E8"/><stop offset="1" stop-color="#DCEBFF"/></linearGradient>'
              '<linearGradient id="neigeS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D3E2F3"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#cielS)"/>'
    s += '<circle cx="900" cy="300" r="70" fill="#FFE27A" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<path d="M-20,1000 L260,380 L470,760 L700,300 L1100,900 L1100,1250 L-20,1250 Z" fill="#9DB4CF" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<path d="M195,520 L260,380 L325,520 L290,500 L260,540 L230,500 Z M630,450 L700,300 L770,450 L735,430 L700,470 L665,430 Z" fill="#fff" stroke="#1b1b1f" stroke-width="4"/>'
    # piste noire qui serpente
    s += '<path d="M700,330 Q640,500 760,640 Q880,780 760,950" stroke="#1b1b1f" stroke-width="26" fill="none" stroke-dasharray="40 22" opacity=".75"/>'
    s += '<g transform="translate(820,560)"><rect x="-6" y="0" width="12" height="90" fill="#1b1b1f"/><path d="M0,0 l40,22 l-40,22 Z" fill="#1b1b1f"/></g>'
    # télésiège
    s += '<path d="M60,1000 L1040,420" stroke="#1b1b1f" stroke-width="6"/>'
    for i, t in enumerate((0.18, 0.45, 0.72)):
        x = 60 + 980 * t; y = 1000 - 580 * t
        s += f'<path d="M{x},{y} L{x},{y+90}" stroke="#1b1b1f" stroke-width="6"/><rect x="{x-45}" y="{y+90}" width="90" height="26" rx="8" fill="#E8343A" stroke="#1b1b1f" stroke-width="5"/>'
    s += '<path d="M0,1080 Q400,1000 1080,1120 L1080,1920 L0,1920 Z" fill="url(#neigeS)" stroke="#1b1b1f" stroke-width="7"/>'
    s += chalet(700, 980) + sapin(80, 1160, 240) + sapin(210, 1190, 180)
    s += '<text x="850" y="1080" text-anchor="middle" font-family="Anton" font-size="44" fill="#fff" stroke="#1b1b1f" stroke-width="3">LA STATION</text>'
    if car:
        s += ('<g transform="translate(-40,1180)"><rect x="0" y="0" width="420" height="190" rx="30" fill="#F7C52B" stroke="#1b1b1f" stroke-width="8"/>'
              '<rect x="30" y="30" width="80" height="70" fill="#BFE3FF" stroke="#1b1b1f" stroke-width="5"/><rect x="130" y="30" width="80" height="70" fill="#BFE3FF" stroke="#1b1b1f" stroke-width="5"/>'
              '<rect x="230" y="30" width="80" height="70" fill="#BFE3FF" stroke="#1b1b1f" stroke-width="5"/><circle cx="90" cy="195" r="40" fill="#333" stroke="#1b1b1f" stroke-width="6"/>'
              '<circle cx="330" cy="195" r="40" fill="#333" stroke="#1b1b1f" stroke-width="6"/></g>')
    if helico:
        s += ('<g transform="translate(330,180) rotate(-6)"><ellipse cx="0" cy="0" rx="120" ry="60" fill="#E8343A" stroke="#1b1b1f" stroke-width="7"/>'
              '<rect x="100" y="-14" width="150" height="26" fill="#E8343A" stroke="#1b1b1f" stroke-width="6"/><path d="M-170,-80 L170,-80" stroke="#1b1b1f" stroke-width="12"/>'
              '<rect x="-8" y="-80" width="16" height="22" fill="#1b1b1f"/><ellipse cx="-40" cy="-10" rx="45" ry="30" fill="#BFE3FF" stroke="#1b1b1f" stroke-width="5"/>'
              '<path d="M-20,20 l0,10 M20,20 l0,10" stroke="#fff" stroke-width="10"/><text x="30" y="30" font-family="Anton" font-size="34" fill="#fff">SOS</text></g>')
    for i in range(45):
        x = (i * 151) % 1080; y = (i * 263) % 1700 + 30; r = 5 + (i * 7) % 7
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#1b1b1f" stroke-width="2" opacity=".9"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s






def panneau(x, y):
    g = f'<g transform="translate({x},{y})">'
    g += '<ellipse cx="0" cy="20" rx="170" ry="24" fill="#000" opacity=".15"/>'
    g += '<rect x="-12" y="-200" width="24" height="220" fill="#6B4226" stroke="#1b1b1f" stroke-width="6"/>'
    g += '<rect x="-180" y="-380" width="360" height="200" rx="18" fill="#FFF3C4" stroke="#1b1b1f" stroke-width="8"/>'
    g += '<text x="0" y="-320" text-anchor="middle" font-family="Anton" font-size="44" fill="#1b1b1f">SALON</text>'
    g += '<text x="0" y="-262" text-anchor="middle" font-family="Anton" font-size="44" fill="#E8343A">BANANE AILERON</text>'
    g += '<text x="0" y="-205" text-anchor="middle" font-family="Anton" font-size="46" fill="#2E7D32">3 € LA COUPE</text>'
    g += '<path d="M-150,-380 q-20,-70 40,-80 q60,-5 40,60" fill="#F7C52B" stroke="#1b1b1f" stroke-width="6"/>'
    g += '</g>'
    return g


def jour():
    return station()


MODE = tampon("💇 TOUTE LA STATION VEUT SA BANANE", "#E8343A", 330, -3, 56)
PRIX = tampon("✂️ BANANE AILERON : 3 €", "#2E7D32", 330, 3, 66)
CLIENTS = tampon("3 SKIEURS × 3 € = +9 €", "#2E7D32", 330, -3, 64)
SECRET = tampon("🕶️ CLIENT MYSTÈRE EN FLUO", "#1b1b1f", 330, 3, 60)
VOILE = tampon("💨 BANANE-VOILE !", "#3E7BD6", 330, -4, 76)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#7CFF9A">💰 14 € + 12 € = 26 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 26 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px">A 📿 bracelet porte-bonheur 10 €<br>B 📸 photomaton à deux 4 €<br>C 🎸 chanson à la guitare 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Tu paierais 3 € pour sa banane ? 💇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="fluo", brille=True)
KF = dict(type="kylian_fluo")
MO = dict(type="momo")
plans = [
    dict(bg=lambda: rayons2("#E0A21B", "#9C6A06"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('SA BANANE VAUT<br><span class="r">DE L\'OR</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Depuis que Max a gagné la course grâce à sa banane, toute la station veut la même coiffure !", {"nosub": True}),
                 ("max", "Attendez, je ne suis pas coiffeur, moi !", {"ov": [MODE], "geste": {"max": "explique"}})]),
    dict(bg=lambda: jour(), fg=panneau(540, 1480), cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="gene", regard=12),
                 "momo": dict(MO, x=910, y=1150, s=0.6, expr="joie", regard=-12)},
         lignes=[("momo", "Max, on ouvre le salon de la banane aileron devant le chalet, trois euros la coupe, et tu gardes tout !", {"ov": [PRIX], "geste": {"momo": "explique", "max": None}}),
                 ("max", "Trois euros la banane, marché conclu, Momo, passe-moi la laque !", {"ov": [PRIX], "expr": {"max": "joie"}, "geste": {"max": "pouce"}}),
                 ("narr", "En une heure, trois skieurs repartent avec une banane qui fend le vent.", {"ov": [CLIENTS], "float": "+9 €", "hud": (23, 100), "expr": {"max": "fier"}})]),
    dict(bg=lambda: jour(), cam=(1.0, 1.08, 560, 1000),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="fier", regard=12),
                 "kylian": dict(KF, x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("narr", "Et là, un client mystère en combinaison fluo vient faire la queue en cachette.", {"ov": [SECRET], "move": {"kylian": (790, 1060, 1.2)}}),
                 ("kylian", "Fais-moi une banane, mais plus grande que la tienne, voilà trois euros.", {"ov": [SECRET], "geste": {"kylian": "explique"}}),
                 ("max", "Avec plaisir, Kylian, une banane géante pour le champion !", {"expr": {"max": "joie"}, "float": "+3 €", "hud": (26, 100), "geste": {"max": "pouce", "kylian": None}})]),
    dict(bg=lambda: jour(), fg=panneau(540, 1480), cam=(1.04, 1.14, 540, 1100),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="joie", regard=12),
                 "momo": dict(MO, x=910, y=1150, s=0.6, expr="choc", regard=-12)},
         lignes=[("momo", "Doucement avec la laque, Max, avec une banane pareille, il va s'envoler !", {"geste": {"momo": "explique"}}),
                 ("max", "Trop tard, Momo, j'ai vidé toute la bombe !", {"expr": {"max": "gene", "momo": "choc"}, "geste": {"max": "explique", "momo": None}})]),
    dict(bg=lambda: jour(), cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="choc", regard=12),
                 "kylian": dict(KF, x=790, y=1060, s=0.8, expr="peur", regard=-12)},
         lignes=[("narr", "Le vent se lève, la banane de Kylian fait voile, et il remonte la piste à reculons !", {"ov": [VOILE], "geste": {"kylian": "toupie", "max": None}}),
                 ("kylian", "Au secours, je skie en marche arrière !", {"ov": [VOILE], "move": {"kylian": (1500, 1060, 1.2)}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="fier")},
         lignes=[("narr", "Bilan, douze euros gagnés, la tirelire remonte à vingt-six euros, et Kylian est toujours en marche arrière.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-six est encore ouvert, A le bracelet, B le photomaton, C la chanson à la guitare, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs25.mp4"), hud0=(26, 14, 100), pill="HORS-SÉRIE · LA BANANE AILERON", travail=TRAVAIL)
