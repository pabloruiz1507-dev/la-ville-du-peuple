# Personnages SVG de « 30 jours pour Max » (dessin animé, contours noirs épais).
# perso(nom, x, y, s, **options) -> chaîne SVG. (x, y) = centre de la tête, s = échelle (1 = tête de ~300 px).
import math, random

K = "#1b1b1f"   # couleur des contours
SW = 7          # épaisseur des contours

_ID = [0]
def _uid():
    _ID[0] += 1
    return f"c{_ID[0]}"

def ombre(forme, ombre_d, couleur="#000", opacite=0.16):
    """Ombre (cel shading) : ombre_d est découpée par la forme (élément SVG sans style)."""
    i = _uid()
    return (f'<clipPath id="{i}">{forme}</clipPath>'
            f'<path d="{ombre_d}" fill="{couleur}" opacity="{opacite}" clip-path="url(#{i})"/>')

def ombre_tete(cx, cy, rx, ry, frange=True):
    forme = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>'
    # croissant d'ombre côté droit + bas du visage
    d = (f'M{cx+rx*0.25},{cy-ry*1.1} Q{cx+rx*0.95},{cy-ry*0.1} {cx+rx*0.15},{cy+ry*1.1} '
         f'L{cx+rx*1.3},{cy+ry*1.3} L{cx+rx*1.3},{cy-ry*1.3} Z')
    s = ombre(forme, d, "#B5562E", 0.22)
    if frange:   # ombre portée des cheveux sur le front
        s += ombre(forme, f'M{cx-rx*1.2},{cy-ry*0.62} Q{cx},{cy-ry*0.38} {cx+rx*1.2},{cy-ry*0.62} L{cx+rx*1.2},{cy-ry*1.3} L{cx-rx*1.2},{cy-ry*1.3} Z', "#B5562E", 0.2)
    # reflet doux en haut à gauche
    s += f'<ellipse cx="{cx-rx*0.42}" cy="{cy-ry*0.25}" rx="{rx*0.22}" ry="{ry*0.12}" fill="#fff" opacity=".22" transform="rotate(-25 {cx-rx*0.42} {cy-ry*0.25})"/>'
    return s

def ombre_corps(d_corps, cx, by):
    forme = f'<path d="{d_corps}"/>'
    s = ombre(forme, f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', "#000", 0.16)
    s += ombre(forme, f'M{cx-400},{by-20} L{cx+400},{by-20} L{cx+400},{by+70} Q{cx},{by+120} {cx-400},{by+70} Z', "#000", 0.12)  # ombre du cou/tête
    return s

import re as _re
def ombre_de(svg, fill, d_ombre, opacite=0.18, couleur="#000"):
    """Retrouve le premier <path> de couleur `fill` et y découpe une ombre."""
    m = _re.search(r'<path d="([^"]+)" fill="' + _re.escape(fill) + '"', svg)
    return ombre(f'<path d="{m.group(1)}"/>', d_ombre, couleur, opacite) if m else ""

def _pimples(n, seed, cx, cy):
    r = random.Random(seed)
    zones = [(-95, 40, 45, 35), (95, 40, 45, 35), (0, -95, 85, 25), (-40, 115, 30, 15), (55, 110, 30, 15)]
    out = []
    for i in range(n):
        zx, zy, w, h = zones[i % len(zones)]
        px, py = cx + zx + r.uniform(-w, w), cy + zy + r.uniform(-h, h)
        rr = r.uniform(7, 11)
        out.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rr:.1f}" fill="#E0463C" stroke="#9E2A23" stroke-width="2.5"/>'
                   f'<circle cx="{px-2:.0f}" cy="{py-2:.0f}" r="{rr*0.35:.1f}" fill="#FFD9C9"/>')
    return "".join(out)

