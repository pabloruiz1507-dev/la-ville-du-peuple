# Scènes ski Histoire 29 (29/12 soir : vote C @l_agridu01 -> mamie suit les bips avec sa radio de 1964 ; Taupe 2 trouvée gelée dans un glaçon sous la patinoire (2/3) ; la radio capte Goudron : « Taupe 3, va creuser sous la caisse de la station » (2840 EUROS, buvette) ; bips sous nos pieds, la buvette tremble ; J-2. Vote Jour 31 : A coffre-fort en acier / B grand yéti saute / C petit yéti déguisé en Taupe)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H29WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j30 import *
from draw_ski_j30 import radio, ecran, coupe, SC30, taupe, tunnel, petit_lampe, eclairs, vapeur, jour, nuit, bas, bg, petit, wyeti, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD, SOMBRE
from draw_ski_j24 import ondes, tremplin
from draw_ski_j16 import patinoire
from draw_ski_j8 import buvette
from draw_ski_hist08 import goudron
from draw_ski_j4 import tasse
import draw_ski as S
ICE=(170,220,245)
def grande_radio(c,x,y,s=1.0):
    c.rect(x-260*s,y-170*s,x+260*s,y+170*s,(150,60,60),r=int(40*s),w=8*SS)
    c.circ(x-110*s,y+10*s,105*s,(60,60,70),w=6*SS)
    for k in range(4): c.line([(x-190*s,y-60*s+k*45*s),(x-30*s,y-60*s+k*45*s)],(110,110,120),int(5*SS))
    c.rect(x+40*s,y-110*s,x+220*s,y-20*s,(240,220,150),r=int(12*s),w=4*SS); c.line([(x+130*s,y-105*s),(x+130*s,y-25*s)],RED,int(5*SS))
    c.circ(x+90*s,y+80*s,36*s,GRIS,w=4*SS); c.circ(x+180*s,y+80*s,36*s,GRIS,w=4*SS)
    c.line([(x+150*s,y-170*s),(x+260*s,y-470*s)],(200,200,210),int(12*SS)); c.circ(x+262*s,y-475*s,16*s,ORG,w=3*SS)
    c.text(x+130*s,y-140*s,"1964",int(40*s),fill=W,stroke=4)
def glacon(c,x,y,s=1.0):
    c.rect(x-420*s,y-560*s,x+560*s,y+140*s,ICE,r=int(40*s),w=8*SS)
    taupe(c,x,y,s*0.85)
    for k in range(6): xx=x-360*s+k*160*s; c.line([(xx,y-520*s),(xx+90*s,y-380*s)],W,int(10*SS))
    c.rect(x-420*s,y-560*s,x+560*s,y-470*s,(225,245,255),r=int(30*s),w=0)
def yeux(c,x,y,s=1.0):
    for dx in (-110,110): c.glow(x+dx*s,y,120*s,(255,230,60),150); c.circ(x+dx*s,y,55*s,(255,220,40),w=6*SS); c.circ(x+dx*s,y,20*s,K,w=0)
def scene_hook29():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,30),(60,40,40)); grande_radio(c,500,1650,1.1); ondes(c,800,1600,4,YEL)
    c.text(540,1060,"BIP ! BIP ! BIP !",120,fill=YEL,stroke=11); bas(c,"UNE VIEILLE RADIO",W,1220,66); c.save('hook29.jpg')
def scene_vote29c():
    c=Canvas(); bg(c,True); c.rect(100,1120,980,1300,BLUE,r=40,w=7*SS); c.text(540,1210,"VOUS AVEZ VOTÉ C",80,stroke=8)
    grande_radio(c,540,1660,0.8); c.save('votec29.jpg')
def scene_radio29():
    c=Canvas(); jour(c); S.mamie(c,250,1660); grande_radio(c,720,1650,0.8)
    c.text(540,1060,"RADIO DE 1964",120,fill=W,stroke=11); bas(c,"ANTENNE = AIGUILLE À TRICOTER",YEL,1200,46); c.save('radio29.jpg')
def scene_grizz29():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,60),(90,80,90)); grande_radio(c,480,1680,1.2)
    for k in range(14): x=120+k*65; c.line([(x,1240),(x+30,1300)],GRIS,int(6*SS))
    c.text(820,1330,"BIP",80,fill=RED,stroke=7); c.text(540,1060,"GRÉSILLEMENT...",110,fill=W,stroke=11); c.save('grizz29.jpg')
def scene_foret29():
    c=Canvas(); jour(c)
    for x,y,s in ((90,1600,1.3),(980,1640,1.4),(860,1500,1.0)): S.sapin(c,x,y,s,True)
    tremplin(c,380,1700,760,1450,0.6); S.mamie(c,320,1720); radio(c,470,1560,0.7)
    for x,y in ((560,1300),(700,1250),(840,1200)): c.text(x,y,"BIP",60,fill=RED,stroke=6)
    c.text(540,1060,"ÇA BIPE PLUS VITE",104,fill=W,stroke=11); c.save('foret29.jpg')
def scene_patin29():
    c=Canvas(); jour(c); patinoire(c,1650); c.text(540,1300,"BIP BIP BIP BIP",80,fill=RED,stroke=8)
    c.text(540,1060,"LA PATINOIRE !",126,fill=W,stroke=11); c.save('patin29.jpg')
