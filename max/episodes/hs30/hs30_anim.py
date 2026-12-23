# HORS-SÉRIE 30 (perte) : « L'appât à pigeons » — Kylian vend à Max un faux parfum de séduction pour Mamie Jo
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, parc2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs30"
shutil.rmtree(TRAVAIL, ignore_errors=True)

# Saison 2 : la jauge ✨ devient ❤️ « cœur de Mamie »
_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


FLACON = ('<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div style="display:inline-block;background:#FFE3F1;border:7px solid #1b1b1f;border-radius:28px;'
          'padding:14px 36px;transform:rotate(-3deg)"><div style="font-size:90px">🧴💘</div><div style="font-family:Anton;font-size:56px;color:#C8207A">SÉDUCTION ABSOLUE</div>'
          '<div style="font-family:Anton;font-size:50px;color:#1b1b1f">7 EUROS</div></div></div>')
ODEUR = tampon("💨 ODEUR : PAIN RASSIS + SARDINE", "#6B5B2E", 330, 3, 54)
PIGEONS = ('<div style="position:absolute;left:0;right:0;top:300px;text-align:center;font-size:84px;line-height:1.05">🐦🐦🐦🐦🐦🐦<br>🐦🐦🐦🐦🐦</div>'
           + tampon("40 PIGEONS · 0 PAPI", "#1b1b1f", 520, -3, 64))
ETIQUETTE = ('<div style="position:absolute;left:150px;right:150px;top:330px;background:#FFF8E1;border:7px solid #1b1b1f;border-radius:20px;padding:18px 30px;transform:rotate(3deg);'
             'text-align:center;font-family:Anton;font-size:56px;color:#1b1b1f;line-height:1.2">ÉTIQUETTE AU DOS :<br><span style="color:#C8202A">APPÂT À PIGEONS</span><br>2 EUROS AU MARCHÉ</div>')
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#FF6B6B">💰 15 € − 7 € = 8 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 1 reste ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 💇 Relooking Momo · 10 €<br>B 📱 Appli de rencontre · 0 €<br>C 😎 Cours de drague Kylian · 5 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#C8207A", "#7A1248"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('UN PARFUM QUI<br>ATTIRE LES <span class="r">PIGEONS</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="determine")},
         lignes=[("narr", "Max veut trouver un amoureux à Mamie Jo, et Kylian a une idée qui sent bon l'arnaque.", {"nosub": True}),
                 ("max", "Un parfum qui rend irrésistible, c'est exactement ce qu'il faut à Mamie !", {"geste": {"max": "explique"}, "expr": {"max": "fier"}})]),
    dict(bg=parc2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("kylian", "Parfum séduction absolue, une goutte et tous les papis tombent amoureux, sept euros seulement.", {"ov": [FLACON], "geste": {"kylian": "explique"}}),
                 ("max", "Sept euros pour l'amour de Mamie, c'est donné, tiens, prends tout !", {"ov": [FLACON], "geste": {"kylian": None, "max": "pouce"}, "float": "−7 €", "hud": (8, 5)}),
                 ("kylian", "Merci, et surtout, ne lis jamais l'étiquette au dos !", {"geste": {"max": None, "kylian": "toupie"}, "expr": {"kylian": "joie"}})]),
    dict(bg=parc2, cam=(1.03, 1.13, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("narr", "Mamie se parfume au milieu du parc, et une odeur étrange envahit toute l'allée.", {"ov": [ODEUR], "expr": {"max": "gene"}}),
                 ("mamie", "Ça sent le pain rassis et la sardine, c'est très moderne, non ?", {"ov": [ODEUR], "geste": {"mamie": "explique"}}),
                 ]),
    dict(bg=parc2, cam=(1.1, 1.18, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Quarante pigeons foncent sur Mamie, et toujours aucun papi à l'horizon.", {"ov": [PIGEONS], "geste": {"mamie": None}, "expr": {"max": "choc", "mamie": "choc"}}),
                 ("mamie", "Bon, au moins, eux, ils me suivent partout !", {"geste": {"mamie": "danse"}, "expr": {"mamie": "fier"}}),
                 ("max", "Attends, l'étiquette dit, appât à pigeons, deux euros au marché !", {"ov": [ETIQUETTE], "geste": {"mamie": None}, "expr": {"max": "choc", "mamie": "joie"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, sept euros perdus, la tirelire tombe à huit euros, et le cœur de Mamie reste à cinq.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour un est encore ouvert, A relooking chez Momo, B profil sur une appli, C cours de drague de Kylian, commente une lettre, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs30.mp4"), hud0=(1, 15, 5), pill="HORS-SÉRIE · L'APPÂT À PIGEONS", travail=TRAVAIL)
