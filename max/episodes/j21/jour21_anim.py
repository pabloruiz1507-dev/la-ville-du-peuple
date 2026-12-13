import sys, os, shutil
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "outils"))
import anim
from decors import rayons2, soiree2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j21"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')

CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">C 🍫 UN CHOCOLAT POUR KYLIAN</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;margin-top:6px">0 commentaire hier : j\'ai choisi pour vous !</div></div>')
TIRE = tampon("🍫 CHOCOLAT −2 € · 13 € EN POCHE", "#E8343A", 640, 3, 58)
PAIX = tampon("🤝 LA PAIX ?", "#2E7D32", 330, -3, 70)
TURBO = tampon("💨 MAMIE A APPUYÉ SUR TURBO", "#E8343A", 330, 3, 60)
BETON = tampon("🧱 BANANE : 0 MILLIMÈTRE", "#2E7D32", 470, -3, 62)
CENT = tampon("✨ BEAUTÉ 100/100 ✨", "#5B2A86", 330, -3, 76)
SKI = tampon("🎿 VACANCES AU SKI AVEC INÈS ?", "#2E5BB0", 330, 3, 60)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:48px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:50px;color:#F7C52B;margin-bottom:6px">MAX NE SAIT PAS SKIER, ON FAIT QUOI ?</div>'
        + opt("A", "👵 COURS DE SKI AVEC MAMIE", "0 €") + opt("B", "🎿 LOUER DES SKIS", "12 €") + opt("C", "✂️ JOB CHEZ MOMO", "+ €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="chemise", brille=True)
MA = dict(type="mamie")
KY = dict(type="kylian")
IN = dict(type="ines")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#7A2E5C", "#4A1A3A"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 21", intro=0.2,
         titre=('LE SOIR<br>DE LA<br><span class="r">SOIRÉE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.15, expr="determine")},
         lignes=[("narr", "Ce soir, c'est la soirée, et Kylian a caché un ventilateur géant.", {"nosub": True}),
                 ("max", "Chemise bleue, banane en béton, je suis prêt !", {"geste": {"max": "pouce"}, "expr": {"max": "joie"}})]),
    # 2. le choix + budget
    dict(bg=lambda: rayons2("#5B2A86", "#3A1A5C"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Personne n'a commenté hier, alors j'ai choisi le C, un chocolat pour Kylian !", {"ov": [CHOIX]}),
                 ("narr", "Le chocolat coûte deux euros, il reste treize euros dans la tirelire.", {"ov": [TIRE], "float": "−2 € (CHOCOLAT)", "hud": (13, 98)})]),
    # 3. le chocolat
    dict(bg=soiree2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1040, s=0.82, expr="gene", regard=12),
                 "kylian": dict(KY, x=780, y=1020, s=0.82, expr="frime", regard=-12)},
         lignes=[("max", "Tiens Kylian, un chocolat, pour faire la paix.", {"ov": [PAIX], "geste": {"max": "explique"}}),
                 ("kylian", "Personne ne m'a jamais offert de chocolat de toute ma vie.", {"ov": [PAIX], "expr": {"kylian": "choc"}}),
                 ("kylian", "Bon, c'est d'accord, j'éteins mon ventilateur.", {"expr": {"kylian": "joie", "max": "joie"}})]),
    # 4. le turbo de Mamie
    dict(bg=lambda: soiree2(turbo=True), cam=(1.02, 1.12, 540, 1000),
         persos={"max": dict(MS, x=260, y=1040, s=0.78, expr="choc", regard=12),
                 "kylian": dict(KY, x=560, y=1030, s=0.78, expr="peur", regard=12),
                 "mamie": dict(MA, x=1500, y=1060, s=0.78, expr="joie", regard=-12)},
         lignes=[("narr", "Mais Mamie Jo, cachée sous la table du DJ, a voulu aider.", {"move": {"mamie": (880, 1060, 1.0)}}),
                 ("mamie", "Oups, j'ai appuyé sur le bouton turbo, mon petit !", {"ov": [TURBO], "expr": {"mamie": "choc"}}),
                 ("kylian", "Mon brushing, mon brushing s'envole !", {"ov": [TURBO], "geste": {"kylian": "toupie"}}),
                 ("mamie", "Ta banane n'a pas bougé, la laque de Momo, c'est du béton !", {"ov": [BETON], "geste": {"kylian": None}, "expr": {"max": "joie", "mamie": "joie"}})]),
    # 5. la danse avec Inès
    dict(bg=soiree2, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MS, x=320, y=1040, s=0.82, expr="joie", regard=12),
                 "ines": dict(IN, x=1450, y=1030, s=0.82, expr="joie", regard=-12)},
         lignes=[("ines", "Max, tu m'avais promis ma première danse.", {"move": {"ines": (770, 1030, 1.0)}}),
                 ("max", "Il y a trente jours, je sentais le fromage, aujourd'hui je danse pour toi.", {"geste": {"max": "danse", "ines": "danse"}}),
                 ("ines", "C'est la plus belle phrase qu'on m'ait jamais dite !", {"ov": [CENT], "geste": {"max": "danse", "ines": "danse"}, "float": "✨ +2", "hud": (13, 100)})]),
    # 6. cliffhanger
    dict(bg=soiree2, cam=(1.04, 1.14, 540, 1000),
         persos={"max": dict(MS, x=320, y=1040, s=0.82, expr="joie", regard=12),
                 "ines": dict(IN, x=770, y=1030, s=0.82, expr="joie", regard=-12)},
         lignes=[("ines", "Je pars au ski pendant les vacances, tu viens avec moi ?", {"ov": [SKI]}),
                 ("max", "Au ski, mais je n'ai jamais skié de ma vie !", {"ov": [SKI], "expr": {"max": "choc"}})]),
    # 7. vote
    dict(bg=lambda: rayons2("#2E5BB0", "#1E3C7A"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MS, x=540, y=1380, s=0.5, expr="determine")},
         lignes=[("narr", "Max doit apprendre à skier, commente A, B ou C !", {"ov": [VOTE]}),
                 ("max", "Cette fois, commentez, sinon c'est encore le narrateur qui choisit !", {"ov": [VOTE], "geste": {"max": "coucou"}}),
                 ("narr", "Abonne-toi pour donner un euro à Max, et tague un pote !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour21.mp4"), hud0=(21, 15, 98), pill="JOUR 21 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
