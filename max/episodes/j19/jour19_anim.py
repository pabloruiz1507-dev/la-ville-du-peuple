import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, parc2, coiffeur2, cape

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j19"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def journal(x=880, y=1015, s=0.8, envers=False):
    w, h = 330 * s / 0.8, 300 * s / 0.8
    rot = 176 if envers else -4
    t = (f'<g transform="rotate({rot} {x} {y+h/2:.0f})"><rect x="{x-w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" fill="#F4F1E8" stroke="#1b1b1f" stroke-width="7"/>'
         f'<path d="M{x},{y} L{x},{y+h:.0f}" stroke="#1b1b1f" stroke-width="4"/>'
         f'<text x="{x-w/2+14:.0f}" y="{y+52:.0f}" font-family="Anton" font-size="40" fill="#1b1b1f">LE JOURNAL</text>')
    for k in range(6):
        t += f'<rect x="{x-w/2+16:.0f}" y="{y+80+k*34:.0f}" width="{w/2-34:.0f}" height="12" fill="#999"/><rect x="{x+16:.0f}" y="{y+80+k*34:.0f}" width="{w/2-34:.0f}" height="12" fill="#999"/>'
    return t + '</g>'


def buisson(cx=230, y0=1150):
    s = ''
    for dx, dy, r in ((-150, 90, 110), (150, 90, 110), (-70, 20, 120), (70, 30, 115), (0, 110, 140)):
        s += f'<circle cx="{cx+dx}" cy="{y0+dy}" r="{r}" fill="#2E8B3E" stroke="#1b1b1f" stroke-width="8"/>'
    for dx, dy in ((-90, 40), (40, 0), (110, 120), (-30, 150)):
        s += f'<circle cx="{cx+dx}" cy="{y0+dy}" r="30" fill="#49B05A"/>'
    return s + f'<rect x="{cx-260}" y="{y0+180}" width="520" height="400" fill="#2E8B3E"/>'


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')

CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">A 💨 LAQUE + C 💐 BOUQUET</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;margin-top:6px">merci @anais__gthr !</div></div>')
TIRE = tampon("🗿 HORS-SÉRIE STATUE : 13 € EN POCHE", "#2E7D32", 640, 3, 60)
LAQUE = ('<div style="position:absolute;left:0;right:0;top:300px;text-align:center">'
         '<svg width="300" height="380" viewBox="0 0 300 380"><ellipse cx="150" cy="365" rx="110" ry="14" fill="#000" opacity=".25"/>'
         '<rect x="70" y="110" width="160" height="250" rx="26" fill="#C0392B" stroke="#1b1b1f" stroke-width="8"/>'
         '<rect x="70" y="170" width="160" height="110" fill="#F7C52B" stroke="#1b1b1f" stroke-width="6"/>'
         '<text x="150" y="215" text-anchor="middle" font-family="Anton" font-size="40" fill="#1b1b1f">LAQUE</text>'
         '<text x="150" y="262" text-anchor="middle" font-family="Anton" font-size="30" fill="#C0392B">TEMPÊTE</text>'
         '<rect x="110" y="60" width="80" height="54" rx="10" fill="#ddd" stroke="#1b1b1f" stroke-width="7"/><rect x="185" y="72" width="40" height="18" fill="#999" stroke="#1b1b1f" stroke-width="5"/></svg>'
         '<div><span style="background:#F7C52B;color:#1b1b1f;border:6px solid #1b1b1f;border-radius:16px;font-family:Anton;font-size:56px;padding:2px 26px">💨 LAQUE ANTI-TEMPÊTE · 4 €</span></div></div>')
TEST = tampon("🌪️ TEST : SÈCHE-CHEVEUX À FOND", "#1b1b1f", 300, -3, 64)
BETON = tampon("✅ BANANE EN BÉTON ARMÉ", "#2E7D32", 440, 3, 66)
BOUQ = ('<div style="position:absolute;left:0;right:0;top:300px;text-align:center">'
        '<svg width="340" height="400" viewBox="0 0 340 400">'
        '<path d="M120,230 L170,390 L220,230 Z" fill="#7FBF4D" stroke="#1b1b1f" stroke-width="7"/>'
        '<path d="M95,220 L170,395 L245,220" fill="#F4F1E8" stroke="#1b1b1f" stroke-width="7"/>'
        + ''.join(f'<circle cx="{x}" cy="{y}" r="44" fill="{c}" stroke="#1b1b1f" stroke-width="7"/><circle cx="{x}" cy="{y}" r="16" fill="#fff" opacity=".35"/>' for x, y, c in ((110,150,"#E8343A"),(230,150,"#FF8FA3"),(170,100,"#E8343A"),(170,195,"#F7C52B"),(90,225,"#FF8FA3"),(250,225,"#E8343A")))
        + '<path d="M150,330 q20,-20 40,0" stroke="#E8343A" stroke-width="10" fill="none"/></svg>'
        '<div><span style="background:#F7C52B;color:#1b1b1f;border:6px solid #1b1b1f;border-radius:16px;font-family:Anton;font-size:56px;padding:2px 26px">💐 BOUQUET POUR INÈS · 5 €</span></div></div>')