def _eyes(cx, cy, expr, lunettes=False, cligne=False, regard=0, iris="#7A5230"):
    ex, ey = 64, cy - 8
    o = []
    if cligne and expr != "joie":
        for sx in (-1, 1):
            o.append(f'<path d="M{cx+sx*ex-30},{ey} Q{cx+sx*ex},{ey+14} {cx+sx*ex+30},{ey}" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>')
        return "".join(o)
    if expr == "joie":
        for sx in (-1, 1):
            o.append(f'<path d="M{cx+sx*ex-30},{ey+8} Q{cx+sx*ex},{ey-30} {cx+sx*ex+30},{ey+8}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
        return "".join(o)
    big = expr in ("choc", "peur")
    rx, ry = (36, 42) if big else (31, 35)
    pr = 10 if big else 15
    for sx in (-1, 1):
        x = cx + sx * ex
        o.append(f'<ellipse cx="{x}" cy="{ey}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{K}" stroke-width="{SW}"/>')
        dx = (6 if expr == "gene" else 0) + regard
        dy = 8 if expr == "triste" else 2
        o.append(f'<circle cx="{x+dx}" cy="{ey+dy}" r="{pr+9}" fill="{iris}" stroke="{K}" stroke-width="3"/>'
                 f'<circle cx="{x+dx}" cy="{ey+dy+3}" r="{pr+3}" fill="{K}" opacity=".25"/>'
                 f'<circle cx="{x+dx}" cy="{ey+dy}" r="{pr-2}" fill="{K}"/>'
                 f'<circle cx="{x+dx-7}" cy="{ey+dy-8}" r="{pr*0.42:.0f}" fill="#fff"/><circle cx="{x+dx+7}" cy="{ey+dy+7}" r="{pr*0.2:.0f}" fill="#fff"/>')
        o.append(f'<path d="M{x-rx},{ey-4} Q{x},{ey-ry-12} {x+rx},{ey-4}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
        if expr == "triste":   # paupière tombante
            o.append(f'<path d="M{x-rx},{ey-6} Q{x},{ey-ry-6} {x+rx},{ey-6} Z" fill="#E8B88C" stroke="{K}" stroke-width="5"/>')
        if expr == "determine":   # paupière en biais (regard décidé)
            a, b = (ey - ry - 4, ey - 6) if sx < 0 else (ey - 6, ey - ry - 4)
            o.append(f'<path d="M{x-rx-4},{a} L{x+rx+4},{b} L{x+rx+4},{ey-ry-12} L{x-rx-4},{ey-ry-12} Z" fill="#F6CFA8"/>')
            o.append(f'<path d="M{x-rx-4},{a} L{x+rx+4},{b}" stroke="{K}" stroke-width="6"/>')
    if lunettes:
        for sx in (-1, 1):
            o.append(f'<rect x="{cx+sx*ex-46}" y="{ey-40}" width="92" height="78" rx="16" fill="none" stroke="#2C2C34" stroke-width="9"/>')
        o.append(f'<path d="M{cx-18},{ey-8} L{cx+18},{ey-8}" stroke="#2C2C34" stroke-width="9"/>')
    return "".join(o)

def _brows(cx, cy, expr, mono):
    y = cy - 62
    if expr == "triste" or expr == "peur":
        a, b = 14, -6
    elif expr in ("determine", "colere"):
        a, b = -10, 14
    elif expr == "choc":
        a, b = -14, -14
    else:
        a, b = 0, 0
    if mono:
        return (f'<path d="M{cx-105},{y+a} Q{cx-60},{y-22+b} {cx},{y+4+b} Q{cx+60},{y-22+b} {cx+105},{y+a}" '
                f'fill="none" stroke="#5A3F1E" stroke-width="20" stroke-linecap="round"/>')
    return (f'<path d="M{cx-100},{y+a} Q{cx-65},{y-16} {cx-30},{y+b}" fill="none" stroke="#6B4A22" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M{cx+100},{y+a} Q{cx+65},{y-16} {cx+30},{y+b}" fill="none" stroke="#6B4A22" stroke-width="13" stroke-linecap="round"/>')

def _mouth(cx, cy, expr, braces, parle=0.0, levre="#7A1E1E"):
    y = cy + 105
    if parle > 0.12:
        ry = 10 + 34 * min(parle, 1); rx = 44 - 8 * min(parle, 1)
        s = f'<ellipse cx="{cx}" cy="{y+8}" rx="{rx:.0f}" ry="{ry:.0f}" fill="{levre}" stroke="{K}" stroke-width="{SW}"/>'
        s += f'<ellipse cx="{cx}" cy="{y+8+ry*0.55:.0f}" rx="{rx*0.55:.0f}" ry="{ry*0.3:.0f}" fill="#E36A6A"/>'
        s += f'<path d="M{cx-rx+8:.0f},{y+8-ry*0.6:.0f} L{cx+rx-8:.0f},{y+8-ry*0.6:.0f}" stroke="#fff" stroke-width="{max(4, ry*0.35):.0f}" stroke-linecap="round"/>'
        if braces:
            s += f'<path d="M{cx-rx+10:.0f},{y+8-ry*0.6:.0f} L{cx+rx-10:.0f},{y+8-ry*0.6:.0f}" stroke="#8C96A3" stroke-width="4"/>'
        return s
    if expr in ("joie", "gene", "fier"):
        w = 62 if expr != "gene" else 52
        d = f"M{cx-w},{y-10} Q{cx},{y+62} {cx+w},{y-10} Z"
        s = f'<path d="{d}" fill="#7A1E1E" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        s += f'<path d="M{cx-w+8},{y-6} L{cx+w-8},{y-6} L{cx+w-18},{y+14} L{cx-w+18},{y+14} Z" fill="#fff"/>'
        if braces:
            s += f'<path d="M{cx-w+10},{y+4} L{cx+w-10},{y+4}" stroke="#9AA3AE" stroke-width="6"/>'
            for i in range(-3, 4):
                s += f'<rect x="{cx+i*15-5}" y="{y-2}" width="10" height="11" rx="2" fill="#C9D1DA" stroke="#6E7782" stroke-width="2"/>'
        if expr == "gene":
            s = s.replace(f"Q{cx},{y+62}", f"Q{cx+10},{y+48}")
        return s
    if expr in ("choc", "peur"):
        s = f'<ellipse cx="{cx}" cy="{y+12}" rx="34" ry="42" fill="#7A1E1E" stroke="{K}" stroke-width="{SW}"/>'
        if braces:
            s += f'<path d="M{cx-26},{y-12} L{cx+26},{y-12}" stroke="#9AA3AE" stroke-width="6"/>'
        return s
    if expr == "triste":
        return f'<path d="M{cx-45},{y+20} Q{cx},{y-14} {cx+45},{y+20}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'
    if expr in ("determine", "colere"):
        s = f'<path d="M{cx-48},{y} L{cx+48},{y} L{cx+40},{y+26} L{cx-40},{y+26} Z" fill="#fff" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        if braces:
            s += f'<path d="M{cx-44},{y+13} L{cx+44},{y+13}" stroke="#9AA3AE" stroke-width="6"/>'
            for i in range(-2, 3):
                s += f'<rect x="{cx+i*17-5}" y="{y+7}" width="10" height="11" rx="2" fill="#C9D1DA" stroke="#6E7782" stroke-width="2"/>'
        return s
    return f'<path d="M{cx-40},{y+5} Q{cx},{y+25} {cx+40},{y+5}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>'

def _hair_max(cx, cy, style):
    if style == "gras":
        col, dark = "#B99A55", "#8C7238"
        top = (f'M{cx-160},{cy-20} C{cx-175},{cy-150} {cx-90},{cy-215} {cx+5},{cy-212} '
               f'C{cx+110},{cy-210} {cx+178},{cy-140} {cx+160},{cy-20} ')
        # mèches grasses collées au front (pointes)
        pts = [(160, -20), (132, -70), (115, -110), (88, -78), (60, -112), (30, -76), (5, -114), (-25, -74), (-55, -112), (-82, -76), (-110, -110), (-130, -70), (-160, -20)]
        fr = " ".join(f"L{cx+x},{cy+y}" for x, y in pts)
        s = f'<path d="{top}{fr} Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
        s += f'<path d="M{cx-110},{cy-165} Q{cx-60},{cy-195} {cx-10},{cy-185}" stroke="#F3E6B8" stroke-width="10" fill="none" stroke-linecap="round" opacity=".85"/>'
        s += f'<path d="M{cx+40},{cy-180} Q{cx+80},{cy-178} {cx+110},{cy-150}" stroke="#F3E6B8" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/>'
        for x, y in [(-60, -140), (20, -150), (90, -120)]:
            s += f'<path d="M{cx+x},{cy+y} q8,30 -4,60" stroke="{dark}" stroke-width="5" fill="none"/>'
        # épi (mèche rebelle)
        s += f'<path d="M{cx+10},{cy-205} q-10,-60 30,-70 q-20,30 -5,68" fill="{col}" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>'
        return s
    if style == "propre":
        col = "#D9B661"
        s = (f'<path d="M{cx-158},{cy-25} C{cx-175},{cy-160} {cx-80},{cy-222} {cx+10},{cy-218} C{cx+120},{cy-214} {cx+180},{cy-150} {cx+158},{cy-25} '
             f'Q{cx+120},{cy-120} {cx+40},{cy-115} Q{cx-60},{cy-140} {cx-158},{cy-25} Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        s += f'<path d="M{cx-90},{cy-180} Q{cx-30},{cy-205} {cx+40},{cy-195}" stroke="#F7E7B0" stroke-width="10" fill="none" stroke-linecap="round"/>'
        return s
    if style == "star":   # coupe de star (banane rock géante façon 1964, Jour 15)
        col = "#C99A3A"
        s = (f'<path d="M{cx-158},{cy-30} C{cx-175},{cy-190} {cx-80},{cy-300} {cx+40},{cy-360} '
             f'C{cx+160},{cy-410} {cx+290},{cy-360} {cx+250},{cy-270} C{cx+225},{cy-215} {cx+185},{cy-190} {cx+158},{cy-30} '
             f'Q{cx+150},{cy-120} {cx+90},{cy-135} Q{cx-20},{cy-150} {cx-158},{cy-30} Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
        for d, w in [(f'M{cx-80},{cy-220} Q{cx+40},{cy-350} {cx+210},{cy-340}', 12), (f'M{cx-40},{cy-180} Q{cx+70},{cy-290} {cx+200},{cy-280}', 8)]:
            s += f'<path d="{d}" stroke="#FFF0B8" stroke-width="{w}" fill="none" stroke-linecap="round" opacity=".9"/>'
        s += f'<path d="M{cx},{cy-170} Q{cx+90},{cy-250} {cx+230},{cy-250}" stroke="#8C6420" stroke-width="6" fill="none"/>'
        for dx, dy, r in [(250, -380, 22), (-40, -330, 16)]:
            x0, y0 = cx + dx, cy + dy
            s += (f'<path d="M{x0},{y0-r} L{x0+r*0.25:.0f},{y0-r*0.25:.0f} L{x0+r},{y0} L{x0+r*0.25:.0f},{y0+r*0.25:.0f} L{x0},{y0+r} '
                  f'L{x0-r*0.25:.0f},{y0+r*0.25:.0f} L{x0-r},{y0} L{x0-r*0.25:.0f},{y0-r*0.25:.0f} Z" fill="#FFF6A8" stroke="#1b1b1f" stroke-width="3"/>')
        return s
    # coiffé : banane / quiff
    col = "#D4AE55"
    s = (f'<path d="M{cx-158},{cy-30} C{cx-170},{cy-170} {cx-60},{cy-250} {cx+60},{cy-262} C{cx+150},{cy-268} {cx+190},{cy-190} {cx+158},{cy-30} '
         f'Q{cx+150},{cy-120} {cx+90},{cy-135} Q{cx-20},{cy-150} {cx-158},{cy-30} Z" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    s += f'<path d="M{cx-60},{cy-200} Q{cx+20},{cy-255} {cx+120},{cy-235}" stroke="#F7E7B0" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return s

def _hoodie(cx, cy, tenue):
    by = cy + 190
    if tenue == "chemise":
        col, col2 = "#2F6FD6", "#255AB0"
    elif tenue == "sweat_bleu":   # nouveau sweat (Jour 7)
        col, col2 = "#2A9D8F", "#1F7A70"
    elif tenue == "fluo":   # combinaison de ski vert fluo (Jour 24)
        col, col2 = "#B8F51F", "#8CC70F"
    else:
        col, col2 = "#E3B23C", "#C9962A"
    dc = (f'M{cx-305},{by+1100} L{cx-290},{by+130} Q{cx-280},{by+40} {cx-170},{by+10} L{cx+170},{by+10} '
          f'Q{cx+280},{by+40} {cx+290},{by+130} L{cx+305},{by+1100} Z')
    s = f'<path d="{dc}" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_corps(dc, cx, by)
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*215},{by+110} Q{cx+sx*245},{by+420} {cx+sx*222},{by+760}" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
        s += f'<path d="M{cx+sx*228},{by+690} Q{cx+sx*265},{by+700} {cx+sx*298},{by+690}" fill="none" stroke="{K}" stroke-width="6" opacity=".6"/>' 
    s += f'<path d="M{cx-200},{by+170} q30,60 10,140 M{cx+215},{by+190} q-25,70 -5,150" fill="none" stroke="{col2}" stroke-width="7" stroke-linecap="round"/>' 
    if tenue == "chemise":
        s += f'<path d="M{cx-60},{by+5} L{cx},{by+90} L{cx+60},{by+5}" fill="#fff" stroke="{K}" stroke-width="6"/>'
        s += f'<path d="M{cx},{by+90} L{cx},{by+420}" stroke="{col2}" stroke-width="6"/>'
        for i in range(3):
            s += f'<circle cx="{cx+16}" cy="{by+150+i*80}" r="8" fill="#fff" stroke="{K}" stroke-width="3"/>'
        return s
    if tenue == "fluo":
        s += f'<path d="M{cx-170},{by+12} Q{cx},{by+90} {cx+170},{by+12}" fill="{col2}" stroke="{K}" stroke-width="6"/>'
        s += f'<path d="M{cx},{by+60} L{cx},{by+700}" stroke="{K}" stroke-width="7"/>'
        for yy in (330, 380):
            s += f'<path d="M{cx-288},{by+yy} L{cx+288},{by+yy}" stroke="#F4F4F4" stroke-width="18" opacity=".9"/>'
        s += f'<path d="M{cx-288},{by+330} L{cx+288},{by+330} M{cx-288},{by+380} L{cx+288},{by+380}" stroke="#E8343A" stroke-width="5" stroke-dasharray="30 20"/>'
        return s
    # capuche + cordons + poche
    s += f'<path d="M{cx-170},{by+12} Q{cx},{by+120} {cx+170},{by+12}" fill="{col2}" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{cx-45},{by+70} l-8,120 M{cx+45},{by+70} l8,120" stroke="#F4F0E6" stroke-width="9" stroke-linecap="round"/>'
    s += f'<path d="M{cx-160},{by+520} L{cx+160},{by+520} L{cx+130},{by+660} L{cx-130},{by+660} Z" fill="{col2}" stroke="{K}" stroke-width="6"/>'
    if tenue == "sweat_tache":
        s += f'<path d="M{cx+95},{by+180} q30,-20 50,5 q20,25 -5,45 q-30,20 -50,-5 q-15,-25 5,-45 Z" fill="#C0392B" stroke="#8E2A20" stroke-width="3"/>'
        s += f'<circle cx="{cx+160}" cy="{by+235}" r="9" fill="#C0392B"/><circle cx="{cx+-90}" cy="{by+250}" r="14" fill="#9C7A3C" opacity=".55"/>'
    return s

def bras(cx, cy, cote, angle, col, geste="ouvert"):
    """Bras partant de l'épaule (cote = -1 gauche, 1 droite), angle en degrés (0 = vers le haut)."""
    sx, sy = cx + cote * 235, cy + 300
    a = math.radians(angle)
    ex, ey = sx + cote * 120 * math.sin(a), sy - 120 * math.cos(a)
    hx, hy = ex + cote * 110 * math.sin(a * 0.6), ey - 110 * math.cos(a * 0.6)
    s = f'<path d="M{sx},{sy} Q{ex},{ey} {hx:.0f},{hy:.0f}" fill="none" stroke="{K}" stroke-width="86" stroke-linecap="round"/>'
    s += f'<path d="M{sx},{sy} Q{ex},{ey} {hx:.0f},{hy:.0f}" fill="none" stroke="{col}" stroke-width="72" stroke-linecap="round"/>'
    s += f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="44" fill="#F6CFA8" stroke="{K}" stroke-width="{SW}"/>'
    if geste == "pouce":
        s += f'<rect x="{hx-14:.0f}" y="{hy-82:.0f}" width="28" height="50" rx="14" fill="#F6CFA8" stroke="{K}" stroke-width="6"/>'
    else:
        for k in (-1, 0, 1):
            s += f'<path d="M{hx+k*20:.0f},{hy-30:.0f} l{k*6},-30" stroke="{K}" stroke-width="22" stroke-linecap="round"/><path d="M{hx+k*20:.0f},{hy-30:.0f} l{k*6},-30" stroke="#F6CFA8" stroke-width="12" stroke-linecap="round"/>'
    return s

def max_(cx, cy, expr="gene", cheveux="gras", boutons=12, appareil=True, monosourcil=True, tenue="sweat_tache",
         odeur=True, sueur=False, larme=False, rouge=False, etiquette=False, brille=False, seed=3, parle=0.0, cligne=False, regard=0, bras_g=None, bras_d=None, geste="ouvert", t=0.0):
    s = _hoodie(cx, cy, tenue)
    s += f'<path d="M{cx-60},{cy+120} L{cx-62},{cy+215} Q{cx},{cy+245} {cx+62},{cy+215} L{cx+60},{cy+120} Z" fill="#E9B98E" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<path d="M{cx-58},{cy+150} Q{cx},{cy+200} {cx+58},{cy+150} L{cx+58},{cy+125} L{cx-58},{cy+125} Z" fill="#B5562E" opacity=".3"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*158}" cy="{cy+15}" rx="30" ry="42" fill="#F3C49C" stroke="{K}" stroke-width="{SW}"/>'
        s += f'<path d="M{cx+sx*150},{cy-5} q{sx*14},20 0,40" fill="none" stroke="#C9845E" stroke-width="6" stroke-linecap="round"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="158" ry="172" fill="#F6CFA8" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 158, 172)
    s += f'<ellipse cx="{cx-95}" cy="{cy+60}" rx="32" ry="18" fill="#F0A58A" opacity=".55"/><ellipse cx="{cx+95}" cy="{cy+60}" rx="32" ry="18" fill="#F0A58A" opacity=".55"/>'
    if rouge:   # visage rouge tomate (gommage trop fort)
        s += f'<ellipse cx="{cx}" cy="{cy+10}" rx="150" ry="160" fill="#E8463A" opacity=".42"/>'
    s += _pimples(boutons, seed, cx, cy)
    s += _eyes(cx, cy, expr, cligne=cligne, regard=regard)
    s += f'<ellipse cx="{cx}" cy="{cy+50}" rx="30" ry="26" fill="#EDAF86" stroke="{K}" stroke-width="6"/>'
    s += f'<ellipse cx="{cx-8}" cy="{cy+42}" rx="9" ry="6" fill="#FBE0C8"/>'
    s += _mouth(cx, cy, expr, appareil, parle)
    if brille:   # dents ultra-blanches (dentifrice blancheur) : halo + étincelles
        s += f'<ellipse cx="{cx}" cy="{cy+112}" rx="95" ry="55" fill="#FFFDE8" opacity=".45"/>'
        for dx, dy, r in [(-85, 80, 22), (90, 95, 26), (10, 160, 18), (-40, 150, 12)]:
            x0, y0 = cx + dx, cy + dy
            s += (f'<path d="M{x0},{y0-r} L{x0+r*0.25:.0f},{y0-r*0.25:.0f} L{x0+r},{y0} L{x0+r*0.25:.0f},{y0+r*0.25:.0f} L{x0},{y0+r} '
                  f'L{x0-r*0.25:.0f},{y0+r*0.25:.0f} L{x0-r},{y0} L{x0-r*0.25:.0f},{y0-r*0.25:.0f} Z" fill="#FFF6A8" stroke="#1b1b1f" stroke-width="3"/>')
    h = _hair_max(cx, cy, cheveux)
    s += h
    col_h = {"gras": "#B99A55", "propre": "#D9B661"}.get(cheveux, "#D4AE55")
    s += ombre_de(h, col_h, f'M{cx+20},{cy-300} Q{cx+150},{cy-200} {cx+120},{cy} L{cx+300},{cy} L{cx+300},{cy-300} Z', 0.2)
    s += ombre_de(h, col_h, f'M{cx-300},{cy-120} Q{cx},{cy-60} {cx+300},{cy-120} L{cx+300},{cy} L{cx-300},{cy} Z', 0.15)
    s += _brows(cx, cy, expr, monosourcil)
    if sueur:
        for x, y in [(130, -110), (150, -60)]:
            s += f'<path d="M{cx+x},{cy+y} q14,22 0,30 q-14,-8 0,-30 Z" fill="#7EC8F2" stroke="{K}" stroke-width="3"/>'
    if larme:
        for sx in (-1, 1):
            s += f'<path d="M{cx+sx*70},{cy+28} q-10,40 0,70 q14,-10 8,-40 Z" fill="#7EC8F2" stroke="#3E8FC4" stroke-width="3"/>'
    tcol = {"chemise": "#2F6FD6", "sweat_bleu": "#2A9D8F", "fluo": "#B8F51F"}.get(tenue, "#E3B23C")
    if etiquette:   # étiquette du prix oubliée, qui pend à l'épaule
        ex, ey = cx + 205, cy + 250
        s += f'<path d="M{ex},{ey} L{ex+30},{ey+70}" stroke="{K}" stroke-width="4"/>'
        s += f'<g transform="rotate(12 {ex+30} {ey+70})"><rect x="{ex-10}" y="{ey+70}" width="92" height="58" rx="8" fill="#fff" stroke="{K}" stroke-width="5"/>'
        s += f'<text x="{ex+36}" y="{ey+112}" text-anchor="middle" font-family="Anton" font-size="34" fill="#E8343A">20€</text></g>' 
    if bras_g is not None: s += bras(cx, cy, -1, bras_g, tcol, geste)
    if bras_d is not None: s += bras(cx, cy, 1, bras_d, tcol, geste)
    if odeur:
        for x in (-230, 210):
            w = 6 * math.sin(t * 5 + x)
            s += (f'<path d="M{cx+x+w:.0f},{cy+60} q-25,-30 0,-60 q25,-30 0,-60 q-25,-30 0,-60" fill="none" stroke="#7BB33C" stroke-width="9" stroke-linecap="round" opacity=".9"/>')
    return f'<g>{s}</g>'

def ines(cx, cy, expr="neutre", lunettes=False, parle=0.0, cligne=False, regard=0):
    """Inès, la fille qu'il veut inviter à la soirée de Noël."""
    col = "#4A2C1E"
    s = f'<path d="M{cx-175},{cy+330} Q{cx-200},{cy-40} {cx-150},{cy-120} L{cx+150},{cy-120} Q{cx+200},{cy-40} {cx+175},{cy+330} Z" fill="{col}" stroke="{K}" stroke-width="{SW}"/>'
    by = cy + 190
    s += (f'<path d="M{cx-285},{by+1100} L{cx-270},{by+130} Q{cx-260},{by+40} {cx-160},{by+10} L{cx+160},{by+10} '
          f'Q{cx+260},{by+40} {cx+270},{by+130} L{cx+285},{by+1100} Z" fill="#E4505F" stroke="{K}" stroke-width="{SW}"/>')
    s += ombre_de(s, "#E4505F", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z')
    s += f'<path d="M{cx-70},{by+8} Q{cx},{by+80} {cx+70},{by+8}" fill="#F6CFA8" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{cx-55},{cy+120} L{cx-55},{cy+205} Q{cx},{cy+230} {cx+55},{cy+205} L{cx+55},{cy+120} Z" fill="#EDBE95" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="148" ry="165" fill="#F8D4B2" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 148, 165)
    s += f'<ellipse cx="{cx-90}" cy="{cy+60}" rx="30" ry="16" fill="#F49A9A" opacity=".6"/><ellipse cx="{cx+90}" cy="{cy+60}" rx="30" ry="16" fill="#F49A9A" opacity=".6"/>'
    s += _eyes(cx, cy, {"neutre": "normal", "joie": "joie", "choc": "choc", "rire": "joie", "degout": "triste"}.get(expr, "normal"), cligne=cligne, regard=regard)
    for sx in (-1, 1):   # cils
        s += f'<path d="M{cx+sx*92},{cy-30} l{sx*18},-12 M{cx+sx*96},{cy-18} l{sx*20},-6" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    s += _brows(cx, cy, "triste" if expr == "degout" else "normal", False).replace("#6B4A22", "#3A2216").replace('stroke-width="13"', 'stroke-width="9"')
    s += f'<path d="M{cx-10},{cy+30} q-8,28 10,30" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    if parle > 0.12:
        s += _mouth(cx, cy - 8, "x", False, parle * 0.8, "#B3263A")
    elif expr in ("joie", "rire"):
        s += f'<path d="M{cx-45},{cy+100} Q{cx},{cy+150} {cx+45},{cy+100} Z" fill="#B3263A" stroke="{K}" stroke-width="6"/>'
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+115}" rx="22" ry="28" fill="#B3263A" stroke="{K}" stroke-width="6"/>'
    elif expr == "degout":
        s += f'<path d="M{cx-40},{cy+118} q20,-18 40,0 q20,18 40,0" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
    else:
        s += f'<path d="M{cx-35},{cy+105} Q{cx},{cy+125} {cx+35},{cy+105}" fill="none" stroke="#B3263A" stroke-width="9" stroke-linecap="round"/>'
    # frange + chignon
    s += (f'<path d="M{cx-152},{cy-10} C{cx-170},{cy-150} {cx-80},{cy-200} {cx},{cy-198} C{cx+90},{cy-200} {cx+170},{cy-150} {cx+152},{cy-10} '
          f'Q{cx+120},{cy-110} {cx+20},{cy-125} Q{cx-80},{cy-100} {cx-152},{cy-10} Z" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
    s += f'<circle cx="{cx+20}" cy="{cy-230}" r="62" fill="{col}" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<path d="M{cx-60},{cy-165} Q{cx},{cy-190} {cx+60},{cy-170}" stroke="#7A5038" stroke-width="8" fill="none" stroke-linecap="round"/>'
    for sx in (-1, 1):
        s += f'<circle cx="{cx+sx*152}" cy="{cy+55}" r="11" fill="#F2C230" stroke="{K}" stroke-width="3"/>'
    return f'<g>{s}</g>'

def mamie(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Mamie Jo, 78 ans : chignon gris, lunettes, gilet violet, collier de perles... et le mono-sourcil de famille."""
    by = cy + 190
    s = (f'<path d="M{cx-295},{by+1100} L{cx-280},{by+130} Q{cx-270},{by+40} {cx-165},{by+10} L{cx+165},{by+10} '
         f'Q{cx+270},{by+40} {cx+280},{by+130} L{cx+295},{by+1100} Z" fill="#8E5CC2" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>')
    s += ombre_de(s, "#8E5CC2", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z')
    s += f'<path d="M{cx-75},{by+5} L{cx},{by+150} L{cx+75},{by+5} Z" fill="#F4EBDD" stroke="{K}" stroke-width="6"/>'
    for i in range(4):
        s += f'<circle cx="{cx+18}" cy="{by+180+i*60}" r="10" fill="#F2C230" stroke="{K}" stroke-width="3"/>'
    s += f'<path d="M{cx-55},{cy+120} L{cx-55},{cy+205} Q{cx},{cy+225} {cx+55},{cy+205} L{cx+55},{cy+120} Z" fill="#EDBE95" stroke="{K}" stroke-width="{SW}"/>'
    for i in range(-4, 5):   # perles
        s += f'<circle cx="{cx+i*16}" cy="{by+18+abs(i)**1.6*3:.0f}" r="9" fill="#FFF8EE" stroke="#9A8F80" stroke-width="2"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*152}" cy="{cy+15}" rx="28" ry="40" fill="#F3C49C" stroke="{K}" stroke-width="{SW}"/>'
        s += f'<circle cx="{cx+sx*152}" cy="{cy+60}" r="12" fill="#FFF8EE" stroke="{K}" stroke-width="3"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="150" ry="165" fill="#F8D4B2" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 150, 165)
    s += f'<ellipse cx="{cx-95}" cy="{cy+60}" rx="32" ry="18" fill="#F49A9A" opacity=".7"/><ellipse cx="{cx+95}" cy="{cy+60}" rx="32" ry="18" fill="#F49A9A" opacity=".7"/>'
    for sx in (-1, 1):   # rides
        s += f'<path d="M{cx+sx*118},{cy-20} q{sx*14},10 {sx*4},24" fill="none" stroke="#C9967A" stroke-width="4"/>'
    s += _eyes(cx, cy, expr if expr in ("joie", "choc", "triste") else "normal", lunettes=True, cligne=cligne, regard=regard)
    s += f'<path d="M{cx-105},{cy-70} Q{cx-55},{cy-92} {cx},{cy-66} Q{cx+55},{cy-92} {cx+105},{cy-70}" fill="none" stroke="#9C9C9C" stroke-width="16" stroke-linecap="round"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+45}" rx="24" ry="22" fill="#EDAF86" stroke="{K}" stroke-width="6"/>'
    if parle > 0.12:
        s += _mouth(cx, cy - 6, "x", False, parle * 0.85, "#A3263A")
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+112}" rx="22" ry="28" fill="#A3263A" stroke="{K}" stroke-width="6"/>'
    else:
        s += f'<path d="M{cx-48},{cy+98} Q{cx},{cy+148} {cx+48},{cy+98} Z" fill="#A3263A" stroke="{K}" stroke-width="6"/>'
        s += f'<path d="M{cx-38},{cy+102} L{cx+38},{cy+102}" stroke="#fff" stroke-width="10"/>'
    # cheveux gris bouclés + chignon
    col = "#D8D8DC"
    s += f'<circle cx="{cx}" cy="{cy-225}" r="70" fill="{col}" stroke="{K}" stroke-width="{SW}"/>'
    s += (f'<path d="M{cx-158},{cy+10} C{cx-185},{cy-120} {cx-110},{cy-200} {cx},{cy-196} C{cx+110},{cy-200} {cx+185},{cy-120} {cx+158},{cy+10} '
          f'Q{cx+140},{cy-90} {cx+60},{cy-110} Q{cx},{cy-90} {cx-60},{cy-112} Q{cx-140},{cy-90} {cx-158},{cy+10} Z" fill="{col}" stroke="{K}" stroke-width="{SW}"/>')
    for x, y in [(-100, -140), (-40, -165), (30, -168), (95, -140), (-130, -60), (130, -60)]:
        s += f'<path d="M{cx+x-18},{cy+y} q18,-22 36,0" fill="none" stroke="#A9A9B0" stroke-width="5"/>'
    return f'<g>{s}</g>'

def momo(cx, cy, expr="joie", parle=0.0, cligne=False, regard=0):
    """Momo, le coiffeur à 15 € : crâne chauve et brillant, grosse moustache, tunique blanche, peigne et ciseaux."""
    by = cy + 190
    d = (f'M{cx-300},{by+1100} L{cx-285},{by+130} Q{cx-275},{by+40} {cx-170},{by+10} L{cx+170},{by+10} '
         f'Q{cx+275},{by+40} {cx+285},{by+130} L{cx+300},{by+1100} Z')
    s = f'<path d="{d}" fill="#F4F4F0" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_de(s, "#F4F4F0", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', 0.14)
    # col mao + boutons pression + poche avec peigne et ciseaux
    s += f'<path d="M{cx-70},{by+5} Q{cx},{by+40} {cx+70},{by+5} L{cx+62},{by+40} Q{cx},{by+70} {cx-62},{by+40} Z" fill="#E2E2DC" stroke="{K}" stroke-width="5"/>'
    for i in range(4):
        s += f'<circle cx="{cx+95}" cy="{by+120+i*70}" r="9" fill="#9AA3AE" stroke="{K}" stroke-width="3"/>'
    s += f'<rect x="{cx-200}" y="{by+150}" width="110" height="120" rx="8" fill="#E2E2DC" stroke="{K}" stroke-width="5"/>'
    s += f'<rect x="{cx-185}" y="{by+100}" width="16" height="80" rx="4" fill="#2B2B33" stroke="{K}" stroke-width="3"/>'
    for k in range(5):
        s += f'<path d="M{cx-169},{by+108+k*14} l14,0" stroke="#2B2B33" stroke-width="5"/>'
    s += f'<circle cx="{cx-135}" cy="{by+118}" r="14" fill="none" stroke="#9AA3AE" stroke-width="7"/><circle cx="{cx-112}" cy="{by+118}" r="14" fill="none" stroke="#9AA3AE" stroke-width="7"/>'
    s += f'<path d="M{cx-130},{by+130} L{cx-110},{by+190} M{cx-117},{by+130} L{cx-133},{by+190}" stroke="#C9D1DA" stroke-width="8" stroke-linecap="round"/>'
    # cou
    s += f'<path d="M{cx-60},{cy+120} L{cx-60},{cy+205} Q{cx},{cy+230} {cx+60},{cy+205} L{cx+60},{cy+120} Z" fill="#C98E62" stroke="{K}" stroke-width="{SW}"/>'
    # oreilles
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*156}" cy="{cy+15}" rx="30" ry="42" fill="#D9A274" stroke="{K}" stroke-width="{SW}"/>'
    s += f'<ellipse cx="{cx}" cy="{cy}" rx="156" ry="170" fill="#DCA77A" stroke="{K}" stroke-width="{SW}"/>'
    s += ombre_tete(cx, cy, 156, 170, frange=False)
    # crâne brillant
    s += f'<ellipse cx="{cx-50}" cy="{cy-120}" rx="55" ry="22" fill="#fff" opacity=".55" transform="rotate(-18 {cx-50} {cy-120})"/>'
    s += f'<circle cx="{cx+20}" cy="{cy-145}" r="9" fill="#fff" opacity=".7"/>'
    # couronne de cheveux sur les côtés (gris-noir)
    for sx in (-1, 1):
        s += (f'<path d="M{cx+sx*150},{cy-70} Q{cx+sx*185},{cy-20} {cx+sx*165},{cy+40} Q{cx+sx*150},{cy-10} {cx+sx*128},{cy-30} Z" '
              f'fill="#3A3A40" stroke="{K}" stroke-width="5"/>')
    s += f'<ellipse cx="{cx-95}" cy="{cy+55}" rx="30" ry="16" fill="#E0805E" opacity=".5"/><ellipse cx="{cx+95}" cy="{cy+55}" rx="30" ry="16" fill="#E0805E" opacity=".5"/>'
    s += _eyes(cx, cy, expr if expr in ("joie", "choc", "triste") else "normal", cligne=cligne, regard=regard, iris="#3A2A1A")
    # gros sourcils noirs
    for sx in (-1, 1):
        lift = -12 if expr == "choc" else 0
        s += f'<path d="M{cx+sx*25},{cy-62+lift} Q{cx+sx*65},{cy-88+lift} {cx+sx*110},{cy-66+lift}" fill="none" stroke="#222" stroke-width="18" stroke-linecap="round"/>'
    s += f'<ellipse cx="{cx}" cy="{cy+45}" rx="34" ry="30" fill="#C98E62" stroke="{K}" stroke-width="6"/>'
    # bouche (sous la moustache)
    if parle > 0.12:
        h = 14 + parle * 34
        s += f'<ellipse cx="{cx}" cy="{cy+118}" rx="{36+parle*8:.0f}" ry="{h/2+6:.0f}" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    elif expr == "choc":
        s += f'<ellipse cx="{cx}" cy="{cy+120}" rx="22" ry="26" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    else:
        s += f'<path d="M{cx-48},{cy+108} Q{cx},{cy+150} {cx+48},{cy+108} Z" fill="#7A1E1E" stroke="{K}" stroke-width="6"/>'
    # grosse moustache en guidon
    s += (f'<path d="M{cx},{cy+78} Q{cx-60},{cy+62} {cx-110},{cy+92} Q{cx-150},{cy+100} {cx-160},{cy+70} Q{cx-150},{cy+118} {cx-95},{cy+112} '
          f'Q{cx-40},{cy+108} {cx},{cy+96} Q{cx+40},{cy+108} {cx+95},{cy+112} Q{cx+150},{cy+118} {cx+160},{cy+70} Q{cx+150},{cy+100} {cx+110},{cy+92} '
          f'Q{cx+60},{cy+62} {cx},{cy+78} Z" fill="#222" stroke="{K}" stroke-width="5"/>')
    s += f'<path d="M{cx-80},{cy+84} Q{cx-50},{cy+78} {cx-20},{cy+86}" stroke="#666" stroke-width="5" fill="none"/>'
    return f'<g>{s}</g>'

def kylian(cx, cy, expr="frime", parle=0.0, cligne=False, regard=0):
    """Kylian, le beau gosse du lycée (rival, Jour 14) : brushing brun parfait, mâchoire carrée, veste en cuir noire, t-shirt blanc, sourire en coin."""
    by = cy + 190
    d = (f'M{cx-310},{by+1100} L{cx-295},{by+130} Q{cx-285},{by+40} {cx-175},{by+10} L{cx+175},{by+10} '
         f'Q{cx+285},{by+40} {cx+295},{by+130} L{cx+310},{by+1100} Z')
    s = f'<path d="{d}" fill="#26262C" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_de(s, "#26262C", f'M{cx+60},{by-20} Q{cx+150},{by+200} {cx+110},{by+1200} L{cx+400},{by+1200} L{cx+400},{by-20} Z', 0.25)
    # t-shirt blanc + revers de la veste + reflets cuir
    s += f'<path d="M{cx-95},{by+8} L{cx+95},{by+8} L{cx+80},{by+1100} L{cx-80},{by+1100} Z" fill="#FAFAF7" stroke="{K}" stroke-width="6"/>'
    s += f'<path d="M{cx-60},{by+8} Q{cx},{by+55} {cx+60},{by+8}" fill="#E9E2D4" stroke="{K}" stroke-width="5"/>'
    for sx in (-1, 1):
        s += f'<path d="M{cx+sx*95},{by+8} L{cx+sx*175},{by+12} L{cx+sx*120},{by+260} L{cx+sx*92},{by+420} Z" fill="#33333B" stroke="{K}" stroke-width="6"/>'
        s += f'<path d="M{cx+sx*210},{by+150} Q{cx+sx*232},{by+400} {cx+sx*218},{by+700}" stroke="#5A5A66" stroke-width="10" fill="none" stroke-linecap="round" opacity=".7"/>'
    s += f'<path d="M{cx+120},{by+300} L{cx+120},{by+620}" stroke="#B9B9C4" stroke-width="5"/>'   # fermeture éclair
    # cou
    s += f'<path d="M{cx-62},{cy+120} L{cx-62},{cy+205} Q{cx},{cy+232} {cx+62},{cy+205} L{cx+62},{cy+120} Z" fill="#D9A27A" stroke="{K}" stroke-width="{SW}"/>'
    for sx in (-1, 1):
        s += f'<ellipse cx="{cx+sx*152}" cy="{cy+15}" rx="28" ry="40" fill="#DDA67E" stroke="{K}" stroke-width="{SW}"/>'
    # visage à mâchoire carrée
    face = (f'M{cx-150},{cy-40} C{cx-150},{cy-170} {cx-80},{cy-170} {cx},{cy-170} C{cx+80},{cy-170} {cx+150},{cy-170} {cx+150},{cy-40} '
            f'L{cx+140},{cy+95} Q{cx+120},{cy+160} {cx+55},{cy+172} L{cx-55},{cy+172} Q{cx-120},{cy+160} {cx-140},{cy+95} Z')
    s += f'<path d="{face}" fill="#E8B48A" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += ombre_tete(cx, cy, 150, 168)
    s += f'<path d="M{cx-120},{cy+120} Q{cx},{cy+190} {cx+120},{cy+120}" fill="none" stroke="#B57E58" stroke-width="5" opacity=".5"/>'  # barbe de 3 jours
    s += _eyes(cx, cy, {"frime": "normal", "joie": "joie", "choc": "choc", "peur": "peur", "colere": "normal"}.get(expr, "normal"), cligne=cligne, regard=regard, iris="#2E8B57")
    # sourcils épais et nets (un relevé quand il frime)
    for sx in (-1, 1):
        lift = -14 if (expr == "frime" and sx == 1) or expr == "choc" else 0
        tilt = 10 if expr == "colere" else 0
        s += f'<path d="M{cx+sx*28},{cy-60+lift+tilt} Q{cx+sx*65},{cy-82+lift} {cx+sx*108},{cy-68+lift}" fill="none" stroke="#2A1A12" stroke-width="15" stroke-linecap="round"/>'
    s += f'<path d="M{cx-6},{cy+20} q-10,30 12,32" fill="none" stroke="{K}" stroke-width="5" stroke-linecap="round"/>'
    if parle > 0.12:
        s += _mouth(cx, cy - 6, "x", False, parle * 0.85, "#8E2A2A")
    elif expr == "choc" or expr == "peur":
        s += f'<ellipse cx="{cx}" cy="{cy+115}" rx="24" ry="30" fill="#8E2A2A" stroke="{K}" stroke-width="6"/>'
    elif expr == "joie":
        s += f'<path d="M{cx-50},{cy+98} Q{cx},{cy+150} {cx+50},{cy+98} Z" fill="#8E2A2A" stroke="{K}" stroke-width="6"/><path d="M{cx-40},{cy+102} L{cx+40},{cy+102}" stroke="#fff" stroke-width="10"/>'
    else:   # sourire en coin
        s += f'<path d="M{cx-40},{cy+112} Q{cx+10},{cy+128} {cx+52},{cy+96}" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
    # brushing brun parfait avec grande mèche
    col = "#3B2416"
    hair = (f'M{cx-155},{cy-30} C{cx-180},{cy-170} {cx-100},{cy-250} {cx},{cy-255} C{cx+90},{cy-262} {cx+200},{cy-220} {cx+175},{cy-120} '
            f'Q{cx+165},{cy-70} {cx+152},{cy-30} Q{cx+140},{cy-120} {cx+60},{cy-130} Q{cx+120},{cy-150} {cx+40},{cy-160} '
            f'Q{cx-60},{cy-150} {cx-120},{cy-110} Q{cx-140},{cy-80} {cx-155},{cy-30} Z')
    s += f'<path d="{hair}" fill="{col}" stroke="{K}" stroke-width="{SW}" stroke-linejoin="round"/>'
    s += f'<path d="M{cx-80},{cy-200} Q{cx+10},{cy-245} {cx+120},{cy-205}" stroke="#7A5238" stroke-width="10" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M{cx-40},{cy-175} Q{cx+40},{cy-210} {cx+130},{cy-170}" stroke="#5E3C26" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # étincelle « beau gosse »
    x0, y0, r = cx + 205, cy - 200, 26
    s += (f'<path d="M{x0},{y0-r} L{x0+r*0.25:.0f},{y0-r*0.25:.0f} L{x0+r},{y0} L{x0+r*0.25:.0f},{y0+r*0.25:.0f} L{x0},{y0+r} '
          f'L{x0-r*0.25:.0f},{y0+r*0.25:.0f} L{x0-r},{y0} L{x0-r*0.25:.0f},{y0-r*0.25:.0f} Z" fill="#FFF6A8" stroke="{K}" stroke-width="3"/>')
    return f'<g>{s}</g>'
