# SAISON 2 · JOUR 2 : cours de drague de Kylian pour Mamie Jo (vote C, aucun commentaire → choix du narrateur)
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, parc2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j02"
shutil.rmtree(TRAVAIL, ignore_errors=True)

# Saison 2 : la jauge ✨ devient ❤️ « cœur de Mamie »
_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


CHOIX = tampon("C 😎 COURS DE DRAGUE DE KYLIAN · 5 €", "#1b1b1f", 330, -3, 54)
LECON1 = tampon("LEÇON 1 : LE REGARD DE BRAISE 🔥", "#E8343A", 330, -3, 60)
LECON2 = tampon("LEÇON 2 : « T'AS PAS UN 06 ? » 📱", "#7A3EA0", 330, 3, 60)
CADRAN = tampon("☎️ TÉLÉPHONE À CADRAN DE 1964", "#6B5B2E", 330, -2, 58)
TEST = tampon("🎯 TEST SUR LE PAPI DU BANC", "#1F4E8C", 330, -3, 62)
ECHEC = tampon("❌ LE PAPI S'ENFUIT EN COURANT", "#C8202A", 330, 3, 60)
PAPI = ('<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font-size:120px">👴👏🎵</div>'
        + tampon("UN PAPI MYSTÈRE APPLAUDIT", "#2E7D32", 470, -3, 62))
COEUR = tampon("❤️ CŒUR DE MAMIE : 5 → 12/100", "#E8343A", 330, 3, 62)
BERET = ('<div style="position:absolute;left:170px;right:170px;top:320px;background:#FFF8E1;border:7px solid #1b1b1f;border-radius:26px;padding:16px 30px;transform:rotate(2deg);'
         'text-align:center;font-family:Anton;color:#1b1b1f"><div style="margin:6px auto 10px;width:190px;height:80px;background:#D32F2F;border:6px solid #1b1b1f;border-radius:50% 50% 30% 30%;position:relative"><div style="position:absolute;left:84px;top:-26px;width:22px;height:26px;background:#D32F2F;border:5px solid #1b1b1f;border-radius:8px"></div></div>'
         '<div style="font-size:54px">BÉRET ROUGE OUBLIÉ</div><div style="font-size:60px;color:#C8202A">BRODÉ : « R. »</div></div>')


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:360px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DÉFI DU JOUR 3 · 💰 3 €</div>'
        + opt("A", "🕵️ ENQUÊTER SUR LE PAPI « R. » · 0 €") + opt("B", "✂️ JOB CHEZ MOMO (GAIN) → RELOOKING") + opt("C", "📱 PROFIL SUR UNE APPLI · 0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.12, 540, 1000), bandeau="SAISON 2 · JOUR 2", intro=0.2,
         titre=('KYLIAN APPREND<br>À MAMIE À <span class="r">DRAGUER</span>', 0.0, 3.0),
         persos={"mamie": dict(MA, x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Saison deux, jour deux, personne n'a voté, alors j'ai choisi le plus dangereux : un cours de drague avec Kylian !", {"nosub": True, "geste": {"mamie": "danse"}})]),
    dict(bg=lambda: rayons2("#1E7A3E", "#0F4A24"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MS, x=540, y=1000, s=1.0, expr="choc")},
         lignes=[("max", "Cinq euros le cours ? Il ne reste plus que trois euros dans ma tirelire !", {"ov": [CHOIX], "float": "−5 €", "hud": (3, 5)})]),
    dict(bg=parc2, cam=(1.0, 1.1, 540, 1050),
         persos={"mamie": dict(MA, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("kylian", "Leçon numéro un, le regard de braise. Tu plisses les yeux, comme ça, et tu ne clignes jamais.", {"ov": [LECON1], "geste": {"kylian": "explique"}}),
                 ("mamie", "Je plisse, je plisse, mais sans mes lunettes, je ne vois plus rien, moi !", {"ov": [LECON1], "geste": {"kylian": None}, "expr": {"mamie": "gene"}}),
                 ("kylian", "Leçon numéro deux, la phrase qui tue. Tu dis : t'as pas un zéro six ?", {"ov": [LECON2], "geste": {"kylian": "toupie"}, "expr": {"mamie": "joie"}}),
                 ("mamie", "Un zéro six ? Moi, j'ai encore mon téléphone à cadran de soixante-quatre !", {"ov": [CADRAN], "geste": {"kylian": None, "mamie": "explique"}, "expr": {"kylian": "choc"}})]),
    dict(bg=parc2, cam=(1.04, 1.16, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="gene", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Mamie teste tout sur un papi assis sur un banc : regard de braise, et phrase qui tue.", {"ov": [TEST]})]),
    dict(bg=parc2, cam=(1.1, 1.18, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Le papi s'enfuit en courant, et il en perd presque son dentier !", {"ov": [ECHEC], "expr": {"max": "choc", "kylian": "choc"}}),
                 ("max", "Bravo Kylian, ta méthode fait fuir les papis plus vite que les pigeons !", {"geste": {"max": "explique"}, "expr": {"max": "colere"}}),
                 ("kylian", "Normal, ma méthode ne marche que sur les filles de seize ans, et encore.", {"geste": {"max": None, "kylian": "explique"}, "expr": {"kylian": "gene"}})]),
    dict(bg=parc2, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="fier", regard=-14)},
         lignes=[("mamie", "Bon, j'oublie Kylian, je fais à ma façon : un petit rock comme en soixante-quatre !", {"geste": {"mamie": "danse"}}),
                 ("narr", "Et là, sur le banc d'en face, un autre papi applaudit, et tape du pied en rythme.", {"ov": [PAPI], "expr": {"max": "choc"}}),
                 ]),
    dict(bg=parc2, cam=(1.06, 1.14, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("max", "Mamie, ton cœur passe à douze ! Mais qui est ce papi ?", {"ov": [COEUR], "float": "❤️ +7", "hud": (3, 12), "geste": {"mamie": None, "max": "hourra"}}),
                 ]),
    dict(bg=parc2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Il disparaît derrière les arbres, et laisse sur le banc un béret rouge, brodé d'une seule lettre : R.", {"ov": [BERET], "geste": {"max": None}, "expr": {"max": "choc", "mamie": "choc"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1180,
         persos={"mamie": dict(MA, x=540, y=1450, s=0.5, expr="joie")},
         lignes=[("narr", "Demain, à vous de choisir : A, enquêter sur le papi au béret. B, un job chez Momo pour payer le relooking. C, un profil sur une appli de rencontre.", {"ov": [VOTE]}),
                 ("narr", "Commente A, B ou C, et abonne-toi, un abonné égale un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "s2jour02.mp4"), hud0=(2, 8, 5), pill="SAISON 2 · JOUR 2 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
