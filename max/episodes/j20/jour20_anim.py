import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, salon2, chambre2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j20"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')

CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">B 💃 ROCK + C 📝 POÈME</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;margin-top:6px">merci @lucie.drd_ !</div></div>')
TIRE = tampon("👵 +1 ABONNÉ = +1 € · 2 € EN POCHE", "#2E7D32", 640, 3, 58)
FIGURE = tampon("🌀 LA FIGURE SECRÈTE DE 1964", "#5B2A86", 300, -3, 62)
PLAFOND = tampon("💥 BOING ! LA BANANE TIENT", "#2E7D32", 440, 3, 66)


def feuille(lignes, barre=False, top=300, rot=-3):
    t = ''.join(f'<div style="font-family:Nunito;font-weight:900;font-size:46px;line-height:64px;color:#1b1b1f">{l}</div>' for l in lignes)
    deco = '<div style="position:absolute;left:30px;right:30px;top:50%;height:12px;background:#E8343A;transform:rotate(-8deg)"></div>' if barre else ''
    return (f'<div style="position:absolute;left:110px;right:110px;top:{top}px;transform:rotate({rot}deg);background:#FFF9E6;border:7px solid #1b1b1f;border-radius:14px;padding:26px 34px;'
            f'background-image:repeating-linear-gradient(#FFF9E6 0 58px,#9EC3E6 58px 64px)">'
            f'<div style="font-family:Anton;font-size:52px;color:#E8343A;margin-bottom:6px">📝 POÈME POUR INÈS</div>{t}{deco}</div>')

P1 = feuille(["Inès, tes yeux sont beaux", "comme une crêpe au chocolat…"], barre=True)
P2 = feuille(["Il y a trente jours, je sentais le fromage,", "aujourd'hui je danse pour toi."], rot=2)
OK = tampon("❤️ VALIDÉ PAR MAMIE", "#2E7D32", 760, -3, 62)
SMS = ('<div style="position:absolute;left:120px;right:120px;top:330px;background:#1b1b1f;border:8px solid #444;border-radius:50px;padding:40px 34px 60px">'
       '<div style="font-family:Anton;font-size:46px;color:#fff;text-align:center;margin-bottom:26px">💬 Inès</div>'
       '<div style="background:#E9E9EF;color:#1b1b1f;border-radius:30px;padding:18px 26px;font-family:Nunito;font-weight:900;font-size:46px;margin-right:60px">Demain 20h, n\'oublie pas ma première danse 💃</div>'
       '<div style="background:#2E7DF6;color:#fff;border-radius:30px;padding:18px 26px;font-family:Nunito;font-weight:900;font-size:46px;margin:22px 0 0 160px">Promis 😎</div></div>')
VENTILO = tampon("⚠️ KYLIAN : VENTILO GÉANT + CONFETTIS", "#E8343A", 1060, 2, 54)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:48px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:48px;color:#F7C52B;margin-bottom:6px">DEMAIN À LA SOIRÉE, CONTRE LE VENTILO DE KYLIAN</div>'
        + opt("A", "🔌 MAMIE DÉBRANCHE LE VENTILO", "0 €") + opt("B", "🕶️ DANSER DOS AU VENTILO", "0 €") + opt("C", "🍫 OFFRIR UN CHOCOLAT À KYLIAN", "2 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 20", intro=0.2,
         titre=('LA VEILLE<br>DE LA<br><span class="r">SOIRÉE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="choc")},
         lignes=[("narr", "Demain, c'est la soirée, et Max n'a que deux euros.", {"nosub": True}),
                 ("max", "Deux euros, un poème et une mamie, ça va suffire !", {"geste": {"max": "pouce"}, "expr": {"max": "determine"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Vous avez voté B et C, la répétition de rock et le poème, merci Lucie !", {"ov": [CHOIX]}),
                 ("narr", "Un nouvel abonné, Mamie paie un euro, la tirelire monte à deux euros.", {"ov": [TIRE], "float": "+1 € (ABONNÉ)", "hud": (2, 96)})]),
    # 3. répétition rock
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1040, s=0.85, expr="joie", regard=12),
                 "mamie": dict(MA, x=800, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("mamie", "Dernière répétition, mon petit, ce soir on fait la figure secrète de 1964 !", {"ov": [FIGURE], "geste": {"mamie": "danse"}}),
                 ("max", "Mamie, attention à ta hanche, la figure secrète me fait peur !", {"ov": [FIGURE], "geste": {"max": "danse"}, "expr": {"max": "choc"}}),
                 ("narr", "Un, deux, trois, Mamie lance Max en l'air, et sa banane cogne le plafond.", {"geste": {"max": "danse", "mamie": "danse"}}),
                 ("mamie", "La banane tient, ma hanche tient, tu es prêt pour demain !", {"ov": [PLAFOND], "geste": {"max": None, "mamie": None}, "expr": {"max": "joie"}, "float": "✨ +1", "hud": (2, 97)})]),
    # 4. le poème
    dict(bg=lambda: chambre2(nuit=True), cam=(1.02, 1.1, 540, 1000),
         persos={"max": dict(MS, x=320, y=1040, s=0.85, expr="determine", regard=12),
                 "mamie": dict(MA, x=1450, y=1000, s=0.85, expr="joie", regard=-12)},
         lignes=[("max", "Inès, tes yeux sont beaux comme une crêpe au chocolat.", {"ov": [P1]}),
                 ("mamie", "Trop sucré, mon petit, écris avec ton cœur, pas avec ton ventre.", {"ov": [P1], "move": {"mamie": (800, 1000, 1.2)}, "expr": {"max": "gene"}}),
                 ("max", "Il y a trente jours, je sentais le fromage, aujourd'hui je danse pour toi.", {"ov": [P2], "expr": {"max": "joie"}}),
                 ("mamie", "Ça, c'est un poème, ton grand-père pleurerait !", {"ov": [P2, OK], "float": "✨ +1", "hud": (2, 98)})]),
    # 5. SMS d'Inès
    dict(bg=lambda: chambre2(nuit=True), cam=(1.04, 1.12, 540, 1000),
         persos={"max": dict(MS, x=540, y=1200, s=0.75, expr="joie")},
         lignes=[("narr", "Et là, bzzz, un message d'Inès.", {"ov": [SMS]}),
                 ("narr", "Mais demain, Kylian arrive avec son ventilateur géant et ses confettis.", {"ov": [SMS, VENTILO], "expr": {"max": "choc"}})]),
    # 6. vote
    dict(bg=lambda: rayons2("#7A2E2E", "#5C2020"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Demain, c'est la grande soirée, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Vous décidez de tout, ne me laissez pas tomber demain !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour20.mp4"), hud0=(20, 1, 96), pill="JOUR 20 · VOUS AVEZ CHOISI B + C", travail=TRAVAIL)
