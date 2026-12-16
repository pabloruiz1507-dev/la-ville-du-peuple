import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs23"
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




def bonhomme(x, y, s=1.0, style="max", fondu=0.0):
    """Bonhomme de neige (rendu v2). style max = banane géante + sourire brillant ; kylian = lunettes + abdos + brushing.
    fondu 0..1 : il s'affaisse en flaque."""
    sq = 1 - 0.55 * fondu
    g = f'<g transform="translate({x},{y}) scale({s},{s*sq})">'
    if fondu:
        g += f'<ellipse cx="0" cy="0" rx="{170+160*fondu:.0f}" ry="{30+20*fondu:.0f}" fill="#BFE3FF" stroke="#1b1b1f" stroke-width="6" opacity=".9"/>'
    g += '<ellipse cx="0" cy="-10" rx="120" ry="22" fill="#000" opacity=".12"/>'
    g += '<circle cx="0" cy="-110" r="115" fill="#fff" stroke="#1b1b1f" stroke-width="8"/><path d="M60,-190 A115,115 0 0 1 60,-30 A95,95 0 0 0 60,-190" fill="#D3E2F3"/>'
    g += '<circle cx="0" cy="-290" r="85" fill="#fff" stroke="#1b1b1f" stroke-width="8"/><path d="M45,-350 A85,85 0 0 1 45,-230 A70,70 0 0 0 45,-350" fill="#D3E2F3"/>'
    tilt = 25 * fondu
    g += f'<g transform="rotate({tilt:.0f} 0 -290)">'
    g += '<circle cx="0" cy="-440" r="68" fill="#fff" stroke="#1b1b1f" stroke-width="8"/><path d="M35,-490 A68,68 0 0 1 35,-390 A55,55 0 0 0 35,-490" fill="#D3E2F3"/>'
    g += '<path d="M0,-438 L70,-428 L0,-418 Z" fill="#F08A24" stroke="#1b1b1f" stroke-width="5"/>'
    if style == "max":
        g += '<circle cx="-25" cy="-462" r="9" fill="#1b1b1f"/><circle cx="22" cy="-462" r="9" fill="#1b1b1f"/>'
        g += '<path d="M-38,-410 Q0,-385 38,-410 Q0,-398 -38,-410 Z" fill="#fff" stroke="#1b1b1f" stroke-width="5"/>'
        g += '<path d="M48,-420 l8,-14 l8,14 l-8,14 Z M-60,-418 l6,-10 l6,10 l-6,10 Z" fill="#FFE27A" stroke="#1b1b1f" stroke-width="3"/>'
        # banane géante (pommes de pin + branches) façon Max
        g += '<path d="M-70,-480 Q-90,-600 40,-620 Q160,-630 150,-560 Q110,-590 40,-570 Q-20,-555 -30,-490 Z" fill="#6B4A22" stroke="#1b1b1f" stroke-width="7"/>'
        g += '<path d="M-40,-520 Q20,-590 120,-575" stroke="#8C6634" stroke-width="10" fill="none"/>'
        g += '<g transform="translate(0,-130)"><circle cx="0" cy="0" r="10" fill="#1b1b1f"/><circle cx="0" cy="45" r="10" fill="#1b1b1f"/><circle cx="0" cy="-45" r="10" fill="#1b1b1f"/></g>'
        g += '<path d="M-60,-370 Q0,-345 60,-370 L60,-345 Q0,-322 -60,-345 Z" fill="#3E7BD6" stroke="#1b1b1f" stroke-width="5"/>'
    else:
        g += '<rect x="-55" y="-478" width="48" height="30" rx="10" fill="#1b1b1f"/><rect x="5" y="-478" width="48" height="30" rx="10" fill="#1b1b1f"/><path d="M-7,-466 L5,-466" stroke="#1b1b1f" stroke-width="6"/>'
        g += '<path d="M-35,-410 Q0,-395 35,-412" stroke="#1b1b1f" stroke-width="7" fill="none"/>'
        g += '<path d="M-68,-470 Q-60,-540 10,-535 Q80,-540 72,-470 Q50,-510 0,-505 Q-40,-505 -68,-470 Z" fill="#F2C94C" stroke="#1b1b1f" stroke-width="7"/>'
        for dy in (-330, -280, -230):
            g += f'<path d="M-40,{dy} Q-20,{dy+20} 0,{dy} Q20,{dy+20} 40,{dy}" stroke="#9DB4CF" stroke-width="7" fill="none"/>'
        g += '<path d="M-60,-372 Q0,-350 60,-372 L60,-350 Q0,-330 -60,-350 Z" fill="#1b1b1f" stroke="#1b1b1f" stroke-width="5"/>'
    g += '</g>'
    g += '<path d="M-110,-300 L-200,-370 M-195,-365 l-20,-5 M-195,-365 l-5,-20 M110,-300 L200,-370 M195,-365 l20,-5 M195,-365 l5,-20" stroke="#5A3A22" stroke-width="9" stroke-linecap="round"/>'
    g += '</g>'
    return g


