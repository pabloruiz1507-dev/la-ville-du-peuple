# HORS-SÉRIE 31 (gain) : « La bûche de Mamie » — soir de Noël, Max vend la bûche 1964 de Mamie Jo au marché de Noël
import sys, os, shutil, random
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, parc2, salon2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs31"
shutil.rmtree(TRAVAIL, ignore_errors=True)

# Saison 2 : la jauge ✨ devient ❤️ « cœur de Mamie »
_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')


def neige():
    r = random.Random(31)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".35"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(120):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def marche():
    return parc2() + neige()


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


BUCHE = ('<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div style="display:inline-block;background:#FFF3E0;border:7px solid #1b1b1f;border-radius:28px;'
         'padding:14px 36px;transform:rotate(-3deg)"><div style="font-size:100px">🪵🍫🎄</div><div style="font-family:Anton;font-size:58px;color:#7A3B12">BÛCHE DE MAMIE · 1964</div></div></div>')
PANNEAU = ('<div style="position:absolute;left:0;right:0;top:320px;text-align:center"><div style="display:inline-block;background:#C8202A;border:7px solid #1b1b1f;border-radius:24px;'
           'padding:10px 34px;transform:rotate(2deg)"><div style="font-family:Anton;font-size:60px;color:#fff">🎄 MARCHÉ DE NOËL 🎄</div>'
           '<div style="font-family:Anton;font-size:54px;color:#FFE27A">BÛCHE : 1 EURO LA PART</div></div></div>')
BERET = ('<div style="position:absolute;left:0;right:0;top:300px;text-align:center"><div style="display:inline-block;background:#16161c;border:7px solid #E8343A;border-radius:28px;'
         'padding:14px 36px;transform:rotate(-2deg)"><div style="font-size:96px">👴🔴</div><div style="font-family:Anton;font-size:56px;color:#fff">LE PAPI AU BÉRET « R. »</div></div></div>')
BILLET = tampon("💶 5 EUROS · SANS RENDU", "#2E8B57", 600, 3, 60)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#7CFC9A">💰 3 € + 12 € = 15 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 2 reste ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 🕵️ Enquêter sur le papi R. · 0 €<br>B ✂️ Job chez Momo · gain<br>C 📱 Appli de rencontre · 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#6E0F16"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('LA BÛCHE DE MAMIE<br>VAUT DE <span class="r">L\'OR</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Soir de Noël, Max n'a plus que trois euros, et Mamie Jo sort une bûche géante de mille neuf cent soixante-quatre.", {"nosub": True}),
                 ("max", "Mamie, cette bûche est énorme, on pourrait la vendre au marché de Noël !", {"geste": {"max": "explique"}, "expr": {"max": "joie"}})]),
    dict(bg=salon2, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="joie", regard=-14)},
         lignes=[("mamie", "Bonne idée mon grand, un euro la part, et pas une miette pour Ginette !", {"ov": [BUCHE], "geste": {"mamie": "explique"}}),
                 ("max", "Marché conclu, je prends la bûche et ma plus belle banane !", {"ov": [BUCHE], "geste": {"mamie": None, "max": "pouce"}, "expr": {"max": "fier"}})]),
    dict(bg=marche, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="joie", regard=14),
                 "kylian": dict(KY, x=860, y=1080, s=0.8, expr="frime", regard=-14)},
         lignes=[("narr", "Au marché de Noël, trois passants goûtent, et achètent chacun une part.", {"ov": [PANNEAU], "float": "+3 €", "hud": (6, 12)}),
                 ("kylian", "Une bûche de mamie, sérieux, c'est ringard ton truc, Max.", {"ov": [PANNEAU], "geste": {"kylian": "explique"}}),
                 ("kylian", "Bon, d'accord, j'en prends quatre parts, mais tu ne le dis à personne !", {"ov": [PANNEAU], "geste": {"kylian": None}, "expr": {"kylian": "joie"}, "float": "+4 €", "hud": (10, 12)}),
                 ("max", "Merci Kylian, et tu as de la crème plein le brushing !", {"geste": {"max": "pouce"}, "expr": {"max": "fier", "kylian": "choc"}})]),
    dict(bg=marche, cam=(1.05, 1.15, 540, 1050),
         persos={"max": dict(MS, x=230, y=1080, s=0.8, expr="choc", regard=14),
                 "mamie": dict(MA, x=850, y=1080, s=0.8, expr="choc", regard=-14)},
         lignes=[("narr", "Il reste une seule part, quand un papi au béret rouge s'approche sans un mot.", {"ov": [BERET], "expr": {"max": "choc", "mamie": "choc"}}),
                 ("mamie", "Ce béret rouge, c'est mon papi mystère du parc, Max, ne le perds pas de vue !", {"ov": [BERET], "geste": {"mamie": "explique"}}),
                 ("narr", "Il pose un billet de cinq euros, prend la dernière part, et disparaît dans la neige.", {"ov": [BERET, BILLET], "geste": {"mamie": "danse"}, "expr": {"mamie": "joie", "max": "joie"}, "float": "+5 €", "hud": (15, 15)})]),
    dict(bg=lambda: rayons2("#2E8B57", "#145A32"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, douze euros gagnés, la tirelire remonte à quinze euros, et le cœur de Mamie monte à quinze.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour deux est encore ouvert, A enquêter sur le papi au béret, B job chez Momo, C profil sur une appli, commente une lettre, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs31.mp4"), hud0=(2, 3, 12), pill="HORS-SÉRIE · LA BÛCHE DE MAMIE", travail=TRAVAIL)
