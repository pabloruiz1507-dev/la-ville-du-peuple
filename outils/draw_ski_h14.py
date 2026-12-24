# Scènes ski HISTOIRE 14 (Goudron tombe dans le piège, casque dans le chocolat, bulldozer sans conducteur)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H14WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j15 import *
from draw_ski_j15 import casque, gcasque, filet, grande_tasse, demi, tampon, petit, wyeti, bas, goudron, bulldozer, RED, BLUE, VIO, ORG, GRN, CHOC
from draw_ski_hist01 import nuit
from draw_ski_j8 import buvette
from draw_ski_j10 import catapulte
import draw_ski as S
def sol_n(c,y=1450): c.rect(0,y,1080,1920,(200,210,235),w=0)
def fumee(c,x,y):
    for k in range(3): c.text(x-100+k*100,y,"~",80,fill=W,stroke=5)
def scene_hook14():
    c=Canvas(); nuit(c); sol_n(c,1550); filet(c,520,1000,1000,1250); grande_tasse(c,760,1690,0.7); fumee(c,760,1380)
    c.text(540,1100,"3 H DU MATIN",110,fill=YEL,stroke=10); c.text(300,1450,"SNIF SNIF...",64,fill=W,stroke=7); c.save('hook14.jpg')
def scene_cache14():
    c=Canvas(); nuit(c); sol_n(c,1600); buvette(c,350,1800)
    for (ex,ey) in ((300,1640),(360,1640),(960,1600),(1010,1600),(280,1780),(330,1780)):
        c.circ(ex,ey,16,W,w=3*SS); c.circ(ex+4,ey+2,7,K,w=0)
    c.text(540,1100,"CACHÉS !",130,fill=YEL,stroke=10); bas(c,"MAMIE + PETIT YÉTI + YVON",W,1880,50); c.save('cache14.jpg')
def scene_tasse14():
    c=Canvas(); nuit(c); sol_n(c,1600); grande_tasse(c,540,1650,0.9); fumee(c,540,1300)
    c.text(540,1100,"50 LITRES",130,fill=(200,140,90),stroke=10); bas(c,"CHOCOLAT TOUT CHAUD",YEL,1880,60); c.save('tasse14.jpg')
def scene_bottes14():
    c=Canvas(); nuit(c); sol_n(c,1550)
    for k in range(4): c.rect(120+k*110,1700-k*20,170+k*110,1730-k*20,(90,90,100),r=10,w=0)
    gcasque(c,720,1800,0.65)
    c.text(540,1100,"MONSIEUR GOUDRON",90,fill=ORG,stroke=9); c.save('bottes14.jpg')
def scene_panneau14():
    c=Canvas(); nuit(c); sol_n(c,1600)
    c.rect(130,1180,620,1360,W,r=16,w=7*SS); c.text(375,1240,"CHOCOLAT",54,fill=RED,stroke=0); c.text(375,1310,"GRATUIT",54,fill=RED,stroke=0)
    c.line([(375,1360),(375,1600)],(150,100,55),16*SS)
    gcasque(c,800,1820,0.6); c.text(640,1450,"?",120,fill=YEL,stroke=9); c.text(960,1450,"?",120,fill=YEL,stroke=9)
    bas(c,"À GAUCHE... À DROITE...",W,1880,56); c.save('panneau14.jpg')
def scene_paille14():
    c=Canvas(); nuit(c); sol_n(c,1600); filet(c,300,1000,900,1220)
    grande_tasse(c,700,1700,0.7); gcasque(c,300,1850,0.55); c.line([(360,1600),(620,1390)],(255,120,160),10*SS)
    c.text(540,1100,"SLURP...",120,fill=YEL,stroke=10); c.save('paille14.jpg')
def scene_clac14():
    c=Canvas(); nuit(c); sol_n(c,1650)
    t=Canvas(); gcasque(t,540,1500,0.75); im=t.im.rotate(180) if hasattr(t,'im') else None
    c.line([(540,980),(540,1150)],(90,70,50),8*SS)
    if im is not None:
        im=im.crop((0,0,im.width,im.height)); c.im.paste(im.resize((im.width,im.height)),(0,int(-im.height*0.62)),None) if False else None
    goudron(c,540,1700,0.6,lampe=False)
    filet(c,300,1150,780,1720)
    c.text(540,1080,"CLAC !",150,fill=YEL,stroke=11); bas(c,"GOUDRON EST PRIS !",W,1860,66); c.save('clac14.jpg')