PLANB = tampon("⚠️ KYLIAN A UN PLAN B", "#E8343A", 300, 3, 70)
def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:50px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">DERNIÈRE PRÉPARATION AVANT LA SOIRÉE</div>'
        + opt("A", "🎀 NŒUD PAPILLON", "4 €") + opt("B", "💃 RÉPÉTITION ROCK AVEC MAMIE", "0 €") + opt("C", "📝 UN POÈME POUR INÈS", "0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
MOMO = dict(type="momo")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 19", intro=0.2,
         titre=('LA BANANE DE MAX<br>CONTRE LA<br><span class="r">TEMPÊTE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="determine")},
         lignes=[("narr", "Aujourd'hui, la banane de Max affronte une vraie tempête.", {"nosub": True}),
                 ("max", "Kylian, ton ventilateur ne me fait pas peur !", {"geste": {"max": "pouce"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez voté A et C, la laque et le bouquet, merci encore Anaïs !", {"ov": [CHOIX]}),
                 ("narr", "Grâce au hors-série de la statue, Max a treize euros dans sa tirelire.", {"ov": [TIRE], "hud": (13, 94)})]),
    # 3. chez Momo : la laque
    dict(bg=coiffeur2, fg=cape(1215), cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=330, y=1000, s=0.9, expr="joie", regard=12),
                 "momo": dict(MOMO, x=1450, y=930, s=0.95, expr="joie", regard=-12)},
         lignes=[("momo", "La laque anti-tempête, mon grand, même un ouragan ne la décoiffe pas !", {"move": {"momo": (800, 930, 1.2)}, "ov": [LAQUE]}),
                 ("narr", "Pschhhit, quatre euros, et toute la boutique sent la noix de coco.", {"ov": [LAQUE], "float": "−4 € · ✨ +2", "hud": (9, 96)}),
                 ("max", "Momo, on fait le test, allume le sèche-cheveux à fond !", {"ov": [TEST], "expr": {"max": "determine"}})]),
    # 4. le test
    dict(bg=coiffeur2, fg=cape(1215), cam=(1.04, 1.16, 540, 980),
         persos={"max": dict(MS, x=330, y=1000, s=0.9, expr="choc", regard=12),
                 "momo": dict(MOMO, x=800, y=930, s=0.95, expr="choc", regard=-12)},
         lignes=[("narr", "Vingt secondes de tempête, la cape s'envole, le peigne s'envole, Momo s'envole presque.", {"ov": [TEST]}),
                 ("momo", "Incroyable, la banane n'a pas bougé d'un millimètre !", {"ov": [BETON], "expr": {"momo": "joie", "max": "joie"}}),
                 ("max", "Elle est dure comme du béton, je peux plus tourner la tête.", {"ov": [BETON], "expr": {"max": "gene"}})]),
    # 5. le bouquet avec Mamie
    dict(bg=lambda: rayons2("#2BA84A", "#1A6E30"), cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1040, s=0.85, expr="joie", regard=12),
                 "mamie": dict(MA, x=800, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("narr", "Ensuite, chez le fleuriste, un bouquet rouge et rose pour Inès, cinq euros.", {"ov": [BOUQ], "float": "−5 € (BOUQUET)", "hud": (4, 96)}),
                 ("mamie", "En 1964, ton grand-père m'a offert des pissenlits, et j'ai dit oui quand même.", {"ov": [BOUQ]}),
                 ("max", "Mamie, on le cache dans ton frigo jusqu'à la soirée ?", {"expr": {"max": "gene"}}),
                 ("mamie", "Entre le fromage et les cornichons, il sera très bien, mon petit.", {"expr": {"max": "joie"}})]),
    # 6. Kylian plan B
    dict(bg=parc2, cam=(1.04, 1.12, 540, 1000),
         persos={"max": dict(MS, x=260, y=1000, s=0.85, expr="joie", regard=14),
                 "kylian": dict(KY, x=1450, y=990, s=0.85, expr="frime", regard=-10)},
         lignes=[("kylian", "Une laque anti-tempête, pas mal, Max, vraiment pas mal.", {"move": {"kylian": (800, 990, 1.2)}}),
                 ("kylian", "Alors j'achète un ventilateur deux fois plus gros, et des confettis !", {"ov": [PLANB], "geste": {"kylian": "toupie"}, "expr": {"max": "choc"}}),
                 ("max", "Des confettis, dans ma banane, c'est de la triche !", {"ov": [PLANB], "geste": {"kylian": None}, "expr": {"max": "colere", "kylian": "joie"}})]),
    # 7. vote
    dict(bg=lambda: rayons2("#7A2E2E", "#5C2020"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Quatre euros en poche, la soirée approche, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Aidez-moi, c'est ma dernière chance avant la soirée !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour19.mp4"), hud0=(19, 13, 94), pill="JOUR 19 · VOUS AVEZ CHOISI A + C", travail=TRAVAIL)
