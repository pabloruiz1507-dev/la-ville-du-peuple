# SAISON 2 · JOUR 1 : « 30 jours pour Mamie Jo » (trouver un cavalier/mari à Mamie Jo avant le bal du club des aînés)
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from decors import rayons2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_s2j01"
shutil.rmtree(TRAVAIL, ignore_errors=True)

# Saison 2 : la jauge ✨ beauté devient ❤️ « cœur de Mamie » /100
_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:60px;color:#F7C52B">C 👵 30 JOURS POUR MAMIE JO</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">« trouver un mari à Mamie Jo » · idée de @truck_spott30 🏆</div></div>')
BAL = tampon("💃 GRAND BAL DES AÎNÉS · DANS 30 JOURS", "#7A3EA0", 330, -3, 52)
LISTE = ('<div style="position:absolute;left:150px;right:150px;top:330px;background:#FFF8E1;border:7px solid #1b1b1f;border-radius:26px;padding:18px 34px;transform:rotate(2deg);'
         'font-family:Nunito;font-weight:900;font-size:48px;color:#1b1b1f;line-height:1.35">'
         '<div style="font-family:Anton;font-size:54px;color:#C8202A;text-align:center">LE CAVALIER IDÉAL</div>'
         '✅ poli<br>✅ sait danser le rock<br>✅ aime ma soupe</div>')
CHARME = tampon("❤️ CŒUR DE MAMIE : 5/100", "#E8343A", 330, 3, 64)
CAISSE = tampon("💰 15 € DANS LA TIRELIRE", "#2E7D32", 330, -3, 64)
GINETTE = tampon("⚠️ RIVALE : GINETTE DU LOTO", "#1b1b1f", 330, 3, 62)


def opt(e, t):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:44px">{t}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">1er DÉFI DE MAMIE JO</div>'
        + opt("A", "💇 RELOOKING CHEZ MOMO · 10 €") + opt("B", "📱 PROFIL SUR UNE APPLI · 0 €") + opt("C", "😎 COURS DE DRAGUE DE KYLIAN · 5 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MP = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.1, 540, 1000), bandeau="SAISON 2 · JOUR 1", intro=0.2,
         titre=('MAMIE JO VEUT<br>UN <span class="r">MARI</span>', 0.0, 3.0),
         persos={"mamie": dict(type="mamie", x=540, y=1000, s=1.0, expr="joie")},
         lignes=[("narr", "Saison deux, jour un, et cette fois, ce n'est pas Max qui doit changer !", {"nosub": True}),
                 ("mamie", "Mon petit Max, ta grand-mère veut un amoureux !", {"geste": {"mamie": "danse"}})]),
    dict(bg=lambda: rayons2("#1E7A3E", "#0F4A24"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MP, x=540, y=1000, s=1.0, expr="choc")},
         lignes=[("narr", "Vous avez choisi C, merci truck spotte, trente jours pour trouver un mari à Mamie Jo !", {"ov": [CHOIX]}),
                 ("max", "Attends, Mamie, tu veux te marier, à soixante-dix-huit ans ?", {"ov": [CHOIX]})]),
    dict(bg=salon2, cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MP, x=250, y=1060, s=0.8, expr="choc", regard=12),
                 "mamie": dict(type="mamie", x=800, y=1060, s=0.8, expr="joie", regard=-12)},
         lignes=[("mamie", "Dans trente jours, c'est le grand bal du club des aînés, et je n'ai pas de cavalier.", {"ov": [BAL]}),
                 ("mamie", "Depuis mon rock de mille neuf cent soixante-quatre, plus personne ne m'a invitée à danser !", {"ov": [BAL], "expr": {"mamie": "triste"}}),
                 ("max", "Mamie, tu m'as aidé pendant trente jours, maintenant, c'est mon tour !", {"expr": {"max": "fier", "mamie": "joie"}, "geste": {"max": "explique"}})]),
    dict(bg=salon2, cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MP, x=200, y=1070, s=0.74, expr="joie", regard=12),
                 "ines": dict(type="ines", x=1500, y=1090, s=0.7, expr="joie", regard=-12),
                 "mamie": dict(type="mamie", x=860, y=1060, s=0.78, expr="joie", regard=-12)},
         lignes=[("ines", "Et moi aussi, on va te trouver le cavalier parfait, Mamie Jo !", {"move": {"ines": (530, 1090, 0.7)}, "geste": {"ines": "hourra"}}),
                 ("mamie", "Il me faut un homme poli, qui danse le rock, et qui aime ma soupe !", {"ov": [LISTE], "geste": {"mamie": "explique"}}),
                 ("ines", "Pour l'instant, le cœur de Mamie est à cinq sur cent, on a du travail !", {"ov": [CHARME], "hud": (15, 5)}),
                 ("max", "Et c'est ma tirelire qui paie, il me reste quinze euros !", {"ov": [CAISSE], "expr": {"max": "gene"}})]),
    dict(bg=salon2, cam=(1.05, 1.2, 860, 950),
         persos={"max": dict(MP, x=200, y=1070, s=0.74, expr="choc", regard=12),
                 "ines": dict(type="ines", x=530, y=1090, s=0.7, expr="choc", regard=12),
                 "mamie": dict(type="mamie", x=860, y=1060, s=0.78, expr="colere", regard=-12)},
         lignes=[("mamie", "Et attention, Ginette du loto veut aller au bal, elle aussi, et elle est rancunière !", {"ov": [GINETTE]}),
                 ("narr", "Une mamie, trente jours, un bal, et c'est vous qui décidez de tout !", {"ov": [GINETTE]})]),
    dict(bg=lambda: rayons2("#7A3EA0", "#4A2266"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"mamie": dict(type="mamie", x=540, y=1380, s=0.5, expr="joie")},
         lignes=[("narr", "Premier défi, relooking, appli de rencontre, ou cours de drague, commente A, B ou C !", {"ov": [VOTE]}),
                 ("narr", "Abonne-toi, chaque nouvel abonné met un euro dans la tirelire !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "s2jour01.mp4"), hud0=(1, 15, 5), pill="SAISON 2 · JOUR 1 · VOUS AVEZ CHOISI C", travail=TRAVAIL)
