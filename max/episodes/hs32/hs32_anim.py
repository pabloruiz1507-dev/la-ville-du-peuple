# HORS-SÉRIE 32 (perte) : « La lettre bidon » — soir de Noël, Kylian vend à Max une fausse lettre d'amour « signée Robert » pour Mamie Jo
import sys, os, shutil, random
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, parc2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs32"
shutil.rmtree(TRAVAIL, ignore_errors=True)

# Saison 2 : la jauge ✨ devient ❤️ « cœur de Mamie »
_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def neige():
    r = random.Random(32)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".35"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(120):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def parc_neige():
    return parc2() + neige()


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


ENVELOPPE = ('<div style="position:absolute;left:0;right:0;top:320px;text-align:center"><div style="display:inline-block;background:#FFF3E0;border:7px solid #1b1b1f;border-radius:28px;'
             'padding:14px 36px;transform:rotate(-3deg)"><div style="font-size:100px">💌</div><div style="font-family:Anton;font-size:54px;color:#C8202A">« LETTRE DE ROBERT »</div>'
             '<div style="font-family:Anton;font-size:50px;color:#1b1b1f">6 EUROS · PAS REMBOURSÉ</div></div></div>')
LETTRE = ('<div style="position:absolute;left:150px;right:150px;top:300px;background:#FFFDF4;border:7px solid #1b1b1f;border-radius:18px;padding:22px 30px;transform:rotate(2deg);'
          'font-family:Nunito;font-weight:900;font-size:46px;color:#1b3a8a;line-height:1.25">Ma ch\'érie Mamie,<br>t\'es trop BG 😎🔥<br>Bisou.<br>'
          '<span style="color:#1b1b1f">Signé : Robert</span><br><span style="text-decoration:line-through;color:#C8202A">Kylian</span></div>')
COURSES = ('<div style="position:absolute;left:170px;right:170px;top:330px;background:#FFFDF4;border:7px solid #1b1b1f;border-radius:18px;padding:22px 30px;transform:rotate(-2deg);'
           'font-family:Nunito;font-weight:900;font-size:44px;color:#1b1b1f;line-height:1.3">AU DOS 👀<br>🛒 Liste de courses<br>• gel cheveux x3<br>• crème abdos<br>— Maman de Kylian</div>')
ARNAQUE = tampon("ARNAQUE DE NOËL", "#E8343A", 1000, -6, 80)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#FF6B6B">💰 15 € − 6 € = 9 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 3 reste ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 💌 Une VRAIE lettre d\'amour · 0 €<br>B ✂️ Relooking chez Momo · 10 €<br>C 🍲 Inviter Robert à goûter la soupe · 2 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#6E0F16"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('6 EUROS POUR UNE<br>LETTRE <span class="r">BIDON</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Soir de Noël, Kylian prétend avoir une lettre d'amour du papi Robert pour Mamie Jo, et il la vend six euros.", {"nosub": True}),
                 ("max", "Une vraie lettre de Robert, c'est cher, mais c'est pour le cœur de Mamie !", {"geste": {"max": "explique"}, "expr": {"max": "joie"}})]),
    dict(bg=parc_neige, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("kylian", "Lettre officielle du papi au béret, écrite à la main, six euros, et pas de remboursement.", {"ov": [ENVELOPPE], "geste": {"kylian": "explique"}}),
                 ("max", "Vendu, Mamie va sauter jusqu'au plafond !", {"ov": [ENVELOPPE], "geste": {"kylian": None, "max": "pouce"}, "expr": {"max": "fier"}, "float": "−6 €", "hud": (9, 24)}),
                 ("kylian", "Joyeux Noël Max, et surtout, ne la lis pas avant elle !", {"geste": {"max": None}, "expr": {"kylian": "joie"}})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Au salon, devant le sapin, Mamie Jo ouvre la lettre en tremblant.", {"ov": [LETTRE]}),
                 ("mamie", "Ma chérie, tu es trop bé gé, signé Robert, mais il écrit comme un ado, celui-là !", {"ov": [LETTRE], "geste": {"mamie": "explique"}, "expr": {"mamie": "choc"}}),
                 ("max", "Attends Mamie, il y a un nom barré tout en bas, c'est écrit Kylian !", {"ov": [LETTRE], "geste": {"mamie": None, "max": "explique"}, "expr": {"max": "choc"}}),
                 ("narr", "Et au dos, c'est la liste de courses de la maman de Kylian, gel pour cheveux et crème pour abdos.", {"ov": [COURSES, ARNAQUE], "geste": {"max": None}, "expr": {"max": "choc", "mamie": "choc"}}),
                 ("mamie", "Robert a quatre-vingt-un ans, mon grand, il n'a jamais dit bé gé de sa vie, tu t'es fait avoir !", {"ov": [ARNAQUE], "geste": {"mamie": "danse"}, "expr": {"mamie": "joie"}})]),
    dict(bg=lambda: rayons2("#7A1F2B", "#3A0E14"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="choc")},
         lignes=[("narr", "Bilan, six euros perdus, la tirelire tombe à neuf euros, et il manque un euro pour le relooking chez Momo.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour trois est encore ouvert, A une vraie lettre d'amour, B relooking chez Momo, C inviter Robert à goûter la soupe, commente une lettre, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs32.mp4"), hud0=(3, 15, 24), pill="HORS-SÉRIE · LA LETTRE BIDON", travail=TRAVAIL)
