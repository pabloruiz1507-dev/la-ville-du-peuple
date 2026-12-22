# Scènes ski HISTOIRE 4 (la famille yéti à la buvette, puis empreinte taille 90).
# usage: python3 draw_ski_hist04.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist01 import *
import draw_ski_hist01 as H1
from draw_ski import touffes, sapin
from draw_ski_j4 import tasse, cabane
FUR=(235,238,248); FACE2=(150,170,210); CHOC=(110,60,30)
def wyeti(c,x,y,s=1.0,col=FUR,bras_haut=False,yeux='open'):
    # y = centre du corps
    for sx in (-1,1):
        c.rect(x+sx*55*s-40*s,y+120*s,x+sx*55*s+40*s,y+230*s,col,r=int(30*s),w=4*SS)
        if bras_haut and sx==1: c.line([(x+110*s,y-60*s),(x+190*s,y-200*s)],col,int(48*SS*s)); c.circ(x+190*s,y-200*s,32*s,col,w=4*SS)
        else: c.line([(x+sx*110*s,y-60*s),(x+sx*150*s,y+80*s)],col,int(48*SS*s)); c.circ(x+sx*150*s,y+80*s,32*s,col,w=4*SS)
    touffes(c,x,y,120*s,150*s,14,col,int(40*s)); c.d.ellipse(P(x-130*s,y-160*s,x+130*s,y+160*s),fill=col)
    hy=y-230*s
    touffes(c,x,hy,85*s,80*s,12,col,int(32*s)); c.circ(x,hy,95*s,col,w=0)
    c.d.ellipse(P(x-70*s,hy-35*s,x+70*s,hy+75*s),fill=FACE2,outline=K,width=4*SS)
    for sx in (-1,1):
        if yeux=='open': c.circ(x+sx*28*s,hy,15*s,W,w=3*SS); c.circ(x+sx*28*s,hy+2*s,7*s,K,w=0)
        else: c.d.arc(P(x+sx*28*s-14*s,hy-8*s,x+sx*28*s+14*s,hy+12*s),20,160,fill=K,width=int(5*SS))
    c.d.arc(P(x-30*s,hy+20*s,x+30*s,hy+58*s),20,160,fill=K,width=int(6*SS))
def bas(c,t,col=YEL,y=1840,size=66): c.text(540,y,t,size if len(t)<20 else 52,fill=col,stroke=8)
def interieur(c):
    c.grad(0,0,1080,1920,(90,55,35),(140,90,55))
    for yy in range(0,1920,120): c.line([(0,yy),(1080,yy)],(110,70,45),6*SS)
    c.rect(0,1600,1080,1920,(170,120,75),w=5*SS)
    c.glow(540,1000,380,(255,220,150),70)
def scene_petit():
    c=Canvas(); nuit(c); sol(c,1350,True)
    cabane(c,60,1700,560,360)
    c.rect(640,1300,760,1700,(120,75,40),r=8,w=5*SS); c.glow(700,1500,200,(255,230,160),80)
    wyeti(c,840,1520,0.55)
    c.rect(890,1350,1010,1430,W,r=6,w=4*SS); c.text(950,1390,"INVITÉ",22,fill=(200,60,55),stroke=0)
    bas(c,"TAILLE 12 !")
    c.save('petit.jpg')
def scene_famille():
    c=Canvas(); interieur(c)
    wyeti(c,250,1440,0.85,(230,225,240)); wyeti(c,720,1400,1.1); wyeti(c,470,1560,0.45)
    c.rect(0,1700,1080,1760,(120,75,40),w=5*SS)
    bas(c,"LA FAMILLE YÉTI",W)
    c.save('famille.jpg')
def scene_tasses():
    c=Canvas(); interieur(c); random.seed(3)
    for k in range(6):
        x=150+k*150; y=1500+random.randint(-60,120); tasse(c,x,y,0.45)
    for k in range(10): c.circ(random.randint(80,1000),random.randint(1650,1800),random.randint(10,24),(240,90,80),w=3*SS)
    for x,y in [(250,1250),(800,1220)]: c.text(x,y,"CLING !",70,fill=YEL,stroke=8)
    bas(c,"TOUTES LES TASSES",W)
    c.save('tasses.jpg')
