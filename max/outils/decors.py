# Décors SVG (1080x1920) + mise en page HTML des plans de « 30 jours pour Max ».
import os, math
K = "#1b1b1f"
FONTS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "fonts"))

def chambre(nuit=True):
    mur, mur2 = ("#2B3A6B", "#24315C") if nuit else ("#7FA7D9", "#6E95C8")
    s = f'<rect width="1080" height="1920" fill="{mur}"/>'
    for i in range(0, 1080, 90):
        s += f'<rect x="{i}" y="0" width="45" height="1300" fill="{mur2}"/>'
    # fenêtre avec lune
    s += f'<rect x="690" y="330" width="300" height="330" rx="10" fill="#101A3A" stroke="{K}" stroke-width="10"/>'
    s += f'<circle cx="900" cy="410" r="45" fill="#F7E7A1"/><circle cx="880" cy="400" r="40" fill="#101A3A"/>'
    for x, y in [(740, 380), (780, 560), (950, 600), (820, 450)]:
        s += f'<circle cx="{x}" cy="{y}" r="5" fill="#fff"/>'
    s += f'<path d="M840,330 L840,660 M690,495 L990,495" stroke="{K}" stroke-width="10"/>'
    # posters
    s += f'<rect x="70" y="360" width="200" height="270" rx="6" fill="#E85D3F" stroke="{K}" stroke-width="8" transform="rotate(-6 170 495)"/>'
    s += f'<text x="170" y="510" font-family="Anton" font-size="62" fill="#fff" text-anchor="middle" transform="rotate(-6 170 495)">GG</text>'
    s += f'<rect x="300" y="330" width="170" height="210" rx="6" fill="#F2C230" stroke="{K}" stroke-width="8" transform="rotate(4 385 435)"/>'
    s += f'<path d="M350,470 l35,-70 l35,70 Z" fill="#2B3A6B" transform="rotate(4 385 435)"/>'
    # calendrier
    s += f'<rect x="520" y="560" width="130" height="150" rx="8" fill="#fff" stroke="{K}" stroke-width="7"/>'
    s += f'<rect x="520" y="560" width="130" height="40" rx="8" fill="#E04848" stroke="{K}" stroke-width="7"/>'
    s += f'<text x="585" y="680" font-family="Anton" font-size="70" fill="{K}" text-anchor="middle">30</text>'
    # sol
    s += f'<rect x="0" y="1300" width="1080" height="620" fill="#8A6A4F"/>'
    for y in range(1340, 1920, 70):
        s += f'<path d="M0,{y} L1080,{y}" stroke="#76583F" stroke-width="5"/>'
    s += f'<path d="M0,1300 L1080,1300" stroke="{K}" stroke-width="10"/>'
    # cartons de pizza + chaussettes
    s += f'<g transform="translate(60,1560) rotate(-8)"><rect width="230" height="40" fill="#D9A55B" stroke="{K}" stroke-width="7"/><rect y="-38" width="230" height="40" fill="#E2B46C" stroke="{K}" stroke-width="7"/><text x="115" y="-8" font-family="Anton" font-size="26" fill="#B33" text-anchor="middle">PIZZA</text></g>'
    s += f'<g transform="translate(800,1640) rotate(10)"><path d="M0,0 l60,0 l0,70 l40,0 l0,40 l-100,0 Z" fill="#F4F4F4" stroke="{K}" stroke-width="6"/><circle cx="85" cy="95" r="9" fill="#C9B9A0"/></g>'
    s += f'<path d="M840,1610 q-20,-40 0,-80 q20,-40 0,-80" fill="none" stroke="#7BB33C" stroke-width="9" stroke-linecap="round"/>'
    return s

