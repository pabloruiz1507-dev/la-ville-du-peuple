import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, coiffeur2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j22"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')

CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">C ✂️ UN JOB CHEZ MOMO</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">@anais__gthr : « Rien ne vaut l\'indépendance ! »</div></div>')
ABO = tampon("👵 +1 ABONNÉ = +1 € · TIRELIRE 9 €", "#2E7D32", 640, 3, 54)
MAMIES = tampon("👵 x12 MAMIES DU LOTO", "#5B2A86", 330, -3, 70)
SHAMP = tampon("🧴 12 SHAMPOINGS EN 1 HEURE", "#2E5BB0", 330, 3, 60)
POURB = tampon("🪙 POURBOIRES : +5 €", "#2E7D32", 480, -3, 64)
BRUSH = tampon("💨 BRUSHING EN DÉTRESSE", "#E8343A", 330, -3, 66)
PAIE = tampon("💰 PAIE : +10 € · TIRELIRE 24 €", "#2E7D32", 330, 3, 58)
CHAMP = tampon("🏆 KYLIAN : CHAMPION DE SKI", "#E8343A", 330, -3, 62)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:48px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">24 € POUR BATTRE KYLIAN AU SKI</div>'
        + opt("A", "🎿 LOUER DES SKIS", "12 €") + opt("B", "👵 COURS DE SKI AVEC MAMIE", "0 €") + opt("C", "🧥 COMBINAISON FLUO", "10 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
KY = dict(type="kylian")
MO = dict(type="momo")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E7D32", "#1B4D20"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 22", intro=0.2,
         titre=('MAX<br>COIFFEUR<br>D\'UN <span class="r">JOUR</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="determine")},
         lignes=[("narr", "Max a besoin de douze euros pour louer des skis, alors il va travailler !", {"nosub": True}),
                 ("max", "Momo, je suis prêt, donne-moi un peigne !", {"geste": {"max": "pouce"}, "expr": {"max": "joie"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez choisi le C, merci Anaïs, rien ne vaut l'indépendance !", {"ov": [CHOIX]}),
                 ("narr", "Un nouvel abonné, Mamie Jo donne un euro, la tirelire monte à neuf euros.", {"ov": [ABO], "float": "+1 € (1 ABONNÉ)", "hud": (9, 100)})]),
    # 3. le club du loto débarque
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=200, y=1040, s=0.85, expr="joie", regard=12),
                 "momo": dict(MO, x=540, y=1040, s=0.85, expr="joie", regard=-12),
                 "mamie": dict(MA, x=1450, y=1060, s=0.85, expr="joie", regard=-12)},
         lignes=[("mamie", "Coucou mon chéri, j'ai amené tout le club du loto, douze mamies !", {"move": {"mamie": (880, 1060, 1.0)}, "ov": [MAMIES], "expr": {"max": "choc"}}),
                 ("momo", "Max, tu fais les shampoings, moi je fais les permanentes !", {"ov": [MAMIES], "geste": {"momo": "explique"}}),
                 ("narr", "Max a lavé douze têtes de mamies en une heure, un record du monde.", {"ov": [SHAMP], "geste": {"max": "danse"}}),
                 ("mamie", "Mes copines ont laissé un pourboire, cinq euros en petites pièces !", {"ov": [SHAMP, POURB], "geste": {"max": None}, "expr": {"max": "joie"}, "float": "+5 € POURBOIRES", "hud": (14, 100)})]),
    # 4. Kylian entre
    dict(bg=coiffeur2, cam=(1.02, 1.1, 540, 1000),
         persos={"max": dict(MS, x=260, y=1040, s=0.85, expr="joie", regard=12),
                 "kylian": dict(KY, x=1450, y=1030, s=0.85, expr="peur", regard=-12)},
         lignes=[("narr", "Et là, devinez qui pousse la porte du salon.", {"move": {"kylian": (780, 1030, 1.0)}}),
                 ("kylian", "Mon brushing s'est envolé à la soirée, il faut le réparer, vite !", {"ov": [BRUSH]}),
                 ("max", "Assieds-toi Kylian, aujourd'hui, c'est moi qui coiffe.", {"expr": {"max": "determine"}, "geste": {"max": "explique"}})]),
    # 5. la paie + cliffhanger
    dict(bg=coiffeur2, cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MS, x=200, y=1040, s=0.85, expr="joie", regard=12),
                 "momo": dict(MO, x=540, y=1040, s=0.85, expr="joie", regard=12),
                 "kylian": dict(KY, x=880, y=1030, s=0.85, expr="frime", regard=-12)},
         lignes=[("momo", "Super journée, voilà ta paie, dix euros, tu l'as bien mérité !", {"ov": [PAIE], "float": "+10 € PAIE", "hud": (24, 100)}),
                 ("kylian", "Au fait, moi aussi je pars au ski, dans la même station qu'Inès.", {"expr": {"max": "choc"}}),
                 ("max", "Quoi, mais tu sais skier, toi ?", {"expr": {"max": "choc"}}),
                 ("kylian", "Je suis champion de ski depuis l'âge de quatre ans.", {"ov": [CHAMP], "geste": {"kylian": "toupie"}})]),
    # 6. vote
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Max a vingt-quatre euros pour battre Kylian sur les pistes, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Commentez vite, je ne veux pas finir dans la neige devant Inès !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour22.mp4"), hud0=(22, 8, 100), pill="JOUR 22 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
