# Scènes ski HISTOIRE 8 (le trou derrière le mur = tunnel de Goudron, plan B par-dessous, 2 bulldozers dans le tunnel).
# usage: python3 draw_ski_hist08.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H8WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j9 import *
from draw_ski_hist03 import costume
ORANGE=(255,140,40); SNOW=(235,240,250)
def sol_nuit(c,y=1450): c.rect(0,y,1080,1920,(200,210,235),w=0)
def trou_n(c,x,y,rx=150,ry=60): c.d.ellipse(P(x-rx,y-ry,x+rx,y+ry),fill=(15,15,25),outline=K,width=5*SS)
def boules(c,pts):
    for x,y,r in pts: c.circ(x,y,r,SNOW,w=4*SS)
def goudron(c,x,y,s=0.5,lampe=True):
    costume(c,x,y,s,tete='homme')
    if lampe:
        hy=y-250*s; c.glow(x,hy-120*s,120,(255,250,190),130); c.circ(x,hy-110*s,22*s+6,(255,250,200),w=4*SS)
def scene_hook8():
    c=Canvas(); nuit(c); sol_nuit(c,1480); mur(c,60,1020,1200,1480)
    trou_n(c,540,1650,170,60); boules(c,[(420,1380,34),(640,1300,40),(760,1420,30),(300,1500,26)])
    c.text(540,1100,"QUI CREUSE ?",96,fill=YEL,stroke=9); bas(c,"SOUS LE MUR...",W,1840,64)
    c.save('hook8.jpg')
def scene_compteur49():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"49",170,fill=W,stroke=8)
    c.rect(760,1040,1010,1150,(60,170,80),r=20,w=5*SS); c.text(885,1095,"+ 1",70,stroke=6)
    bas(c,"BIENVENUE À TOI !",YEL,1830,60); c.save('compteur49.jpg')
def scene_trou8():
    c=Canvas(); bg(c,True); mur(c,30,1050,1150,1500); c.rect(0,1500,1080,1920,SNOW,w=0)
    trou_n(c,540,1650,170,65); c.text(540,1800,"UN TROU TOUT ROND",64,fill=(200,60,55),stroke=7)
    c.save('trou8.jpg')
def scene_cachette8():
    c=Canvas(); nuit(c); sol_nuit(c,1560); bulldozer(c,560,1700,1.3)
    c.rect(330,1330,560,1390,W,r=10,w=4*SS); c.text(445,1360,"DAMEUSE",32,fill=K,stroke=0)
    wyeti(c,860,1560,0.32); c.circ(980,1520,40,(255,214,172)); c.circ(980,1480,26,(225,225,235))
    c.text(540,1100,"3 H DU MATIN",90,fill=YEL,stroke=9); bas(c,"CACHÉS DERRIÈRE LA DAMEUSE",W,1850,44)
    c.save('cachette8.jpg')
def scene_pouf():
    c=Canvas(); nuit(c); sol_nuit(c,1500); trou_n(c,540,1620,180,60)
    for k in range(5): c.line([(540,1580),(300+k*120,1250+abs(k-2)*40)],(220,230,250),5*SS)
    boules(c,[(300,1250,40),(420,1210,44),(540,1190,48),(660,1210,44),(780,1250,40)])
    c.text(540,1100,"POUF !",130,fill=W,stroke=10); bas(c,"TOUTES LES 10 SECONDES",YEL,1840,54)
    c.save('pouf.jpg')
def thermos(c,x,y,s=1.0):
    c.rect(x-50*s,y-170*s,x+50*s,y+40*s,(200,50,50),r=20,w=5*SS); c.rect(x-40*s,y-210*s,x+40*s,y-165*s,(80,80,90),r=10,w=4*SS)
    for k in range(3): c.line([(x-20+k*20,y-230*s),(x-30+k*20,y-300*s)],(240,240,250),5*SS)
def scene_thermos():
    c=Canvas(); nuit(c); sol_nuit(c,1500); trou_n(c,380,1640,150,55); thermos(c,720,1640,1.2)
    c.text(540,1100,"LE PIÈGE",110,fill=YEL,stroke=9); bas(c,"THERMOS DE CHOCOLAT CHAUD",W,1850,44)
    c.save('thermos.jpg')
def gant(c,x,y,s=1.0):
    c.rect(x-70*s,y-160*s,x+70*s,y+60*s,ORANGE,r=40,w=5*SS)
    for k in range(4): c.rect(x-70*s+k*36*s,y-250*s,x-40*s+k*36*s,y-120*s,ORANGE,r=14,w=4*SS)
    c.rect(x-95*s,y-60*s,x-50*s,y+10*s,ORANGE,r=14,w=4*SS)
def scene_gant():
    c=Canvas(); nuit(c); sol_nuit(c,1550); trou_n(c,540,1650,190,60); gant(c,540,1600,1.3)
    c.rect(330,1270,750,1340,W,r=10,w=4*SS); c.text(540,1305,"GOUDRON T.P.",44,fill=(200,60,55),stroke=0)
    c.text(540,1110,"UNE MAIN !",100,fill=YEL,stroke=9); bas(c,"UN GANT ORANGE",ORANGE,1840,64)
    c.save('gant.jpg')
