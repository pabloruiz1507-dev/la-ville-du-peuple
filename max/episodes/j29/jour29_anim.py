import sys, os, shutil, math
sys.path.insert(0, "/tmp/maxw/max/outils")
import anim, persos
from persos import K
from decors import rayons2, salon2, _defs

# directeur(), maison() et gateau() viennent du Jour 28 (copie locale à côté de ce script)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from j28_lib import directeur, maison

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_j29"
shutil.rmtree(TRAVAIL, ignore_errors=True)

anim.VOIX["directeur"] = ("fr-CH-FabriceNeural", "-6%", "-12Hz", "LE DIRECTEUR", "#C0C6D0")
persos.directeur = directeur

_max_orig = persos.max_


def _pull(cx, cy, t):
    """Motif du pull de Noël : bande zigzag, sapin, guirlande qui clignote (couleurs qui tournent avec t)."""
    by = cy + 190
    s = ''
    for yy in (by + 120, by + 730):
        pts = " ".join(f"{cx-285+i*30},{yy + (18 if i % 2 else -18)}" for i in range(20))
        s += f'<polyline points="{pts}" fill="none" stroke="#FFFFFF" stroke-width="12" stroke-linejoin="round"/>'
    s += f'<path d="M{cx},{by+200} L{cx+110},{by+470} L{cx-110},{by+470} Z" fill="#1E9E4A" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    s += f'<rect x="{cx-22}" y="{by+470}" width="44" height="40" fill="#7A4A22" stroke="{K}" stroke-width="5"/>'
    s += f'<path d="M{cx},{by+165} l10,20 22,3 -16,15 4,22 -20,-10 -20,10 4,-22 -16,-15 22,-3 Z" fill="#F7C52B" stroke="{K}" stroke-width="4"/>'
    cols = ["#FF3B3B", "#FFE14D", "#4DD0FF", "#7CFF6B"]
    k = int(t * 4)
    lum = [(cx - 60, by + 300), (cx + 45, by + 340), (cx - 30, by + 410), (cx + 70, by + 440), (cx - 80, by + 455), (cx + 5, by + 260)]
    for i, (x, y) in enumerate(lum):
        c = cols[(i + k) % 4]
        s += f'<circle cx="{x}" cy="{y}" r="26" fill="{c}" opacity=".45"/><circle cx="{x}" cy="{y}" r="13" fill="{c}" stroke="{K}" stroke-width="3"/>'
    return s


_hoodie_orig = persos._hoodie
_PULL = {"on": False, "t": 0.0}


def _hoodie(cx, cy, tenue):
    h = _hoodie_orig(cx, cy, tenue)
    return h + _pull(cx, cy, _PULL["t"]) if _PULL["on"] else h
persos._hoodie = _hoodie


def max_(cx, cy, tenue="sweat_tache", t=0.0, **kw):
    if tenue != "pull_noel":
        return _max_orig(cx, cy, tenue=tenue, t=t, **kw)
    _PULL.update(on=True, t=t)
    try:
        s = _max_orig(cx, cy, tenue="sweat_bleu", t=t, **kw)
    finally:
        _PULL["on"] = False
    return s.replace("#2A9D8F", "#C8202A").replace("#1F7A70", "#8E1620")
persos.max_ = max_


def gui():
    return ('<path d="M540,0 L540,250" stroke="#1b1b1f" stroke-width="6"/>'
            '<path d="M540,250 q-90,-20 -120,40 q70,30 120,-40 Z M540,250 q90,-20 120,40 q-70,30 -120,-40 Z" fill="#3E8A4E" stroke="#111" stroke-width="5"/>'
            '<circle cx="528" cy="268" r="14" fill="#fff" stroke="#111" stroke-width="4"/><circle cx="552" cy="272" r="14" fill="#fff" stroke="#111" stroke-width="4"/>'
            '<path d="M515,245 q25,-30 50,0" fill="none" stroke="#C8202A" stroke-width="12"/>')


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


