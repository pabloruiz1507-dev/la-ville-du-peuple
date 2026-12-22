# Scènes ski HISTOIRE 2 (piège au chocolat chaud, 3 ombres, fermeture éclair, porte-clés Goudron).
# usage: SKIEURS=14 HIER=7 python3 draw_ski_hist02.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_hist01 as H
from draw_ski_hist01 import *
from draw_ski_j3 import balai
def thermos(c,x,y,s=1.0,vide=False):
    c.shadow((x-90*s,y+180*s,x+90*s,y+220*s),90,8)
    c.rect(x-70*s,y-150*s,x+70*s,y+200*s,(200,60,55),r=30,w=6*SS)
    c.rect(x-70*s,y-40*s,x+70*s,y+40*s,(240,240,245),r=4,w=4*SS)
    c.text(x,y,"CHOCO",int(34*s),fill=(120,70,40),stroke=0)
    c.rect(x-50*s,y-210*s,x+50*s,y-140*s,(90,90,100),r=14,w=5*SS)
    if not vide:
        for k in range(3): c.circ(x-30*s+k*30*s,y-250*s-k*25*s,20*s,(235,235,240),w=0)
def scene_thermos():
    c=Canvas(); nuit(c); sol(c,1350,True)
    sapin(c,180,1520,1.4,True); sapin(c,930,1480,1.2,True)
    thermos(c,540,1470,1.2)
    c.rect(330,1700,750,1790,NAVY,r=20,w=6*SS); c.text(540,1745,"LE PIÈGE",60,fill=YEL,stroke=0)
    c.save('thermos.jpg')
def scene_thermos_vide():
    c=Canvas(); nuit(c); sol(c,1350,True)
    c.d.ellipse(P(330,1640,760,1700),fill=(130,80,50))
    thermos(c,540,1440,1.2,True)
    c.text(540,1180,"VIDE !",110,fill=YEL,stroke=9)
    for i,(x,y) in enumerate([(250,1780),(820,1760)]): pied(c,x,y,0.6)
    c.save('thermos_vide.jpg')
def ombre(c,x,y,s):
    col=(15,15,25)
    c.circ(x,y-150*s,55*s,col,w=0); c.rect(x-60*s,y-110*s,x+60*s,y+60*s,col,r=40,w=0)
    for sx in (-1,1): c.line([(x+sx*55*s,y-80*s),(x+sx*95*s,y+10*s)],col,22*SS*s)
    for sx in (-1,1): c.circ(x+sx*22*s,y-160*s,8*s,(255,240,120),w=0)
def scene_ombres():
    c=Canvas(); nuit(c)
    c.poly([(0,1920),(0,1750),(1080,1100),(1080,1920)],(190,200,230))
    c.line([(0,1600),(1080,980)],(190,150,80),9*SS)
    for (x,s) in [(270,1.3),(560,0.8),(780,0.75)]:
        y=1600-(x/1080)*620
        balai(c,x,y+30,0.8)
        ombre(c,x,y+40,s)
    c.text(540,1830,"3 OMBRES",80,fill=YEL,stroke=8)
    c.save('ombres.jpg')
def scene_empreintes2():
    c=Canvas(); nuit(c); c.grad(0,1050,1080,1920,(215,225,245),(185,195,225)); c.line([(0,1050),(1080,1050)],K,LW)
    for i,(x,y) in enumerate([(200,1780),(330,1600),(450,1440),(560,1300),(650,1180)]): pied(c,x,y,1.25-i*0.13)
    for i,(x,y) in enumerate([(620,1820),(700,1660),(780,1520),(850,1390),(910,1280),(960,1180)]): pied(c,x,y,0.55-i*0.05)
    c.rect(60,1860-60,480,1880,NAVY,r=20,w=5*SS); c.text(270,1840,"TAILLE 58",48,fill=YEL,stroke=0)
    c.rect(600,1860-60,1020,1880,NAVY,r=20,w=5*SS); c.text(810,1840,"TAILLE 12",48,fill=YEL,stroke=0)
    c.save('empreintes2.jpg')
def scene_zip():
    c=Canvas(); nuit(c); sol(c,1350,True)
    c.glow(540,1450,300,(255,255,220),80)
    x0,y0=300,1260
    c.line([(x0,y0),(x0+480,y0+300)],(150,150,160),30*SS)
    for k in range(16):
        t=k/15; x=x0+480*t; y=y0+300*t
        c.rect(x-14,y-26,x+14,y+26,(200,200,210),r=3,w=3*SS)
    c.rect(x0-30,y0-60,x0+30,y0+50,(170,170,180),r=10,w=5*SS); c.circ(x0,y0+80,22,None,w=6*SS)
    random.seed(8)
    for _ in range(26):
        x=random.randint(260,820); y=random.randint(1200,1600); a=random.random()*6.28
        c.line([(x,y),(x+40*math.cos(a),y+40*math.sin(a))],(160,170,200),6*SS)
    c.text(540,1760,"FERMETURE ÉCLAIR + POILS",56,fill=YEL,stroke=8)
    c.save('zip.jpg')
def scene_cles():
    c=Canvas(); nuit(c); sol(c,1350,True)
    c.glow(540,1450,300,(255,255,220),80)
    c.circ(420,1400,60,None,w=10*SS)
    for k,dx in enumerate((-30,20)):
        x=420+dx; c.rect(x-14,1460,x+14,1640,(200,180,90),r=6,w=5*SS)
        for j in range(3): c.rect(x+14,1560+j*25,x+34,1575+j*25,(200,180,90),r=2,w=3*SS)
    c.rect(520,1330,900,1530,(250,200,50),r=24,w=6*SS)
    c.text(710,1395,"GOUDRON",58,fill=K,stroke=0); c.text(710,1470,"TRAVAUX PUBLICS",34,fill=K,stroke=0)
    c.line([(470,1380),(520,1400)],K,6*SS)
    c.text(540,1780,"UN PORTE-CLÉS...",70,fill=YEL,stroke=8)
    c.save('cles.jpg')
def scene_chalet_nuit():
    c=Canvas(); nuit(c); sol(c,1350,True)
    chalet(c,540,1600,460,300)
    ombre(c,880,1620,1.5)
    for k in range(3): c.text(820-k*60,1240-k*70,"GRRR",44+k*8,fill=YEL,stroke=6)
    c.save('chalet_nuit.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT:
    if w in SC: SC[w]()
    else: getattr(H,'scene_'+w)()
print('ok hist02')
