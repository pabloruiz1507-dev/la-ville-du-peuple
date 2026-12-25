# Scènes ski Jour 7 (bureau de Goudron fermé, toit de la buvette, canon à neige maison, mamie bonhomme de neige).
# usage: python3 draw_ski_j7.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J7WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist05 import *
import draw_ski as S
import draw_ski_j2 as J
from draw_ski_j2 import bg, tableau
from draw_ski_j6 import etiquette
def com7(c,pseudo,l1,l2,col,b):
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.circ(190,1180,50,col,w=5*SS); c.text(190,1180,pseudo[0].upper(),50,fill=W,stroke=0)
    c.text(560,1180,"@"+pseudo,46,fill=(60,60,80),stroke=0)
    c.text(540,1310,l1,64 if len(l1)<16 else 50,fill=(200,60,55),stroke=5); c.text(540,1390,l2,58 if len(l2)<16 else 48,fill=(200,60,55),stroke=5)
    bas(c,b,YEL)
def scene_depart():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"21",170,fill=W,stroke=8)
    c.rect(780,1040,1000,1150,(200,60,55),r=20,w=5*SS); c.text(890,1095,"- 1",70,stroke=6)
    bas(c,"QUI EST PARTI ?",W,1830,64)
    c.save('depart.jpg')
def scene_evier():
    c=Canvas(); interieur(c)
    c.rect(150,1400,930,1520,(170,175,190),r=20,w=6*SS); c.rect(220,1420,860,1500,(110,150,200),r=14,w=4*SS)
    for k in range(6): c.circ(300+k*95,1385-(k%2)*30,48,(240,240,250),w=4*SS)
    c.text(540,1120,"PERSONNE",80,fill=YEL,stroke=8); c.text(540,1220,"À LA VAISSELLE",64,fill=W,stroke=7)
    bas(c,"GOUDRON N'EST PAS VENU",W,1840,52)
    c.save('evier.jpg')
def scene_vote():
    c=Canvas(); bg(c,True); com7(c,"benjamin_mrll","VOIR","MR GOUDRON",(60,150,90),"VOTE B : GAGNÉ")
    c.save('vote.jpg')
def scene_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(150,150,160),(110,110,120))
    c.rect(280,1000,800,1900,(120,80,50),r=10,w=7*SS)
    c.rect(360,1080,720,1180,(230,230,235),r=8,w=4*SS); c.text(540,1130,"GOUDRON T.P.",44,fill=K,stroke=0)
    c.circ(730,1500,22,(230,200,80),w=4*SS)
    c.shadow((330,1270,760,1560),110,8,shape='rect',r=8)
    c.rect(320,1260,750,1550,(255,250,200),r=8,w=5*SS)
    for i,l in enumerate(["PARTI ACHETER","DES BULLDOZERS","SIGNÉ : G."]): c.text(535,1330+i*85,l,46 if i<2 else 38,fill=(60,60,140) if i==2 else K,stroke=0)
    c.text(540,1780,"FERMÉ !",80,fill=YEL,stroke=9)
    c.save('porte.jpg')
def scene_cesoir():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    c.rect(150,1060,930,1300,(200,60,55),r=30,w=7*SS); c.text(540,1130,"CE SOIR, 20 H",76,stroke=7); c.text(540,1230,"HISTOIRE 6",66,fill=YEL,stroke=6)
    bas(c,"YVON RETOURNE LE CHERCHER",W,1840,46)
    c.save('cesoir.jpg')
