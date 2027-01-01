# HORS-SÉRIE 39 (gain) : « Les confettis du Nouvel An » — Max ramasse les confettis du club, Kylian dort dessous, photo de 1964 de Robert, +14 €
import sys, os, shutil
sys.path.insert(0, "/tmp/maxw/outils")
import anim, persos
from persos import K, SW, ombre_de, ombre_tete, _eyes
from decors import rayons2, salon2, parc2
import random

ICI = os.path.dirname(os.path.abspath(__file__))
TRAVAIL = "/tmp/max_rendu_hs39"
shutil.rmtree(TRAVAIL, ignore_errors=True)

_img = anim.image
anim.image = lambda *a, **k: _img(*a, **k).replace('<div class="chip beaute">✨', '<div class="chip beaute">❤️')
anim.VOIX["robert"] = ("fr-FR-YvesNeural", "-10%", "-20Hz", "ROBERT", "#E8524A")

anim.VOIX["ginette"] = ("fr-BE-CharlineNeural", "+2%", "-12Hz", "GINETTE", "#E0457B")


def ginette(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Ginette, la rivale du loto : permanente violette, gilet fuchsia, grandes créoles dorées, grain de beauté."""
    e = {"colere": "normal", "frime": "joie"}.get(expr, expr)
    s = persos.mamie(cx, cy, e, parle, cligne, regard)
    s = s.replace("#8E5CC2", "#E0457B").replace("#D8D8DC", "#A77BE0").replace("#A9A9B0", "#7E55B8").replace("#F2C230", "#1b1b1f")
    s = s.replace("#9C9C9C", "#5A3A8A")   # sourcil foncé
    extra = ""
    for sx in (-1, 1):   # grandes créoles dorées
        extra += f'<circle cx="{cx+sx*152}" cy="{cy+95}" r="34" fill="none" stroke="{K}" stroke-width="13"/><circle cx="{cx+sx*152}" cy="{cy+95}" r="34" fill="none" stroke="#F2C230" stroke-width="7"/>'
    extra += f'<circle cx="{cx+70}" cy="{cy+90}" r="8" fill="#5A3A2A"/>'   # grain de beauté
    if expr == "colere":   # sourcils froncés
        extra += f'<path d="M{cx-110},{cy-95} L{cx-30},{cy-60} M{cx+110},{cy-95} L{cx+30},{cy-60}" stroke="#5A3A8A" stroke-width="18" stroke-linecap="round"/>'
        if parle <= 0.12:   # bouche boudeuse
            extra += f'<ellipse cx="{cx}" cy="{cy+118}" rx="60" ry="36" fill="#F8D4B2"/><path d="M{cx-40},{cy+125} Q{cx},{cy+98} {cx+40},{cy+125}" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return s[:-4] + extra + "</g>"


persos.ginette = ginette


def robert(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Robert, 81 ans : béret rouge brodé « R. », grosse moustache blanche, gilet marron, nœud papillon rouge."""
    by = cy + 190
    d = (f'M{cx-300},{by+1100} L{cx-288},{by+130} Q{cx-278},{by+40} {cx-170},{by+10} L{cx+170},{by+10} '
         f'Q{cx+278},{by+40} {cx+288},{by+130} L{cx+300},{by+1100} Z')
    s = f'<path d="{d}" fill="#8A5A34" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_de(s, "#8A5A34", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', 0.22)
    for i in range(0, 8):   # mailles du gilet
        s += f'<path d="M{cx-250},{by+120+i*110} Q{cx-150},{by+150+i*110} {cx-60},{by+120+i*110} M{cx+60},{by+120+i*110} Q{cx+150},{by+150+i*110} {cx+250},{by+120+i*110}" stroke="#6E4524" stroke-width="5" fill="none"/>'
    s += f'<path d="M{cx-80},{by+8} L{cx+80},{by+8} L{cx+20},{by+800} L{cx-20},{by+800} Z" fill="#F4EEE0" stroke="{K}" stroke-width="6"/>'
    for i in range(4):
        s += f'<circle cx="{cx+40}" cy="{by+200+i*130}" r="12" fill="#3A2412" stroke="{K}" stroke-width="3"/>'
    s += (f'<path d="M{cx},{by+40} L{cx-60},{by+10} L{cx-60},{by+75} Z M{cx},{by+40} L{cx+60},{by+10} L{cx+60},{by+75} Z" fill="#D2232E" stroke="{K}" stroke-width="5" stroke-linejoin="round"/>'
          f'<circle cx="{cx}" cy="{by+42}" r="14" fill="#B01A24" stroke="{K}" stroke-width="4"/>')
    s += f'<path d="M{cx-58},{cy+120} L{cx-58},{cy+200} Q{cx},{cy+225} {cx+58},{cy+200} L{cx+58},{cy+120} Z" fill="#E0A982" stroke="{K}" stroke-width="{SW}"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*152}" cy="{cy+18}" rx="30" ry="44" fill="#E6B08A" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+5}" rx="150" ry="168" fill="#EDBC96" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 150, 168)
    s += f'<ellipse cx="{cx-98}" cy="{cy+62}" rx="30" ry="17" fill="#F08A80" opacity=".6"/><ellipse cx="{cx+98}" cy="{cy+62}" rx="30" ry="17" fill="#F08A80" opacity=".6"/>'
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*120},{cy-10} q{sx*14},12 {sx*4},26 M{cx+sx*112},{cy+20} q{sx*12},10 {sx*4},22" fill="none" stroke="#C08A66" stroke-width="4"/>'
    s += f'<path d="M{cx-70},{cy-120} q35,-10 70,0 q35,-10 70,0" stroke="#C08A66" stroke-width="4" fill="none" opacity=".7"/>'
    e = {"joie": "joie", "rire": "joie", "choc": "choc", "triste": "triste", "peur": "choc"}.get(expr, "normal")
    s += _eyes(cx, cy, e, cligne=cligne, regard=regard, iris="#3E6E5A")
    for sx in (-1, 1):   # gros sourcils blancs broussailleux
        lift = -14 if expr in ("choc", "joie", "rire") else (10 if expr == "triste" else 0)
        s += f'<path d="M{cx+sx*25},{cy-70+lift} Q{cx+sx*70},{cy-98+lift} {cx+sx*118},{cy-74+lift}" fill="none" stroke="#F2F2F2" stroke-width="22" stroke-linecap="round"/>'
        s += f'<path d="M{cx+sx*25},{cy-70+lift} Q{cx+sx*70},{cy-98+lift} {cx+sx*118},{cy-74+lift}" fill="none" stroke="#B9B9C2" stroke-width="4" stroke-dasharray="8 10"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+42}" rx="30" ry="26" fill="#E09A78" stroke="{K}" stroke-width="6"/>'
    # bouche
    if parle > 0.12:
        s += f'<ellipse cx="{cx}" cy="{cy+128}" rx="{30+parle*10:.0f}" ry="{8+parle*20:.0f}" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+128}" rx="22" ry="28" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr in ("joie", "rire"):
        s += f'<path d="M{cx-50},{cy+112} Q{cx},{cy+168} {cx+50},{cy+112} Z" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    else:
        s += f'<path d="M{cx-36},{cy+126} Q{cx},{cy+138} {cx+36},{cy+126}" stroke="{K}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # grosse moustache blanche en guidon
    s += (f'<path d="M{cx},{cy+78} Q{cx-60},{cy+62} {cx-105},{cy+90} Q{cx-130},{cy+100} {cx-128},{cy+72} Q{cx-140},{cy+118} {cx-95},{cy+118} '
          f'Q{cx-45},{cy+112} {cx},{cy+98} Q{cx+45},{cy+112} {cx+95},{cy+118} Q{cx+140},{cy+118} {cx+128},{cy+72} Q{cx+130},{cy+100} {cx+105},{cy+90} Q{cx+60},{cy+62} {cx},{cy+78} Z" '
          f'fill="#FAFAFA" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    # touffes blanches sur les côtés
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*150},{cy+30} Q{cx+sx*178},{cy-40} {cx+sx*140},{cy-90} Q{cx+sx*120},{cy-30} {cx+sx*132},{cy+30} Z" fill="#F2F2F2" stroke="{K}" stroke-width="5"/>'
    # béret rouge
    s += (f'<path d="M{cx-175},{cy-95} Q{cx-200},{cy-230} {cx-20},{cy-245} Q{cx+170},{cy-250} {cx+200},{cy-150} Q{cx+205},{cy-100} {cx+150},{cy-100} '
          f'Q{cx},{cy-125} {cx-150},{cy-80} Q{cx-180},{cy-75} {cx-175},{cy-95} Z" fill="#D2232E" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    s += f'<path d="M{cx-150},{cy-130} Q{cx},{cy-160} {cx+170},{cy-140}" stroke="#A3161F" stroke-width="10" fill="none" opacity=".7"/>'
    s += f'<path d="M{cx+10},{cy-248} q6,-26 22,-20" stroke="{K}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M{cx-80},{cy-215} Q{cx},{cy-235} {cx+80},{cy-220}" stroke="#F05A60" stroke-width="10" fill="none" stroke-linecap="round" opacity=".8"/>'
    s += f'<text x="{cx+120}" y="{cy-150}" font-family="Anton" font-size="48" fill="#F7C52B" stroke="{K}" stroke-width="2" text-anchor="middle">R.</text>'
    return f'<g>{s}</g>'


persos.robert = robert


def mamie_star(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Mamie Jo relookée : choucroute 1964 géante + ruban rouge à pois + rouge à lèvres."""
    s = persos.mamie(cx, cy, expr, parle, cligne, regard)
    col = "#E4E4EA"
    x = (f'<path d="M{cx-160},{cy-120} C{cx-210},{cy-330} {cx-120},{cy-470} {cx},{cy-475} C{cx+120},{cy-470} {cx+210},{cy-330} {cx+160},{cy-120} '
         f'Q{cx+90},{cy-150} {cx},{cy-140} Q{cx-90},{cy-150} {cx-160},{cy-120} Z" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
    for yy in (-400, -330, -260, -190):
        x += f'<path d="M{cx-120},{cy+yy} Q{cx},{cy+yy-30} {cx+120},{cy+yy}" fill="none" stroke="#B4B4BE" stroke-width="5"/>'
    x += f'<path d="M{cx-165},{cy-150} Q{cx},{cy-200} {cx+165},{cy-150} L{cx+160},{cy-120} Q{cx},{cy-165} {cx-160},{cy-120} Z" fill="#E8343A" stroke="{K}" stroke-width="6"/>'
    for k in range(-3, 4):
        x += f'<circle cx="{cx+k*42}" cy="{cy-158+abs(k)*4}" r="7" fill="#fff"/>'
    x += (f'<path d="M{cx+140},{cy-160} l70,-50 l10,70 Z M{cx+140},{cy-160} l80,20 l-50,55 Z" fill="#E8343A" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>')
    x += '<g opacity=".9">' + ''.join(f'<path d="M{cx+dx},{cy+dy} l8,-22 l8,22 l22,8 l-22,8 l-8,22 l-8,-22 l-22,-8 Z" fill="#FFF4C2"/>' for dx, dy in ((-200, -420), (190, -360), (-150, -250))) + '</g>'
    return s[:-4] + x + "</g>"


persos.mamie_star = mamie_star

def neige():
    r = random.Random(35)
    s = '<rect width="1080" height="1920" fill="#1F3A66" opacity=".3"/>'
    s += '<path d="M0 1500 Q270 1440 540 1490 T1080 1470 L1080 1920 L0 1920Z" fill="#F4F8FF" opacity=".9"/>'
    for _ in range(110):
        s += f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1900)}" r="{r.randint(3,9)}" fill="#fff" opacity=".85"/>'
    return s


def tampon(txt, coul="#E8343A", top=380, rot=-4, taille=84):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><span style="background:{coul};color:#fff;border:7px solid #1b1b1f;border-radius:20px;'
            f'font-family:Anton;font-size:{taille}px;padding:6px 34px;display:inline-block;transform:rotate({rot}deg)">{txt}</span></div>')


def carte(emoji, l1, l2, top=420, rot=-2, fond="#FFF8E1", c2="#C8202A"):
    return (f'<div style="position:absolute;left:0;right:0;top:{top}px;text-align:center"><div style="display:inline-block;background:{fond};border:7px solid #1b1b1f;border-radius:28px;'
            f'padding:14px 36px;transform:rotate({rot}deg)"><div style="font-size:96px">{emoji}</div><div style="font-family:Anton;font-size:54px;color:#1b1b1f">{l1}</div>'
            f'<div style="font-family:Anton;font-size:58px;color:{c2}">{l2}</div></div></div>')







def salle():
    """Salle du club des aînés le matin du 1er janvier : guirlandes, banderole, confettis partout."""
    r = random.Random(39)
    o = rayons2("#2E5C7A", "#1F445C")
    o += '<rect x="0" y="1380" width="1080" height="540" fill="#B8864E"/>'
    for i in range(0, 1080, 120):
        o += f'<rect x="{i}" y="1380" width="60" height="540" fill="#A6743F" opacity=".6"/>'
    o += '<path d="M0 1380 L1080 1380" stroke="#1b1b1f" stroke-width="8"/>'
    o += '<path d="M0 200 Q270 300 540 200 T1080 200" stroke="#1b1b1f" stroke-width="5" fill="none"/>'
    cols = ["#E8343A", "#F7C52B", "#2BA84A", "#5BB8E8", "#E0457B"]
    for i in range(14):
        x = 40 + i * 76; y = 200 + 60 * abs(__import__("math").sin((x / 540) * 3.1416))
        o += f'<path d="M{x-22},{y} L{x+22},{y} L{x},{y+48} Z" fill="{cols[i%5]}" stroke="#1b1b1f" stroke-width="4"/>'
    o += ('<g><rect x="200" y="380" width="680" height="100" rx="18" fill="#7A3E1E" stroke="#1b1b1f" stroke-width="8"/>'
          '<text x="540" y="452" font-family="Anton" font-size="56" fill="#F7C52B" text-anchor="middle">BONNE ANNÉE 2027</text></g>')
    for _ in range(160):   # confettis au sol
        x, y = r.randint(0, 1080), r.randint(1390, 1910)
        o += f'<rect x="{x}" y="{y}" width="{r.randint(10,18)}" height="{r.randint(6,10)}" fill="{cols[r.randint(0,4)]}" transform="rotate({r.randint(0,90)} {x} {y})"/>'
    for _ in range(50):    # confettis qui flottent
        x, y = r.randint(0, 1080), r.randint(520, 1350)
        o += f'<rect x="{x}" y="{y}" width="12" height="7" fill="{cols[r.randint(0,4)]}" opacity=".8" transform="rotate({r.randint(0,90)} {x} {y})"/>'
    return o


def tas(x=860, y=1380, chapeau=True):
    """Gros tas de confettis (premier plan) ; Kylian dort dedans."""
    r = random.Random(7)
    cols = ["#E8343A", "#F7C52B", "#2BA84A", "#5BB8E8", "#E0457B"]
    o = f'<path d="M{x-330},{y+540} Q{x-300},{y-60} {x},{y-90} Q{x+300},{y-60} {x+330},{y+540} Z" fill="#F4D36B" stroke="{K}" stroke-width="9"/>'
    for _ in range(260):
        px = r.randint(x - 300, x + 300); py = r.randint(y - 60, y + 520)
        o += f'<rect x="{px}" y="{py}" width="16" height="9" fill="{cols[r.randint(0,4)]}" transform="rotate({r.randint(0,90)} {px} {py})"/>'
    return o


def sacs(n):
    """n sacs poubelle pleins de confettis (à gauche)."""
    o = ""
    for i in range(n):
        x = 90 + i * 110; y = 1560
        o += (f'<g><path d="M{x-50},{y} Q{x-60},{y-120} {x},{y-140} Q{x+60},{y-120} {x+50},{y} Z" fill="#2B2B33" stroke="{K}" stroke-width="7"/>'
              f'<path d="M{x-14},{y-140} l14,-26 l14,26" stroke="{K}" stroke-width="6" fill="#2B2B33"/>'
              f'<rect x="{x-14}" y="{y-80}" width="14" height="8" fill="#F7C52B"/><rect x="{x+6}" y="{y-50}" width="14" height="8" fill="#E8343A"/></g>')
    return o


def photo():
    return ('<div style="position:absolute;left:0;right:0;top:330px;text-align:center"><div style="display:inline-block;background:#F3E7C9;border:7px solid #1b1b1f;border-radius:10px;'
            'padding:18px 18px 10px;transform:rotate(-4deg)"><div style="width:420px;height:280px;background:linear-gradient(#8C7A5C,#5C4C34);display:flex;align-items:center;justify-content:center;font-size:130px;filter:sepia(.6)">💃🕺</div>'
            '<div style="font-family:Anton;font-size:46px;color:#1b1b1f;margin-top:8px">BAL 1964 · ROBERT ❤️ JOSETTE</div></div></div>')


PRIX = carte("🗑️", "1 SAC DE CONFETTIS =", "1 EURO", top=330, rot=2, c2="#1E8A3E")
SACS = tampon("🗑️ 4 SACS = +4 EUROS", "#2E7D32", 620, -3, 66)
BOUGE = tampon("😱 LE TAS BOUGE…", "#E8343A", 330, 3, 72)
KYDORT = carte("😴", "KYLIAN DORMAIT LÀ", "DEPUIS MINUIT", top=330, rot=-2)
SECRET = tampon("🤫 IL A DANSÉ LE ROCK AVEC GINETTE", "#B01A24", 620, 2, 50)
PHOTO = photo()
DIX = tampon("💶 ROBERT DONNE +10 EUROS", "#2E7D32", 700, -3, 64)
BILAN = ('<div style="position:absolute;left:70px;right:70px;top:330px;background:#16161c;border:7px solid #F7C52B;border-radius:30px;padding:22px 30px;color:#fff;text-align:center">'
         '<div style="font-family:Anton;font-size:62px;color:#7CF29A">💰 2 € + 4 € + 10 € = 16 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;margin:8px 0">Le vote du JOUR 11 est ouvert :</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px">A 👗 Robe de bal de 1964 · 12 €<br>B 💼 Petit boulot chez Momo · gain<br>C 🕵️ Espionner Ginette · 0 €</div>'
         '<div style="font-family:Nunito;font-weight:900;font-size:40px;color:#F7C52B;margin-top:10px">Commente A, B ou C 👇</div></div>')

MS = dict(type="max", cheveux="star", monosourcil=False, boutons=2, odeur=False, tenue="sweat_bleu", brille=True)
KY = dict(type="kylian")
RO = dict(type="robert")
plans = [
    dict(bg=lambda: rayons2("#1F5E3A", "#0A2414"), cam=(1.0, 1.12, 540, 1000), bandeau="HORS-SÉRIE", intro=0.2,
         titre=('MAX RAMASSE<br>LES CONFETTIS… ET<br>TROUVE <span class="r">KYLIAN</span>', 0.0, 3.0),
         persos={"max": dict(MS, x=540, y=1000, s=1.1, expr="choc")},
         lignes=[("narr", "Premier janvier, le club des aînés est couvert de confettis, et la tirelire de Max est à deux euros.", {"nosub": True})]),
    dict(bg=salle, cam=(1.0, 1.08, 540, 980),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="joie", regard=14),
                 "robert": dict(RO, x=1500, y=1120, s=0.72, expr="joie", regard=-14)},
         lignes=[("robert", "Petit, je te donne un euro par sac de confettis ramassé, d'accord ?", {"move": {"robert": (890, 1120, 0.72)}, "ov": [PRIX], "geste": {"robert": "explique"}}),
                 ("max", "Marché conclu, la banane et moi, on est des aspirateurs !", {"geste": {"max": "pouce"}})]),
    dict(bg=salle, fg=sacs(4), cam=(1.04, 1.16, 540, 950),
         persos={"max": dict(MS, x=540, y=1120, s=0.72, expr="joie")},
         lignes=[("narr", "Un sac, deux sacs, trois sacs, quatre sacs, quatre euros !", {"ov": [SACS], "float": "+4 €", "hud": (6, 99), "geste": {"max": "hourra"}})]),
    dict(bg=salle, fg=tas(), cam=(1.0, 1.1, 540, 980),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="choc", regard=14),
                 "kylian": dict(KY, x=860, y=1200, s=0.72, expr="peur", regard=-14)},
         lignes=[("kylian", "Hé, arrête, c'est moi que tu ramasses, je dors là depuis minuit !", {"ov": [BOUGE, KYDORT]}),
                 ("max", "Kylian, qu'est-ce que tu fais caché sous les confettis ?", {"expr": {"max": "choc"}}),
                 ("kylian", "Chut, ne dis à personne que j'ai dansé le rock avec Ginette toute la nuit.", {"ov": [SECRET], "expr": {"max": "rire"}})]),
    dict(bg=salle, cam=(1.04, 1.14, 540, 1000),
         persos={"max": dict(MS, x=190, y=1120, s=0.72, expr="choc", regard=14),
                 "robert": dict(RO, x=890, y=1120, s=0.72, expr="choc", regard=-14)},
         lignes=[("narr", "Au fond du dernier sac, Max trouve une vieille photo, le bal de mille neuf cent soixante-quatre.", {"ov": [PHOTO]}),
                 ("robert", "Ma photo avec Josette, je la cherchais depuis soixante ans, tiens, dix euros pour sa robe de bal !", {"ov": [PHOTO, DIX], "float": "+10 €", "hud": (16, 99), "expr": {"robert": "joie", "max": "joie"}})]),
    dict(bg=lambda: rayons2("#1F5E3A", "#0A2414"), cam=(1.0, 1.04, 540, 900), sub_y=1020,
         persos={"max": dict(MS, x=540, y=1150, s=0.48, expr="joie")},
         lignes=[("narr", "Bilan, quatre euros de confettis et dix euros de Robert, la tirelire remonte à seize euros, assez pour la robe de bal.", {"ov": [BILAN]}),
                 ("narr", "Le vote du jour onze est ouvert, A robe de bal, B petit boulot chez Momo, C espionner Ginette, commente une lettre et abonne-toi !", {"ov": [BILAN], "pause": 0.5})]),
]

anim.construire(plans, os.path.join(ICI, "hs39.mp4"), hud0=(10, 2, 99), pill="HORS-SÉRIE · LES CONFETTIS", travail=TRAVAIL)
