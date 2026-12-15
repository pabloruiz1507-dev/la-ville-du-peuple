import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2, _defs

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j23"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


# --- décor : colline enneigée du parc (rendu v2) ---
def sapin(x, y, h):
    w = h * 0.55
    s = f'<rect x="{x-12}" y="{y}" width="24" height="{h*0.18:.0f}" fill="#6B4226" stroke="#1b1b1f" stroke-width="5"/>'
    for k in range(3):
        yy = y - k * h * 0.28; ww = w * (1 - k * 0.25)
        s += f'<path d="M{x-ww/2:.0f},{yy:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/2:.0f},{yy:.0f} Z" fill="#2F6B45" stroke="#1b1b1f" stroke-width="6"/>'
        s += f'<path d="M{x-ww/4:.0f},{yy-h*0.2:.0f} L{x:.0f},{yy-h*0.42:.0f} L{x+ww/4:.0f},{yy-h*0.2:.0f} Q{x:.0f},{yy-h*0.15:.0f} {x-ww/4:.0f},{yy-h*0.2:.0f} Z" fill="#fff"/>'
    return s


def bonhomme(x=900, y=1290, casse=False):
    if casse:
        return (f'<ellipse cx="{x}" cy="{y+80}" rx="150" ry="50" fill="#fff" stroke="#1b1b1f" stroke-width="6"/>'
                f'<circle cx="{x-90}" cy="{y+40}" r="40" fill="#fff" stroke="#1b1b1f" stroke-width="6"/>'
                f'<path d="M{x+40},{y+30} l70,-20 l-60,40 Z" fill="#F08A24" stroke="#1b1b1f" stroke-width="5"/>')
    s = (f'<circle cx="{x}" cy="{y}" r="95" fill="#fff" stroke="#1b1b1f" stroke-width="7"/>'
         f'<circle cx="{x}" cy="{y-140}" r="68" fill="#fff" stroke="#1b1b1f" stroke-width="7"/>'
         f'<circle cx="{x-22}" cy="{y-152}" r="8" fill="#1b1b1f"/><circle cx="{x+22}" cy="{y-152}" r="8" fill="#1b1b1f"/>'
         f'<path d="M{x},{y-138} l55,12 l-55,8 Z" fill="#F08A24" stroke="#1b1b1f" stroke-width="4"/>'
         f'<rect x="{x-50}" y="{y-235}" width="100" height="22" fill="#1b1b1f"/><rect x="{x-32}" y="{y-295}" width="64" height="64" fill="#1b1b1f"/>'
         f'<path d="M{x-60},{y-95} Q{x},{y-70} {x+60},{y-95} L{x+50},{y-70} Q{x},{y-50} {x-50},{y-70} Z" fill="#E8343A" stroke="#1b1b1f" stroke-width="4"/>')
    return s