def concours(cheminee=False):
    s = station()
    s = s.replace('<rect width="1080" height="1920" fill="url(#vign)"/>', '')
    s += ('<g transform="translate(120,860)"><rect x="0" y="0" width="420" height="130" rx="18" fill="#E8343A" stroke="#1b1b1f" stroke-width="7"/>'
          '<text x="210" y="58" text-anchor="middle" font-family="Anton" font-size="44" fill="#fff">CONCOURS</text>'
          '<text x="210" y="108" text-anchor="middle" font-family="Anton" font-size="36" fill="#FFE27A">BONHOMMES DE NEIGE · 15 €</text></g>')
    if cheminee:
        s += '<g opacity=".85"><circle cx="905" cy="760" r="40" fill="#ddd"/><circle cx="930" cy="700" r="52" fill="#eee"/><circle cx="900" cy="630" r="60" fill="#f4f4f4"/></g>'
        s += '<rect x="880" y="800" width="50" height="90" fill="#8A5A34" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


TIRELIRE = tampon("💰 19 € DANS LA TIRELIRE", "#2E7D32", 330, -3, 62)
PRIX = tampon("🏆 1er PRIX : 15 €", "#F7C52B", 330, 3, 72).replace("color:#fff", "color:#1b1b1f")
PRO = tampon("🛠️ KIT DE SCULPTEUR PRO", "#1b1b1f", 330, -3, 62)
SOSIE = tampon("🍌 BONHOMME BANANE", "#F7C52B", 330, -3, 70).replace("color:#fff", "color:#1b1b1f")
ABDOS = tampon("😎 BONHOMME À ABDOS", "#1b1b1f", 330, 3, 66)
FOND = tampon("🔥 CHEMINÉE DU CHALET", "#E8343A", 330, -3, 66)
GAGNE = tampon("🏆 GAGNANT : MAX !", "#2E7D32", 470, 3, 74)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#7CF07C">💰 19 € + 15 € = 34 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 24 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px">A ⚫ skis de Mamie 0 €<br>B 🎿 moniteur 15 €<br>C 👵 Mamie en car 8 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Ton bonhomme de neige aurait gagné ? ⛄</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="fluo", brille=True)
KY = dict(type="kylian")
IN = dict(type="ines")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('UN BONHOMME DE NEIGE<br>À <span class="r">15 €</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Ce soir à la station, il y a un concours de bonhommes de neige, avec quinze euros à gagner !", {"nosub": True}),
                 ("max", "Quinze euros, avec ça je peux enfin me payer un vrai moniteur de ski !", {"ov": [PRIX], "expr": {"max": "joie"}, "geste": {"max": "explique"}})]),
    # 2. Kylian arrive
    dict(bg=lambda: concours(), cam=(1.0, 1.08, 560, 1000),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="joie", regard=12),
                 "kylian": dict(KY, x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("narr", "Problème, Kylian s'est inscrit aussi, avec un kit de sculpteur professionnel.", {"move": {"kylian": (790, 1060, 1.2)}, "ov": [PRO], "expr": {"max": "choc"}, "geste": {"max": None}}),
                 ("kylian", "Laisse tomber, Max, mon bonhomme de neige sera plus beau que toi, c'est facile.", {"ov": [PRO], "expr": {"max": "gene"}}),
                 ("max", "On verra bien, moi j'ai une idée de génie !", {"expr": {"max": "determine", "kylian": "frime"}})]),
    # 3. le bonhomme de Max
    dict(bg=lambda: concours(), fg=bonhomme(540, 1430, 0.85, "max"), cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="fier", regard=12),
                 "ines": dict(IN, x=910, y=1170, s=0.58, expr="rire", regard=-10)},
         lignes=[("narr", "Max sculpte un bonhomme avec une banane géante, exactement la même coiffure que lui.", {"ov": [SOSIE]}),
                 ("ines", "Max, il te ressemble trop, il a même ton sourire qui brille !", {"ov": [SOSIE], "expr": {"max": "joie"}})]),
    # 3b. le bonhomme de Kylian
    dict(bg=lambda: concours(cheminee=True), fg=bonhomme(540, 1430, 0.85, "kylian"), cam=(1.0, 1.08, 540, 1150),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="gene", regard=12),
                 "kylian": dict(KY, x=910, y=1150, s=0.6, expr="frime", regard=-12)},
         lignes=[("kylian", "Le mien a des lunettes de soleil et des abdos, regarde un peu la classe.", {"ov": [ABDOS]})]),
    # 4. le chalet chauffe
    dict(bg=lambda: concours(cheminee=True), fg=bonhomme(540, 1430, 0.85, "kylian", 0.75), cam=(1.04, 1.16, 540, 1150),
         persos={"max": dict(MS, x=170, y=1150, s=0.6, expr="choc", regard=12),
                 "kylian": dict(KY, x=910, y=1150, s=0.6, expr="choc", regard=-12)},
         lignes=[("narr", "Mais Kylian a construit le sien juste devant la cheminée du chalet, et il fond à vue d'œil.", {"ov": [FOND]}),
                 ("kylian", "Non, pas les abdos, mon chef-d'œuvre se transforme en flaque !", {"ov": [FOND], "expr": {"kylian": "peur"}})]),
    # 5. résultat
    dict(bg=lambda: concours(cheminee=True), fg=bonhomme(800, 1500, 0.7, "kylian", 1.0), cam=(1.0, 1.08, 540, 1050),
         persos={"max": dict(MS, x=120, y=1150, s=0.6, expr="choc", regard=12),
                 "ines": dict(IN, x=540, y=1180, s=0.58, expr="joie", regard=-10),
                 "kylian": dict(KY, x=970, y=1150, s=0.6, expr="colere", regard=-12)},
         lignes=[("ines", "Le jury a voté, et le gagnant, c'est le bonhomme banane de Max !", {"ov": [GAGNE]}),
                 ("max", "J'ai gagné, quinze euros pour la tirelire, merci la banane !", {"ov": [GAGNE], "expr": {"max": "joie"}, "geste": {"max": "pouce"}, "float": "+15 €", "hud": (34, 100)}),
                 ("kylian", "Ce n'est pas fini, demain sur la piste noire, c'est toi qui vas fondre !", {"expr": {"max": "peur", "kylian": "colere"}, "geste": {"max": None}})]),
    # 6. bilan
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quinze euros gagnés, la tirelire monte à trente-quatre euros, et Kylian repart avec une flaque.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-quatre est encore ouvert, A foncer sur les skis de Mamie, B un cours avec un moniteur, C faire venir Mamie en car, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs23.mp4"), hud0=(24, 19, 100), pill="HORS-SÉRIE · LE BONHOMME BANANE", travail=TRAVAIL)
