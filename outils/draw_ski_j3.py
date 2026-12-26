# Scènes ski Jour 3 (tire-fesses amélioré : perches manches à balai + moteur de mobylette). usage: python3 draw_ski_j3.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_j2 as J
from draw_ski_j2 import *
def scene_compteur():
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ","7",(130,230,110),"HIER : 7")
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210),(240,200,60),(80,190,200)]
    for i,col in enumerate(cols): skieur(c,120+i*140,1580+(i%2)*40,col,0.85)
    c.save('compteur.jpg')
def scene_caisse70():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","70 €",(130,230,110),"7 SKIEURS x 10 €")
    for i in range(7):
        x=90+i*135; c.rect(x,1490,x+120,1570,(120,200,120),r=10,w=5*SS); c.text(x+60,1530,"10 €",32,fill=W,stroke=4)
    c.save('caisse70.jpg')
def scene_commentaire():
    c=Canvas(); bg(c,True)
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.poly([(220,1430),(200,1540),(320,1436)],W,w=0); c.line([(220,1440),(200,1540),(320,1440)],K,LW)
    c.circ(190,1180,50,(60,110,200),w=5*SS); c.text(190,1180,"E",50,fill=W,stroke=0)
    c.text(560,1180,"@ethan.grph",52,fill=(60,60,80),stroke=0)
    c.text(540,1310,"AMÉLIORE LE",70,fill=(200,60,55),stroke=6)
    c.text(540,1385,"TIRE-FESSES !!",70,fill=(200,60,55),stroke=6)
    c.text(540,1650,"COMMENTAIRE LE PLUS LIKÉ",50,fill=W,stroke=6)
    c.save('commentaire.jpg')
def balai(c,x,y,s=1.0,ang=0):
    c.line([(x,y),(x+ang*s,y+330*s)],(170,120,60),14*SS)
    bx=x+ang*s; by=y+330*s
    c.poly([(bx-55*s,by+110*s),(bx-25*s,by),(bx+25*s,by),(bx+55*s,by+110*s)],(230,190,90),w=5*SS)
    for k in range(-2,3): c.line([(bx+k*12*s,by+10*s),(bx+k*20*s,by+105*s)],(190,150,60),3*SS)
def scene_balais():
    c=Canvas(); bg(c)
    for i in range(5): balai(c,170+i*185,1100,1.0,(i-2)*10)
    c.rect(330,1640,750,1730,W,r=14,w=5*SS); c.text(540,1685,"5 BALAIS : 20 €",50,fill=K,stroke=0)
    c.text(540,1810,"LES NOUVELLES PERCHES",52,fill=W,stroke=6)
    c.save('balais.jpg')
def mobylette(c,x,y,s=1.0):
    for wx in (x-130*s,x+130*s):
        c.circ(wx,y+90*s,62*s,(40,40,45)); c.circ(wx,y+90*s,24*s,(170,170,180))
    c.poly([(x-140*s,y+40*s),(x-60*s,y-40*s),(x+90*s,y-40*s),(x+140*s,y+40*s)],(60,150,200),w=6*SS)
    c.rect(x-90*s,y-80*s,x+20*s,y-45*s,(40,40,45),r=12)
    c.line([(x+90*s,y-40*s),(x+120*s,y-150*s)],(80,80,90),10*SS); c.line([(x+90*s,y-150*s),(x+160*s,y-150*s)],K,10*SS)
    c.circ(x-160*s,y+30*s,18*s,(150,150,160))
def scene_mobylette():
    c=Canvas(); bg(c)
    mobylette(c,540,1430,1.3)
    c.rect(360,1120,720,1210,W,r=14,w=5*SS); c.text(540,1165,"45 €",60,fill=K,stroke=0)
    c.text(540,1760,"MOTEUR DE MOBYLETTE",56,fill=W,stroke=6)
    c.save('mobylette.jpg')
def scene_tirefesses():
    c=Canvas(); sky(c,(70,150,240),(210,235,255),1920); sun(c,940,800,55)
    c.poly([(0,1920),(0,1700),(1080,1080),(1080,1920)],SNOW)
    for i in range(5): sapin(c,60+i*80,1640-i*40,0.6,True)
    c.rect(990,1000,1020,1140,(140,90,50),r=4); mobylette(c,930,990,0.45)
    c.rect(120,1600,150,1760,(140,90,50),r=4)
    c.line([(135,1620),(1000,1060)],(190,150,80),9*SS)
    for t,col in [(0.25,(60,110,200)),(0.5,(60,150,90)),(0.75,(230,140,40))]:
        x=135+(1000-135)*t; y=1620+(1060-1620)*t
        balai(c,x,y,0.25,0); skieur(c,x+5,y+40,col,0.8)
    for k in range(4): c.line([(300+k*40,1720-k*6),(360+k*40,1720-k*6)],(200,210,230),5*SS)
    sx,sy=200,1780
    c.circ(sx,sy,40,(230,170,90)); c.d.arc(P(sx-22,sy-22,sx+22,sy+22),0,300,fill=K,width=5*SS)
    c.rect(sx-60,sy+22,sx+70,sy+44,(150,200,120),r=12,w=4*SS)
    panneau(c,500,1500,520,130,"VITESSE : 3 KM/H",50,col=(60,150,90))
    c.save('tirefesses.jpg')
def scene_escargot():
    c=Canvas(); bg(c,True)
    sx,sy=540,1500
    c.circ(sx,sy,110,(230,170,90)); c.d.arc(P(sx-60,sy-60,sx+60,sy+60),0,300,fill=K,width=8*SS)
    c.rect(sx-170,sy+60,sx+200,sy+120,(150,200,120),r=30,w=5*SS)
    c.line([(sx+170,sy+60),(sx+200,sy-20)],K,6*SS); c.line([(sx+190,sy+60),(sx+240,sy-10)],K,6*SS)
    c.text(540,1180,"ESCARGOT",96,fill=W,stroke=8); c.text(540,1300,"BATTU",120,fill=(255,90,80),stroke=9)
    c.save('escargot.jpg')
def scene_klaxon():
    c=Canvas(); bg(c)
    c.poly([(380,1400),(640,1300),(640,1600),(380,1500)],(240,200,60),w=6*SS)
    c.circ(330,1450,80,(230,60,50))
    for r in (80,140,200): c.d.arc(P(640-r+40,1450-r,640+r+40,1450+r),-40,40,fill=W,width=8*SS)
    c.text(540,1180,"TUUUT !",110,fill=YEL,stroke=9)
    c.rect(360,1650,720,1740,W,r=14,w=5*SS); c.text(540,1695,"KLAXON : 5 €",50,fill=K,stroke=0)
    c.save('klaxon.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and v.__module__==__name__}
for w in WANT: SC[w]()
print('ok j3')
