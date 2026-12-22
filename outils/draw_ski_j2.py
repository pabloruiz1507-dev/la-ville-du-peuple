# Scènes ski Jour 2 (tire-fesses maison). usage: python3 draw_ski_j2.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import draw_ski as S
from draw_ski import *
W=(255,255,255); NAVY=(25,30,62); YEL=(255,214,60)
NOMS=os.environ.get('NOMS','cupdom._suisse,???,???,???').split(',')
def tableau(c,titre,val,col,sous=None):
    c.shadow((150,1100,930,1420),130,12,shape='rect',r=30)
    c.rect(140,1080,940,1400,NAVY,r=30,w=7*SS)
    c.text(540,1150,titre,44,fill=YEL,stroke=0)
    c.text(540,1275,val,150,fill=col,stroke=8)
    if sous: c.text(540,1365,sous,40,fill=W,stroke=0)
def bg(c,neige=False): sky(c,(70,120,200),(170,205,240)); montagnes(c,1150,neige); sol(c,1350,neige)
def skieur(c,x,y,col,s=1.0):
    c.line([(x-40*s,y+95*s),(x+60*s,y+95*s)],K,10*SS)
    c.rect(x-25*s,y-10*s,x+25*s,y+90*s,col,r=20*s)
    c.circ(x,y-45*s,34*s,(255,214,172)); c.d.chord(P(x-36*s,y-85*s,x+36*s,y-30*s),180,360,fill=dark(col,0.8),outline=K,width=LW)
    c.rect(x-30*s,y-55*s,x+30*s,y-38*s,(60,60,70),r=8,w=3*SS)
def scene_compteur():
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ","4","(155,230,120)" and (130,230,110),"HIER : 0")
    for i,col in enumerate([(200,60,55),(60,110,200),(60,150,90),(230,140,40)]): skieur(c,200+i*230,1560,col,1.1)
    c.save('compteur.jpg')
def caisse(name,val,col,toile=False):
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION",val,col,"4 SKIEURS x 10 €" if not toile else "TOUT DÉPENSÉ")
    if toile:
        for a in range(6): c.line([(880,1100),(880-110*math.cos(a*0.3),1100+110*math.sin(a*0.3))],(230,230,240),3*SS)
        for r in (40,75,105): c.d.arc(P(880-r,1100-r,880+r,1100+r),90,180,fill=(230,230,240),width=3*SS)
    else:
        for i in range(4):
            x=230+i*200; c.rect(x,1490,x+150,1580,(120,200,120),r=10,w=5*SS); c.text(x+75,1535,"10 €",40,fill=W,stroke=5)
    c.save(name)
def scene_caisse40(): caisse('caisse40.jpg',"40 €",(130,230,110))
def scene_caisse0(): caisse('caisse0.jpg',"0 €",(255,90,80),True)
def scene_commentaire():
    c=Canvas(); bg(c,True)
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.poly([(220,1430),(200,1540),(320,1436)],W,w=0); c.line([(220,1440),(200,1540),(320,1440)],K,LW)
    c.circ(190,1180,50,(200,40,40),w=5*SS); c.rect(170,1170,210,1190,W,r=2,w=0); c.rect(180,1160,200,1200,W,r=2,w=0)
    c.text(560,1180,"@cupdom._suisse",48,fill=(60,60,80),stroke=0)
    c.text(540,1320,"UN TIRE-FESSES !!!",84,fill=(200,60,55),stroke=6)
    c.text(820,1400,"3 LIKES",40,fill=(220,50,80),stroke=0)
    c.text(540,1650,"COMMENTAIRE LE PLUS LIKÉ",50,fill=W,stroke=6)
    c.save('commentaire.jpg')
def scene_prix():
    c=Canvas(); bg(c)
    panneau(c,90,1080,420,260,"TIRE-FESSES\nNEUF",56,col=(60,110,200))
    panneau(c,570,1080,420,260,"MA\nCAISSE",60,col=(200,60,55))
    c.text(300,1470,"40 000 €",92,fill=YEL,stroke=8); c.text(780,1470,"40 €",110,fill=(255,90,80),stroke=8)
    c.text(540,1470,"≠",90,fill=W,stroke=8)
    c.save('prix.jpg')
