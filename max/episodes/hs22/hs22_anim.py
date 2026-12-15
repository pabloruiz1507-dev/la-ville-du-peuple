import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim
from decors import rayons2, salon2, coiffeur2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs22"
shutil.rmtree(TRAVAIL, ignore_errors=True)

def pancarte(txt, fond="#F7C52B", coul="#1b1b1f", rot=-3, top=420, taille=66):
    return ('<div style="position:absolute;left:0;right:0;top:%dpx;text-align:center"><span style="background:%s;color:%s;border:7px solid #1b1b1f;border-radius:20px;'
            'font-family:Anton;font-size:%dpx;padding:6px 30px;display:inline-block;transform:rotate(%ddeg)">%s</span></div>' % (top, fond, coul, taille, rot, txt))

def bonnet_svg(trou=False, couleur="#D9473F", w=300):
    """Bonnet à pompon dessiné en SVG ; trou=True : une banane jaune sort par un trou (bonnet volcan)."""
    s = f'<svg width="{w}" height="{int(w*0.9)}" viewBox="0 0 300 270">'
    s += f'<path d="M40,200 Q40,60 150,55 Q260,60 260,200 Z" fill="{couleur}" stroke="#111" stroke-width="8"/>'
    for x in (90, 130, 170, 210):
        s += f'<path d="M{x},75 L{x},200" stroke="#111" stroke-width="3" opacity=".25"/>'
    s += '<rect x="28" y="190" width="244" height="58" rx="22" fill="#fff" stroke="#111" stroke-width="8"/>'
    s += '<path d="M50,205 L250,205 M50,232 L250,232" stroke="#ccc" stroke-width="5"/>'
    if trou:
        s += ('<path d="M115,70 Q150,-40 215,10 Q250,30 205,60 Q180,40 170,75 Z" fill="#F2C21B" stroke="#111" stroke-width="8"/>'
              '<path d="M150,40 Q185,0 215,18" stroke="#fff" stroke-width="6" fill="none" opacity=".7"/>'
              '<path d="M105,80 l-18,-22 M200,78 l20,-20 M150,62 l0,-6" stroke="#111" stroke-width="6"/>'
              '<circle cx="80" cy="60" r="9" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="240" cy="50" r="7" fill="#fff" stroke="#111" stroke-width="4"/>')
    else:
        s += '<circle cx="150" cy="45" r="38" fill="#fff" stroke="#111" stroke-width="8"/>'
    return s + '</svg>'

def carte_objet(svg, txt, top=380, fond="#FFF4DC", coul="#1b1b1f", rot=-2):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;'
            f'border-radius:30px;padding:16px 34px;transform:rotate({rot}deg)">{svg}<div style="font-family:Anton;font-size:52px;color:{coul}">{txt}</div></div></div>')

