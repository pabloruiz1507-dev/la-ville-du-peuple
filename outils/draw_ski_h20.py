# Scènes ski HISTOIRE 20 (aucun vote -> A ski de nuit aux lampes de mamie ; 23h59 rallonge débranchée, rire de Goudron, bulldozer doré monte ; 1 minute avant minuit)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H20WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j21 import *
from draw_ski_j21 import pylone, telecab, montee, bitume, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, papier, GRIS, tableau, LAINE, nroute, bdore, piste, collier, cle, skieur, GOLD, ciseaux
from draw_ski_h18 import nuitsol, thermos
import draw_ski as S
LJ=(255,240,150); LN=(230,80,120)
def lampe(c,x,y,s=1.0,on=True):
    if on: c.circ(x,y-90*s,120*s,(255,245,190),w=0)
    c.poly([(x-60*s,y-40*s),(x+60*s,y-40*s),(x+40*s,y-130*s),(x-40*s,y-130*s)],LJ if on else (120,110,90),w=4*SS)
    c.rect(x-8*s,y-40*s,x+8*s,y+30*s,GRIS,r=3,w=3*SS); c.rect(x-45*s,y+25*s,x+45*s,y+45*s,(150,90,50),r=6,w=3*SS)
def noir(c): c.grad(0,0,1080,1920,(5,5,15),(15,15,30))
def npiste(c,on=True):
    nuitsol(c); piste(c,1380)
    if on:
        for k in range(6):
            t=k/5; y=1380+t*540; lampe(c,330-330*t,y-20,0.35+t*0.4); lampe(c,750+330*t,y-20,0.35+t*0.4)
def scene_hookh20():
    c=Canvas(); noir(c)
    for x in (430,650): c.circ(x,1600,30,(255,230,80),w=0); c.circ(x,1600,12,K,w=0)
    c.text(540,1060,"MINUIT MOINS UNE",100,fill=YEL,stroke=10); bas(c,"NOIR TOTAL !",W,1250,80); c.save('hookh20.jpg')
def scene_choixA20():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,RED,r=40,w=7*SS); c.text(540,1470,"A · SKI DE NUIT",76,stroke=8); bas(c,"AUX LAMPES DE MAMIE",W,1700,60); c.save('choixA20.jpg')
def scene_lampes20():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,90),(120,80,130))
    for i in range(14): lampe(c,120+(i%5)*210,1450+(i//5)*190,0.7)
    c.text(540,1060,"49 LAMPES !",140,fill=YEL,stroke=11); bas(c,"UNE PAR SKIEUR",W,1250,66); c.save('lampes20.jpg')
def scene_rallonge20():
    c=Canvas(); bg(c,True); S.mamie(c,300,1620)
    pts=[(420,1560)]+[(420+k*70,1560+60*math.sin(k*0.9)+k*15) for k in range(1,10)]
    c.line(pts,LN,int(16*SS)); c.circ(980,1700,40,LN,w=4*SS)
    c.text(540,1060,"3 KM DE RALLONGE",96,fill=YEL,stroke=10); bas(c,"EN LAINE !",W,1250,80); c.save('rallonge20.jpg')
def scene_brille20():
    c=Canvas(); npiste(c); c.text(540,1060,"22 H 00",150,fill=YEL,stroke=12); bas(c,"ÇA BRILLE !",W,1250,80); c.save('brille20.jpg')
def scene_descend20():
    c=Canvas(); npiste(c); random.seed(20); cols=[RED,BLUE,VIO,ORG,GRN]
    for k in range(10):
        t=0.1+k/11; y=1420+t*460; x=540+random.uniform(-1,1)*(120+200*t); skieur(c,x,y,cols[k%5],0.35+t*0.5)
    c.text(540,1060,"ON SKIE LA NUIT !",100,fill=YEL,stroke=10); c.save('descend20.jpg')
def scene_attend20():
    c=Canvas(); nuitsol(c); bdore(c,720,1650,1.0,bouton=False); bitume(c,280,1880,0.75)
    c.circ(430,1500,60,W,w=5*SS); c.line([(430,1500),(430,1460)],K,int(5*SS)); c.line([(430,1500),(460,1510)],K,int(5*SS))
    c.text(540,1060,"IL ATTEND...",130,fill=GOLD,stroke=11); c.save('attend20.jpg')
def scene_choco20():
    c=Canvas(); nuitsol(c); S.mamie(c,330,1620); thermos(c,720,1700,1.2)
    c.text(540,1060,"23 H 00",150,fill=YEL,stroke=12); bas(c,"CHOCOLAT CHAUD !",W,1250,70); c.save('choco20.jpg')
def scene_guet20():
    c=Canvas(); nuitsol(c); c.rect(420,1500,660,1920,(140,100,60),r=6,w=6*SS); petit(c,540,1520,0.6,casque=True,bras=True)
    for k in range(5): cle(c,430+k*45,1440,0.3)
    c.text(540,1060,"LE GUET",150,fill=YEL,stroke=12); bas(c,"11 CLÉS AU COU",W,1250,66); c.save('guet20.jpg')
def scene_pleine20():
    c=Canvas(); npiste(c); random.seed(59)
    for k in range(16):
        t=0.05+k/17; y=1410+t*480; x=540+random.uniform(-1,1)*(120+220*t); skieur(c,x,y,[RED,BLUE,VIO,ORG,GRN][k%5],0.3+t*0.45)
    c.text(540,1060,"23 H 59",150,fill=YEL,stroke=12); bas(c,"PISTE PLEINE !",W,1250,70); c.save('pleine20.jpg')
def scene_clac20():
    c=Canvas(); noir(c); c.text(540,1060,"CLAC !",200,fill=W,stroke=14); bas(c,"NOIR TOTAL",(150,150,170),1500,80); c.save('clac20.jpg')
def scene_prise20():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,35),(40,40,60))
    c.rect(140,1450,420,1700,W,r=20,w=6*SS); c.circ(240,1575,22,K,w=0); c.circ(320,1575,22,K,w=0)
    c.rect(600,1500,820,1650,LN,r=20,w=6*SS); c.line([(640,1540),(560,1540)],GRIS,int(10*SS)); c.line([(640,1610),(560,1610)],GRIS,int(10*SS))
    c.line([(820,1575),(1080,1700)],LN,int(16*SS))
    c.text(540,1060,"DÉBRANCHÉE !",130,fill=RED,stroke=11); c.save('prise20.jpg')
