import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j24"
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


def skis_epaule():
    """Skis en bois de 1964 portés par Max (premier plan, à gauche)."""
    s = ''
    for dx in (0, 46):
        s += (f'<g transform="rotate(-18 {160+dx} 1300)"><path d="M{140+dx},1700 L{150+dx},760 Q{158+dx},700 {190+dx},690 L{190+dx},720 Q{176+dx},730 {176+dx},770 L{172+dx},1700 Z" fill="#B5652E" stroke="#1b1b1f" stroke-width="7"/>'
              f'<rect x="{140+dx}" y="1250" width="36" height="60" fill="#5A3A22" stroke="#1b1b1f" stroke-width="5"/></g>')
    return s


CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#B8F51F">B 🟢 COMBINAISON FLUO</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">0 commentaire hier : on a pris le plus drôle 😅</div></div>')
BUDGET = tampon("💰 29 € − 10 € = 19 €", "#2E7D32", 640, 3, 64)
FLUO = tampon("🟢 VISIBLE DE L'ESPACE", "#5B9E0F", 330, -3, 70)
MUSEE = tampon("🪵 SKIS DE 1964", "#B5652E", 330, 3, 72)
DEFI = tampon("⚫ PISTE NOIRE · DEMAIN", "#1b1b1f", 330, -3, 66)
PARI = tampon("LE PERDANT PORTE LA COMBI 🟢", "#E8343A", 470, 3, 52)
SOS = tampon("🚁 « BALISE DE DÉTRESSE ? »", "#E8343A", 330, -3, 62)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">19 € · LA COURSE CONTRE KYLIAN</div>'
        + opt("A", "⚫ FONCER SUR LES SKIS DE MAMIE", "0 €") + opt("B", "🎿 COURS AVEC UN MONITEUR", "15 €") + opt("C", "👵 FAIRE VENIR MAMIE (CAR)", "8 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="fluo", brille=True)
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#3F8A12", "#245A08"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 24", intro=0.2,
         titre=('LA COMBI<br>QUI SE VOIT DE <span class="r">L\'ESPACE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Max arrive au ski habillé comme un surligneur géant !", {"nosub": True}),
                 ("max", "Avec ça, Inès ne pourra jamais me perdre de vue !", {"geste": {"max": "pouce"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="fier")},
         lignes=[("narr", "Personne n'a commenté hier, alors on a pris le plus drôle, la combinaison fluo !", {"ov": [CHOIX]}),
                 ("narr", "Dix euros, il reste dix-neuf euros dans la tirelire, et les skis de Mamie.", {"ov": [BUDGET], "hud": (19, 100), "float": "-10 €"})]),
    # 3. arrivée à la station, Inès
    dict(bg=lambda: station(car=True), fg=skis_epaule(), cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=330, y=1060, s=0.8, expr="joie", regard=12),
                 "ines": dict(type="ines", x=780, y=1060, s=0.8, expr="rire", regard=-12)},
         lignes=[("narr", "Sept heures, le car arrive à la station, et Inès l'attend déjà.", {}),
                 ("ines", "Max, je t'ai repéré depuis le car, tu brilles comme un sapin de Noël !", {"ov": [FLUO]}),
                 ("max", "C'est exprès, je suis une décoration de Noël vivante !", {"ov": [FLUO], "expr": {"max": "fier"}})]),
    # 4. Kylian
    dict(bg=station, cam=(1.0, 1.1, 600, 1000),
         persos={"max": dict(MS, x=260, y=1060, s=0.78, expr="gene", regard=12),
                 "ines": dict(type="ines", x=540, y=1090, s=0.72, expr="neutre", regard=12),
                 "kylian": dict(type="kylian", x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("narr", "Mais voilà Kylian, le champion, en combinaison de pro.", {"move": {"kylian": (830, 1060, 0.8)}}),
                 ("kylian", "Des skis en bois, tu les as volés dans un musée ou quoi ?", {"ov": [MUSEE], "expr": {"max": "choc", "kylian": "frime"}}),
                 ("max", "Non, ce sont les skis de ma grand-mère, championne du quartier !", {"ov": [MUSEE], "expr": {"max": "determine"}}),
                 ("kylian", "Alors demain, course sur la piste noire, et le perdant porte ta combinaison fluo !", {"ov": [DEFI, PARI], "expr": {"kylian": "joie", "max": "peur"}})]),
    # 5. gag + cliffhanger
    dict(bg=lambda: station(helico=True), cam=(1.05, 1.15, 560, 1000),
         persos={"max": dict(MS, x=330, y=1080, s=0.8, expr="choc", regard=12),
                 "ines": dict(type="ines", x=760, y=1080, s=0.8, expr="joie", regard=-12)},
         lignes=[("narr", "Même l'hélicoptère de secours prend Max pour une balise de détresse.", {"ov": [SOS]}),
                 ("ines", "Moi, je trouve ça mignon, je viendrai t'encourager demain !", {"expr": {"max": "joie"}}),
                 ("max", "La piste noire, mais moi, je sais juste faire la pizza !", {"expr": {"max": "peur"}})]),
    # 6. vote
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Max a dix-neuf euros pour battre Kylian, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Aidez-moi, je ne veux pas finir en sapin fluo devant Inès !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour24.mp4"), hud0=(24, 29, 100), pill="JOUR 24 · VOUS AVEZ CHOISI B", travail=TRAVAIL)
