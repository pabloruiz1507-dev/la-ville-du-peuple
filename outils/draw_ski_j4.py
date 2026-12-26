# Scènes ski Jour 4 (buvette à chocolat chaud). usage: python3 draw_ski_j4.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_j2 as J
from draw_ski_j2 import *
from draw_ski_j3 import mobylette
BROWN=(120,70,40); CHOC=(110,60,30)
def scene_compteur():
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ","19",(130,230,110),"HIER MIDI : 7")
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210),(240,200,60),(80,190,200)]
    for i in range(10): skieur(c,70+i*105,1560+(i%2)*60,cols[i%7],0.7)
    c.save('compteur.jpg')
def scene_caisse190():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","190 €",(130,230,110),"19 SKIEURS x 10 €")
    for i in range(19):
        x=60+(i%10)*97; y=1480+(i//10)*95
        c.rect(x,y,x+88,y+70,(120,200,120),r=8,w=4*SS); c.text(x+44,y+35,"10 €",26,fill=W,stroke=3)
    c.save('caisse190.jpg')
def scene_caisse45():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","45 €",(255,200,80),"190 € - 145 €")
    c.save('caisse45.jpg')
def scene_commentaire():
    c=Canvas(); bg(c,True)
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.poly([(220,1430),(200,1540),(320,1436)],W,w=0); c.line([(220,1440),(200,1540),(320,1440)],K,LW)
    c.circ(190,1180,50,(60,110,200),w=5*SS); c.text(190,1180,"E",50,fill=W,stroke=0)
    c.text(560,1180,"@ethan.grph",52,fill=(60,60,80),stroke=0)
    c.text(540,1310,"CHOCOLAT",80,fill=CHOC,stroke=6)
    c.text(540,1390,"CHAUD !!!!",80,fill=CHOC,stroke=6)
    c.text(540,1650,"COMMENTAIRE LE PLUS LIKÉ",50,fill=W,stroke=6)
    c.save('commentaire.jpg')
def scene_canon():
    c=Canvas(); bg(c,True)
    x,y=540,1430
    c.rect(x-40,y,x+40,y+260,(150,150,160),r=10)
    c.poly([(x-60,y-30),(x+260,y-210),(x+320,y-110),(x+10,y+60)],(230,230,240),w=6*SS)
    c.circ(x+290,y-160,70,(200,200,210),w=6*SS); c.circ(x+290,y-160,40,(90,90,100),w=4*SS)
    flocons(c,40,5)
    c.rect(200,1080,880,1200,W,r=20,w=6*SS); c.text(540,1140,"CANON À NEIGE : 4 000 €",50,fill=K,stroke=0)
    c.line([(220,1220),(860,1060)],(220,40,40),18*SS); c.line([(220,1060),(860,1220)],(220,40,40),18*SS)
    c.text(540,1810,"TROP CHER...",80,fill=W,stroke=8)
    c.save('canon.jpg')
def cabane(c,x,base,w=520,h=330,bache=True):
    for i in range(5):  # palettes
        y=base-h+i*(h/5); c.rect(x,y,x+w,y+h/5-8,(200,160,100),r=4,w=4*SS)
    if bache: c.poly([(x-60,base-h+10),(x+w/2,base-h-170),(x+w+60,base-h+10)],(60,120,200),w=6*SS)
    c.rect(x+60,base-h*0.55,x+w-60,base-h*0.25,(250,240,220),r=10,w=5*SS)
def scene_buvette():
    c=Canvas(); bg(c,True)
    cabane(c,280,1700)
    c.text(540,1568,"CHOCOLAT 2 €",46,fill=CHOC,stroke=0)
    # client poilu de dos
    c.circ(880,1560,120,(245,248,255)); c.circ(880,1400,85,(245,248,255))
    for a in range(10): c.line([(880+110*math.cos(a*0.63),1560+110*math.sin(a*0.63)),(880+140*math.cos(a*0.63),1560+140*math.sin(a*0.63))],(205,220,245),8*SS)
    c.text(860,1240,"?",120,fill=YEL,stroke=8)
    panneau(c,150,1010,600,130,"BUVETTE DU MONT",52,col=(200,60,55))
    c.save('buvette.jpg')
def scene_cabane():
    c=Canvas(); bg(c,True)
    cabane(c,280,1650)
    c.rect(330,1700,750,1790,W,r=14,w=5*SS); c.text(540,1745,"3 PALETTES + 1 BÂCHE : 40 €",34,fill=K,stroke=0)
    c.text(540,1100,"LA CABANE",90,fill=W,stroke=8)
    c.save('cabane.jpg')
def scene_casserole():
    c=Canvas(); bg(c)
    c.d.ellipse(P(240,1250,840,1380),fill=(70,70,80),outline=K,width=LW)
    c.rect(240,1310,840,1640,(170,175,185),r=30)
    c.d.ellipse(P(250,1255,830,1370),fill=CHOC,outline=K,width=4*SS)
    c.line([(840,1360),(1040,1300)],(60,60,70),26*SS)
    for k in range(3): c.line([(400+k*140,1230),(420+k*140,1130),(400+k*140,1040)],(240,240,245),8*SS)
    c.rect(360,1690,720,1780,W,r=14,w=5*SS); c.text(540,1735,"CASSEROLE GÉANTE : 25 €",34,fill=K,stroke=0)
    c.save('casserole.jpg')
def tablette(c,x,y,a=0):
    c.rect(x,y,x+180,y+110,CHOC,r=8,w=5*SS)
    for i in range(1,4): c.line([(x+i*45,y+6),(x+i*45,y+104)],(80,40,20),3*SS)
    c.line([(x+6,y+55),(x+174,y+55)],(80,40,20),3*SS)
def scene_chocolat():
    c=Canvas(); bg(c)
    for r in range(4):
        for i in range(5): tablette(c,70+i*190+(r%2)*40,1120+r*130)
    c.rect(340,1700,740,1790,W,r=14,w=5*SS); c.text(540,1745,"CHOCOLAT : 80 €",44,fill=K,stroke=0)
    c.save('chocolat.jpg')
def scene_touille():
    c=Canvas(); bg(c,True)
    J.S.mamie(c,250,1420)
    c.rect(560,1450,940,1700,(170,175,185),r=20); c.d.ellipse(P(560,1410,940,1490),fill=CHOC,outline=K,width=4*SS)
    mobylette(c,760,1270,0.55)
    c.line([(760,1320),(750,1450)],(150,100,55),12*SS)
    for k in range(5): c.circ(600+k*70,1380-k*25,18,CHOC,w=3*SS)
    c.text(540,1830,"TOUILLÉ À LA MOBYLETTE",54,fill=W,stroke=7)
    c.save('touille.jpg')
def tasse(c,x,y,s=1.0):
    c.rect(x-80*s,y-90*s,x+80*s,y+90*s,(240,90,80),r=20*s)
    c.d.ellipse(P(x-80*s,y-110*s,x+80*s,y-70*s),fill=CHOC,outline=K,width=4*SS)
    c.d.arc(P(x+50*s,y-50*s,x+140*s,y+50*s),-90,90,fill=K,width=int(14*SS*s))
    for k in range(3): c.line([(x-40*s+k*40*s,y-130*s),(x-30*s+k*40*s,y-200*s)],(240,240,245),6*SS)
def scene_tasse():
    c=Canvas(); bg(c,True)
    tasse(c,540,1330,1.6)
    c.rect(220,1560,860,1660,W,r=16,w=6*SS); c.text(540,1610,"LA TASSE : 2 €",58,fill=K,stroke=0)
    c.text(540,1770,"GRATUIT POUR ETHAN",64,fill=YEL,stroke=7)
    c.save('tasse.jpg')
def scene_cadenas():
    c=Canvas(); bg(c,True)
    cabane(c,280,1700)
    c.d.arc(P(430,1230,650,1450),180,360,fill=(150,150,160),width=30*SS)
    c.rect(400,1330,680,1560,(240,200,60),r=26,w=7*SS); c.circ(540,1430,24,K,w=0); c.rect(530,1430,550,1500,K,r=4,w=0)
    c.text(540,1110,"ANTI-VOLEUR",80,fill=W,stroke=8)
    c.save('cadenas.jpg')
def scene_choix():
    c=Canvas(); sky(c); cloud(c,700,520,0.8); montagnes(c,1100,True); sol(c,1300,True)
    for i,(t,col) in enumerate([("PISTE DE LUGE ?",(60,110,200)),("CABINE EN CADDIE ?",(200,60,55)),("TA PROPRE IDÉE ?",(150,80,210))]):
        y=990+i*240; x=120+(i%2)*80
        c.shadow((x+10,y+12,x+760,y+182),120,8,shape='rect',r=30)
        c.rect(x,y,x+750,y+170,col,r=30,w=7*SS); c.text(x+375,y+85,t,60,stroke=7)
    c.save('choix.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT: SC[w]()
print('ok j4')
