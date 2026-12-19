import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from decors import rayons2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j27"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def kylian_fluo(cx, cy, **kw):
    """Kylian dans la combinaison vert fluo (perdant de la course, Jour 25)."""
    s = persos.kylian(cx, cy, **kw)
    for a, b in (("#26262C", "#B8F51F"), ("#33333B", "#8FCC10"), ("#5A5A66", "#E9FF8A"), ("#FAFAF7", "#C9FF3A"), ("#E9E2D4", "#A6E01A")):
        s = s.replace(a, b)
    return s
persos.kylian_fluo = kylian_fluo


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def sapin(x, y, h):
    w = h * 0.55
    s = f'<rect x="{x-12}" y="{y}" width="24" height="{h*0.18:.0f}" fill="#4A2E1A" stroke="#1b1b1f" stroke-width="5"/>'
    for k in range(3):
        yy = y - k * h * 0.28; ww = w * (1 - k * 0.25)
        s += f'<path d="M{x-ww/2:.0f},{yy:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/2:.0f},{yy:.0f} Z" fill="#1F4A33" stroke="#1b1b1f" stroke-width="6"/>'
        s += f'<path d="M{x-ww/4:.0f},{yy-h*0.2:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/4:.0f},{yy-h*0.2:.0f} Q{x:.0f},{yy-h*0.15:.0f} {x-ww/4:.0f},{yy-h*0.2:.0f} Z" fill="#DDE6F5"/>'
    return s


def chalet(x, y):
    s = (f'<rect x="{x}" y="{y}" width="300" height="230" fill="#6B4428" stroke="#1b1b1f" stroke-width="7"/>'
         f'<path d="M{x-40},{y+10} L{x+150},{y-140} L{x+340},{y+10} Z" fill="#4A2E1A" stroke="#1b1b1f" stroke-width="7"/>'
         f'<path d="M{x-30},{y} L{x+150},{y-128} L{x+330},{y} L{x+300},{y-8} L{x+150},{y-100} L{x},{y-8} Z" fill="#DDE6F5"/>'
         f'<rect x="{x+40}" y="{y+60}" width="80" height="70" fill="#FFC94A" stroke="#1b1b1f" stroke-width="6"/>'
         f'<rect x="{x+180}" y="{y+90}" width="80" height="140" fill="#3A2414" stroke="#1b1b1f" stroke-width="6"/>')
    return s


def flamme(x, y, r=1.0):
    return (f'<circle cx="{x}" cy="{y}" r="{60*r:.0f}" fill="url(#halo)"/>'
            f'<path d="M{x},{y-48*r:.0f} Q{x+26*r:.0f},{y-8*r:.0f} {x+16*r:.0f},{y+14*r:.0f} Q{x},{y+26*r:.0f} {x-16*r:.0f},{y+14*r:.0f} Q{x-26*r:.0f},{y-8*r:.0f} {x},{y-48*r:.0f} Z" fill="#FF8A1F" stroke="#1b1b1f" stroke-width="4"/>'
            f'<path d="M{x},{y-22*r:.0f} Q{x+10*r:.0f},{y} {x},{y+12*r:.0f} Q{x-10*r:.0f},{y} {x},{y-22*r:.0f} Z" fill="#FFE27A"/>')