def scene_yeux29():
    c=Canvas(); jour(c); patinoire(c,1650,500,230,False); yeux(c,540,1660,1.0)
    c.text(540,1060,"DEUX YEUX JAUNES",108,fill=YEL,stroke=11); bas(c,"SOUS LA GLACE",W,1250,66); c.save('yeux29.jpg')
def scene_glacon29():
    c=Canvas(); c.grad(0,0,1080,1920,(120,180,230),(220,240,255)); glacon(c,420,1800,0.95)
    c.text(540,1060,"COINCÉE DANS LA GLACE",90,fill=W,stroke=11); bas(c,"LA TAUPE NUMÉRO 2",BLUE,1180,62); c.save('glacon29.jpg')
def scene_bonk29():
    c=Canvas(); c.grad(0,0,1080,1920,(120,180,230),(220,240,255)); glacon(c,300,1880,0.6); wyeti(c,860,1700,0.55)
    c.text(700,1420,"BONK !",110,fill=RED,stroke=9); ecran(c,540,1230,0.5,"TAUPE 2/3")
    c.text(540,1060,"DEUX SUR TROIS !",110,fill=GRN,stroke=11); c.save('bonk29.jpg')
def scene_parle29():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,30),(60,40,40)); grande_radio(c,460,1650,1.1); ondes(c,760,1640,4,W)
    c.text(880,1300,"?!",120,fill=YEL,stroke=9); c.text(540,1060,"LA RADIO PARLE !",112,fill=W,stroke=11); c.save('parle29.jpg')
def scene_goudron29():
    c=Canvas(); tunnel(c); goudron(c,260,1880,1.0,lampe=False)
    c.rect(480,1250,1040,1500,W,r=40,w=7*SS); c.text(760,1330,"ALLÔ TAUPE 3",56,fill=K,stroke=0); c.text(760,1420,"ICI GOUDRON",56,fill=RED,stroke=0)
    c.text(540,1060,"LA VOIX DE GOUDRON",96,fill=W,stroke=11); c.save('goudron29.jpg')
def scene_caisse29():
    c=Canvas(); tunnel(c); taupe(c,330,1880,0.55); c.text(700,1500,"→",200,fill=YEL,stroke=10)
    c.rect(780,1380,1040,1640,GOLD,r=30,w=7*SS); c.text(910,1510,"CAISSE",48,fill=K,stroke=0)
    c.text(540,1060,"SOUS LA CAISSE !",116,fill=RED,stroke=11); bas(c,"OUBLIE LE CHALET",W,1220,60); c.save('caisse29.jpg')
def scene_buvette29():
    c=Canvas(); jour(c); buvette(c,350,1720); c.rect(160,1760,920,1880,GOLD,r=30,w=7*SS); c.text(540,1820,"2840 EUROS",70,fill=K,stroke=0)
    c.text(540,1060,"NOTRE CAISSE !",126,fill=RED,stroke=11); bas(c,"CACHÉE DANS LA BUVETTE",W,1200,56); c.save('buvette29.jpg')
def scene_skieurs29():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"53 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"MERCI POUR LE VOTE !",52,fill=K,stroke=0); c.save('skieurs29.jpg')
def scene_bipvite29():
    c=Canvas(); c.grad(0,0,1080,1920,(60,10,10),(30,10,10)); radio(c,540,1700,1.3)
    for i,(x,y) in enumerate([(180,1250),(420,1300),(660,1250),(900,1300),(300,1420),(800,1420)]): c.text(x,y,"BIP",64,fill=YEL,stroke=6)
    c.text(540,1060,"DE PLUS EN PLUS VITE",92,fill=W,stroke=11); c.save('bipvite29.jpg')
def scene_pieds29():
    c=Canvas(); c.grad(0,0,1080,1920,(110,180,240),(200,230,250)); c.rect(-20,1560,1100,1940,(110,85,60),r=0,w=0)
    c.rect(-20,1540,1100,1580,W,r=0,w=0); buvette(c,350,1545); taupe(c,470,1900,0.5); c.text(540,1640,"BIP BIP BIP",60,fill=RED,stroke=6)
    c.text(540,1060,"JUSTE SOUS NOS PIEDS !",88,fill=RED,stroke=11); c.save('pieds29.jpg')
def scene_tremble29():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); c.rect(80,1600,1000,1680,(140,95,60),r=10,w=6*SS)
    c.line([(200,1680),(200,1900)],K,int(14*SS)); c.line([(880,1680),(880,1900)],K,int(14*SS))
    for i,x in enumerate((230,430,640,850)): tasse(c,x,1470-(i%2)*110,0.8)
    for k in range(6): c.line([(60+k*190,1930),(110+k*190,1880)],K,int(8*SS))
    c.text(540,1060,"ÇA TREMBLE !",140,fill=W,stroke=11); bas(c,"LES TASSES SAUTENT",YEL,1220,64); c.save('tremble29.jpg')
def scene_vote29():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,30),(70,60,60)); taupe(c,500,1890,0.45)
    c.text(540,1060,"DEMAIN, ON FAIT QUOI ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · COFFRE-FORT EN ACIER",VIO),("B · LE GRAND YÉTI SAUTE",ORG),("C · PETIT YÉTI EN TAUPE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote29.jpg')
def scene_tague29():
    c=Canvas(); jour(c); buvette(c,350,1880)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague29.jpg')
SC29={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H29WANT: (SC29.get(w) or SC30.get(w))()
print('ok h29')
