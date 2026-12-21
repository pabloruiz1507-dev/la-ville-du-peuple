import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from persos import K
from decors import rayons2

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs28"
shutil.rmtree(TRAVAIL, ignore_errors=True)


def pince(lot="collier", x0=390, y0=560, w=300, h=1120, bras_y=0):
    """Machine à pince (premier plan, au centre) : caisson rose, vitre, pince, peluches, collier banane en or."""
    cx = x0 + w // 2
    s = f'<g>'
    s += f'<rect x="{x0+12}" y="{y0+12}" width="{w}" height="{h}" rx="26" fill="#000" opacity=".18"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="#FF5FA2" stroke="{K}" stroke-width="9"/>'
    s += f'<rect x="{x0+20}" y="{y0+20}" width="{w-40}" height="110" rx="18" fill="#2B1B4A" stroke="{K}" stroke-width="6"/>'
    s += (f'<text x="{cx}" y="{y0+72}" text-anchor="middle" font-family="Anton" font-size="44" fill="#F7C52B">SUPER</text>'
          f'<text x="{cx}" y="{y0+118}" text-anchor="middle" font-family="Anton" font-size="44" fill="#7CF29A">PINCE</text>')
    gy0, gh = y0 + 150, 560
    s += f'<rect x="{x0+20}" y="{gy0}" width="{w-40}" height="{gh}" rx="10" fill="#BFE8FF" stroke="{K}" stroke-width="7"/>'
    # pile de peluches au fond
    cols = ["#FF8FA3", "#7FD1B9", "#B9A6FF", "#F7C52B", "#5FA8FF", "#FF8FA3"]
    for i, (dx, dy) in enumerate(((-90, 0), (-30, -15), (35, 0), (95, -10), (-60, -60), (50, -55))):
        px, py = cx + dx, gy0 + gh - 50 + dy
        s += f'<circle cx="{px}" cy="{py}" r="36" fill="{cols[i]}" stroke="{K}" stroke-width="5"/>'
        s += f'<circle cx="{px-12}" cy="{py-6}" r="5" fill="{K}"/><circle cx="{px+12}" cy="{py-6}" r="5" fill="{K}"/>'
    # licorne rose (corne dorée)
    s += f'<path d="M{cx+70},{gy0+gh-150} l14,-50 l14,50 Z" fill="#F7C52B" stroke="{K}" stroke-width="4"/>'
    # pince + câble
    py = gy0 + 70 + bras_y
    s += f'<line x1="{cx}" y1="{gy0}" x2="{cx}" y2="{py}" stroke="{K}" stroke-width="7"/>'
    s += f'<rect x="{cx-30}" y="{py-10}" width="60" height="30" rx="8" fill="#C9CED6" stroke="{K}" stroke-width="6"/>'
    s += (f'<path d="M{cx-25},{py+18} q-40,30 -20,70" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
          f'<path d="M{cx+25},{py+18} q40,30 20,70" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
    if lot == "collier":   # collier banane en or qui pend dans la pince
        s += (f'<path d="M{cx-38},{py+70} Q{cx},{py+150} {cx+38},{py+70}" fill="none" stroke="#F7C52B" stroke-width="9"/>'
              f'<path d="M{cx-22},{py+128} Q{cx},{py+180} {cx+30},{py+118} Q{cx+10},{py+150} {cx-22},{py+128} Z" fill="#FFD23F" stroke="{K}" stroke-width="5"/>')
    elif lot == "licorne":
        s += (f'<circle cx="{cx}" cy="{py+115}" r="42" fill="#FF8FA3" stroke="{K}" stroke-width="5"/>'
              f'<path d="M{cx-8},{py+78} l10,-46 l10,46 Z" fill="#F7C52B" stroke="{K}" stroke-width="4"/>'
              f'<circle cx="{cx-14}" cy="{py+108}" r="5" fill="{K}"/><circle cx="{cx+14}" cy="{py+108}" r="5" fill="{K}"/>')
    # bas : fente + trou de sortie
    by = gy0 + gh + 30
    s += f'<rect x="{x0+40}" y="{by}" width="{w-80}" height="70" rx="12" fill="#2B1B4A" stroke="{K}" stroke-width="6"/>'
    s += f'<text x="{cx}" y="{by+50}" text-anchor="middle" font-family="Anton" font-size="38" fill="#fff">1 € = 1 ESSAI</text>'
    s += f'<circle cx="{cx+90}" cy="{by+130}" r="26" fill="#F7C52B" stroke="{K}" stroke-width="6"/>'
    s += f'<rect x="{x0+40}" y="{by+190}" width="{w-80}" height="150" rx="12" fill="#1b1b1f" stroke="{K}" stroke-width="6"/>'
    s += '</g>'
    return s


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


RATE = tampon("RATÉ ! − 1 €", "#E8343A", 330, -4, 76)
RATE4 = tampon("4 ESSAIS = 4 € = RIEN", "#1b1b1f", 330, 3, 70)
LICORNE = tampon("🦄 1 ESSAI = GAGNÉ", "#FF5FA2", 330, -3, 70)
SECOUSSE = tampon("SECOUSSE ROCK 1964 !", "#7A3FE0", 330, 4, 66)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:64px;color:#FF7A7A">💰 15 € − 4 € + 1 € = 12 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Vote du Jour 29 encore ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 🍌 collier banane en or 15 €<br>B 💋 déclaration sous le gui 0 €<br>C 🎸 chanson avec Kylian 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Il lui manque 3 € pour le A 😬</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
MA = dict(type="mamie")
MALL = lambda: rayons2("#C23B6B", "#6E1F45")
plans = [
    dict(bg=lambda: rayons2("#C23B3B", "#7A1F1F"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('IL PERD 4 €<br>DANS LA <span class="r">PINCE</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="determine")},
         lignes=[("narr", "Ce soir, Max a quinze euros, et dans la machine à pince, il y a un collier banane en or.", {"nosub": True}),
                 ("max", "Un euro l'essai, je l'attrape du premier coup, c'est le cadeau parfait pour Inès !", {"geste": {"max": "explique"}, "expr": {"max": "fier"}})]),
    dict(bg=MALL, fg=pince("collier", bras_y=120), cam=(1.0, 1.1, 540, 1050),
         persos={"max": dict(MS, x=190, y=1060, s=0.8, expr="determine", regard=14)},
         lignes=[("narr", "Premier essai, la pince attrape le collier, puis le lâche juste au-dessus du trou.", {"ov": [RATE], "expr": {"max": "choc"}, "float": "−1 €", "hud": (14, 100)}),
                 ("max", "Elle est truquée, cette pince, encore trois essais et je l'ai !", {"ov": [RATE], "expr": {"max": "colere"}, "geste": {"max": "explique"}}),
                 ("narr", "Trois essais plus tard, quatre euros envolés, et toujours rien.", {"ov": [RATE4], "expr": {"max": "triste"}, "geste": {"max": None}, "float": "−3 €", "hud": (11, 100)})]),
    dict(bg=MALL, fg=pince("licorne", bras_y=60), cam=(1.03, 1.13, 540, 1050),
         persos={"max": dict(MS, x=190, y=1060, s=0.8, expr="triste", regard=14),
                 "kylian": dict(KY, x=890, y=1060, s=0.8, expr="frime", regard=-14)},
         lignes=[("kylian", "Laisse faire le champion, un seul euro et je repars avec le gros lot.", {"geste": {"kylian": "explique"}}),
                 ("narr", "La pince descend, et ressort avec une licorne rose.", {"ov": [LICORNE], "expr": {"max": "choc"}, "geste": {"kylian": None}}),
                 ("kylian", "Ma licorne, il me manquait celle-là dans ma collection, tu ne dis rien à personne !", {"ov": [LICORNE], "expr": {"kylian": "joie", "max": "rire"}, "geste": {"kylian": "hourra"}})]),
    dict(bg=MALL, fg=pince("vide", bras_y=0), cam=(1.0, 1.12, 540, 1050),
         persos={"max": dict(MS, x=190, y=1060, s=0.8, expr="triste", regard=14),
                 "mamie": dict(MA, x=890, y=1060, s=0.8, expr="joie", regard=-14)},
         lignes=[("mamie", "Laissez faire Mamie, en mille neuf cent soixante-quatre, je battais toutes les machines du quartier.", {"geste": {"mamie": "explique"}}),
                 ("mamie", "Un petit coup de hanche de rock, et hop !", {"ov": [SECOUSSE], "geste": {"mamie": "danse"}, "expr": {"max": "choc"}}),
                 ("narr", "La machine tremble, et rend une seule pièce d'un euro.", {"ov": [SECOUSSE], "geste": {"mamie": None}, "expr": {"max": "joie", "mamie": "fier"}, "float": "+1 €", "hud": (12, 100)}),
                 ("max", "Merci Mamie, ça fait quand même trois euros de perdus.", {"expr": {"max": "gene"}, "geste": {"max": "pouce"}})]),
    dict(bg=lambda: rayons2("#3A7BD5", "#1F4E8C"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="gene")},
         lignes=[("narr", "Bilan, trois euros perdus, la tirelire tombe à douze euros, et le collier en or coûte quinze.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour vingt-neuf est encore ouvert, A le collier, B la déclaration sous le gui, C la chanson avec Kylian, commente une lettre, tague un pote, et abonne-toi, un abonné égale un euro pour Max.", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs28.mp4"), hud0=(29, 15, 100), pill="HORS-SÉRIE · LA PINCE TRUQUÉE", travail=TRAVAIL)
