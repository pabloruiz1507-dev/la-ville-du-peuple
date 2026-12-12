# Scènes du "Tribunal des Commentaires" (extraits de démo). Usage: python3 draw.py OUTDIR
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
O = sys.argv[1]; os.makedirs(O, exist_ok=True)
W, H = 1080, 1920
F = '/tmp/trib/LuckiestGuy.ttf'
def font(s): return ImageFont.truetype(F, s)
OUT = (25, 18, 12)

def txt(d, xy, s, size, fill=(255, 255, 255), stroke=10, anchor='mm', sc=OUT):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sc)

def fit(d, xy, s, maxw, size, **k):
    while size > 30 and d.textlength(s, font=font(size)) > maxw: size -= 4
    txt(d, xy, s, size, **k)

def bg_grad(c1, c2):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(int(c1[i] * (1 - t) + c2[i] * t) for i in range(3)))
    return im

def rays(im, col, n=18, alpha=60):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    cx, cy = W // 2, 800
    for k in range(n):
        a1 = 2 * math.pi * k / n; a2 = a1 + math.pi / n
        d.polygon([(cx, cy), (cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1)), (cx + 2000 * math.cos(a2), cy + 2000 * math.sin(a2))], fill=col + (alpha,))
    im.paste(ov, (0, 0), ov)

def banner(d, y, s, fill=(255, 214, 0), bgc=(200, 30, 40), size=78):
    w = min(1000, d.textlength(s, font=font(size)) + 90)
    d.rounded_rectangle([W / 2 - w / 2, y - 62, W / 2 + w / 2, y + 62], 30, fill=bgc, outline=OUT, width=8)
    fit(d, (W / 2, y + 4), s, w - 60, size, fill=fill, stroke=6)