def scene_casserole():
    c=Canvas(); interieur(c)
    wyeti(c,540,1400,1.25,bras_haut=False,yeux='closed')
    c.d.ellipse(P(330,1120,750,1230),fill=(70,70,80),outline=K,width=6*SS); c.rect(330,1160,750,1330,(150,150,165),r=20,w=6*SS)
    c.d.ellipse(P(350,1130,730,1200),fill=CHOC)
    c.text(540,1250,"GLOUP",70,fill=W,stroke=7)
    bas(c,"EN UNE GORGÉE")
    c.save('casserole.jpg')
def scene_voiture():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    x,y=540,1640
    c.rect(x-330,y-30,x+330,y+40,(40,40,48),r=16,w=6*SS)
    for wx in (x-220,x+220): c.d.ellipse(P(wx-80,y+20,wx+80,y+70),fill=(25,25,30),outline=K,width=4*SS)
    c.rect(x-110,y-20,x+110,y+20,W,r=6,w=3*SS); c.text(x,y,"GOUDRON",28,fill=K,stroke=0)
    wyeti(c,560,1370,0.8,bras_haut=True)
    c.rect(330,1560,800,1600,(190,140,85),r=8,w=5*SS)
    c.text(540,1100,"CRAAAC !",90,fill=YEL,stroke=9)
    bas(c,"TOUTE PLATE",W)
    c.save('voiture.jpg')
def scene_boule():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,130),(120,170,230))
    c.glow(540,1400,330,(200,240,255),140)
    c.circ(540,1400,190,(245,250,255),w=7*SS)
    for k in range(10):
        a=k*math.pi/5; c.line([(540+220*math.cos(a),1400+220*math.sin(a)),(540+290*math.cos(a),1400+290*math.sin(a))],(255,255,220),8*SS)
    c.text(540,1100,"UN CADEAU",80,fill=W,stroke=9)
    bas(c,"NE FOND JAMAIS",YEL)
    c.save('boule.jpg')
def scene_depart():
    c=Canvas(); c.grad(0,0,1080,1920,(250,170,120),(255,225,170))
    montagnes(c,1150,True); sol(c,1350,True)
    for x,y,s in [(120,1700,1.5),(980,1720,1.6)]: sapin(c,x,y,s,True)
    wyeti(c,700,1230,0.42); wyeti(c,600,1260,0.38,(230,225,240)); wyeti(c,520,1300,0.22,bras_haut=True)
    c.text(400,1180,"COUCOU !",54,fill=(150,80,210),stroke=6)
    bas(c,"VERS LE SOMMET",W)
    c.save('depart.jpg')
def scene_empreinte90():
    c=Canvas(); c.grad(0,0,1080,1920,(170,200,235),(235,245,255)); sol(c,1050,True)
    H1.pied(c,540,1420,2.6,(150,165,200)); H1.pied(c,880,1600,0.45,(150,165,200))
    c.rect(170,1060,520,1150,(200,60,55),r=20,w=5*SS); c.text(345,1105,"TAILLE 90",56,stroke=6)
    c.rect(760,1690,1000,1760,W,r=14,w=4*SS); c.text(880,1725,"TAILLE 12",34,fill=K,stroke=0)
    bas(c,"BEAUCOUP PLUS GRAND...",W,1850,52)
    c.save('empreinte90.jpg')
def scene_vote():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1100,"QUI EST-CE ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · ON L'INVITE AUSSI",(60,150,90)),("B · ON SE CACHE",(150,80,210))]):
        y=1260+i*240
        c.shadow((150,y+12,950,y+172),120,8,shape='rect',r=30)
        c.rect(140,y,940,y+160,col,r=30,w=7*SS); c.text(540,y+80,t,52,stroke=7)
    c.text(540,1800,"RÉPONDS EN COMMENTAIRE",50,fill=W,stroke=6)
    c.save('vote.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT: SC[w]()
print('ok hist04')