def scene_rire20():
    c=Canvas(); noir(c)
    for x in (470,610): c.d.ellipse(P(x-30,1540,x+30,1580),fill=W)
    c.d.arc(P(430,1580,650,1700),10,170,fill=W,width=int(8*SS))
    c.text(540,1060,"HA HA HA !",140,fill=W,stroke=11); bas(c,"GOUDRON ?!",RED,1850,90); c.save('rire20.jpg')
def scene_monte20():
    c=Canvas(); noir(c); S.montagnes(c,1150,True)
    c.poly([(560,1560),(160,1250),(100,1420)],(255,250,190),w=0); bdore(c,640,1660,0.9,bouton=True)
    c.text(540,1060,"VRRROOOM !",140,fill=GOLD,stroke=11); c.save('monte20.jpg')
def scene_rien20():
    c=Canvas(); noir(c)
    for k,x in enumerate((220,420,640,860)): c.text(x,1500+(k%2)*120,"?",120,fill=W,stroke=8)
    c.text(540,1060,"ON NE VOIT RIEN",110,fill=YEL,stroke=10); bas(c,"PAS S'ARRÊTER !",W,1850,70); c.save('rien20.jpg')
def scene_minute20():
    c=Canvas(); noir(c); c.circ(540,1560,260,W,w=8*SS)
    for k in range(12): a=math.radians(k*30); c.circ(540+220*math.cos(a),1560+220*math.sin(a),10,K,w=0)
    c.line([(540,1560),(540,1340)],K,int(12*SS)); c.line([(540,1560),(530,1370)],RED,int(6*SS))
    c.text(540,1060,"1 MINUTE !",150,fill=RED,stroke=12); c.save('minute20.jpg')
def scene_vote20():
    c=Canvas(); noir(c)
    c.text(540,1060,"COMMENT ON RALLUME ?",76,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · YEUX DU GRAND YÉTI",RED),("B · MAMIE VÉLO DYNAMO",BLUE),("C · PHARES DES BULLDOZERS",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 54,stroke=7)
    c.save('vote20.jpg')
def scene_tague20():
    c=Canvas(); noir(c); lampe(c,540,1700,1.6,on=False)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI A PEUR DU NOIR",W,1330,56); c.save('tague20.jpg')
SC20={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H20WANT: SC20[w]()
print('ok h20')