CHOIX = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:58px;color:#F7C52B">B 🎄 PULL QUI CLIGNOTE<br>+ C 🕺 ROCK DE MAMIE</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin-top:6px">choix de @truck_spott30 🏆</div></div>')
BUDGET = tampon("💰 25 € − 10 € = 15 €", "#2E7D32", 700, 3, 64)
INTERDIT = tampon("🚫 INTERDIT AU LYCÉE", "#E8343A", 330, 3, 66)
SPECTACLE = tampon("🕺 LE SPECTACLE DE MAMIE JO", "#7A3EA0", 330, -3, 62)
CANTINE = tampon("😲 MAMIE = LA DAME DE LA CANTINE !", "#F7C52B", 330, 3, 52)
RIRE = tampon("😂 LE DIRECTEUR DANSE LE ROCK", "#2E7D32", 330, -3, 56)
SURPRISE = tampon("🎁 DEMAIN : LA SURPRISE D'INÈS", "#E8343A", 330, 3, 56)


def opt(e, t, prix):
    return (f'<div style="display:flex;align-items:center;gap:22px;margin:12px 0"><span style="font-size:72px">{e}</span>'
            f'<span style="flex:1;font-family:Anton;font-size:42px">{t}</span><span style="font-family:Anton;background:#F7C52B;color:#1b1b1f;border-radius:14px;padding:0 18px;font-size:54px">{prix}</span></div>')
VOTE = ('<div style="position:absolute;left:60px;right:60px;top:400px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:22px 36px;color:#fff">'
        '<div style="text-align:center;font-family:Anton;font-size:46px;color:#F7C52B;margin-bottom:6px">DERNIER JOUR · 15 € · POUR INÈS</div>'
        + opt("A", "💍 COLLIER BANANE EN OR", "15 €") + opt("B", "💌 DÉCLARATION SOUS LE GUI", "0 €") + opt("C", "🎸 CHANSON AVEC KYLIAN", "0 €")
        + '<div style="text-align:center;font-family:Nunito;font-weight:900;font-size:42px;color:#F7C52B;margin-top:8px">commente A, B ou C 👇</div></div>')