TIRELIRE = pancarte("🐷 TIRELIRE : 36 € · DÉPART AU SKI DEMAIN 7H", "#F7C52B", "#1b1b1f", 3, top=1280, taille=46)
NEUF = carte_objet(bonnet_svg(), "🧶 BONNET SPÉCIAL BANANE · 7 €", top=300)
BETON = pancarte("🧱 BANANE EN BÉTON ARMÉ (LAQUE ANTI-TEMPÊTE)", "#5A6470", "#fff", -3, top=330, taille=44)
VOLCAN = carte_objet(bonnet_svg(trou=True), "CRAC ! LE BONNET VOLCAN 🌋", top=380, fond="#1b1b1f", coul="#F7C52B", rot=3)
MAMIE_B = carte_objet(bonnet_svg(trou=True, couleur="#3A7BD5"), "🧶 BONNET DE MAMIE · TROU EXPRÈS · 0 €", top=380, fond="#E6F0FF", rot=-3)
BILAN = ('<div style="position:absolute;left:60px;right:60px;top:300px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#F7C52B">BILAN DU BONNET</div>'
         '<div style="font-family:Anton;font-size:56px">💰 −7 € · TIRELIRE : 29 €</div>'
         '<div style="font-family:Anton;font-size:46px;color:#E85D7A">BONNET DE MOMO TROUÉ PAR LA BANANE</div>'
         '<div style="font-family:Anton;font-size:52px;color:#F7C52B;margin-top:16px">LE VOTE DU JOUR 23 EST ENCORE OUVERT 👇</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:44px">A 🎿 skis modernes 12 €<br>B 🟢 combinaison fluo 10 €<br>C 👵 garder les skis de Mamie 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:10px">Tu aurais porté le bonnet volcan ? 🌋</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
MA = dict(type="mamie")
MO = dict(type="momo")
plans = [
    # 1. accroche
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('LA BANANE DE MAX<br>CONTRE UN <span class="r">BONNET</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Demain matin, Max part au ski avec Inès, mais il a un gros problème sur la tête.", {"nosub": True, "ov": [TIRELIRE]}),
                 ("max", "Avec un bonnet normal, ma banane va être écrasée comme une crêpe !", {"ov": [TIRELIRE], "expr": {"max": "gene"}, "geste": {"max": "explique"}})]),
    # 2. chez Momo
    dict(bg=coiffeur2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="gene", regard=10),
                 "momo": dict(MO, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("momo", "Max, regarde ma nouveauté, le bonnet spécial banane, garanti grand froid, sept euros.", {"move": {"momo": (780, 1000, 1.2)}, "ov": [NEUF]}),
                 ("max", "Sept euros, c'est cher, mais Inès mérite une banane parfaite, je le prends !", {"ov": [NEUF], "expr": {"max": "joie"}, "geste": {"max": "explique"}, "float": "−7 € (BONNET)", "hud": (29, 100)}),
                 ("momo", "Attention, il est en laine délicate, ne tire pas trop fort dessus.", {"ov": [NEUF], "expr": {"max": "joie"}, "geste": {"max": None}})]),
    # 3. l'essayage
    dict(bg=salon2, cam=(1.05, 1.18, 540, 1000),
         persos={"max": dict(MS, x=320, y=1000, s=0.95, expr="joie", regard=10)},
         lignes=[("narr", "Mais depuis la laque anti-tempête, la banane de Max, c'est du béton armé.", {"ov": [BETON]}),
                 ("max", "Oh non, ma banane a transpercé le bonnet, on dirait un volcan !", {"ov": [VOLCAN], "expr": {"max": "choc"}})]),
    # 4. Mamie
    dict(bg=salon2, cam=(1.0, 1.08, 540, 1000),
         persos={"max": dict(MS, x=300, y=1000, s=0.95, expr="triste", regard=10),
                 "mamie": dict(MA, x=1450, y=1000, s=0.9, expr="joie", regard=-12)},
         lignes=[("mamie", "Mon petit, je t'ai tricoté un bonnet gratuit, avec un trou exprès pour ta banane.", {"move": {"mamie": (780, 1000, 1.2)}, "ov": [MAMIE_B]}),
                 ("max", "Mamie, tu ne pouvais pas le dire avant que je dépense sept euros ?", {"ov": [MAMIE_B], "expr": {"max": "gene"}, "geste": {"max": "explique"}}),
                 ("mamie", "Tu ne m'as rien demandé, et en mille neuf cent soixante-quatre, on ne gaspillait pas.", {"expr": {"max": "gene", "mamie": "joie"}, "geste": {"max": None}})]),
    # 5. bilan
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, sept euros perdus, la tirelire descend à vingt-neuf euros, mais la banane est prête pour la montagne.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-trois est encore ouvert, A des skis modernes, B la combinaison fluo, C garder les skis de Mamie, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs22.mp4"), hud0=(23, 36, 100), pill="HORS-SÉRIE · LE BONNET VOLCAN", travail=TRAVAIL)