def colline(casse=False):
    s = _defs('<linearGradient id="cielH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9CC9F0"/><stop offset="1" stop-color="#E8F3FF"/></linearGradient>'
              '<linearGradient id="neigeH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D8E6F5"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#cielH)"/>'
    s += '<path d="M0,700 L220,420 L420,640 L640,360 L900,620 L1080,480 L1080,1300 L0,1300 Z" fill="#B9CCE0" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<path d="M170,485 L220,420 L270,480 L245,470 L220,490 L195,470 Z M590,425 L640,360 L690,420 L665,410 L640,430 L615,410 Z" fill="#fff"/>'
    # colline qui descend de gauche à droite
    s += '<path d="M0,760 Q300,780 600,1000 T1080,1180 L1080,1920 L0,1920 Z" fill="url(#neigeH)" stroke="#1b1b1f" stroke-width="7"/>'
    for i in range(30):
        x = (i * 173) % 1080; y = 1050 + (i * 97) % 820
        s += f'<path d="M{x},{y} q30,-10 60,0" stroke="#B9CCE0" stroke-width="5" fill="none"/>'
    s += sapin(90, 860, 260) + sapin(230, 900, 200) + sapin(1000, 1120, 240)
    s += '<path d="M60,880 Q400,960 700,1150 T1080,1300" stroke="#9FB6CF" stroke-width="6" fill="none" stroke-dasharray="20 18"/>'
    s += bonhomme(900, 1290, casse)
    for i in range(55):
        x = (i * 151) % 1080; y = (i * 263) % 1700 + 30; r = 5 + (i * 7) % 8
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#1b1b1f" stroke-width="2" opacity=".9"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def skis_bois():
    """Les skis en bois de 1964, posés contre le mur du salon (premier plan)."""
    s = ''
    for dx in (0, 70):
        x = 760 + dx
        s += (f'<path d="M{x},1560 L{x+20},760 Q{x+30},700 {x+60},690 L{x+60},720 Q{x+45},730 {x+44},770 L{x+44},1560 Z" fill="#B5652E" stroke="#1b1b1f" stroke-width="7"/>'
              f'<rect x="{x+4}" y="1180" width="40" height="70" fill="#5A3A22" stroke="#1b1b1f" stroke-width="5"/>'
              f'<path d="M{x+14},900 L{x+30},1500" stroke="#8A4A1E" stroke-width="5"/>')
    s += '<text x="830" y="1640" text-anchor="middle" font-family="Anton" font-size="54" fill="#fff" stroke="#1b1b1f" stroke-width="3">1964</text>'
    return s


CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:60px;color:#F7C52B">B 👵 COURS DE SKI AVEC MAMIE</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">@lucie.drd_ : « Mamie connaît tout 😉 »</div></div>')
BUDGET = tampon("💰 COURS GRATUIT · TIRELIRE 36 €", "#2E7D32", 640, 3, 58)
SKIS = tampon("🪵 SKIS EN BOIS DE 1964", "#B5652E", 330, -3, 68)
CHAMPIONNE = tampon("🏅 CHAMPIONNE DU QUARTIER", "#5B2A86", 480, 3, 60)
PIZZA = tampon("🍕 LEÇON 1 : LA PIZZA", "#E8343A", 330, -3, 72)
VITESSE = tampon("🚀 45 KM/H", "#E8343A", 330, 3, 90)
BOUM = tampon("💥 BOUM !", "#1b1b1f", 330, -4, 100)
LAQUE = tampon("✅ LA BANANE A TENU", "#2E7D32", 500, 3, 64)
SMS = ('<div style="position:absolute;left:110px;right:110px;top:330px;background:#fff;border:7px solid #1b1b1f;border-radius:34px;padding:20px 30px;color:#1b1b1f">'
       '<div style="font-family:Anton;font-size:44px;color:#E85D7A">💬 INÈS</div>'
       '<div style="font-family:Nunito;font-weight:900;font-size:46px">Le car pour la station part demain matin à 7h ! T\'es prêt ? ⛷️</div></div>')


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:46px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">36 € AVANT LE DÉPART AU SKI</div>'
        + opt("A", "🎿 SKIS MODERNES", "12 €") + opt("B", "🟢 COMBINAISON FLUO", "10 €") + opt("C", "🪵 GARDER LES SKIS DE MAMIE", "0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 23", intro=0.2,
         titre=('MAMIE<br>PROF DE <span class="r">SKI</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=320, y=1000, s=1.0, expr="choc", regard=12),
                 "mamie": dict(MA, x=780, y=1020, s=1.0, expr="joie", regard=-12)},
         lignes=[("narr", "Max n'a jamais skié de sa vie, et c'est Mamie Jo qui va lui apprendre !", {"nosub": True}),
                 ("max", "Mamie, tu es sûre que tu sais skier, toi ?", {"expr": {"max": "choc"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez choisi le B, merci Lucie, Mamie connaît tout !", {"ov": [CHOIX]}),
                 ("narr", "Le cours est gratuit, alors la tirelire reste à trente-six euros.", {"ov": [BUDGET], "hud": (36, 100)})]),
    # 3. les skis de 1964
    dict(bg=salon2, fg=skis_bois(), cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=230, y=1040, s=0.85, expr="joie", regard=12),
                 "mamie": dict(MA, x=560, y=1060, s=0.85, expr="joie", regard=-12)},
         lignes=[("mamie", "Regarde, mes skis en bois de 1964, j'étais la championne du quartier !", {"ov": [SKIS, CHAMPIONNE], "geste": {"mamie": "explique"}}),
                 ("max", "Mamie, ces skis sont plus vieux que la télé !", {"ov": [SKIS], "expr": {"max": "choc"}})]),
    # 4. la colline
    dict(bg=colline, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=200, y=900, s=0.75, expr="peur", regard=12),
                 "mamie": dict(MA, x=430, y=1000, s=0.8, expr="joie", regard=-12)},
         lignes=[("narr", "Direction la colline du parc, toute blanche de neige.", {}),
                 ("mamie", "Leçon numéro un, les pieds en pizza, comme une part de quatre fromages !", {"ov": [PIZZA], "geste": {"mamie": "explique"}}),
                 ("max", "D'accord, je fais la pizza, je fais la pizza !", {"ov": [PIZZA], "expr": {"max": "determine"}}),
                 ("narr", "Max descend, il prend de la vitesse, beaucoup trop de vitesse.", {"ov": [VITESSE], "move": {"max": (720, 1150, 0.9)}, "expr": {"max": "peur"}}),
                 ("max", "Mamie, comment on freine une pizza ?", {"ov": [VITESSE], "expr": {"max": "peur"}})]),
    # 5. boum + cliffhanger
    dict(bg=lambda: colline(casse=True), cam=(1.05, 1.15, 600, 1050),
         persos={"max": dict(MS, x=760, y=1160, s=0.75, expr="choc", regard=-12),
                 "mamie": dict(MA, x=330, y=1060, s=0.8, expr="joie", regard=12)},
         lignes=[("narr", "Boum, en plein dans le bonhomme de neige, mais la banane a tenu, merci la laque !", {"ov": [BOUM, LAQUE]}),
                 ("mamie", "Pas mal pour un débutant, demain, je t'apprends le saut !", {"expr": {"max": "choc"}}),
                 ("narr", "Mais sur son téléphone, un message d'Inès vient d'arriver.", {"ov": [SMS], "expr": {"max": "joie"}})]),
    # 6. vote
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Max a trente-six euros avant de partir au ski, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Aidez-moi, je ne veux pas skier avec des skis de musée devant Inès !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour23.mp4"), hud0=(23, 36, 100), pill="JOUR 23 · VOUS AVEZ CHOISI B", travail=TRAVAIL)