MP = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="pull_noel", brille=True)
DIR = dict(type="directeur")
plans = [
    dict(bg=lambda: rayons2("#C8202A", "#7A1218"), cam=(1.0, 1.1, 540, 1000), bandeau="JOUR 29", intro=0.2,
         titre=('RÉVEILLON CHEZ<br>LE <span class="r">DIRECTEUR</span>', 0.0, 3.0),
         persos={"max": dict(MP, x=540, y=1000, s=1.0, expr="peur")},
         lignes=[("narr", "Réveillon de Noël chez le directeur, et Max arrive avec un pull qui clignote !", {"nosub": True}),
                 ("max", "S'il ne rigole pas ce soir, je suis renvoyé du lycée !", {"geste": {"max": "explique"}})]),
    dict(bg=lambda: rayons2("#1E7A3E", "#0F4A24"), cam=(1.0, 1.06, 540, 1000),
         persos={"max": dict(MP, x=540, y=1000, s=1.0, expr="fier")},
         lignes=[("narr", "Vous avez choisi B et C, merci truck spotte ! Le pull à dix euros, et le spectacle de Mamie Jo !", {"ov": [CHOIX, BUDGET], "hud": (15, 100), "float": "−10 €"})]),
    dict(bg=maison, cam=(1.0, 1.1, 540, 1000),
         persos={"max": dict(MP, x=250, y=1060, s=0.8, expr="joie", regard=12),
                 "directeur": dict(DIR, x=1500, y=1040, s=0.82, expr="severe", regard=-12)},
         lignes=[("directeur", "Bonsoir Max. Un pull qui clignote ? Au lycée, c'est interdit.", {"move": {"directeur": (820, 1040, 0.82)}, "ov": [INTERDIT]}),
                 ("max", "Mais monsieur, on n'est pas au lycée, c'est Noël !", {"expr": {"max": "gene"}, "geste": {"max": "explique"}})]),
    dict(bg=maison, cam=(1.0, 1.12, 540, 1000),
         persos={"max": dict(MP, x=200, y=1070, s=0.74, expr="gene", regard=12),
                 "ines": dict(type="ines", x=540, y=1090, s=0.7, expr="joie", regard=12),
                 "directeur": dict(DIR, x=860, y=1050, s=0.78, expr="severe", regard=-12)},
         lignes=[("ines", "Papa, regarde, il clignote en rythme avec ton sapin !", {"geste": {"ines": "explique"}}),
                 ("narr", "Le directeur ne rigole toujours pas. Soudain, la porte s'ouvre.", {"expr": {"max": "peur", "ines": "gene"}})]),
    dict(bg=maison, cam=(1.0, 1.14, 540, 1000),
         persos={"max": dict(MP, x=230, y=1060, s=0.8, expr="choc", regard=12),
                 "mamie": dict(type="mamie", x=1500, y=1060, s=0.8, expr="joie", regard=-12)},
         lignes=[("mamie", "Place au spectacle ! Rock de mille neuf cent soixante-quatre, musique !", {"move": {"mamie": (820, 1060, 0.8)}, "ov": [SPECTACLE], "geste": {"mamie": "danse"}}),
                 ("max", "Mamie, pas la figure secrète, pas ici !", {"ov": [SPECTACLE], "geste": {"max": "danse", "mamie": "danse"}, "expr": {"max": "gene"}})]),
    dict(bg=maison, cam=(1.05, 1.2, 540, 1000),
         persos={"mamie": dict(type="mamie", x=250, y=1060, s=0.8, expr="joie", regard=12),
                 "directeur": dict(DIR, x=820, y=1040, s=0.82, expr="choc", regard=-12)},
         lignes=[("directeur", "Ce rock… Madame Jo ? La dame de la cantine ?", {"ov": [CANTINE]}),
                 ("mamie", "Petit Bernard ! Tu me volais toujours deux parts de gâteau !", {"ov": [CANTINE], "geste": {"mamie": "explique"}})]),
    dict(bg=maison, cam=(1.0, 1.15, 540, 1000),
         persos={"max": dict(MP, x=200, y=1070, s=0.74, expr="joie", regard=12),
                 "ines": dict(type="ines", x=540, y=1090, s=0.7, expr="rire", regard=12),
                 "directeur": dict(DIR, x=860, y=1050, s=0.78, expr="rire", regard=-12)},
         lignes=[("directeur", "Je n'ai pas ri comme ça depuis trente ans ! Max, tu viens à tous nos Noëls !", {"ov": [RIRE], "geste": {"max": "danse"}}),
                 ("ines", "Papa danse le rock, je vais m'en souvenir toute ma vie !", {"ov": [RIRE], "geste": {"ines": "hourra", "max": "danse"}})]),
    dict(bg=maison, fg=gui(), cam=(1.0, 1.12, 540, 900),
         persos={"max": dict(MP, x=330, y=1060, s=0.82, expr="joie", regard=12),
                 "ines": dict(type="ines", x=750, y=1080, s=0.78, expr="joie", regard=-12)},
         lignes=[("ines", "Max, demain c'est le dernier jour… J'ai une surprise pour toi.", {"ov": [SURPRISE]}),
                 ("max", "Une surprise ? Pour moi ? Demain ?", {"ov": [SURPRISE], "expr": {"max": "choc"}})]),
    dict(bg=lambda: rayons2("#B0452E", "#7A2A1E"), cam=(1.0, 1.03, 540, 900), sub_y=1080,
         persos={"max": dict(MP, x=540, y=1380, s=0.5, expr="peur")},
         lignes=[("narr", "Dernier jour demain ! Max a quinze euros pour Inès, commente A, B ou C !", {"ov": [VOTE]}),
                 ("narr", "Tu veux donner de l'argent à Max ? Abonne-toi, Mamie Jo lui donne un euro !", {"ov": [VOTE], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "jour29.mp4"), hud0=(29, 25, 100), pill="JOUR 29 · VOUS AVEZ CHOISI B + C", travail=TRAVAIL)