def wood(im):
    d = ImageDraw.Draw(im)
    for x in range(0, W, 120):
        d.rectangle([x, 0, x + 118, H], fill=(120 + (x // 120) % 2 * 10, 72, 38))
        d.line([(x, 0), (x, H)], fill=(80, 45, 22), width=4)
    return im

# ---------- personnages ----------
def bulldog(mouth='closed', scale=1.0):
    S = int(900 * scale); im = Image.new('RGBA', (900, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # robe
    d.pieslice([120, 560, 780, 1240], 180, 360, fill=(30, 30, 40), outline=OUT, width=8)
    d.polygon([(390, 600), (450, 700), (510, 600)], fill=(255, 255, 255), outline=OUT)
    # perruque (rouleaux)
    for i in range(6):
        for side in (-1, 1):
            cx = 450 + side * (250 + (i % 2) * 20); cy = 240 + i * 62
            d.ellipse([cx - 55, cy - 40, cx + 55, cy + 40], fill=(245, 245, 240), outline=OUT, width=6)
    d.ellipse([200, 60, 700, 330], fill=(245, 245, 240), outline=OUT, width=8)
    # oreilles
    d.ellipse([150, 200, 300, 360], fill=(110, 70, 40), outline=OUT, width=8)
    d.ellipse([600, 200, 750, 360], fill=(110, 70, 40), outline=OUT, width=8)
    # tête + bajoues
    d.ellipse([220, 170, 680, 600], fill=(214, 168, 112), outline=OUT, width=10)
    d.ellipse([250, 430, 460, 640], fill=(232, 196, 150), outline=OUT, width=8)
    d.ellipse([440, 430, 650, 640], fill=(232, 196, 150), outline=OUT, width=8)
    # sourcils froncés + yeux
    d.line([(300, 300), (410, 330)], fill=OUT, width=16); d.line([(600, 300), (490, 330)], fill=OUT, width=16)
    for ex in (355, 545):
        d.ellipse([ex - 38, 340, ex + 38, 410], fill='white', outline=OUT, width=6)
        d.ellipse([ex - 16, 358, ex + 16, 396], fill=OUT)
    # nez
    d.ellipse([395, 420, 505, 490], fill=(30, 20, 20))
    d.ellipse([420, 430, 450, 450], fill=(120, 120, 120))
    # bouche
    if mouth == 'open':
        d.chord([360, 520, 540, 660], 0, 180, fill=(150, 30, 40), outline=OUT, width=8)
        d.polygon([(380, 545), (400, 545), (390, 585)], fill='white'); d.polygon([(500, 545), (520, 545), (510, 585)], fill='white')
    else:
        d.arc([370, 520, 530, 590], 200, 340, fill=OUT, width=10)
        d.polygon([(385, 548), (405, 548), (395, 525)], fill='white'); d.polygon([(495, 548), (515, 548), (505, 525)], fill='white')
    return im.resize((S, S), Image.LANCZOS)

def person(d, cx, cy, r, skin, hair, style, mood='neutre', extra=None):
    if style in ('long', 'queue'):
        d.rounded_rectangle([cx - r * 1.15, cy - r * 0.9, cx + r * 1.15, cy + r * 1.25], int(r * 0.6), fill=hair, outline=OUT, width=8)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=skin, outline=OUT, width=10)
    if style in ('long', 'queue', 'court'):
        d.chord([cx - r, cy - r * 1.05, cx + r, cy + r * 0.3], 180, 360, fill=hair, outline=OUT, width=8)
    if style == 'pic':
        for k in range(7):
            x = cx - r * 0.9 + k * r * 0.3
            d.polygon([(x, cy - r * 0.55), (x + r * 0.15, cy - r * 1.35), (x + r * 0.3, cy - r * 0.55)], fill=hair, outline=OUT)
    ey = cy - r * 0.05
    for s in (-1, 1):
        ex = cx + s * r * 0.38
        d.ellipse([ex - r * 0.17, ey - r * 0.2, ex + r * 0.17, ey + r * 0.2], fill='white', outline=OUT, width=5)
        d.ellipse([ex - r * 0.08, ey - r * 0.08, ex + r * 0.08, ey + r * 0.12], fill=OUT)
        if mood == 'colere': d.line([(ex - s * r * 0.25, ey - r * 0.38), (ex + s * r * 0.2, ey - r * 0.25)], fill=OUT, width=12)
        if mood == 'fatigue':
            d.arc([ex - r * 0.2, ey + r * 0.05, ex + r * 0.2, ey + r * 0.35], 0, 180, fill=(110, 60, 130), width=8)
            d.rectangle([ex - r * 0.18, ey - r * 0.22, ex + r * 0.18, ey - r * 0.02], fill=skin)
            d.line([(ex - r * 0.18, ey - r * 0.02), (ex + r * 0.18, ey - r * 0.02)], fill=OUT, width=6)
    my = cy + r * 0.5
    if mood == 'colere': d.arc([cx - r * 0.3, my, cx + r * 0.3, my + r * 0.35], 200, 340, fill=OUT, width=10)
    elif mood == 'coupable':
        d.line([(cx - r * 0.3, my + r * 0.1), (cx - r * 0.1, my), (cx + r * 0.1, my + r * 0.1), (cx + r * 0.3, my)], fill=OUT, width=9)
        d.ellipse([cx + r * 0.7, cy - r * 0.6, cx + r * 0.88, cy - r * 0.3], fill=(120, 200, 255), outline=OUT, width=4)
    elif mood == 'chante':
        d.ellipse([cx - r * 0.2, my - r * 0.1, cx + r * 0.2, my + r * 0.3], fill=(150, 30, 40), outline=OUT, width=7)
    elif mood == 'fatigue': d.line([(cx - r * 0.25, my + r * 0.12), (cx + r * 0.25, my + r * 0.12)], fill=OUT, width=9)
    else: d.arc([cx - r * 0.3, my - r * 0.15, cx + r * 0.3, my + r * 0.2], 20, 160, fill=OUT, width=10)
    # corps
    d.pieslice([cx - r * 1.3, cy + r * 0.95, cx + r * 1.3, cy + r * 3.2], 180, 360, fill=extra or (60, 120, 200), outline=OUT, width=8)

def fries_box(d, cx, cy, s=1.0, n=7):
    for k in range(n):
        x = cx - 120 * s + k * 40 * s
        d.rectangle([x, cy - 190 * s - (k % 3) * 30 * s, x + 30 * s, cy], fill=(255, 205, 60), outline=OUT, width=5)
    d.polygon([(cx - 160 * s, cy - 60 * s), (cx + 160 * s, cy - 60 * s), (cx + 120 * s, cy + 200 * s), (cx - 120 * s, cy + 200 * s)], fill=(220, 40, 40), outline=OUT)
    d.line([(cx - 160 * s, cy - 60 * s), (cx + 160 * s, cy - 60 * s), (cx + 120 * s, cy + 200 * s), (cx - 120 * s, cy + 200 * s), (cx - 160 * s, cy - 60 * s)], fill=OUT, width=8)

def card(name, top, sub, painter, c1=(255, 230, 140), c2=(255, 140, 60), ray=(255, 255, 255)):
    im = bg_grad(c1, c2); rays(im, ray); d = ImageDraw.Draw(im)
    banner(d, 260, top)
    if sub: fit(d, (W / 2, 420), sub, 980, 84, fill=(255, 255, 255))
    painter(im, d)
    im.save(f'{O}/{name}.jpg', quality=92)

# ---------- scènes ----------
def salle():
    im = wood(Image.new('RGB', (W, H))); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 330], fill=(60, 30, 20)); txt(d, (W / 2, 120), 'TRIBUNAL', 120, fill=(255, 214, 0)); txt(d, (W / 2, 245), 'DES COMMENTAIRES', 86, fill=(255, 255, 255))
    # balance
    d.ellipse([W / 2 - 60, 380, W / 2 + 60, 500], fill=(255, 214, 0), outline=OUT, width=6)
    im.save(f'{O}/salle.jpg', quality=92)
    # bureau (premier plan, posé par le montage)
    b = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rectangle([40, 1080, W - 40, 1400], fill=(90, 50, 25), outline=OUT, width=10)
    bd.rectangle([40, 1060, W - 40, 1110], fill=(140, 85, 40), outline=OUT, width=8)
    txt(bd, (W / 2, 1250), 'JUGE BOULEDOGUE', 72, fill=(255, 214, 0))
    # marteau
    bd.rectangle([760, 980, 800, 1075], fill=(110, 60, 30), outline=OUT, width=5)
    bd.rounded_rectangle([700, 930, 870, 1000], 18, fill=(150, 85, 40), outline=OUT, width=7)
    b.save(f'{O}/bureau.png')
    im2 = bg_grad((90, 40, 30), (40, 15, 10)); rays(im2, (255, 200, 80), alpha=35)
    im2.save(f'{O}/juge.jpg', quality=92)

def affaire():
    def p(im, d):
        d.rounded_rectangle([170, 560, 910, 1300], 30, fill=(240, 200, 120), outline=OUT, width=10)
        d.rectangle([170, 560, 450, 620], fill=(220, 175, 95), outline=OUT, width=6)
        fries_box(d, W / 2, 980, 1.3)
        txt(d, (W / 2, 1180), 'TOP SECRET', 60, fill=(220, 30, 30), stroke=5, sc=(255, 255, 255))
    card('affaire', 'AFFAIRE N°1', 'LA DERNIÈRE FRITE', p)
def lea():
    card('lea', 'LA PLAIGNANTE', 'LÉA, 19 ANS', lambda im, d: person(d, W / 2, 820, 230, (250, 210, 180), (90, 50, 30), 'long', 'colere', (230, 70, 120)), (190, 230, 255), (80, 140, 230))
def toilettes():
    def p(im, d):
        d.rectangle([300, 540, 780, 1300], fill=(180, 210, 230), outline=OUT, width=10)
        d.ellipse([700, 900, 740, 940], fill=(255, 214, 0), outline=OUT, width=4)
        txt(d, (540, 700), 'WC', 150, fill=(255, 255, 255))
        d.ellipse([380, 860, 700, 1180], fill=(255, 255, 255), outline=OUT, width=10)
        d.line([(540, 1020), (540, 900)], fill=OUT, width=12); d.line([(540, 1020), (630, 1020)], fill=OUT, width=12)
        txt(d, (540, 1110), '2:00', 60, fill=(220, 30, 30), stroke=4, sc=(255, 255, 255))
    card('toilettes', 'DEUX MINUTES.', 'PAS PLUS.', p, (200, 240, 220), (60, 170, 130))
def assiette():
    def p(im, d):
        d.ellipse([140, 700, 940, 1200], fill=(255, 255, 255), outline=OUT, width=10)
        d.ellipse([260, 780, 820, 1120], fill=(235, 235, 235), outline=OUT, width=6)
        for k in range(6): d.ellipse([500 + k * 23, 930 + (k % 2) * 20, 510 + k * 23, 940 + (k % 2) * 20], fill=(255, 205, 60))
        txt(d, (W / 2, 640), '?', 220, fill=(255, 214, 0))
    card('assiette', 'DISPARUE !', 'IL NE RESTE QUE DU SEL', p, (255, 200, 200), (200, 40, 60))
def kevin():
    def p(im, d):
        person(d, W / 2, 820, 230, (240, 200, 160), (40, 30, 20), 'pic', 'coupable', (60, 160, 90))
        for k in range(14):
            x = 380 + (k * 47) % 330; y = 1020 + (k * 31) % 60; d.rectangle([x, y, x + 9, y + 9], fill='white', outline=OUT)
    card('kevin', "L'ACCUSÉ", 'KEVIN, LE MEILLEUR AMI', p, (255, 240, 200), (230, 150, 50))
def serveur():
    def p(im, d):
        person(d, W / 2, 820, 230, (230, 190, 150), (30, 30, 30), 'court', 'neutre', (250, 250, 250))
        d.polygon([(W / 2 - 80, 1170), (W / 2, 1210), (W / 2 - 80, 1250)], fill=OUT); d.polygon([(W / 2 + 80, 1170), (W / 2, 1210), (W / 2 + 80, 1250)], fill=OUT)
        d.ellipse([W / 2 - 110, 870, W / 2 - 5, 915], fill=OUT); d.ellipse([W / 2 + 5, 870, W / 2 + 110, 915], fill=OUT)
    card('serveur', 'TÉMOIN N°1', 'LE SERVEUR. IL A TOUT VU.', p, (230, 220, 255), (120, 90, 200))
def vote():
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W / 2, H], fill=(220, 40, 50)); d.rectangle([W / 2, 0, W, H], fill=(40, 170, 80))
    d.line([(W / 2, 0), (W / 2, H)], fill=OUT, width=14)
    txt(d, (W / 4, 800), 'C', 380, fill=(255, 255, 255), stroke=16); txt(d, (3 * W / 4, 800), 'I', 380, fill=(255, 255, 255), stroke=16)
    txt(d, (W / 4, 1060), 'COUPABLE', 70); txt(d, (3 * W / 4, 1060), 'INNOCENT', 70)
    banner(d, 300, 'À VOUS DE JUGER !', bgc=(30, 30, 40))
    im.save(f'{O}/vote.jpg', quality=92)