def nuit(eteint=False, halo_x=None):
    """Station de ski la nuit : lune, étoiles, file de flambeaux sur la piste (ou tout éteint)."""
    s = _defs('<linearGradient id="cielN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0A1030"/><stop offset="1" stop-color="#2A3A78"/></linearGradient>'
              '<linearGradient id="neigeN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B9C8E8"/><stop offset="1" stop-color="#6E80B0"/></linearGradient>'
              '<radialGradient id="halo"><stop offset="0" stop-color="#FFB347" stop-opacity=".75"/><stop offset="1" stop-color="#FFB347" stop-opacity="0"/></radialGradient>'
              '<radialGradient id="haloV"><stop offset="0" stop-color="#C9FF3A" stop-opacity=".85"/><stop offset=".6" stop-color="#9BE60F" stop-opacity=".35"/><stop offset="1" stop-color="#9BE60F" stop-opacity="0"/></radialGradient>')
    s += '<rect width="1080" height="1920" fill="url(#cielN)"/>'
    for i in range(40):
        x = (i * 197) % 1080; y = (i * 131) % 700 + 40
        s += f'<circle cx="{x}" cy="{y}" r="{2 + i % 4}" fill="#FFF7D6" opacity=".9"/>'
    s += '<circle cx="860" cy="250" r="80" fill="#FFF3C4" stroke="#1b1b1f" stroke-width="6"/><circle cx="890" cy="230" r="70" fill="#0E1638"/>'
    s += '<path d="M-20,1000 L260,380 L470,760 L700,300 L1100,900 L1100,1250 L-20,1250 Z" fill="#3E4F80" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<path d="M195,520 L260,380 L325,520 L290,500 L260,540 L230,500 Z M630,450 L700,300 L770,450 L735,430 L700,470 L665,430 Z" fill="#C9D6F0" stroke="#1b1b1f" stroke-width="4"/>'
    s += '<path d="M700,330 Q640,500 760,640 Q880,780 760,950" stroke="#0A0A14" stroke-width="26" fill="none" stroke-dasharray="40 22" opacity=".7"/>'
    if not eteint:
        for k in range(9):
            t = k / 8
            x = 700 + (-60 * 2 * t * (1 - t)) + 60 * t * t if t < .5 else 760
            pts = [(700, 330), (680, 430), (690, 520), (760, 640), (830, 720), (820, 800), (760, 950), (700, 1000), (640, 1040)]
            px, py = pts[k]
            s += flamme(px, py, 0.45)
    s += '<path d="M0,1080 Q400,1000 1080,1120 L1080,1920 L0,1920 Z" fill="url(#neigeN)" stroke="#1b1b1f" stroke-width="7"/>'
    s += chalet(700, 980) + sapin(80, 1160, 240) + sapin(210, 1190, 180)
    if eteint:
        s += '<rect width="1080" height="1920" fill="#000010" opacity=".55"/>'
    if halo_x is not None:
        s += f'<circle cx="{halo_x}" cy="1250" r="430" fill="url(#haloV)"/>'
    for i in range(30):
        x = (i * 151) % 1080; y = (i * 263) % 1700 + 30; r = 4 + (i * 7) % 6
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".7"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def torche(x, y, allume=True):
    """Flambeau tenu à la main (premier plan) : x,y = position du perso (tête)."""
    s = f'<path d="M{x+150},{y+560} L{x+190},{y+250}" stroke="#5A3A22" stroke-width="22" stroke-linecap="round"/><path d="M{x+150},{y+560} L{x+190},{y+250}" stroke="#1b1b1f" stroke-width="30" stroke-linecap="round" opacity=".25"/>'
    if allume:
        s += flamme(x + 192, y + 215, 1.3)
    else:
        s += f'<path d="M{x+190},{y+230} q-25,-40 5,-70 q30,-30 0,-70" stroke="#9AA0B5" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
    return s



def guitare(x, y, r=1.0):
    """Guitare tenue en travers (premier plan)."""
    return (f'<g transform="rotate(-28 {x} {y})">'
            f'<rect x="{x}" y="{y-14*r:.0f}" width="{330*r:.0f}" height="{28*r:.0f}" fill="#5A3A22" stroke="#1b1b1f" stroke-width="6"/>'
            f'<rect x="{x+320*r:.0f}" y="{y-24*r:.0f}" width="{60*r:.0f}" height="{48*r:.0f}" rx="8" fill="#3A2414" stroke="#1b1b1f" stroke-width="6"/>'
            f'<ellipse cx="{x-40*r:.0f}" cy="{y}" rx="{95*r:.0f}" ry="{80*r:.0f}" fill="#D9822B" stroke="#1b1b1f" stroke-width="7"/>'
            f'<ellipse cx="{x-150*r:.0f}" cy="{y}" rx="{120*r:.0f}" ry="{105*r:.0f}" fill="#D9822B" stroke="#1b1b1f" stroke-width="7"/>'
            f'<circle cx="{x-70*r:.0f}" cy="{y}" r="{34*r:.0f}" fill="#2A1A0E"/>'
            f'<path d="M{x-200*r:.0f},{y} L{x+360*r:.0f},{y}" stroke="#EEE" stroke-width="3"/></g>')


def notes(x, y):
    return ''.join(f'<text x="{x+i*70}" y="{y-(i%2)*60}" font-size="80" fill="#FFE27A" stroke="#1b1b1f" stroke-width="3" font-family="Anton">{c}</text>' for i, c in enumerate("♪♫♪"))


CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">A 📿 BRACELET + C 🎸 CHANSON</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">merci @truck_spott30 💛</div></div>')
BUDGET = tampon("💰 26 € − 10 € = 16 €", "#2E7D32", 640, 3, 64)
GUITARE = tampon("🎸 KYLIAN À LA GUITARE", "#E8343A", 330, -3, 64)
FAUX = tampon("🙉 LA PLUS FAUSSE DE L'HISTOIRE", "#1b1b1f", 330, 3, 54)
BRACELET = tampon("📿 BRACELET PORTE-BONHEUR", "#F7C52B", 330, -3, 60)
IMPORTANT = tampon("❓ LE TRUC IMPORTANT…", "#E8343A", 330, 3, 64)
PAPA = tampon("😱 SON PÈRE = LE DIRECTEUR", "#E8343A", 330, -3, 60)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:48px;color:#F7C52B;margin-bottom:6px">16 € · SÉDUIRE LE DIRECTEUR</div>'
        + opt("A", "👔 CRAVATE DU DIMANCHE", "8 €") + opt("B", "🎂 GÂTEAU DE MAMIE JO", "0 €") + opt("C", "🎩 COURS DE POLITESSE (MOMO)", "5 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KF = dict(type="kylian_fluo")
plans = [
    dict(bg=lambda: rayons2("#1b1b1f", "#3A3A44"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 27", intro=0.2,
         titre=('IL CHANTE POUR<br>INÈS… <span class="r">AÏE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="determine")},
         lignes=[("narr", "Dernier soir au ski, Max chante pour Inès, et ça tourne très mal !", {"nosub": True}),
                 ("max", "Ce soir, je lui chante une chanson, à la guitare !", {"geste": {"max": "explique"}})]),
    dict(bg=lambda: rayons2("#3E7A12", "#24500A"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="fier")},
         lignes=[("narr", "Truck spotte trente a commenté A et C, donc un bracelet à dix euros, et la chanson !", {"ov": [CHOIX, BUDGET], "hud": (16, 100)})]),
    dict(bg=nuit, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1060, s=0.8, expr="gene", regard=12),
                 "kylian": dict(KF, x=1500, y=1060, s=0.8, expr="frime", regard=-12)},
         lignes=[("max", "Kylian, tu sais jouer de la guitare, toi ?", {"move": {"kylian": (790, 1060, 0.8)}}),
                 ("kylian", "Champion de ski et de guitare depuis mes quatre ans, évidemment !", {"ov": [GUITARE], "geste": {"kylian": "toupie"}})]),
    dict(bg=nuit, fg=guitare(860, 1560, 0.9) + notes(180, 700), cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MS, x=250, y=1060, s=0.76, expr="joie", regard=12),
                 "ines": dict(type="ines", x=540, y=1090, s=0.72, expr="choc", regard=-12),
                 "kylian": dict(KF, x=840, y=1060, s=0.78, expr="joie", regard=-12)},
         lignes=[("narr", "Kylian joue, Max chante, et toute la station se bouche les oreilles !", {"geste": {"max": "danse"}}),
                 ("ines", "Max, c'est la chanson la plus fausse de toute ma vie !", {"ov": [FAUX], "expr": {"ines": "rire", "max": "gene"}})]),
    dict(bg=nuit, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=330, y=1060, s=0.8, expr="fier", regard=12),
                 "ines": dict(type="ines", x=770, y=1060, s=0.8, expr="rire", regard=-12)},
         lignes=[("max", "Attends, j'ai aussi un bracelet porte-bonheur, rien que pour toi !", {"ov": [BRACELET], "geste": {"max": "explique"}, "hud": (16, 100)}),
                 ("ines", "Il est trop beau, je ne l'enlèverai jamais !", {"ov": [BRACELET], "geste": {"ines": "hourra"}, "expr": {"ines": "joie"}})]),
    dict(bg=nuit, cam=(1.0, 1.14, 540, 1000),
         persos={"max": dict(MS, x=230, y=1080, s=0.74, expr="joie", regard=12),
                 "ines": dict(type="ines", x=540, y=1100, s=0.7, expr="gene", regard=-12),
                 "kylian": dict(KF, x=850, y=1080, s=0.76, expr="frime", regard=-12)},
         lignes=[("kylian", "Bon, je vous laisse, le truc important, c'est entre vous !", {"move": {"kylian": (1500, 1080, 0.76)}}),
                 ("ines", "Max, le truc important, c'est que mon père veut te rencontrer.", {"ov": [IMPORTANT]})]),
    dict(bg=nuit, cam=(1.05, 1.2, 540, 1000),
         persos={"max": dict(MS, x=330, y=1060, s=0.8, expr="choc", regard=12),
                 "ines": dict(type="ines", x=770, y=1060, s=0.8, expr="gene", regard=-12)},
         lignes=[("max", "Ton père, mais il fait quoi, ton père ?", {"expr": {"max": "peur"}}),
                 ("ines", "C'est le directeur du lycée, et il ne rigole jamais.", {"ov": [PAPA], "expr": {"max": "choc"}})]),
    dict(bg=lambda: rayons2("#B0452E", "#7A2A1E"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="peur")},
         lignes=[("narr", "Max a seize euros pour séduire le directeur, commente A, B ou C !", {"ov": [VOTE]}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour27.mp4"), hud0=(27, 26, 100), pill="JOUR 27 · VOUS AVEZ CHOISI A + C", travail=TRAVAIL)