def tondeuse(c,x,y):
    c.rect(x,y,x+200,y+110,(220,60,50),r=20)
    c.rect(x+40,y-50,x+160,y,(60,60,70),r=10)
    for wx in (x+30,x+170): c.circ(wx,y+120,32,(40,40,45))
    c.text(x+100,y+55,"VROUM?",30,fill=W,stroke=4)
def scene_corde():
    c=Canvas(); bg(c)
    # corde enroulée + tondeuse + étiquettes
    for r in range(60,150,18): c.d.ellipse(P(260-r,1460-r*0.6,260+r,1460+r*0.6),outline=(190,150,80),width=12*SS)
    tondeuse(c,640,1400)
    c.rect(160,1150,380,1240,W,r=14,w=5*SS); c.text(270,1195,"30 €",56,fill=K,stroke=0)
    c.rect(630,1150,850,1240,W,r=14,w=5*SS); c.text(740,1195,"10 €",56,fill=K,stroke=0)
    c.text(540,1720,"CORDE + MOTEUR DE TONDEUSE",46,fill=W,stroke=6)
    c.save('corde.jpg')
def scene_tirefesses():
    c=Canvas(); sky(c,(70,150,240),(210,235,255),1920); sun(c,940,800,55)
    # pente
    c.poly([(0,1920),(0,1700),(1080,1080),(1080,1920)],SNOW)
    for i in range(5): sapin(c,60+i*80,1640-i*40,0.6,True)
    # poteaux + corde
    c.rect(990,1000,1020,1140,(140,90,50),r=4); tondeuse(c,880,1000)
    c.rect(120,1600,150,1760,(140,90,50),r=4)
    c.line([(135,1620),(1000,1060)],(190,150,80),9*SS)
    # skieurs accrochés
    for t,col in [(0.3,(60,110,200)),(0.55,(60,150,90)),(0.78,(230,140,40))]:
        x=135+(1000-135)*t; y=1620+(1060-1620)*t; skieur(c,x,y+60,col,0.9); c.line([(x,y),(x+5,y+30)],K,5*SS)
    # escargot
    sx,sy=520,1530
    c.circ(sx,sy,45,(230,170,90)); c.d.arc(P(sx-25,sy-25,sx+25,sy+25),0,300,fill=K,width=5*SS)
    c.rect(sx-70,sy+25,sx+80,sy+50,(150,200,120),r=12,w=4*SS)
    panneau(c,560,1500,470,130,"VITESSE : 1 KM/H",48,col=(200,60,55))
    c.save('tirefesses.jpg')
def scene_casiers():
    c=Canvas(); c.grad(0,0,1080,1920,(120,85,60),(90,60,40))
    for y in range(0,1920,60): c.line([(0,y),(1080,y)],(100,70,48),4*SS)
    cols=[(60,110,200),(200,60,55),(60,150,90),(230,140,40)]
    labels=NOMS+["LIBRE"]*4
    for k in range(8):
        r,i=divmod(k,4); x=40+i*255; y=1080+r*400; col=cols[(i+r)%4]
        c.shadow((x+8,y+10,x+238,y+380),120,8,shape='rect',r=14)
        c.rect(x,y,x+230,y+370,col,r=14)
        c.text(x+115,y+60,str(k+1),56,stroke=5)
        c.circ(x+195,y+190,12,(230,230,235),w=4*SS)
        c.rect(x+12,y+260,x+218,y+330,W,r=8,w=4*SS)
        l=labels[k]; c.text(x+115,y+295,l,22 if len(l)>11 else 30,fill=(30,30,35),stroke=0)
    c.save('casiers.jpg')
def scene_choix():
    c=Canvas(); sky(c); cloud(c,700,520,0.8); montagnes(c,1100,True); sol(c,1300,True)
    for i,(t,col) in enumerate([("PISTE DE LUGE ?",(60,110,200)),("CANON À NEIGE ?",(200,60,55)),("CHOCOLAT CHAUD ?",(150,80,210))]):
        y=1080+i*230; x=120+(i%2)*80
        c.shadow((x+10,y+12,x+760,y+182),120,8,shape='rect',r=30)
        c.rect(x,y,x+750,y+170,col,r=30,w=7*SS); c.text(x+375,y+85,t,64,stroke=7)
    c.save('choix.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and v.__module__==__name__}
for w in sys.argv[2:]: SC[w]()
print('ok j2')
