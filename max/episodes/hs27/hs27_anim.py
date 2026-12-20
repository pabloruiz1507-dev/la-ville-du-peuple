import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from persos import K
from decors import rayons2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs27"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def momo_noel(cx, cy, **kw):
    """Momo déguisé en Père Noël du supermarché : tunique rouge, barbe blanche (bouche visible), bonnet rouge à pompon."""
    s = persos.momo(cx, cy, **kw)
    s = s.replace("#F4F4F0", "#D7262E").replace("#E2E2DC", "#FFFFFF")
    # barbe en anneau autour du visage (laisse la bouche visible)
    s += (f'<path d="M{cx-150},{cy+20} Q{cx-175},{cy+300} {cx},{cy+360} Q{cx+175},{cy+300} {cx+150},{cy+20} '
          f'L{cx+120},{cy+70} Q{cx+110},{cy+190} {cx},{cy+200} Q{cx-110},{cy+190} {cx-120},{cy+70} Z" '
          f'fill="#FFFFFF" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>')
    for x, y in ((-90, 250), (0, 300), (90, 250), (-40, 230), (50, 235)):
        s += f'<path d="M{cx+x-25},{cy+y} q25,22 50,0" fill="none" stroke="#C9CED6" stroke-width="5"/>'
    # bonnet
    s += (f'<path d="M{cx-165},{cy-120} Q{cx-60},{cy-330} {cx+60},{cy-330} Q{cx+200},{cy-320} {cx+250},{cy-180} '
          f'L{cx+170},{cy-120} Z" fill="#D7262E" stroke="{K}" stroke-width="8" stroke-linejoin="round"/>')
    s += f'<rect x="{cx-180}" y="{cy-160}" width="360" height="70" rx="35" fill="#fff" stroke="{K}" stroke-width="7"/>'
    s += f'<circle cx="{cx+255}" cy="{cy-175}" r="42" fill="#fff" stroke="{K}" stroke-width="7"/>'
    return s


def max_lutin(cx, cy, **kw):
    """Max en lutin : bonnet vert pointu PERCÉ par la banane (elle sort par le trou), grelots."""
    kw2 = dict(cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True); kw2.update(kw)
    s = persos.max_(cx, cy, **kw2)
    # bord du bonnet autour de la base de la banane + deux pointes qui pendent
    s += f'<path d="M{cx-175},{cy-110} L{cx-300},{cy+40} L{cx-150},{cy-60} Z" fill="#1E9E4A" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<path d="M{cx+175},{cy-110} L{cx+300},{cy+40} L{cx+150},{cy-60} Z" fill="#1E9E4A" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<rect x="{cx-185}" y="{cy-150}" width="370" height="62" rx="28" fill="#1E9E4A" stroke="{K}" stroke-width="7"/>'
    s += f'<path d="M{cx-185},{cy-110} L{cx+185},{cy-110}" stroke="#E8343A" stroke-width="10"/>'
    for x in (-300, 300):
        s += f'<circle cx="{cx+x}" cy="{cy+48}" r="20" fill="#F7C52B" stroke="{K}" stroke-width="5"/>'
    return s


persos.momo_noel = momo_noel
persos.max_lutin = max_lutin
anim.VOIX.setdefault("momo_noel", anim.VOIX.get("momo"))


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


PRIX = tampon("📸 PHOTO AVEC LE PÈRE NOËL = 2 €", "#1E9E4A", 330, -3, 60)
PHOTOS = tampon("📸 x5 PHOTOS EN 1 HEURE", "#E8343A", 330, 3, 70)
SANS = tampon("📸 PHOTO SANS LUTIN = 4 €", "#1b1b1f", 330, -4, 66)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#7CF29A">💰 11 € + 14 € = 25 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 28 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px">A ☕ mug « meilleur directeur » 6 €<br>B 🎄 pull de Noël qui clignote 10 €<br>C 🎸 spectacle de rock de Mamie 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Toi, tu payerais 4 € pour Kylian ? 🎅</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
ML = dict(MS, type="max_lutin")
MO = dict(type="momo_noel")
KY = dict(type="kylian")
NOEL = lambda: rayons2("#1E7A3E", "#0F4A24")
plans = [
    dict(bg=lambda: rayons2("#C23B3B", "#7A1F1F"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('IL GAGNE 14 €<br>EN <span class="r">LUTIN</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="gene")},
         lignes=[("narr", "Il reste onze euros à Max, et le pull de Noël qui clignote en coûte dix.", {"nosub": True}),
                 ("max", "Il me faut de l'argent avant le réveillon, je prends n'importe quel job !", {"geste": {"max": "explique"}, "expr": {"max": "peur"}})]),
    dict(bg=NOEL, cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=250, y=1050, s=0.85, expr="choc", regard=12),
                 "momo": dict(MO, x=830, y=1050, s=0.85, expr="joie", regard=-12)},
         lignes=[("momo", "Ho ho ho, Max, mon lutin est malade, deux euros par photo, tu le remplaces ?", {"ov": [PRIX], "geste": {"momo": "explique"}}),
                 ("max", "Lutin officiel, j'adore, mais le bonnet ne passe pas sur ma banane !", {"ov": [PRIX], "expr": {"max": "gene"}, "geste": {"max": "explique", "momo": None}})]),
    dict(bg=NOEL, cam=(1.04, 1.14, 540, 1050),
         persos={"max": dict(ML, x=250, y=1050, s=0.85, expr="fier", regard=12),
                 "momo": dict(MO, x=830, y=1050, s=0.85, expr="choc", regard=-12)},
         lignes=[("narr", "Alors Max perce le bonnet avec sa banane, et les enfants font la queue jusqu'aux surgelés.", {"ov": [PHOTOS], "geste": {"max": "pouce"}}),
                 ("momo", "Incroyable, tous les enfants veulent une photo avec la banane du lutin !", {"ov": [PHOTOS], "expr": {"momo": "joie", "max": "joie"}, "geste": {"max": None, "momo": "pouce"},
                                                                                                   "float": "+10 €", "hud": (21, 100)})]),
    dict(bg=NOEL, cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(ML, x=250, y=1050, s=0.85, expr="choc", regard=12),
                 "kylian": dict(KY, x=830, y=1050, s=0.85, expr="frime", regard=-12)},
         lignes=[("kylian", "Moi aussi je veux une photo avec le Père Noël, mais sans le lutin, il gâche ma beauté.", {"geste": {"kylian": "explique"}}),
                 ("max", "Une photo sans lutin, c'est deux euros de plus, champion.", {"ov": [SANS], "expr": {"max": "fier"}, "geste": {"max": "pouce", "kylian": None}}),
                 ("kylian", "Bon, voilà quatre euros, mais personne ne doit savoir que je crois encore au Père Noël !", {"ov": [SANS], "expr": {"kylian": "peur", "max": "joie"}, "geste": {"max": None},
                                                                                                             "float": "+4 €", "hud": (25, 100)})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(ML, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quatorze euros gagnés, la tirelire monte à vingt-cinq euros, et le pull qui clignote devient possible.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-huit est encore ouvert, A le mug, B le pull qui clignote, C le spectacle de rock de Mamie, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs27.mp4"), hud0=(28, 11, 100), pill="HORS-SÉRIE · LE LUTIN BANANE", travail=TRAVAIL)