def scene_plouf14():
    c=Canvas(); nuit(c); sol_n(c,1650); grande_tasse(c,540,1720,0.85); casque(c,540,1360,0.9)
    for (x,y) in ((380,1300),(700,1280),(330,1400),(760,1420)): c.circ(x,y,22,CHOC,w=3*SS)
    c.text(540,1100,"PLOUF !",150,fill=YEL,stroke=11); bas(c,"LE CASQUE !",W,1880,64); c.save('plouf14.jpg')
def scene_petit14():
    c=Canvas(); nuit(c); sol_n(c,1650); petit(c,540,1900,1.0,casque=False,bras=True)
    c.d.chord(P(410,1220,670,1420),180,360,fill=CHOC,outline=K,width=int(6*SS)); c.rect(390,1310,690,1340,CHOC,r=6,w=5*SS)
    c.text(540,1100,"TOUT MARRON",110,fill=(200,140,90),stroke=10); c.save('petit14.jpg')
def scene_moitie14():
    c=Canvas(); nuit(c)
    demi(c,240,1150,600,420,False,[("",10,K)]); tampon(c,540,1360,1.2)
    for (x,y) in ((300,1200),(780,1500),(450,1540),(700,1180)): c.circ(x,y,20,CHOC,w=0)
    c.text(540,1080,"LA MOITIÉ TAMPONNÉE",70,fill=YEL,stroke=8); bas(c,"COLLANTE MAIS ENTIÈRE",W,1800,58); c.save('moitie14.jpg')
def scene_deux14():
    c=Canvas(); bg(c,True)
    demi(c,240,1100,600,300,True,[("ACTE DE PROPRIÉTÉ",40,K),("FAMILLE YÉTI · 1924",36,K)])
    demi(c,240,1400,600,300,False,[("",10,K)]); tampon(c,540,1560,1.0)
    c.text(540,1080,"",10); bas(c,"PAS DE PARKING !",GRN,1830,96); c.save('deux14.jpg')
def scene_siffle14():
    c=Canvas(); nuit(c); sol_n(c,1700); goudron(c,540,1780,0.6,lampe=False); filet(c,300,1250,780,1780)
    c.text(540,1100,"FUIIIIIT !",140,fill=YEL,stroke=11); c.save('siffle14.jpg')
def scene_phares14():
    c=Canvas(); nuit(c); c.poly([(0,1920),(0,1500),(1080,1150),(1080,1920)],(200,210,235))
    c.poly([(780,1180),(0,1500),(0,1800)],(255,250,190)); bulldozer(c,860,1180,0.9)
    c.text(540,1050,"VROUM !",140,fill=YEL,stroke=11); c.save('phares14.jpg')
def scene_descend14():
    c=Canvas(); nuit(c); sol_n(c,1700); buvette(c,40,1880); bulldozer(c,760,1700,1.6)
    c.circ(700,1490,30,(120,120,140),w=0); c.text(700,1440,"?",70,fill=W,stroke=6)
    c.text(540,1100,"PERSONNE",120,fill=RED,stroke=10); c.text(540,1230,"AU VOLANT !",110,fill=W,stroke=10); c.save('descend14.jpg')
def scene_mamie14():
    c=Canvas(); nuit(c); sol_n(c,1750); S.mamie(c,300,1650); bulldozer(c,800,1720,1.0)
    c.text(540,1100,"MOI, JE SAIS",110,fill=YEL,stroke=10); c.text(540,1230,"CONDUIRE ÇA",110,fill=YEL,stroke=10); c.save('mamie14.jpg')
def scene_vote14():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"QUI ARRÊTE LE BULLDOZER ?",56,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · MAMIE SAUTE DEDANS",RED),("B · LA CATAPULTE",BLUE),("C · LE GRAND YÉTI",VIO)]):
        y=1190+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote14.jpg')
def scene_tague14():
    c=Canvas(); bg(c,True); grande_tasse(c,540,1700,0.8)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI PLONGE DANS UN CHOCOLAT",W,1330,44); c.save('tague14.jpg')
SC14={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H14WANT: SC14[w]()
print('ok h14')
