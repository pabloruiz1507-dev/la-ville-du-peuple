import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, parc2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j18"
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
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">A 👞 CHAUSSURES + C 🕵️ ESPIONNAGE</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;margin-top:6px">merci @anais__gthr !</div></div>')
ABO = tampon("👥 +2 ABONNÉS · ❤️ 600 LIKES", "#2E7D32", 640, 3, 66)
CHAUSS = ('<div style="position:absolute;left:0;right:0;top:330px;text-align:center">'
          '<svg width="560" height="330" viewBox="0 0 560 330">'
          '<ellipse cx="280" cy="300" rx="250" ry="22" fill="#000" opacity=".25"/>'
          '<path d="M30,250 L40,170 Q60,140 110,150 L160,170 Q230,200 255,240 L255,275 L30,275 Z" fill="#141418" stroke="#000" stroke-width="7"/>'
          '<path d="M300,250 L310,170 Q330,140 380,150 L430,170 Q500,200 525,240 L525,275 L300,275 Z" fill="#141418" stroke="#000" stroke-width="7"/>'
          '<path d="M70,180 Q110,165 150,185 M340,180 Q380,165 420,185" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
          '<path d="M200,120 l0,-30 M185,105 l30,0 M470,110 l0,-30 M455,95 l30,0 M120,95 l0,-22 M109,84 l22,0" stroke="#F7C52B" stroke-width="7" stroke-linecap="round"/></svg>'
          '<div><span style="background:#F7C52B;color:#1b1b1f;border:6px solid #1b1b1f;border-radius:16px;font-family:Anton;font-size:56px;padding:2px 26px">👞 CHAUSSURES DE SOIRÉE · 12 €</span></div></div>')
ESPION = tampon("🕵️ MISSION : ESPIONNER KYLIAN", "#1b1b1f", 300, -3, 66)
PLAN = ('<div style="position:absolute;left:110px;right:110px;top:300px;background:#FFF8D6;border:7px solid #1b1b1f;border-radius:18px;padding:16px 26px;transform:rotate(2deg);text-align:center">'
        '<div style="font-family:Anton;font-size:56px;color:#E8343A">PLAN SECRET DE KYLIAN</div>'
        '<div style="font-family:Nunito;font-weight:900;font-size:44px;color:#1b1b1f">1. 💨 ventilateur sous la table du DJ<br>2. 🍌 la banane de Max s\'envole<br>3. 💃 Inès danse avec moi</div></div>')
GUERRE = tampon("⚠️ DÉCLARATION DE GUERRE", "#E8343A", 300, 3, 70)
def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:50px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">POUR SAUVER LA BANANE, MAX…</div>'
        + opt("A", "💨 LAQUE ANTI-TEMPÊTE", "4 €") + opt("B", "🔌 DÉBRANCHE LE VENTILO EN SECRET", "0 €") + opt("C", "💐 BOUQUET POUR INÈS", "5 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 18", intro=0.2,
         titre=('MAX DÉCOUVRE LE<br><span class="r">PLAN SECRET</span><br>DE KYLIAN', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="determine")},
         lignes=[("narr", "Aujourd'hui, Max devient agent secret, avec des chaussures neuves.", {"nosub": True}),
                 ("max", "Kylian, ton plan secret, je vais le découvrir !", {"geste": {"max": "pouce"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez voté A et C, les chaussures et l'espionnage, merci Anaïs !", {"ov": [CHOIX]}),
                 ("narr", "Deux nouveaux abonnés, deux euros de Mamie, et six cents likes, cinq euros de bonus !", {"ov": [ABO], "float": "+7 € (ABONNÉS + LIKES)", "hud": (17, 90)})]),
    # 3. les chaussures
    dict(bg=lambda: rayons2("#2BA84A", "#1A6E30"), cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1040, s=0.85, expr="joie", regard=12),
                 "mamie": dict(MA, x=800, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("narr", "Max achète des souliers noirs, brillants comme ses dents, beauté plus quatre !", {"ov": [CHAUSS], "float": "−12 € · ✨ +4", "hud": (5, 94)}),
                 ("max", "Elles brillent tellement que je me vois dedans !", {"ov": [CHAUSS], "geste": {"max": "danse"}}),
                 ("mamie", "Parfait, maintenant on passe en mode espion, mon petit.", {"expr": {"max": "determine"}})]),
    # 4. espionnage au parc
    dict(bg=parc2, cam=(1.0, 1.08, 540, 1000), fg=buisson(220, 1150) + journal(860, 1000, 0.75),
         persos={"max": dict(MS, x=220, y=1000, s=0.8, expr="determine", regard=14),
                 "kylian": dict(KY, x=560, y=990, s=0.85, expr="frime", regard=-10),
                 "mamie": dict(MA, x=860, y=980, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Au parc, Mamie se cache derrière son journal, et Max derrière un buisson trop petit.", {"ov": [ESPION]}),
                 ("kylian", "Plan secret pour la soirée, un ventilateur caché sous la table du DJ.", {"ov": [PLAN], "geste": {"kylian": "toupie"}}),
                 ("kylian", "Je l'allume, et pouf, la banane de Max s'envole devant Inès !", {"ov": [PLAN], "geste": {"kylian": None}, "expr": {"kylian": "joie", "max": "choc"}})]),
    # 5. démasqués
    dict(bg=parc2, cam=(1.04, 1.12, 540, 1000), fg=buisson(220, 1150) + journal(860, 1000, 0.75, envers=True),
         persos={"max": dict(MS, x=220, y=1000, s=0.8, expr="colere", regard=14),
                 "kylian": dict(KY, x=560, y=990, s=0.85, expr="joie", regard=10),
                 "mamie": dict(MA, x=860, y=980, s=0.8, expr="joie", regard=-14)},
         lignes=[("max", "Ma banane, c'est une déclaration de guerre !", {"ov": [GUERRE], "expr": {"kylian": "choc"}}),
                 ("mamie", "Chut, mon petit, un espion ne crie jamais.", {}),
                 ("kylian", "Madame, pourquoi votre journal est à l'envers ?", {"expr": {"kylian": "colere", "max": "gene"}}),
                 ("mamie", "Je lis les nouvelles de l'Australie, mon grand.", {"expr": {"kylian": "choc", "max": "joie"}})]),
    # 6. vote
    dict(bg=lambda: rayons2("#7A2E2E", "#5C2020"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Cinq euros en poche, il faut sauver la banane, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Aidez-moi, ma banane compte sur vous !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour18.mp4"), hud0=(18, 10, 90), pill="JOUR 18 · VOUS AVEZ CHOISI A + C", travail=TRAVAIL)