def verdict():
    def p(im, d):
        d.rounded_rectangle([150, 560, 930, 900], 30, fill=(255, 255, 255), outline=OUT, width=8)
        d.rounded_rectangle([180, 600, 180 + 600, 700], 20, fill=(220, 40, 50), outline=OUT, width=6); txt(d, (480, 652), 'C  80%', 58)
        d.rounded_rectangle([180, 740, 180 + 150, 840], 20, fill=(40, 170, 80), outline=OUT, width=6); txt(d, (420, 792), 'I  20%', 58, fill=(40, 170, 80), stroke=4, sc=(255, 255, 255))
        st = Image.new('RGBA', (900, 300), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([20, 20, 880, 280], 30, outline=(220, 30, 30), width=18); txt(sd, (450, 155), 'COUPABLE', 170, fill=(220, 30, 30), stroke=0)
        st = st.rotate(12, expand=True, resample=Image.BICUBIC); im.paste(st, (W // 2 - st.width // 2, 980), st)
    card('verdict', 'VERDICT', "L'AFFAIRE DE LA FRITE", p, (255, 240, 220), (120, 70, 40))
def peine():
    def p(im, d):
        fries_box(d, 330, 1030, 1.1)
        d.rounded_rectangle([560, 640, 960, 1100], 20, fill='white', outline=OUT, width=8)
        d.rectangle([560, 640, 960, 740], fill=(220, 40, 50), outline=OUT, width=8); txt(d, (760, 692), '1 MOIS', 60)
        for r in range(4):
            for c in range(5): d.line([(590 + c * 75, 780 + r * 80), (640 + c * 75, 830 + r * 80)], fill=(220, 30, 30), width=8)
        txt(d, (W / 2, 1300), '+ LA SAUCE', 110, fill=(255, 214, 0))
    card('peine', 'LA PEINE', 'DES FRITES POUR LÉA', p, (255, 240, 180), (240, 120, 40))
def affaire2():
    def p(im, d):
        d.ellipse([290, 600, 790, 1100], fill='white', outline=OUT, width=12)
        d.line([(540, 850), (540, 680)], fill=OUT, width=16); d.line([(540, 850), (540, 1010)], fill=OUT, width=10)
        txt(d, (540, 1180), '6:00', 130, fill=(255, 214, 0))
        for k, (x, y) in enumerate([(200, 700), (880, 760), (230, 1050), (860, 1100)]):
            d.ellipse([x - 35, y + 40, x + 25, y + 90], fill=OUT); d.line([(x + 22, y + 65), (x + 22, y - 60)], fill=OUT, width=10)
    card('affaire2', 'AFFAIRE N°2', 'LE CHANTEUR DE 6H DU MATIN', p, (210, 220, 255), (70, 70, 170))
def chloe():
    card('chloe', 'LA PLAIGNANTE', 'CHLOÉ, 5H DE SOMMEIL', lambda im, d: person(d, W / 2, 820, 230, (245, 205, 175), (200, 110, 40), 'queue', 'fatigue', (150, 110, 200)), (220, 210, 240), (110, 90, 160))
def douche():
    def p(im, d):
        d.rectangle([220, 560, 860, 1350], fill=(180, 225, 245), outline=OUT, width=10)
        d.ellipse([480, 520, 600, 600], fill=(200, 200, 210), outline=OUT, width=6)
        for k in range(12): d.line([(470 + k * 14, 610), (420 + k * 24, 900)], fill=(90, 160, 230), width=5)
        person(d, W / 2, 1000, 150, (240, 200, 160), (60, 40, 20), 'court', 'chante', (240, 200, 160))
        d.ellipse([W / 2 - 160, 820, W / 2 + 160, 900], fill=(255, 120, 170), outline=OUT, width=6)
        for (x, y) in [(260, 700), (800, 760), (300, 1200), (790, 1150)]:
            d.ellipse([x - 30, y + 30, x + 20, y + 75], fill=OUT); d.line([(x + 18, y + 52), (x + 18, y - 50)], fill=OUT, width=9)
    card('douche', 'TOUS LES MATINS', 'TOUJOURS FAUX. TOUJOURS À 6H.', p, (200, 240, 255), (40, 120, 200))
def theo():
    def p(im, d):
        person(d, W / 2, 820, 230, (240, 200, 160), (60, 40, 20), 'court', 'chante', (255, 255, 255))
        d.ellipse([W / 2 - 250, 560, W / 2 + 250, 690], fill=(255, 120, 170), outline=OUT, width=8)
        d.rounded_rectangle([760, 900, 840, 1150], 20, fill=(80, 200, 220), outline=OUT, width=7)
    card('theo', "L'ACCUSÉ", 'THÉO, LE COLOC', p, (255, 230, 240), (220, 90, 150))
def voisin():
    def p(im, d):
        d.rectangle([120, 750, 720, 1150], fill=(240, 240, 240), outline=OUT, width=10)
        d.rectangle([720, 880, 960, 1150], fill=(230, 60, 60), outline=OUT, width=10)
        d.rectangle([780, 910, 920, 1000], fill=(160, 220, 255), outline=OUT, width=6)
        for x in (260, 820): d.ellipse([x - 70, 1100, x + 70, 1240], fill=(40, 40, 40), outline=OUT, width=8)
        txt(d, (420, 950), 'DÉMÉNAGEMENT', 54, fill=(230, 60, 60), stroke=4, sc=(255, 255, 255))
        txt(d, (W / 2, 1380), 'ADIEU, LES 6H', 80, fill=(255, 214, 0))
    card('voisin', 'PIÈCE À CONVICTION', 'LE VOISIN DU DESSOUS', p, (220, 240, 200), (90, 150, 60))

for f in (salle, affaire, lea, toilettes, assiette, kevin, serveur, vote, verdict, peine, affaire2, chloe, douche, theo, voisin): f()
for m in ('open', 'closed'): bulldog(m).save(f'{O}/juge_{m}.png')
print('ok')