def scene_caisse438():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","438 EUROS",(130,230,110),"228 + 21 SKIEURS x 10 EUROS")
    for i in range(21):
        x=60+(i%11)*88; y=1470+(i//11)*95
        c.rect(x,y,x+80,y+70,(120,200,120),r=8,w=4*SS); c.text(x+40,y+35,"10",26,fill=W,stroke=3)
    c.save('caisse438.jpg')
def scene_sanstoit():
    c=Canvas(); bg(c,True)
    c.rect(200,1420,880,1760,(140,95,60),w=6*SS)
    c.rect(330,1520,520,1640,(255,220,150),r=8,w=5*SS)
    for k in range(25): c.circ(random.randint(220,860),random.randint(1430,1740),8,W,w=0)
    c.text(540,1120,"URGENCE",90,fill=(255,90,80),stroke=9); c.text(540,1250,"PLUS DE TOIT",70,fill=W,stroke=8)
    bas(c,"IL NEIGE DANS LA BUVETTE",YEL,1850,48)
    c.save('sanstoit.jpg')
def scene_tole():
    c=Canvas(); bg(c,True)
    c.rect(200,1460,880,1760,(140,95,60),w=6*SS)
    c.poly([(160,1470),(540,1300),(920,1470)],(170,180,190))
    for k in range(9): c.line([(200+k*80,1460),(540,1310)],(120,130,140),4*SS)
    S.mamie(c,250,1580)
    c.text(700,1150,"TOC TOC",70,fill=YEL,stroke=8)
    etiquette(c,"TÔLE ONDULÉE : 35 EUROS")
    c.text(540,1870,"CLOUÉE À LA CHAUSSURE",44,fill=W,stroke=6)
    c.save('tole.jpg')
def frigo(c,x,y,s=1.0):
    c.rect(x-110*s,y-200*s,x+110*s,y+200*s,(235,240,245),r=int(20*s),w=6*SS)
    c.line([(x-110*s,y-40*s),(x+110*s,y-40*s)],K,5*SS); c.rect(x+70*s,y-160*s,x+85*s,y-80*s,(150,150,160),r=4)
def scene_canon7():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.rect(100,1040,980,1240,(60,110,200),r=30,w=7*SS); c.text(540,1100,"CONSTRUCTION DU JOUR",44,fill=YEL,stroke=6); c.text(540,1180,"CANON À NEIGE MAISON",56,stroke=7)
    frigo(c,330,1560,1.0)
    c.rect(480,1480,760,1560,(230,120,40),r=20,w=5*SS); c.poly([(760,1490),(940,1440),(940,1600),(760,1550)],(230,120,40))
    bas(c,"PERSONNE N'A VOTÉ : YVON CHOISIT",W,1850,40)
    c.save('canon7.jpg')
def scene_pieces():
    c=Canvas(); bg(c,True)
    frigo(c,220,1480,0.8)
    c.rect(400,1430,620,1500,(230,120,40),r=18,w=5*SS); c.poly([(620,1440),(720,1410),(720,1530),(620,1490)],(230,120,40))
    for k in range(5): c.rect(780+(k%2)*90,1380+(k//2)*110,860+(k%2)*90,1470+(k//2)*110,(190,225,250),r=10,w=4*SS)
    for i,l in enumerate(["SOUFFLEUR DE FEUILLES : 40","VIEUX FRIGO : 60","10 SACS DE GLAÇONS : 10"]):
        c.text(540,1680+i*70,l,44,fill=W,stroke=6)
    c.text(540,1130,"110 EUROS",100,fill=(130,230,110),stroke=9)
    c.save('pieces.jpg')
def scene_neige():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    frigo(c,200,1550,0.8)
    c.poly([(300,1480),(1000,1250),(1000,1500),(300,1560)],(240,245,255))
    random.seed(3)
    for k in range(60): c.circ(random.randint(350,1000),random.randint(1260,1540),random.choice([10,14,18]),W,w=2*SS)
    S.mamie(c,820,1600)
    c.text(540,1100,"FFFFFF !",110,fill=W,stroke=10)
    bas(c,"DIRECT SUR MAMIE",YEL)
    c.save('neige.jpg')
def scene_bonhomme():
    c=Canvas(); bg(c,True)
    c.circ(540,1600,190,W,w=6*SS); c.circ(540,1330,130,W,w=6*SS)
    for ex in (495,585): c.circ(ex,1310,18,K,w=0)
    c.poly([(540,1340),(640,1360),(540,1375)],(240,140,40))
    c.d.chord(P(450,1170,630,1290),180,360,fill=(225,225,235),outline=K,width=LW)
    c.text(540,1080,"MAMIE ?",90,fill=YEL,stroke=9)
    c.rect(700,1170,1010,1280,W,r=20,w=5*SS); c.text(855,1225,"ENCORE !",52,fill=(200,60,55),stroke=0)
    bas(c,"BONHOMME DE NEIGE",W,1860,56)
    c.save('bonhomme.jpg')
def scene_caisse293():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","293 EUROS",(130,230,110),"438 - 35 - 110")
    c.save('caisse293.jpg')
def scene_vote7():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · CABINE EN CADDIE",(60,110,200)),("B · MUR ANTI-BULLDOZER",(200,60,55)),("C · TON IDÉE",(150,80,210))]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,50,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote7.jpg')
def scene_tague7():
    c=Canvas(); bg(c,True)
    for k,col in enumerate([(200,60,55),(60,110,200),(60,150,90)]): J.skieur(c,250+k*280,1580,col,1.0)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI DOIT VENIR AVANT LUNDI",W,1850,50)
    c.save('tague7.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J7WANT: SC[w]()
print('ok j7')
