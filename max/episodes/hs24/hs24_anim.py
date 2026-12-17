import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs24"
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





def boite_objets(x, y):
    g = f'<g transform="translate({x},{y})">'
    g += '<ellipse cx="0" cy="10" rx="190" ry="26" fill="#000" opacity=".15"/>'
    g += '<rect x="-170" y="-170" width="340" height="180" rx="14" fill="#C8894E" stroke="#1b1b1f" stroke-width="8"/>'
    g += '<path d="M-170,-170 L-200,-230 L200,-230 L170,-170 Z" fill="#A86E3A" stroke="#1b1b1f" stroke-width="8"/>'
    g += '<rect x="-150" y="-120" width="300" height="70" rx="10" fill="#fff" stroke="#1b1b1f" stroke-width="5"/>'
    g += '<text x="0" y="-72" text-anchor="middle" font-family="Anton" font-size="40" fill="#1b1b1f">OBJETS PERDUS</text>'
    g += '<text x="0" y="-20" text-anchor="middle" font-family="Anton" font-size="34" fill="#2E7D32">GRATUIT</text>'
    for i, c in enumerate(("#E8343A", "#3E7BD6", "#F7C52B")):
        g += f'<path d="M{-120+i*90},-230 q-10,-60 25,-70 q35,-5 35,40 l0,30 Z" fill="{c}" stroke="#1b1b1f" stroke-width="5"/>'
    g += '</g>'
    return g


def nuit():
    s = station().replace('<rect width="1080" height="1920" fill="url(#vign)"/>', '')
    s += '<rect width="1080" height="1920" fill="#0B1640" opacity=".45"/>'
    s += '<text x="540" y="1010" text-anchor="middle" font-family="Anton" font-size="50" fill="#9FE3FF" stroke="#1b1b1f" stroke-width="3">−15 °C</text>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


FROID = tampon("🥶 −15 °C À LA STATION", "#3E7BD6", 330, -3, 66)
GANTS = tampon("🧤 GANTS « CHAUFFANTS » : 6 €", "#E8343A", 330, 3, 60)
FEUTRE = tampon("✍️ « CHAUFFANT » ÉCRIT AU FEUTRE", "#1b1b1f", 330, -3, 56)
REMB = tampon("❌ NON REMBOURSABLE", "#E8343A", 470, 4, 66)
PERDUS = tampon("📦 OBJETS PERDUS = GRATUIT", "#2E7D32", 330, -3, 62)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#FF7C7C">💰 20 € − 6 € = 14 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 25 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px">A 🔥 flambeau doré 6 €<br>B ☕ chocolat au chalet 8 €<br>C 🤝 inviter Kylian 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Max doit se venger de Kylian ? 🧤</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="fluo", brille=True)
KY = dict(type="kylian")
MO = dict(type="momo")
plans = [
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('DES GANTS À <span class="r">6 €</span><br>QUI NE CHAUFFENT PAS', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="peur")},
         lignes=[("narr", "Ce soir, c'est la descente aux flambeaux avec Inès, et il fait moins quinze à la station.", {"nosub": True}),
                 ("max", "J'ai les doigts gelés, je ne pourrai jamais tenir un flambeau comme ça !", {"ov": [FROID], "geste": {"max": "explique"}})]),
    dict(bg=lambda: nuit(), cam=(1.0, 1.08, 560, 1000),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="peur", regard=12),
                 "kylian": dict(KY, x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("narr", "Kylian, encore vexé d'avoir perdu la course, arrive avec un grand sourire.", {"move": {"kylian": (790, 1060, 1.2)}, "geste": {"max": None}}),
                 ("kylian", "Max, j'ai des gants chauffants de champion, rien que pour toi, six euros.", {"ov": [GANTS]}),
                 ("max", "Six euros, c'est cher, mais mes doigts sont des glaçons, marché conclu !", {"ov": [GANTS], "expr": {"max": "joie"}, "geste": {"max": "pouce"}, "float": "−6 €", "hud": (14, 100)})]),
    dict(bg=lambda: nuit(), cam=(1.04, 1.16, 540, 1050),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="choc", regard=12),
                 "kylian": dict(KY, x=790, y=1060, s=0.8, expr="joie", regard=-12)},
         lignes=[("narr", "Sauf que les gants ne chauffent pas du tout, le mot chauffant est juste écrit au feutre.", {"ov": [FEUTRE], "geste": {"max": None}}),
                 ("max", "Kylian, tes gants sont encore plus froids que mes mains !", {"ov": [FEUTRE], "expr": {"max": "colere"}, "geste": {"max": "explique"}}),
                 ("kylian", "Pas de remboursement, c'était écrit en tout petit, salut champion !", {"ov": [REMB], "geste": {"kylian": "toupie"}, "move": {"kylian": (1500, 1060, 1.2)}})]),
    dict(bg=lambda: nuit(), fg=boite_objets(540, 1480), cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="triste", regard=12),
                 "momo": dict(MO, x=910, y=1150, s=0.6, expr="choc", regard=-12)},
         lignes=[("momo", "Ces gants viennent de la boîte des objets perdus du chalet, ils sont gratuits pour tout le monde !", {"ov": [PERDUS]}),
                 ("max", "Quoi ? J'ai payé six euros pour des gants gratuits ?", {"ov": [PERDUS], "expr": {"max": "choc"}}),
                 ("momo", "Tiens, prends ces moufles, elles sont gratuites aussi, et elles chauffent pour de vrai.", {"expr": {"max": "gene", "momo": "joie"}, "geste": {"momo": "explique"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, six euros perdus, la tirelire descend à quatorze euros, mais Max a enfin les mains au chaud.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-cinq est encore ouvert, A le flambeau doré, B le chocolat au chalet, C inviter Kylian, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs24.mp4"), hud0=(25, 20, 100), pill="HORS-SÉRIE · LES GANTS DE KYLIAN", travail=TRAVAIL)