def scene_tire():
    c=Canvas(); nuit(c); sol_nuit(c,1550); trou_n(c,760,1680,170,55); gant(c,700,1560,0.6)
    S.mamie(c,330,1440); c.line([(420,1460),(650,1560)],ORANGE,14*SS)
    c.text(540,1110,"FORT.",110,fill=W,stroke=9); bas(c,"TRÈS FORT.",YEL,1840,80)
    c.save('tire.jpg')
def scene_mineur():
    c=Canvas(); nuit(c); sol_nuit(c,1600); trou_n(c,540,1760,220,60)
    goudron(c,540,1480,0.6); pelle(c,760,1700)
    c.text(540,1100,"M. GOUDRON !",96,fill=YEL,stroke=9); bas(c,"CASQUE DE MINEUR + PELLE",W,1880,42)
    c.save('mineur.jpg')
def scene_planb8():
    c=Canvas(); nuit(c); sol_nuit(c,1500)
    c.rect(120,1100,960,1480,NAVY,r=30,w=8*SS)
    c.text(540,1180,"PLAN B",90,fill=YEL,stroke=8)
    c.text(540,1290,"PAR-DESSUS ? NON.",54,fill=W,stroke=0); c.text(540,1390,"PAR-DESSOUS !",76,fill=(255,90,80),stroke=6)
    bas(c,"SIGNÉ GOUDRON",ORANGE,1800,60); c.save('planb8.jpg')
def scene_tunnel():
    c=Canvas(); sky(c,(20,25,60),(50,60,110),1920)
    c.poly([(0,1250),(1080,1100),(1080,1920),(0,1920)],SNOW)
    c.rect(470,1020,540,1170,ICE,w=4*SS); c.text(505,1100,"MUR",24,fill=K,stroke=0)
    buvette(c,780,1140)
    pts=[(60,1700),(300,1640),(500,1560),(700,1470),(880,1300)]
    for i in range(len(pts)-1): c.line([pts[i],pts[i+1]],(40,35,40),70*SS)
    for i in range(len(pts)-1): c.line([pts[i],pts[i+1]],(90,70,60),10*SS)
    c.text(250,1800,"BAS DE LA PISTE",44,fill=K,stroke=0); c.text(540,1880,"UN TUNNEL SOUS LA NEIGE",54,fill=(200,60,55),stroke=5)
    c.save('tunnel.jpg')
def scene_rigole():
    c=Canvas(); nuit(c); sol_nuit(c,1650); goudron(c,300,1450,0.55); thermos(c,430,1420,0.5)
    c.rect(500,1120,1040,1340,W,r=40,w=6*SS); c.poly([(560,1330),(470,1420),(640,1335)],W,w=0)
    c.text(770,1190,"LE TUNNEL...",50,fill=K,stroke=0); c.text(770,1270,"PAS POUR MOI !",50,fill=(200,60,55),stroke=0)
    bas(c,"HA HA HA",YEL,1840,70); c.save('rigole.jpg')
def scene_tremble():
    c=Canvas(); nuit(c); sol_nuit(c,1300)
    random.seed(3)
    for k in range(6):
        x=100+k*170; c.line([(x,1300),(x+40,1420),(x-20,1540),(x+30,1680)],(60,60,80),7*SS)
    c.text(540,1120,"VROUM...",110,fill=W,stroke=9); bas(c,"SOUS NOS PIEDS",YEL,1840,70)
    c.save('tremble.jpg')
def scene_phares8():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.circ(540,1450,420,(40,35,40),w=8*SS); c.circ(540,1450,330,(15,12,18),w=0)
    for x in (430,650): c.glow(x,1450,160,(255,250,190),200); c.circ(x,1450,55,(255,255,220),w=5*SS)
    c.text(540,1110,"AU FOND DU TUNNEL",70,fill=YEL,stroke=9); bas(c,"LES 2 DERNIERS BULLDOZERS",W,1850,46)
    c.save('phares8.jpg')
def scene_lundi():
    c=Canvas(); bg(c,True)
    c.rect(280,1100,800,1620,W,r=30,w=8*SS); c.rect(280,1100,800,1240,(200,60,55),r=30,w=8*SS)
    c.text(540,1170,"LUNDI",70,stroke=6); c.text(540,1420,"23",220,fill=K,stroke=0)
    bas(c,"DANS 2 JOURS. AGIR CETTE NUIT.",YEL,1820,40); c.save('lundi.jpg')
def scene_vote8():
    c=Canvas(); nuit(c); sol_nuit(c,1500)
    c.text(540,1080,"CETTE NUIT ON FAIT QUOI ?",52,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · BOUCHER AU CANON À NEIGE",(200,60,55)),("B · CHOCOLAT CHAUD QUI GÈLE",(60,110,200)),("C · LE GRAND YÉTI S'ASSOIT",(150,80,210))]):
        y=1170+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,42,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote8.jpg')
def scene_tague8():
    c=Canvas(); bg(c,True); c.rect(0,1500,1080,1920,(240,215,150),w=0)
    trou_n(c,700,1650,170,55); pelle(c,900,1660)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI CREUSE DES TROUS À LA PLAGE",W,1850,42)
    c.save('tague8.jpg')
SC8={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H8WANT: SC8[w]()