def lycee():
    s = f'<rect width="1080" height="1920" fill="#E9E4D6"/>'
    s += f'<rect x="0" y="0" width="1080" height="180" fill="#D3CCBA"/>'
    for i in range(6):
        x = 20 + i * 180
        s += f'<rect x="{x}" y="380" width="160" height="900" rx="6" fill="#4C7CC4" stroke="{K}" stroke-width="8"/>'
        for j in range(4):
            s += f'<rect x="{x+50}" y="{420+j*22}" width="60" height="8" rx="3" fill="#2F5A9A"/>'
        s += f'<rect x="{x+120}" y="760" width="16" height="60" rx="5" fill="#C9D1DA" stroke="{K}" stroke-width="4"/>'
    s += f'<rect x="0" y="1280" width="1080" height="640" fill="#BFB7A3"/>'
    for i in range(-2, 12):
        s += f'<path d="M{i*120},1280 L{i*120-200},1920" stroke="#AAA28C" stroke-width="5"/>'
    s += f'<path d="M0,1280 L1080,1280" stroke="{K}" stroke-width="10"/>'
    # guirlande de Noël
    s += f'<path d="M0,250 Q270,330 540,250 T1080,250" fill="none" stroke="#2E8B57" stroke-width="16"/>'
    cols = ["#E04848", "#F2C230", "#4C7CC4", "#fff"]
    for i in range(12):
        x = 45 + i * 90
        y = 250 + 70 * (1 - ((x % 540) / 270 - 1) ** 2) * (1 if (x // 540) % 2 == 0 else 1)
        s += f'<circle cx="{x}" cy="{y+18:.0f}" r="14" fill="{cols[i%4]}" stroke="{K}" stroke-width="4"/>'
    return s

def rayons(c1="#5B2A86", c2="#3A1A5C"):
    import math
    s = f'<rect width="1080" height="1920" fill="{c2}"/>'
    for i in range(0, 360, 20):
        a, b = math.radians(i), math.radians(i + 10)
        s += f'<path d="M540,960 L{540+2000*math.cos(a):.0f},{960+2000*math.sin(a):.0f} L{540+2000*math.cos(b):.0f},{960+2000*math.sin(b):.0f} Z" fill="{c1}"/>'
    return s

CSS = f"""
@font-face{{font-family:Anton;src:url('file://{FONTS}/Anton-Regular.ttf')}}
@font-face{{font-family:Nunito;src:url('file://{FONTS}/Nunito.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:#111}}
svg.bg{{position:absolute;left:0;top:0}}
.titre{{position:absolute;left:40px;right:40px;top:250px;text-align:center;font-family:Anton;font-size:142px;line-height:1.02;
 color:#fff;-webkit-text-stroke:16px {K};paint-order:stroke fill;text-transform:uppercase;letter-spacing:1px;text-shadow:0 10px 0 rgba(0,0,0,.35)}}
.titre .r{{color:#E8343A}} .titre .j{{color:#F7C52B}}
.bandeau{{position:absolute;left:50%;transform:translateX(-50%);top:168px;background:#F7C52B;border:7px solid {K};border-radius:10px;
 font-family:Anton;font-size:50px;padding:4px 30px;color:{K};white-space:nowrap}}
.pill{{position:absolute;left:60px;right:60px;bottom:300px;height:104px;border-radius:52px;background:#16161c;border:6px solid #F7C52B;
 color:#fff;font-family:Anton;font-size:50px;display:flex;align-items:center;justify-content:center;letter-spacing:1px}}
.hud{{position:absolute;left:40px;right:40px;bottom:428px;display:flex;gap:18px;justify-content:center}}
.chip{{background:#fff;border:6px solid {K};border-radius:22px;padding:6px 22px;font-family:Anton;font-size:52px;color:{K};white-space:nowrap}}
.chip.argent{{background:#7CD67A}} .chip.beaute{{background:#FFD9E6}} .chip.j{{background:#F7C52B}}
.bulles{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:0}}
.bulle{{background:#fff;color:#111;font-family:Nunito;font-weight:900;font-size:66px;padding:8px 28px;border-radius:22px;text-align:center;line-height:1.15;margin-top:-6px;box-shadow:0 6px 0 rgba(0,0,0,.25)}}
.bulle.s{{font-size:54px}} .bulle.noir{{background:#16161c;color:#fff}} .bulle.rouge{{background:#E8343A;color:#fff}}
.carte{{position:absolute;left:60px;right:60px;background:#16161c;border:7px solid #F7C52B;border-radius:34px;padding:30px 36px;color:#fff;font-family:Nunito;font-weight:900}}
.ligne{{display:flex;align-items:center;gap:24px;font-size:56px;margin:16px 0}}
.tag{{font-family:Anton;background:#F7C52B;color:{K};border-radius:14px;padding:2px 18px;font-size:54px;white-space:nowrap}}
.tag.v{{background:#7CD67A}} .tag.r{{background:#E8343A;color:#fff}}
.sous{{font-size:40px;color:#C9C9D6;font-weight:700}}
"""

def page(svg, titre=None, bandeau=None, pill=None, hud=None, bulles=None, bulles_top=760, extra=""):
    h = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
    h += f'<svg class="bg" width="1080" height="1920" viewBox="0 0 1080 1920">{svg}</svg>'
    if bandeau: h += f'<div class="bandeau">★ {bandeau} ★</div>'
    if titre: h += f'<div class="titre">{titre}</div>'
    if bulles:
        h += f'<div class="bulles" style="top:{bulles_top}px">' + "".join(
            f'<div class="bulle {c}">{t}</div>' for t, c in bulles) + '</div>'
    if hud:
        jour, argent, beaute = hud
        h += (f'<div class="hud"><div class="chip j">J-{30-jour+1}</div><div class="chip argent">💰 {argent} €</div>'
              f'<div class="chip beaute">✨ {beaute}/100</div></div>')
    if pill: h += f'<div class="pill">{pill}</div>'
    h += extra + '</body></html>'
    return h

def salon():
    s = f'<rect width="1080" height="1920" fill="#E9B7A0"/>'
    for i in range(0, 1080, 120):
        for j in range(0, 1300, 120):
            s += f'<circle cx="{i+60}" cy="{j+60}" r="14" fill="#DFA38A"/>'
    # cadres photo
    s += f'<rect x="90" y="420" width="220" height="260" rx="8" fill="#F5E6C8" stroke="#8A5A2B" stroke-width="16"/><circle cx="200" cy="530" r="55" fill="#F6CFA8" stroke="{K}" stroke-width="5"/><path d="M150,500 q50,-50 100,0" fill="#B99A55" stroke="{K}" stroke-width="5"/>'
    s += f'<rect x="770" y="380" width="220" height="190" rx="8" fill="#BFD8F0" stroke="#8A5A2B" stroke-width="16"/><path d="M790,550 l50,-70 l40,40 l40,-60 l60,90 Z" fill="#6AA35A"/>'
    # lampe
    s += f'<path d="M880,780 L960,780 L990,880 L850,880 Z" fill="#F7E7A1" stroke="{K}" stroke-width="7"/><rect x="912" y="880" width="16" height="300" fill="#8A5A2B"/>'
    # canapé
    s += f'<rect x="0" y="1150" width="1080" height="260" rx="40" fill="#5E8C6A" stroke="{K}" stroke-width="10"/>'
    s += f'<rect x="-40" y="1050" width="1160" height="140" rx="50" fill="#6FA07C" stroke="{K}" stroke-width="10"/>'
    s += f'<rect x="0" y="1400" width="1080" height="520" fill="#9C6B45"/><path d="M0,1400 L1080,1400" stroke="{K}" stroke-width="10"/>'
    # tapis
    s += f'<ellipse cx="540" cy="1700" rx="460" ry="120" fill="#C4485A" stroke="{K}" stroke-width="8"/>'
    return s

# ============================================================== DÉCORS V2 (perspective, lumière, détails)
VP = (540, 860)   # point de fuite

def _defs(extra=""):
    return ('<defs>'
            '<radialGradient id="vign" cx="50%" cy="45%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity=".45"/></radialGradient>'
            + extra + '</defs>')

def _sol_planches(y0, col1, col2, n=14):
    s = f'<rect x="0" y="{y0}" width="1080" height="{1920-y0}" fill="{col1}"/>'
    for i in range(-n, n + 1):
        x = 540 + i * 120
        s += f'<path d="M{540 + (x-540)*0.35:.0f},{y0} L{540 + (x-540)*3:.0f},1920" stroke="{col2}" stroke-width="5"/>'
    for k, y in enumerate([y0 + 40, y0 + 110, y0 + 220, y0 + 380, y0 + 620]):
        s += f'<path d="M0,{y} L1080,{y}" stroke="{col2}" stroke-width="3" opacity=".6"/>'
    return s

def chambre2(nuit=True):
    s = _defs('<linearGradient id="murC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E3F78"/><stop offset="1" stop-color="#1F2A52"/></linearGradient>'
              '<radialGradient id="ecran" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#5FE0FF" stop-opacity=".55"/><stop offset="1" stop-color="#5FE0FF" stop-opacity="0"/></radialGradient>'
              '<radialGradient id="lune" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF6C8" stop-opacity=".5"/><stop offset="1" stop-color="#FFF6C8" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="ciel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1433"/><stop offset="1" stop-color="#263A7A"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murC)"/>'
    # murs latéraux en perspective
    s += f'<path d="M0,0 L150,150 L150,1230 L0,1420 Z" fill="#1A2448"/><path d="M1080,0 L930,150 L930,1230 L1080,1420 Z" fill="#1A2448"/>'
    s += f'<path d="M150,150 L930,150" stroke="#141C3A" stroke-width="6"/>'
    # bande LED violette au plafond
    s += f'<path d="M0,40 L150,180 L930,180 L1080,40" fill="none" stroke="#C86BFF" stroke-width="10" opacity=".9"/>'
    s += f'<path d="M0,40 L150,180 L930,180 L1080,40" fill="none" stroke="#C86BFF" stroke-width="40" opacity=".18"/>'
    # papier peint : rayures discrètes
    for x in range(150, 930, 60):
        s += f'<rect x="{x}" y="150" width="28" height="1080" fill="#fff" opacity=".025"/>'
    # fenêtre + lune + rideaux
    s += '<rect x="610" y="300" width="270" height="330" rx="8" fill="url(#ciel)" stroke="#111" stroke-width="10"/>'
    s += '<circle cx="800" cy="390" r="120" fill="url(#lune)"/><circle cx="800" cy="390" r="42" fill="#FFF3B8"/><circle cx="782" cy="378" r="38" fill="#18245A"/>'
    for x, y in [(650, 350), (690, 560), (850, 560), (720, 420), (860, 470)]:
        s += f'<circle cx="{x}" cy="{y}" r="4" fill="#fff"/>'
    s += '<path d="M745,300 L745,630 M610,465 L880,465" stroke="#111" stroke-width="9"/>'
    s += '<path d="M585,280 Q620,450 595,660 L640,660 Q660,450 640,280 Z" fill="#8E3B46" stroke="#111" stroke-width="6"/>'
    s += '<path d="M905,280 Q870,450 895,660 L850,660 Q830,450 850,280 Z" fill="#8E3B46" stroke="#111" stroke-width="6"/>'
    s += '<rect x="570" y="268" width="350" height="18" rx="9" fill="#5A3A22" stroke="#111" stroke-width="5"/>'
    # étagère avec trophée, figurines, manette
    s += '<rect x="190" y="560" width="300" height="22" fill="#6B4A2E" stroke="#111" stroke-width="6"/>'
    s += '<path d="M220,560 l0,-60 l40,0 l0,60 Z" fill="#E85D3F" stroke="#111" stroke-width="5"/><path d="M275,560 l0,-80 l30,0 l0,80 Z" fill="#4C7CC4" stroke="#111" stroke-width="5"/>'
    s += '<path d="M330,560 l10,-40 l30,0 l10,40 Z M345,520 q0,-40 20,-40 q20,0 20,40" fill="#F2C230" stroke="#111" stroke-width="5"/>'
    s += '<rect x="410" y="525" width="60" height="35" rx="16" fill="#2B2B33" stroke="#111" stroke-width="5"/>'
    # posters
    s += '<g transform="rotate(-5 260 370)"><rect x="180" y="250" width="170" height="230" rx="6" fill="#E85D3F" stroke="#111" stroke-width="8"/><text x="265" y="390" font-family="Anton" font-size="70" fill="#fff" text-anchor="middle">GG</text><path d="M200,440 l130,0" stroke="#fff" stroke-width="6"/></g>'
    s += '<g transform="rotate(4 445 360)"><rect x="380" y="270" width="140" height="180" rx="6" fill="#F2C230" stroke="#111" stroke-width="8"/><path d="M415,420 l35,-80 l35,80 Z" fill="#2E3F78"/></g>'
    # calendrier
    s += '<rect x="400" y="620" width="120" height="140" rx="8" fill="#fff" stroke="#111" stroke-width="7"/><rect x="400" y="620" width="120" height="38" rx="8" fill="#E04848" stroke="#111" stroke-width="7"/><text x="460" y="740" font-family="Anton" font-size="66" fill="#111" text-anchor="middle">30</text>'
    # bureau + écran gaming qui éclaire
    s += '<circle cx="880" cy="900" r="330" fill="url(#ecran)"/>'
    s += '<rect x="700" y="760" width="300" height="190" rx="12" fill="#111" stroke="#111" stroke-width="8"/><rect x="714" y="774" width="272" height="160" rx="6" fill="#3FC7F0"/>'
    s += '<path d="M730,900 l50,-50 l40,30 l60,-70 l90,90" fill="none" stroke="#fff" stroke-width="6" opacity=".7"/><rect x="835" y="950" width="30" height="50" fill="#222"/>'
    s += '<rect x="640" y="995" width="440" height="30" fill="#5A3A22" stroke="#111" stroke-width="7"/>'
    # lit à gauche (couverture froissée)
    s += '<path d="M0,1010 L330,1010 Q360,1010 360,1040 L360,1250 L0,1250 Z" fill="#3C5BA8" stroke="#111" stroke-width="8"/>'
    s += '<path d="M0,1060 Q120,1020 200,1080 Q260,1120 360,1080" fill="none" stroke="#2C4588" stroke-width="10"/>'
    s += '<rect x="20" y="960" width="170" height="70" rx="30" fill="#F4F0E6" stroke="#111" stroke-width="7"/>'
    # sol en perspective
    s += _sol_planches(1230, "#7A5636", "#5E4128")
    s += '<path d="M0,1230 L1080,1230" stroke="#111" stroke-width="8"/>'
    # rayon de lune au sol
    s += '<path d="M610,630 L880,630 L1000,1700 L420,1700 Z" fill="#FFF6C8" opacity=".05"/>'
    # bazar au sol
    s += '<g transform="translate(60,1560) rotate(-8)"><rect width="240" height="40" fill="#D9A55B" stroke="#111" stroke-width="7"/><rect y="-38" width="240" height="40" fill="#E2B46C" stroke="#111" stroke-width="7"/><text x="120" y="-8" font-family="Anton" font-size="26" fill="#B33" text-anchor="middle">PIZZA</text></g>'
    s += '<g transform="translate(820,1620) rotate(14)"><rect width="46" height="80" rx="8" fill="#3EB15B" stroke="#111" stroke-width="6"/><rect y="16" width="46" height="16" fill="#fff"/></g>'
    s += '<g transform="translate(900,1700) rotate(-70)"><rect width="46" height="80" rx="8" fill="#E04848" stroke="#111" stroke-width="6"/></g>'
    s += '<path d="M560,1820 q-30,-40 20,-60 l90,10 q20,30 -10,50 Z" fill="#F4F4F4" stroke="#111" stroke-width="6"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def lycee2():
    s = _defs('<linearGradient id="fond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF7DF"/><stop offset="1" stop-color="#F3E7C4"/></linearGradient>'
              '<radialGradient id="lum" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFFBEA" stop-opacity=".9"/><stop offset="1" stop-color="#FFFBEA" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="solL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CFC6AE"/><stop offset="1" stop-color="#A89E84"/></linearGradient>')
    vx, vy = 540, 820
    s += '<rect width="1080" height="1920" fill="#E8E1CC"/>'
    # plafond
    s += f'<path d="M0,0 L1080,0 L700,{vy-150} L380,{vy-150} Z" fill="#D9D2BD"/>'
    for k in range(5):   # néons en perspective
        t = 0.15 + k * 0.17; y = (vy - 150) * t; w = 260 * (1 - t) + 40
        s += f'<rect x="{540-w/2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{18*(1-t)+5:.0f}" rx="6" fill="#FFFDF2" stroke="#BDB49A" stroke-width="3"/>'
    # mur du fond (porte vitrée lumineuse)
    s += f'<rect x="380" y="{vy-150}" width="320" height="330" fill="url(#fond)" stroke="#9A917A" stroke-width="6"/>'
    s += f'<rect x="460" y="{vy-110}" width="160" height="290" fill="#BFE6FF" stroke="#7A6F58" stroke-width="8"/><path d="M540,{vy-110} L540,{vy+180}" stroke="#7A6F58" stroke-width="6"/>'
    s += f'<circle cx="540" cy="{vy}" r="260" fill="url(#lum)"/>'
    # casiers en perspective (gauche et droite)
    for side in (-1, 1):
        x_near, x_far = (0, 380) if side < 0 else (1080, 700)
        top_near, top_far, bot_near, bot_far = 260, vy - 150, 1500, vy + 180
        n = 7
        for i in range(n):
            a, b = i / n, (i + 1) / n
            f = lambda t: (t ** 0.75)
            xa = x_near + (x_far - x_near) * f(a); xb = x_near + (x_far - x_near) * f(b)
            ta = top_near + (top_far - top_near) * f(a); tb = top_near + (top_far - top_near) * f(b)
            ba = bot_near + (bot_far - bot_near) * f(a); bb = bot_near + (bot_far - bot_near) * f(b)
            col = ["#3F6FB8", "#4A7CC6", "#E0574A", "#3F6FB8", "#4A7CC6", "#F2B33D", "#3F6FB8"][i]
            s += f'<path d="M{xa:.0f},{ta:.0f} L{xb:.0f},{tb:.0f} L{xb:.0f},{bb:.0f} L{xa:.0f},{ba:.0f} Z" fill="{col}" stroke="#1b1b1f" stroke-width="{7*(1-a)+2:.0f}"/>'
            # aérations + poignée
            for j in range(3):
                yy = ta + (ba - ta) * (0.1 + j * 0.04)
                s += f'<path d="M{xa+(xb-xa)*0.25:.0f},{yy:.0f} L{xa+(xb-xa)*0.75:.0f},{yy+(tb-ta)*0.5:.0f}" stroke="#1b1b1f" stroke-width="{4*(1-a)+1:.0f}" opacity=".45"/>'
            hx = xa + (xb - xa) * (0.82 if side < 0 else 0.18)
            s += f'<rect x="{hx-6:.0f}" y="{ta+(ba-ta)*0.45:.0f}" width="{12*(1-a)+4:.0f}" height="{50*(1-a)+12:.0f}" rx="4" fill="#D7DDE5" stroke="#1b1b1f" stroke-width="2"/>'
            # reflet
            s += f'<path d="M{xa+(xb-xa)*0.12:.0f},{ta+(ba-ta)*0.05:.0f} L{xa+(xb-xa)*0.22:.0f},{ta+(ba-ta)*0.05:.0f} L{xa+(xb-xa)*0.22:.0f},{ba-(ba-ta)*0.3:.0f} L{xa+(xb-xa)*0.12:.0f},{ba-(ba-ta)*0.3:.0f} Z" fill="#fff" opacity=".18"/>'
    # sol en carrelage brillant
    s += f'<path d="M0,1500 L380,{vy+180} L700,{vy+180} L1080,1500 L1080,1920 L0,1920 Z" fill="url(#solL)"/>'
    for i in range(-8, 9):
        s += f'<path d="M{540+i*40},{vy+180} L{540+i*260},1920" stroke="#9A917A" stroke-width="3" opacity=".7"/>'
    for y in [vy + 200, vy + 240, vy + 300, vy + 400, vy + 560, vy + 820]:
        s += f'<path d="M0,{y} L1080,{y}" stroke="#9A917A" stroke-width="3" opacity=".6"/>'
    s += f'<path d="M420,{vy+180} L660,{vy+180} L800,1920 L280,1920 Z" fill="#fff" opacity=".12"/>'
    # guirlande de Noël
    s += '<path d="M0,170 Q270,280 540,190 T1080,170" fill="none" stroke="#2E8B57" stroke-width="18"/>'
    cols = ["#E04848", "#F2C230", "#4C7CC4", "#fff"]
    for i in range(12):
        x = 45 + i * 90; t = x / 1080
        y = 170 + (110 * 4 * t * (0.5 - t) if t < 0.5 else 0) + 20
        s += f'<circle cx="{x}" cy="{y:.0f}" r="14" fill="{cols[i%4]}" stroke="#1b1b1f" stroke-width="4"/><circle cx="{x}" cy="{y:.0f}" r="26" fill="{cols[i%4]}" opacity=".25"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def salon2():
    s = _defs('<radialGradient id="lampe" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE7A8" stop-opacity=".6"/><stop offset="1" stop-color="#FFE7A8" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="murS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0C2A8"/><stop offset="1" stop-color="#DFA88C"/></linearGradient>'
              '<pattern id="pp" width="90" height="90" patternUnits="userSpaceOnUse"><path d="M45,15 q12,15 0,30 q-12,-15 0,-30 Z" fill="#D9927A" opacity=".55"/><circle cx="0" cy="60" r="6" fill="#D9927A" opacity=".5"/><circle cx="90" cy="60" r="6" fill="#D9927A" opacity=".5"/></pattern>')
    s += '<rect width="1080" height="1920" fill="url(#murS)"/><rect width="1080" height="1240" fill="url(#pp)"/>'
    s += '<path d="M0,0 L120,120 L120,1180 L0,1330 Z" fill="#C98E74"/>'
    # plinthe + moulure
    s += '<rect x="0" y="330" width="1080" height="14" fill="#fff" opacity=".5"/>'
    # fenêtre avec voilage (jour)
    s += '<rect x="700" y="360" width="290" height="380" rx="8" fill="#BFE6FF" stroke="#7A4E2E" stroke-width="14"/><path d="M845,360 L845,740 M700,550 L990,550" stroke="#7A4E2E" stroke-width="10"/>'
    s += '<path d="M700,360 Q760,550 720,740 L700,740 Z M990,360 Q930,550 970,740 L990,740 Z" fill="#fff" opacity=".7"/>'
    s += '<path d="M700,740 L990,740 L1080,1300 L600,1300 Z" fill="#FFF8E0" opacity=".12"/>'
    # cadres photo (famille)
    s += '<rect x="170" y="400" width="200" height="240" rx="8" fill="#F5E6C8" stroke="#8A5A2B" stroke-width="14"/><circle cx="270" cy="500" r="50" fill="#F6CFA8" stroke="#111" stroke-width="5"/><path d="M225,470 q45,-45 90,0" fill="#B99A55" stroke="#111" stroke-width="5"/><path d="M235,465 Q270,445 305,465" stroke="#5A3F1E" stroke-width="9" fill="none"/>'
    s += '<rect x="410" y="450" width="150" height="120" rx="8" fill="#F5E6C8" stroke="#8A5A2B" stroke-width="12"/><circle cx="460" cy="510" r="25" fill="#F8D4B2" stroke="#111" stroke-width="4"/><circle cx="510" cy="510" r="25" fill="#F8D4B2" stroke="#111" stroke-width="4"/><circle cx="510" cy="480" r="16" fill="#D8D8DC" stroke="#111" stroke-width="4"/>'
    # horloge
    s += '<circle cx="560" cy="300" r="55" fill="#fff" stroke="#7A4E2E" stroke-width="10"/><path d="M560,300 L560,265 M560,300 L585,315" stroke="#111" stroke-width="6" stroke-linecap="round"/>'
    # lampe + halo
    s += '<circle cx="190" cy="860" r="300" fill="url(#lampe)"/><path d="M130,780 L250,780 L280,890 L100,890 Z" fill="#F7E7A1" stroke="#111" stroke-width="7"/><rect x="182" y="890" width="16" height="260" fill="#7A4E2E"/>'
    # plante
    s += '<rect x="900" y="1060" width="110" height="110" rx="10" fill="#C4485A" stroke="#111" stroke-width="7"/>'
    for a in (-50, -20, 10, 40):
        s += f'<path d="M955,1065 q{a},-120 {a*2},-160" fill="none" stroke="#3E8A4E" stroke-width="22" stroke-linecap="round"/>'
    # canapé avec coussins
    s += '<rect x="-40" y="1000" width="1160" height="170" rx="60" fill="#5E8C6A" stroke="#111" stroke-width="10"/>'
    s += '<rect x="80" y="960" width="200" height="140" rx="40" fill="#F2C230" stroke="#111" stroke-width="8" transform="rotate(-8 180 1030)"/>'
    s += '<rect x="780" y="960" width="200" height="140" rx="40" fill="#E85D7A" stroke="#111" stroke-width="8" transform="rotate(8 880 1030)"/>'
    s += '<rect x="0" y="1150" width="1080" height="200" rx="30" fill="#4E7A5A" stroke="#111" stroke-width="10"/>'
    s += '<path d="M60,1170 L1020,1170" stroke="#6FA07C" stroke-width="10" stroke-linecap="round"/>'
    # parquet
    s += _sol_planches(1340, "#9C6B45", "#7E5535")
    s += '<path d="M0,1340 L1080,1340" stroke="#111" stroke-width="10"/>'
    s += '<ellipse cx="540" cy="1680" rx="500" ry="150" fill="#C4485A" stroke="#111" stroke-width="8"/><ellipse cx="540" cy="1680" rx="400" ry="105" fill="none" stroke="#F2C230" stroke-width="8"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def rayons2(c1="#5B2A86", c2="#3A1A5C"):
    return rayons(c1, c2) + _defs() + '<rect width="1080" height="1920" fill="url(#vign)"/>'

def sdb2():
    s = _defs('<radialGradient id="vap" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
    s += '<rect width="1080" height="1920" fill="#BDE6E4"/>'
    for y in range(0, 1400, 90):
        for x in range(0 - (45 if (y // 90) % 2 else 0), 1080, 90):
            s += f'<rect x="{x+3}" y="{y+3}" width="84" height="84" rx="6" fill="#D2F0EE" stroke="#9CCFCB" stroke-width="3"/>'
    s += '<path d="M0,0 L130,130 L130,1250 L0,1400 Z" fill="#9FD3D0"/>'
    # pommeau de douche + tuyau
    s += '<path d="M860,140 L860,330 Q860,380 800,380 L700,380" fill="none" stroke="#9AA3AE" stroke-width="22" stroke-linecap="round"/>'
    s += '<path d="M640,350 L760,350 L740,420 L660,420 Z" fill="#C9D1DA" stroke="#1b1b1f" stroke-width="7"/>'
    for i in range(7):
        s += f'<path d="M{665+i*12},430 l{(i-3)*6},120" stroke="#7EC8F2" stroke-width="5" stroke-linecap="round" opacity=".8"/>'
    # étagère produits
    s += '<rect x="180" y="560" width="260" height="20" fill="#fff" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect x="200" y="470" width="50" height="90" rx="10" fill="#F2C230" stroke="#1b1b1f" stroke-width="5"/><rect x="265" y="490" width="45" height="70" rx="8" fill="#E85D7A" stroke="#1b1b1f" stroke-width="5"/><rect x="330" y="455" width="40" height="105" rx="8" fill="#4C7CC4" stroke="#1b1b1f" stroke-width="5"/>'
    # tringle
    s += '<rect x="130" y="700" width="950" height="16" rx="8" fill="#9AA3AE" stroke="#1b1b1f" stroke-width="5"/>'
    s += '<rect x="0" y="1400" width="1080" height="520" fill="#E9F4F3"/><path d="M0,1400 L1080,1400" stroke="#1b1b1f" stroke-width="8"/>'
    for c in [(250, 820, 200), (850, 760, 240), (560, 640, 260)]:
        s += f'<circle cx="{c[0]}" cy="{c[1]}" r="{c[2]}" fill="url(#vap)"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def rideau_douche(y0=1180):
    """Premier plan : rideau de douche qui cache le corps (à mettre dans fg)."""
    s = f'<path d="M-20,{y0} Q100,{y0-30} 200,{y0} T420,{y0} T640,{y0} T860,{y0} T1100,{y0} L1100,1920 L-20,1920 Z" fill="#7FC4F0" stroke="#1b1b1f" stroke-width="9"/>'
    for x in range(40, 1080, 110):
        s += f'<path d="M{x},{y0+10} Q{x+25},{y0+300} {x-10},1920" fill="none" stroke="#5AA6D6" stroke-width="10"/>'
    for x, y in [(160, 1350), (420, 1520), (700, 1380), (920, 1600), (300, 1750)]:
        s += f'<circle cx="{x}" cy="{y}" r="34" fill="#fff" opacity=".85" stroke="#1b1b1f" stroke-width="4"/><circle cx="{x-10}" cy="{y-10}" r="9" fill="#fff"/>'
    return s

def coiffeur2():
    """Salon « Chez Momo » : carrelage vert, grand miroir à ampoules, enseigne 15 €, poteau de barbier, sol en damier."""
    s = _defs('<linearGradient id="murCo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6EBD3"/><stop offset="1" stop-color="#EAD9B6"/></linearGradient>'
              '<radialGradient id="ampoule" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF4C2" stop-opacity=".8"/><stop offset="1" stop-color="#FFF4C2" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="glace" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFE9F2"/><stop offset="1" stop-color="#8FB9C9"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murCo)"/>'
    # soubassement carrelé vert
    s += '<rect x="0" y="820" width="1080" height="430" fill="#2E7D64"/>'
    for y in range(820, 1250, 60):
        for x in range(0 - (30 if (y // 60) % 2 else 0), 1080, 60):
            s += f'<rect x="{x+2}" y="{y+2}" width="56" height="56" rx="4" fill="#358C71" stroke="#24624F" stroke-width="2"/>'
    s += '<rect x="0" y="808" width="1080" height="18" fill="#C9A24A" stroke="#1b1b1f" stroke-width="5"/>'
    # enseigne
    s += '<rect x="250" y="200" width="580" height="120" rx="20" fill="#E8343A" stroke="#1b1b1f" stroke-width="9"/>'
    s += '<text x="540" y="282" font-family="Anton" font-size="72" fill="#fff" text-anchor="middle">CHEZ MOMO ✂</text>'
    s += '<g transform="rotate(-6 930 380)"><rect x="850" y="330" width="170" height="110" rx="12" fill="#F7C52B" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<text x="935" y="377" font-family="Anton" font-size="34" fill="#1b1b1f" text-anchor="middle">COUPE</text><text x="935" y="425" font-family="Anton" font-size="48" fill="#E8343A" text-anchor="middle">15 €</text></g>'
    # grand miroir avec ampoules
    s += '<rect x="230" y="370" width="620" height="520" rx="26" fill="#6B4A2E" stroke="#1b1b1f" stroke-width="10"/>'
    s += '<rect x="262" y="402" width="556" height="456" rx="14" fill="url(#glace)" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<path d="M300,420 L420,420 L300,600 Z" fill="#fff" opacity=".35"/><path d="M700,840 L800,700 L800,840 Z" fill="#fff" opacity=".25"/>'
    for i in range(6):
        x = 270 + i * 108
        s += f'<circle cx="{x}" cy="385" r="50" fill="url(#ampoule)"/><circle cx="{x}" cy="385" r="15" fill="#FFF4C2" stroke="#1b1b1f" stroke-width="4"/>'
    for j in range(1, 5):
        y = 385 + j * 100
        for x in (245, 835):
            s += f'<circle cx="{x}" cy="{y}" r="44" fill="url(#ampoule)"/><circle cx="{x}" cy="{y}" r="14" fill="#FFF4C2" stroke="#1b1b1f" stroke-width="4"/>'
    # poteau de barbier
    s += '<rect x="70" y="360" width="90" height="420" rx="40" fill="#fff" stroke="#1b1b1f" stroke-width="8"/>'
    s += '<clipPath id="poteau"><rect x="74" y="364" width="82" height="412" rx="38"/></clipPath><g clip-path="url(#poteau)">'
    for k in range(-2, 10):
        y = 360 + k * 60
        s += f'<path d="M60,{y} L170,{y-70} L170,{y-40} L60,{y+30} Z" fill="#E8343A"/><path d="M60,{y+30} L170,{y-40} L170,{y-20} L60,{y+50} Z" fill="#2F6FD6"/>'
    s += '</g><rect x="60" y="330" width="110" height="40" rx="14" fill="#C9A24A" stroke="#1b1b1f" stroke-width="6"/><rect x="60" y="770" width="110" height="40" rx="14" fill="#C9A24A" stroke="#1b1b1f" stroke-width="6"/>'
    # tablette avec produits, tondeuse, spray
    s += '<rect x="880" y="700" width="200" height="22" fill="#6B4A2E" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect x="900" y="620" width="40" height="80" rx="8" fill="#4C7CC4" stroke="#1b1b1f" stroke-width="5"/><rect x="950" y="600" width="44" height="100" rx="10" fill="#E85D7A" stroke="#1b1b1f" stroke-width="5"/>'
    s += '<rect x="1005" y="640" width="60" height="60" rx="12" fill="#2B2B33" stroke="#1b1b1f" stroke-width="5"/>'
    # photos de coupes au mur
    s += '<g transform="rotate(5 140 1000)"><rect x="60" y="900" width="150" height="190" rx="6" fill="#fff" stroke="#1b1b1f" stroke-width="6"/><circle cx="135" cy="980" r="40" fill="#F6CFA8" stroke="#1b1b1f" stroke-width="4"/><path d="M95,965 q40,-60 80,0" fill="#2B2B33" stroke="#1b1b1f" stroke-width="4"/></g>'
    # fauteuil de barbier (dossier rouge, derrière le client)
    s += '<rect x="330" y="980" width="420" height="330" rx="60" fill="#B3263A" stroke="#1b1b1f" stroke-width="10"/>'
    s += '<path d="M370,1010 L370,1280 M710,1010 L710,1280" stroke="#8C1C2D" stroke-width="10"/>'
    # sol en damier en perspective
    y0 = 1250
    s += f'<rect x="0" y="{y0}" width="1080" height="{1920-y0}" fill="#F2F0EA"/>'
    rows = [y0, y0 + 50, y0 + 115, y0 + 200, y0 + 320, y0 + 480, y0 + 700]
    for r in range(len(rows) - 1):
        ya, yb = rows[r], rows[r + 1]
        for i in range(-12, 13):
            if (i + r) % 2: continue
            fa = lambda x, y: 540 + (x - 540) * (0.6 + 2.4 * (y - y0) / (1920 - y0))
            xa0, xa1 = fa(540 + i * 90, ya), fa(540 + (i + 1) * 90, ya)
            xb0, xb1 = fa(540 + i * 90, yb), fa(540 + (i + 1) * 90, yb)
            s += f'<path d="M{xa0:.0f},{ya} L{xa1:.0f},{ya} L{xb1:.0f},{yb} L{xb0:.0f},{yb} Z" fill="#2B2B33"/>'
    s += f'<path d="M0,{y0} L1080,{y0}" stroke="#1b1b1f" stroke-width="8"/>'
    # mèches de cheveux par terre
    for x, y, r in [(200, 1700, -20), (820, 1640, 30), (640, 1800, 10), (380, 1560, -40)]:
        s += f'<path d="M{x},{y} q30,-25 60,0 q30,25 60,0" fill="none" stroke="#B99A55" stroke-width="9" stroke-linecap="round" transform="rotate({r} {x} {y})"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def cape(y0=1230):
    """Premier plan : cape de coiffeur rayée posée sur le client (à mettre dans fg)."""
    s = f'<path d="M290,{y0+30} Q540,{y0-50} 790,{y0+30} L1100,1920 L-20,1920 Z" fill="#2B2B33" stroke="#1b1b1f" stroke-width="9"/>'
    for k in range(-5, 6):
        s += f'<path d="M{540+k*30},{y0-15} L{540+k*95},1920" stroke="#E8343A" stroke-width="10" opacity=".8"/>'
    s += f'<path d="M430,{y0-12} Q540,{y0-50} 650,{y0-12}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round"/>'
    for x, y in [(300, 1600), (720, 1520), (520, 1740), (840, 1780), (420, 1420)]:
        s += f'<path d="M{x},{y} q20,-18 40,0 q20,18 40,0" fill="none" stroke="#B99A55" stroke-width="8" stroke-linecap="round"/>'
    return s

def parc2():
    """Parc du dimanche matin : ciel, arbres ronds, allée en perspective, banc, réverbère (rendu v2)."""
    s = _defs('<linearGradient id="cielP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FD3FF"/><stop offset="1" stop-color="#DDF3FF"/></linearGradient>'
              '<linearGradient id="herbeP" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7CC46A"/><stop offset="1" stop-color="#4E9A45"/></linearGradient>'
              '<radialGradient id="soleilP" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF6C8" stop-opacity=".95"/><stop offset="1" stop-color="#FFF6C8" stop-opacity="0"/></radialGradient>')
    s += '<rect width="1080" height="1920" fill="url(#cielP)"/>'
    s += '<circle cx="820" cy="260" r="300" fill="url(#soleilP)"/><circle cx="820" cy="260" r="80" fill="#FFE27A" stroke="#1b1b1f" stroke-width="6"/>'
    for x, y, r in [(180, 300, 50), (260, 280, 60), (340, 305, 45)]:
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".9"/>'
    # collines + arbres du fond
    s += '<path d="M0,820 Q270,700 540,790 T1080,760 L1080,960 L0,960 Z" fill="#9BD483" stroke="#1b1b1f" stroke-width="6"/>'
    for x, y, r, c in [(90, 760, 90, "#3E8A4E"), (230, 730, 110, "#4C9B57"), (900, 720, 120, "#3E8A4E"), (1020, 760, 90, "#4C9B57"), (640, 770, 70, "#5AAA62")]:
        s += f'<rect x="{x-14}" y="{y+r*0.6:.0f}" width="28" height="{r*0.9:.0f}" fill="#7A4E2E" stroke="#1b1b1f" stroke-width="5"/>'
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#1b1b1f" stroke-width="7"/>'
        s += f'<circle cx="{x-r*0.3:.0f}" cy="{y-r*0.3:.0f}" r="{r*0.35:.0f}" fill="#fff" opacity=".15"/>'
    # pelouse
    s += '<rect x="0" y="900" width="1080" height="1020" fill="url(#herbeP)"/><path d="M0,900 L1080,900" stroke="#1b1b1f" stroke-width="6"/>'
    for i in range(40):
        x = (i * 137) % 1080; y = 960 + (i * 89) % 900
        s += f'<path d="M{x},{y} l8,-22 l8,22" fill="none" stroke="#3E8A3E" stroke-width="5" opacity=".6"/>'
    # allée en perspective
    s += '<path d="M470,900 L610,900 L1000,1920 L80,1920 Z" fill="#E8D4A6" stroke="#1b1b1f" stroke-width="7"/>'
    for y in (1000, 1150, 1380, 1700):
        s += f'<path d="M{540-(y-860)*0.45:.0f},{y} L{540+(y-860)*0.45:.0f},{y}" stroke="#CDB582" stroke-width="5" opacity=".7"/>'
    # banc + réverbère
    s += '<rect x="760" y="1000" width="260" height="26" rx="8" fill="#B5652E" stroke="#1b1b1f" stroke-width="6"/><rect x="760" y="1040" width="260" height="26" rx="8" fill="#B5652E" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect x="780" y="1066" width="16" height="70" fill="#333"/><rect x="984" y="1066" width="16" height="70" fill="#333"/>'
    s += '<rect x="132" y="560" width="18" height="560" fill="#2F3A44" stroke="#1b1b1f" stroke-width="4"/><path d="M106,560 L176,560 L160,500 L122,500 Z" fill="#F7E7A1" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def distributeur(x0=30, y0=600, w=360, h=930, panne=False):
    """Distributeur de boissons du lycée (premier plan, à gauche), rendu v2."""
    s = f'<ellipse cx="{x0+w/2+30}" cy="{y0+h+8}" rx="{w*0.62:.0f}" ry="34" fill="#000" opacity=".22"/>'
    # côté (profondeur)
    s += f'<path d="M{x0+w},{y0} L{x0+w+50},{y0+40} L{x0+w+50},{y0+h-10} L{x0+w},{y0+h} Z" fill="#8E1F25" stroke="#1b1b1f" stroke-width="7"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="#D8333B" stroke="#1b1b1f" stroke-width="9"/>'
    s += f'<rect x="{x0+w-60}" y="{y0+20}" width="40" height="{h-40}" rx="14" fill="#000" opacity=".12"/>'
    # enseigne
    s += f'<rect x="{x0+24}" y="{y0+24}" width="{w-48}" height="90" rx="16" fill="#FFF3D6" stroke="#1b1b1f" stroke-width="6"/>'
    s += f'<text x="{x0+w/2}" y="{y0+86}" text-anchor="middle" font-family="Anton" font-size="56" fill="#D8333B">☕ CHOCO</text>'
    # vitre
    vx, vy, vw, vh = x0 + 30, y0 + 140, w - 150, 470
    s += f'<rect x="{vx}" y="{vy}" width="{vw}" height="{vh}" rx="14" fill="#2B3A4A" stroke="#1b1b1f" stroke-width="7"/>'
    cols = ["#7A4A2A", "#E8B04A", "#3F7FCF", "#7A4A2A"]
    for r in range(4):
        yy = vy + 30 + r * 110
        s += f'<rect x="{vx+8}" y="{yy+70}" width="{vw-16}" height="10" fill="#9AA6B2"/>'
        for c in range(3):
            cx = vx + 40 + c * (vw - 60) / 2.4
            s += f'<path d="M{cx-22},{yy+10} L{cx+22},{yy+10} L{cx+17},{yy+70} L{cx-17},{yy+70} Z" fill="{cols[(r+c)%4]}" stroke="#1b1b1f" stroke-width="4"/>'
            s += f'<rect x="{cx-22}" y="{yy+4}" width="44" height="10" rx="4" fill="#fff" stroke="#1b1b1f" stroke-width="3"/>'
    s += f'<path d="M{vx+20},{vy+20} L{vx+70},{vy+20} L{vx+20},{vy+200} Z" fill="#fff" opacity=".18"/>'
    # panneau monnayeur
    px = x0 + w - 108
    s += f'<rect x="{px}" y="{vy}" width="84" height="{vh}" rx="12" fill="#B9C2CC" stroke="#1b1b1f" stroke-width="6"/>'
    ecran = "#5BE37A" if not panne else "#FF5A5A"
    s += f'<rect x="{px+10}" y="{vy+16}" width="64" height="44" rx="6" fill="#16161c"/><text x="{px+42}" y="{vy+49}" text-anchor="middle" font-family="Anton" font-size="28" fill="{ecran}">2,00</text>'
    s += f'<rect x="{px+30}" y="{vy+90}" width="24" height="60" rx="8" fill="#16161c"/>'
    for k in range(6):
        s += f'<circle cx="{px+24+(k%2)*36}" cy="{vy+200+(k//2)*56}" r="15" fill="#F7F7F7" stroke="#1b1b1f" stroke-width="4"/>'
    s += f'<rect x="{px+16}" y="{vy+380}" width="52" height="40" rx="8" fill="#16161c"/>'
    # trappe
    s += f'<rect x="{x0+40}" y="{y0+660}" width="{w-80}" height="130" rx="16" fill="#16161c" stroke="#1b1b1f" stroke-width="7"/>'
    s += f'<rect x="{x0+56}" y="{y0+672}" width="{w-112}" height="40" rx="8" fill="#3A3A44"/>'
    s += f'<text x="{x0+w/2}" y="{y0+770}" text-anchor="middle" font-family="Anton" font-size="34" fill="#888">POUSSER</text>'
    # pieds
    s += f'<rect x="{x0+30}" y="{y0+h-6}" width="50" height="24" fill="#1b1b1f"/><rect x="{x0+w-80}" y="{y0+h-6}" width="50" height="24" fill="#1b1b1f"/>'
    if panne:
        s += f'<g transform="translate({x0+w/2},{y0+330}) rotate(-8)"><rect x="-150" y="-40" width="300" height="80" rx="10" fill="#fff" stroke="#1b1b1f" stroke-width="5"/>'
        s += '<text x="0" y="18" text-anchor="middle" font-family="Anton" font-size="44" fill="#1b1b1f">MERCI 😋</text></g>'
    return s

def creperie2():
    """Crêperie chic (Jour 13) : mur en pierres claires, poutres, ardoise du menu, suspensions, fenêtre (rendu v2)."""
    s = _defs('<radialGradient id="suspC" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFE3A0" stop-opacity=".75"/><stop offset="1" stop-color="#FFE3A0" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="murC" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F3E2C6"/><stop offset="1" stop-color="#E2C9A2"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murC)"/>'
    # pierres
    for r in range(14):
        y = 120 + r * 85
        for c in range(-1, 9):
            x = c * 150 + (75 if r % 2 else 0)
            s += f'<rect x="{x+5}" y="{y+5}" width="140" height="75" rx="22" fill="#EAD5B3" stroke="#C9AB80" stroke-width="4"/>'
    # poutres
    s += '<rect x="0" y="0" width="1080" height="110" fill="#6B4226" stroke="#1b1b1f" stroke-width="8"/>'
    for x in (60, 520, 980):
        s += f'<rect x="{x-24}" y="110" width="48" height="1250" fill="#7A4E2E" stroke="#1b1b1f" stroke-width="7"/>'
    # ardoise du menu
    s += '<rect x="100" y="300" width="380" height="420" rx="14" fill="#2B2F2E" stroke="#8A5A2B" stroke-width="18"/>'
    s += '<text x="290" y="370" text-anchor="middle" font-family="Anton" font-size="52" fill="#fff">CRÊPES</text>'
    for i, (t, p) in enumerate([("Sucre", "4 €"), ("Chocolat", "6 €"), ("Caramel", "6 €"), ("Formule duo", "15 €")]):
        col = "#F7C52B" if i == 3 else "#EDEDED"
        s += f'<text x="130" y="{450+i*68}" font-family="Nunito" font-weight="900" font-size="38" fill="{col}">{t}</text><text x="450" y="{450+i*68}" text-anchor="end" font-family="Nunito" font-weight="900" font-size="38" fill="{col}">{p}</text>'
    # fenêtre à petits carreaux
    s += '<rect x="620" y="280" width="330" height="440" rx="10" fill="#BFE6FF" stroke="#6B4226" stroke-width="16"/>'
    s += '<path d="M785,280 L785,720 M620,430 L950,430 M620,575 L950,575" stroke="#6B4226" stroke-width="9"/>'
    s += '<path d="M640,300 L700,300 L660,700 L640,700 Z" fill="#fff" opacity=".35"/>'
    # suspensions
    for x in (300, 780):
        s += f'<circle cx="{x}" cy="880" r="260" fill="url(#suspC)"/><path d="M{x},110 L{x},780" stroke="#1b1b1f" stroke-width="5"/>'
        s += f'<path d="M{x-70},850 Q{x},740 {x+70},850 Z" fill="#C4485A" stroke="#1b1b1f" stroke-width="7"/><circle cx="{x}" cy="858" r="16" fill="#FFF3C0"/>'
    # guirlande
    s += '<path d="M0,150 Q270,230 540,160 T1080,150" fill="none" stroke="#2E8B57" stroke-width="12"/>'
    for i in range(10):
        x = 50 + i * 110
        s += f'<circle cx="{x}" cy="{175 + (25 if i % 2 else 0)}" r="11" fill="{["#E04848","#F2C230","#4C7CC4","#fff"][i%4]}" stroke="#1b1b1f" stroke-width="3"/>'
    # banquette + sol
    s += '<rect x="0" y="1180" width="1080" height="200" rx="20" fill="#8E2F3C" stroke="#1b1b1f" stroke-width="9"/>'
    s += _sol_planches(1360, "#8C5A36", "#6E4428")
    s += '<path d="M0,1360 L1080,1360" stroke="#111" stroke-width="10"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s

def table_creperie(y0=1330, crepes=True, chocolat=False):
    """Premier plan : table avec nappe à carreaux rouges, deux assiettes de crêpes, bougie."""
    s = f'<rect x="-20" y="{y0}" width="1120" height="70" rx="20" fill="#fff" stroke="#1b1b1f" stroke-width="8"/>'
    s += f'<rect x="-20" y="{y0+60}" width="1120" height="{1920-y0}" fill="#fff" stroke="#1b1b1f" stroke-width="8"/>'
    for i in range(0, 1100, 80):
        s += f'<rect x="{i}" y="{y0+60}" width="40" height="{1920-y0}" fill="#E04848" opacity=".85"/>'
    for j in range(y0 + 60, 1920, 80):
        s += f'<rect x="0" y="{j}" width="1080" height="40" fill="#E04848" opacity=".45"/>'
    if crepes:
        for x in (300, 780):
            s += f'<ellipse cx="{x}" cy="{y0+20}" rx="150" ry="38" fill="#fff" stroke="#1b1b1f" stroke-width="6"/>'
            s += f'<path d="M{x-100},{y0+20} Q{x},{y0-25} {x+100},{y0+20} Q{x},{y0+45} {x-100},{y0+20} Z" fill="#E6A85A" stroke="#1b1b1f" stroke-width="5"/>'
            if chocolat:
                s += f'<path d="M{x-70},{y0+10} q35,-14 70,0 q35,14 70,0" fill="none" stroke="#5A2E16" stroke-width="12" stroke-linecap="round"/>'
    s += f'<rect x="525" y="{y0-90}" width="30" height="90" rx="6" fill="#FFF3D6" stroke="#1b1b1f" stroke-width="5"/><path d="M540,{y0-120} q-14,18 0,30 q14,-12 0,-30 Z" fill="#F7C52B" stroke="#1b1b1f" stroke-width="3"/>'
    return s

def soiree2(turbo=False):
    """Soirée de Noël du lycée (Jour 21) : gymnase décoré, boule à facettes, guirlandes, sapin, table du DJ + ventilateur géant (rendu v2)."""
    s = _defs('<radialGradient id="spotS" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
              '<linearGradient id="murS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241A4A"/><stop offset="1" stop-color="#15102E"/></linearGradient>')
    s += '<rect width="1080" height="1920" fill="url(#murS)"/>'
    # faisceaux de projecteurs colorés
    for x, c, a in ((120, "#FF4FA3", 18), (540, "#4FD8FF", -4), (960, "#F7C52B", -20)):
        s += f'<path d="M{x},120 L{x-260+a*10},1380 L{x+260+a*10},1380 Z" fill="{c}" opacity=".16"/>'
    # banderole
    s += '<rect x="140" y="170" width="800" height="120" rx="20" fill="#C4283A" stroke="#1b1b1f" stroke-width="9"/>'
    s += '<text x="540" y="255" text-anchor="middle" font-family="Anton" font-size="68" fill="#fff">SOIRÉE DE NOËL</text>'
    # boule à facettes
    s += '<path d="M540,0 L540,330" stroke="#1b1b1f" stroke-width="6"/><circle cx="540" cy="400" r="78" fill="#C9CCD6" stroke="#1b1b1f" stroke-width="8"/>'
    for i in range(-3, 4):
        s += f'<path d="M{540+i*22},{326+abs(i)*4} L{540+i*22},{474-abs(i)*4}" stroke="#8C90A0" stroke-width="3"/>'
        s += f'<path d="M{466+abs(i)*4},{400+i*22} L{614-abs(i)*4},{400+i*22}" stroke="#8C90A0" stroke-width="3"/>'
    s += '<path d="M500,360 l18,-6 l4,18 l-18,6 Z" fill="#fff"/><circle cx="540" cy="400" r="220" fill="url(#spotS)" opacity=".5"/>'
    # guirlandes lumineuses
    for y0, dy in ((110, 70), (520, 60)):
        s += f'<path d="M0,{y0} Q270,{y0+dy} 540,{y0+10} T1080,{y0}" fill="none" stroke="#2E8B57" stroke-width="10"/>'
        for i in range(12):
            x = 45 + i * 90
            s += f'<circle cx="{x}" cy="{y0 + 30 + (18 if i % 2 else 0)}" r="13" fill="{["#E04848","#F2C230","#4C7CC4","#fff","#FF4FA3"][i%5]}" stroke="#1b1b1f" stroke-width="3"/>'
    # sapin à gauche
    for k, (w, y) in enumerate(((150, 760), (200, 900), (250, 1050))):
        s += f'<path d="M140,{y-170} L{140-w},{y} L{140+w},{y} Z" fill="#1F7A44" stroke="#1b1b1f" stroke-width="8" stroke-linejoin="round"/>'
    s += '<rect x="115" y="1050" width="50" height="80" fill="#6B4226" stroke="#1b1b1f" stroke-width="7"/>'
    s += '<path d="M140,560 l14,30 l32,4 l-24,22 l7,32 l-29,-16 l-29,16 l7,-32 l-24,-22 l32,-4 Z" fill="#F7C52B" stroke="#1b1b1f" stroke-width="5"/>'
    for x, y, c in ((90, 820, "#E04848"), (190, 900, "#4C7CC4"), (60, 990, "#F2C230"), (230, 1010, "#fff")):
        s += f'<circle cx="{x}" cy="{y}" r="16" fill="{c}" stroke="#1b1b1f" stroke-width="4"/>'
    # table du DJ à droite + platines + enceinte
    s += '<rect x="700" y="1000" width="380" height="300" rx="16" fill="#2B2B33" stroke="#1b1b1f" stroke-width="9"/>'
    s += '<text x="890" y="1170" text-anchor="middle" font-family="Anton" font-size="64" fill="#4FD8FF">DJ</text>'
    for x in (780, 1000):
        s += f'<ellipse cx="{x}" cy="990" rx="70" ry="22" fill="#111" stroke="#1b1b1f" stroke-width="6"/><circle cx="{x}" cy="988" r="10" fill="#E04848"/>'
    s += '<rect x="930" y="700" width="150" height="300" rx="14" fill="#1E1E24" stroke="#1b1b1f" stroke-width="8"/><circle cx="1005" cy="780" r="38" fill="#333" stroke="#555" stroke-width="8"/><circle cx="1005" cy="910" r="56" fill="#333" stroke="#555" stroke-width="8"/>'
    # ventilateur géant (devant la table)
    s += '<rect x="745" y="1300" width="30" height="80" fill="#888" stroke="#1b1b1f" stroke-width="6"/>'
    s += '<circle cx="760" cy="1170" r="150" fill="#DDE3EA" stroke="#1b1b1f" stroke-width="10"/>'
    for a in range(0, 360, 72):
        s += f'<path d="M760,1170 q{70*math.cos(math.radians(a)):.0f},{70*math.sin(math.radians(a)):.0f} {130*math.cos(math.radians(a+25)):.0f},{130*math.sin(math.radians(a+25)):.0f} q{-40*math.cos(math.radians(a+60)):.0f},{-40*math.sin(math.radians(a+60)):.0f} {-130*math.cos(math.radians(a+25)):.0f},{-130*math.sin(math.radians(a+25)):.0f}" fill="#7FA8D8" stroke="#1b1b1f" stroke-width="4"/>'
    for r in (60, 100, 140):
        s += f'<circle cx="760" cy="1170" r="{r}" fill="none" stroke="#1b1b1f" stroke-width="3" opacity=".6"/>'
    s += '<circle cx="760" cy="1170" r="22" fill="#E04848" stroke="#1b1b1f" stroke-width="5"/>'
    s += f'<text x="760" y="1360" text-anchor="middle" font-family="Anton" font-size="38" fill="#F7C52B">{"TURBO" if turbo else "MAX 3000"}</text>'
    if turbo:
        for i in range(7):
            y = 1050 + i * 40
            s += f'<path d="M600,{y} q-120,-20 -260,{(i-3)*10} q-80,10 -200,-5" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".55"/>'
    # piste de danse en damier lumineux
    for r in range(6):
        for c in range(9):
            y = 1380 + r * 95
            col = ["#FF4FA3", "#4FD8FF", "#F7C52B", "#7A5CFF"][(r + c) % 4]
            s += f'<rect x="{c*120}" y="{y}" width="120" height="95" fill="{col}" opacity="{.35 if (r+c)%2 else .6}" stroke="#1b1b1f" stroke-width="4"/>'
    s += '<path d="M0,1380 L1080,1380" stroke="#111" stroke-width="10"/>'
    # confettis
    import random
    rnd = random.Random(21)
    for _ in range(60 if turbo else 22):
        x, y = rnd.randint(0, 1080), rnd.randint(300, 1380)
        s += f'<rect x="{x}" y="{y}" width="16" height="9" fill="{rnd.choice(["#E04848","#F2C230","#4C7CC4","#fff","#FF4FA3","#2E8B57"])}" transform="rotate({rnd.randint(0,180)} {x} {y})"/>'
    s += '<rect width="1080" height="1920" fill="url(#vign)"/>'
    return s
