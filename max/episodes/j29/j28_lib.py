import sys
sys.path.insert(0, "/tmp/maxw/max/outils")
import persos
from persos import K, SW, ombre_de, ombre_tete, _eyes, _mouth
from decors import _defs, _sol_planches


def directeur(cx, cy, expr="severe", parle=0.0, cligne=False, regard=0):
    """M. Morel, directeur du lycée et père d'Inès (Jour 28) : costume gris, cravate rouge, lunettes rondes, cheveux gris raie sur le côté, moustache grise."""
    by = cy + 190
    d = (f'M{cx-310},{by+1100} L{cx-295},{by+130} Q{cx-285},{by+40} {cx-175},{by+10} L{cx+175},{by+10} '
         f'Q{cx+285},{by+40} {cx+295},{by+130} L{cx+310},{by+1100} Z')
    s = f'<path d="{d}" fill="#5A6270" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_de(s, "#5A6270", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', 0.22)
    s += f'<path d="M{cx-95},{by+8} L{cx+95},{by+8} L{cx+20},{by+700} L{cx-20},{by+700} Z" fill="#FAFAF7" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{cx-26},{by+20} L{cx+26},{by+20} L{cx+18},{by+60} L{cx+40},{by+520} L{cx},{by+580} L{cx-40},{by+520} L{cx-18},{by+60} Z" fill="#C0282E" stroke="{K}" stroke-width="5"/>'
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*95},{by+8} L{cx+sx*175},{by+12} L{cx+sx*110},{by+300} L{cx+sx*40},{by+700} Z" fill="#4A515E" stroke="{K}" stroke-width="6"/>'
    s += f'<rect x="{cx+150}" y="{by+260}" width="80" height="14" fill="#3A404B" stroke="{K}" stroke-width="3"/><path d="M{cx+170},{by+262} l12,-30 l12,30" fill="#fff" stroke="{K}" stroke-width="3"/>'
    s += f'<path d="M{cx-62},{cy+120} L{cx-62},{cy+205} Q{cx},{cy+232} {cx+62},{cy+205} L{cx+62},{cy+120} Z" fill="#D9A27A" stroke="{K}" stroke-width="{SW}"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*152}" cy="{cy+15}" rx="28" ry="40" fill="#DDA67E" stroke="{K}" stroke-width="{SW}"/>'
    face = (f'M{cx-150},{cy-40} C{cx-150},{cy-170} {cx-80},{cy-175} {cx},{cy-175} C{cx+80},{cy-175} {cx+150},{cy-170} {cx+150},{cy-40} '
            f'L{cx+140},{cy+95} Q{cx+120},{cy+165} {cx+40},{cy+175} L{cx-40},{cy+175} Q{cx-120},{cy+165} {cx-140},{cy+95} Z')
    s += f'<path d="{face}" fill="#E3AD86" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_tete(cx, cy, 150, 172)
    s += f'<path d="M{cx-110},{cy-110} q30,-10 60,0 M{cx+50},{cy-118} q30,-10 60,0" stroke="#B57E58" stroke-width="4" fill="none" opacity=".6"/>'  # rides
    e = {"severe": "normal", "joie": "joie", "rire": "joie", "choc": "choc", "colere": "normal"}.get(expr, "normal")
    s += _eyes(cx, cy, e, cligne=cligne, regard=regard, iris="#4A6A8A")
    for sx in (-1, 1):   # lunettes rondes
        s += f'<circle cx="{cx+sx*62}" cy="{cy-5}" r="52" fill="#fff" fill-opacity=".12" stroke="#2B2B33" stroke-width="8"/>'
    s += f'<path d="M{cx-12},{cy-8} Q{cx},{cy-20} {cx+12},{cy-8}" stroke="#2B2B33" stroke-width="7" fill="none"/>'
    for sx in (-1, 1):
        lift = -16 if expr in ("choc", "joie", "rire") else 0
        tilt = 14 if expr in ("severe", "colere") else 0
        s += f'<path d="M{cx+sx*22},{cy-72+lift+tilt} Q{cx+sx*65},{cy-92+lift} {cx+sx*112},{cy-78+lift}" fill="none" stroke="#9A9AA2" stroke-width="17" stroke-linecap="round"/>'
    s += f'<path d="M{cx-6},{cy+25} q-12,30 12,32" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    if parle > 0.12:
        s += f'<ellipse cx="{cx}" cy="{cy+122}" rx="{30+parle*8:.0f}" ry="{8+parle*18:.0f}" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+122}" rx="22" ry="28" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr in ("joie", "rire"):
        s += f'<path d="M{cx-55},{cy+105} Q{cx},{cy+165} {cx+55},{cy+105} Z" fill="#7A1E1E" stroke="{K}" stroke-width="6"/><path d="M{cx-44},{cy+110} L{cx+44},{cy+110}" stroke="#fff" stroke-width="10"/>'
    else:
        s += f'<path d="M{cx-40},{cy+122} L{cx+40},{cy+122}" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
    s += (f'<path d="M{cx},{cy+82} Q{cx-50},{cy+70} {cx-80},{cy+95} Q{cx-60},{cy+112} {cx},{cy+100} Q{cx+60},{cy+112} {cx+80},{cy+95} Q{cx+50},{cy+70} {cx},{cy+82} Z" '
          f'fill="#B8B8C0" stroke="{K}" stroke-width="5"/>')
    hair = (f'M{cx-155},{cy-20} C{cx-175},{cy-160} {cx-90},{cy-215} {cx},{cy-212} C{cx+100},{cy-215} {cx+180},{cy-160} {cx+155},{cy-20} '
            f'Q{cx+140},{cy-100} {cx+80},{cy-130} Q{cx-30},{cy-150} {cx-60},{cy-170} Q{cx-110},{cy-120} {cx-155},{cy-20} Z')
    s += f'<path d="{hair}" fill="#C9CBD2" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M{cx-60},{cy-170} Q{cx-40},{cy-200} {cx-20},{cy-208}" stroke="#8E909A" stroke-width="6" fill="none"/>'
    s += f'<path d="M{cx},{cy-190} Q{cx+70},{cy-190} {cx+120},{cy-150}" stroke="#E8E9EE" stroke-width="8" fill="none" stroke-linecap="round"/>'
    return f'<g>{s}</g>'



def maison():
    """Salle à manger du directeur : boiseries vertes, bibliothèque, diplômes, horloge, sapin."""
    s = _defs('<linearGradient id="murD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E5A48"/><stop offset="1" stop-color="#1F4234"/></linearGradient>'
              '<radialGradient id="lustre"><stop offset="0" stop-color="#FFE7A8" stop-opacity=".55"/><stop offset="1" stop-color="#FFE7A8" stop-opacity="0"/></radialGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murD)"/>'
    for x in range(0, 1080, 60):
        s += f'<rect x="{x}" y="0" width="22" height="1240" fill="#fff" opacity=".04"/>'
    s += '<rect x="0" y="820" width="1080" height="420" fill="#5A3A22" stroke="#111" stroke-width="8"/>'
    for x in range(30, 1080, 210):
        s += f'<rect x="{x}" y="860" width="170" height="340" rx="6" fill="none" stroke="#3E2616" stroke-width="8"/>'
    # bibliothèque
    s += '<rect x="40" y="250" width="300" height="560" fill="#4A2E1A" stroke="#111" stroke-width="8"/>'
    cols = ["#C0282E", "#2E5AA8", "#E8B23A", "#3E8A4E", "#7A4AA0", "#D9822B"]
    for r in range(4):
        y = 270 + r * 135
        s += f'<rect x="40" y="{y+115}" width="300" height="12" fill="#2E1C10"/>'
        for i in range(9):
            h = 80 + (i * 17 + r * 11) % 30
            s += f'<rect x="{55+i*31}" y="{y+115-h}" width="26" height="{h}" fill="{cols[(i+r)%6]}" stroke="#111" stroke-width="3"/>'
    # diplômes encadrés
    for x, y, t in ((420, 300, "DIPLÔME"), (420, 520, "MEILLEUR<br>DIRECTEUR")):
        s += f'<rect x="{x}" y="{y}" width="230" height="170" fill="#F5ECD6" stroke="#B08A3A" stroke-width="14"/>'
    s += '<text x="535" y="395" font-family="Anton" font-size="38" text-anchor="middle" fill="#3A2A1A">DIPLÔME</text>'
    s += '<text x="535" y="595" font-family="Anton" font-size="30" text-anchor="middle" fill="#3A2A1A">MEILLEUR</text><text x="535" y="635" font-family="Anton" font-size="30" text-anchor="middle" fill="#3A2A1A">DIRECTEUR</text>'
    # horloge
    s += '<circle cx="840" cy="330" r="80" fill="#fff" stroke="#B08A3A" stroke-width="14"/><path d="M840,330 L840,275 M840,330 L840,380" stroke="#111" stroke-width="7" stroke-linecap="round"/><text x="840" y="455" font-family="Anton" font-size="40" text-anchor="middle" fill="#F7C52B">18:00</text>'
    # sapin décoré
    s += '<path d="M840,520 L980,800 L700,800 Z" fill="#1F6A3A" stroke="#111" stroke-width="7"/><path d="M840,600 L1010,900 L670,900 Z" fill="#237A42" stroke="#111" stroke-width="7"/>'
    for i, (x, y) in enumerate(((800, 700), (880, 740), (760, 850), (900, 860), (830, 800), (950, 880))):
        s += f'<circle cx="{x}" cy="{y}" r="16" fill="{cols[i]}" stroke="#111" stroke-width="4"/>'
    s += '<path d="M840,490 l12,24 26,4 -19,18 5,26 -24,-12 -24,12 5,-26 -19,-18 26,-4 Z" fill="#F7C52B" stroke="#111" stroke-width="4"/>'
    s += '<circle cx="540" cy="160" r="420" fill="url(#lustre)"/><path d="M440,140 L640,140 L600,200 L480,200 Z" fill="#E8B23A" stroke="#111" stroke-width="6"/><path d="M540,0 L540,140" stroke="#111" stroke-width="6"/>'
    s += _sol_planches(1240, "#7E5535", "#6A4528")
    s += '<path d="M0,1240 L1080,1240" stroke="#111" stroke-width="10"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s


def gateau(x, y, r=1.0, croque=False):
    """Gros gâteau au chocolat de Mamie Jo, bougie « 1964 »."""
    s = f'<ellipse cx="{x}" cy="{y+10*r:.0f}" rx="{190*r:.0f}" ry="{40*r:.0f}" fill="#fff" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{x-150*r:.0f},{y-130*r:.0f} L{x-150*r:.0f},{y} Q{x},{y+40*r:.0f} {x+150*r:.0f},{y} L{x+150*r:.0f},{y-130*r:.0f} Z" fill="#5A2E16" stroke="{K}" stroke-width="6"/>'
    s += f'<ellipse cx="{x}" cy="{y-130*r:.0f}" rx="{150*r:.0f}" ry="{36*r:.0f}" fill="#7A3E1E" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{x-150*r:.0f},{y-70*r:.0f} Q{x},{y-35*r:.0f} {x+150*r:.0f},{y-70*r:.0f}" stroke="#F5E6C8" stroke-width="{12*r:.0f}" fill="none"/>'
    for k in range(6):
        s += f'<circle cx="{x-110*r+k*44*r:.0f}" cy="{y-132*r+(k%2)*10*r:.0f}" r="{12*r:.0f}" fill="#E04848" stroke="{K}" stroke-width="3"/>'
    if croque:
        s += f'<path d="M{x+70*r:.0f},{y-150*r:.0f} L{x+150*r:.0f},{y-130*r:.0f} L{x+150*r:.0f},{y-20*r:.0f} L{x+90*r:.0f},{y-40*r:.0f} Z" fill="#3A1C0C" stroke="{K}" stroke-width="5"/>'
    s += f'<rect x="{x-60*r:.0f}" y="{y-215*r:.0f}" width="{120*r:.0f}" height="{70*r:.0f}" rx="8" fill="#F7C52B" stroke="{K}" stroke-width="5"/>'
    s += f'<text x="{x}" y="{y-163*r:.0f}" font-family="Anton" font-size="{48*r:.0f}" text-anchor="middle" fill="#1b1b1f">1964</text>'
    s += f'<path d="M{x},{y-250*r:.0f} q-14,18 0,32 q14,-14 0,-32 Z" fill="#FF8A1F" stroke="{K}" stroke-width="3"/>'
    return s


