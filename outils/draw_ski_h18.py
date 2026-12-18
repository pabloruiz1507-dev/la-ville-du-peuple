# Scènes ski HISTOIRE 18 (aucun vote -> A grand yéti garde le pylône ; Bitume l'endort avec le coussin rouge, ciseaux géants, CLIC, réveil casseroles, câble tient à un fil)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H18WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j19 import *
from draw_ski_j19 import pylone, cabine, telecab, montee, bitume, voiture, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, com_card, papier, GRIS
from draw_ski_j18 import reveil
from draw_ski_hist01 import nuit
from draw_ski_h14 import sol_n
from draw_ski_h16 import zz
from draw_ski_j2 import tableau
import draw_ski as S
def nuitsol(c):
    nuit(c); S.montagnes(c,1150,True); sol_n(c,1150)
def ciseaux(c,x,y,s=1.0,ouvert=True):
    a=28 if ouvert else 6
    for sg in (-1,1):
        ang=math.radians(sg*a); dx=math.cos(ang); dy=math.sin(ang)
        c.poly([(x,y),(x+330*s*dx-14*s*dy,y+330*s*dy+14*s*dx),(x+330*s*dx+14*s*dy,y+330*s*dy-14*s*dx)],(200,205,215),w=4*SS)
        c.circ(x-80*s*dx+40*s*dy*sg,y-80*s*dy,46*s,ORG,w=5*SS); c.circ(x-80*s*dx+40*s*dy*sg,y-80*s*dy,24*s,(30,30,40),w=0)
    c.circ(x,y,14*s,GRIS,w=3*SS)
def thermos(c,x,y,s=1.0):
    c.rect(x-50*s,y-170*s,x+50*s,y+60*s,RED,r=int(20*s),w=5*SS); c.rect(x-40*s,y-210*s,x+40*s,y-165*s,GRIS,r=10,w=4*SS)
    c.text(x,y-50*s,"CAFÉ",int(34*s),fill=W,stroke=4)
def coussin(c,x,y,s=1.0):
    c.d.ellipse(P(x-260*s,y-60*s,x+260*s,y+90*s),fill=(200,50,60),outline=K,width=int(6*SS))
def scene_hookh18():
    c=Canvas(); nuitsol(c); pylone(c,700,1900,700,1.4); c.line([(0,1150),(1080,1180)],(40,40,45),int(7*SS))
    bitume(c,640,1500,0.32); ciseaux(c,800,1230,0.8)
    c.text(540,1060,"DES CISEAUX GÉANTS !",84,fill=YEL,stroke=10); c.save('hookh18.jpg')
def scene_choixA18():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE À MIDI",58,fill=(60,60,80),stroke=0)
    c.rect(200,1360,880,1580,RED,r=40,w=7*SS); c.text(540,1470,"A · GRAND YÉTI",72,stroke=8); bas(c,"GARDE LE PYLÔNE",W,1700,66); c.save('choixA18.jpg')
def scene_thermos18():
    c=Canvas(); bg(c,True); wyeti(c,360,1560,1.0); S.mamie(c,820,1650); thermos(c,620,1720,1.2)
    c.text(540,1060,"3 LITRES DE CAFÉ",96,fill=YEL,stroke=10); c.save('thermos18.jpg')
def scene_garde18():
    c=Canvas(); nuitsol(c); pylone(c,780,1880,560,1.3); wyeti(c,360,1560,1.0)
    c.text(540,1060,"22 H 00",130,fill=YEL,stroke=10); bas(c,"LES YEUX GRANDS OUVERTS",W,1860,52); c.save('garde18.jpg')
def scene_phares18():
    c=Canvas(); nuitsol(c)
    for sx in (-1,1): c.poly([(540+sx*200,1700),(540+sx*520,1450),(540+sx*560,1600)],(255,250,190),w=0)
    voiture(c,540,1820,1.2)
    c.text(540,1060,"MINUIT",140,fill=YEL,stroke=11); bas(c,"LA VOITURE NOIRE",W,1250,66); c.save('phares18.jpg')
def scene_bitume18():
    c=Canvas(); nuitsol(c); voiture(c,820,1700,0.8); bitume(c,420,1720,0.9)
    c.text(540,1060,"MONSIEUR BITUME",100,fill=YEL,stroke=10); c.save('bitume18.jpg')
def scene_cadeau18():
    c=Canvas(); nuitsol(c); wyeti(c,300,1560,1.0); bitume(c,760,1760,0.6)
    c.rect(560,1100,1020,1330,W,r=40,w=6*SS); c.text(790,1180,"UN CADEAU",50,fill=K,stroke=0); c.text(790,1260,"TRÈS MOELLEUX",42,fill=RED,stroke=0)
    c.save('cadeau18.jpg')
def scene_tete18():
    c=Canvas(); nuitsol(c); coussin(c,540,1700,1.5); wyeti(c,540,1520,0.9,yeux='closed')
    c.text(540,1060,"JUSTE UNE SECONDE...",86,fill=YEL,stroke=10); c.save('tete18.jpg')
def scene_hiberne18():
    c=Canvas(); nuitsol(c); coussin(c,540,1720,1.5); wyeti(c,540,1540,0.9,yeux='closed'); zz(c,720,1420)
    c.text(540,1060,"IL HIBERNE...",120,fill=YEL,stroke=10); c.save('hiberne18.jpg')
def scene_ronfle18():
    c=Canvas(); nuitsol(c)
    for x in (130,950): S.sapin(c,x,1620,1.4,True)
    random.seed(7)
    for _ in range(40): c.circ(random.randint(30,1050),random.randint(1250,1800),random.randint(8,16),W,w=2*SS)
    coussin(c,540,1780,1.1); wyeti(c,540,1640,0.6,yeux='closed')
    c.text(540,1060,"RONNN... PSHHH !",104,fill=YEL,stroke=10); c.save('ronfle18.jpg')
def scene_ciseaux18():
    c=Canvas(); nuitsol(c); ciseaux(c,560,1480,1.3); bitume(c,280,1820,0.45)
    c.text(540,1060,"PLUS GRANDS QUE LUI",88,fill=YEL,stroke=10); c.save('ciseaux18.jpg')
def scene_grimpe18():
    c=Canvas(); nuitsol(c); pylone(c,540,1900,760,1.5); c.line([(0,1110),(1080,1140)],(40,40,45),int(7*SS))
    bitume(c,540,1560,0.35); ciseaux(c,650,1230,0.6)
    bas(c,"MARCHE APRÈS MARCHE",W,1860,60); c.save('grimpe18.jpg')
def scene_clic18():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(60,40,70)); c.line([(0,1550),(1080,1550)],(40,40,45),int(14*SS))
    ciseaux(c,420,1550,1.2,ouvert=False)
    c.text(540,1160,"CLIC.",200,fill=W,stroke=12); c.save('clic18.jpg')
def scene_reveil18b():
    c=Canvas(); nuitsol(c); reveil(c,540,1600,1.2)
    for i,t in enumerate(["BING !","BANG !","BONG !"]): c.text(200+i*340,1200+(i%2)*90,t,80,fill=YEL,stroke=9)
    c.save('reveil18b.jpg')
def scene_fuite18():
    c=Canvas(); nuitsol(c); wyeti(c,280,1560,1.0,bras_haut=True); voiture(c,800,1800,0.7)
    for k in range(4): c.line([(1000+k*15,1660+k*30),(1080,1660+k*30)],W,int(5*SS))
    c.text(540,1060,"IL S'ENFUIT !",120,fill=YEL,stroke=10); c.save('fuite18.jpg')
def scene_fil18():
    c=Canvas(); c.grad(0,0,1080,1920,(60,70,110),(140,150,190))
    c.rect(-20,1480,380,1560,(40,40,45),r=10,w=0); c.rect(700,1480,1100,1560,(40,40,45),r=10,w=0)
    for x in (380,700): c.poly([(x-30,1480),(x+30,1500),(x-30,1520),(x+30,1540),(x-30,1560)],(40,40,45),w=0)
    c.line([(380,1520),(700,1520)],(200,180,60),int(4*SS))
    c.text(540,1060,"UN SEUL FIL !",130,fill=YEL,stroke=11); bas(c,"IL TIENT... POUR L'INSTANT",W,1760,56); c.save('fil18.jpg')
def scene_j2h18():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=4)
    c.rect(240,1080,840,1430,W,r=30,w=7*SS); c.rect(240,1080,840,1190,(200,60,55),r=30,w=7*SS)
    c.text(540,1135,"DIMANCHE 20",56,stroke=5); c.text(540,1315,"J - 2",130,fill=(40,40,50),stroke=0); c.save('j2h18.jpg')
def scene_vote18():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"RÉPARER LE CÂBLE ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · MAMIE LE TRICOTE",RED),("B · LE PETIT YÉTI AUX DENTS",BLUE),("C · CÂBLE NEUF 900 EUROS",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 56,stroke=7)
    c.save('vote18.jpg')
def scene_tague18():
    c=Canvas(); nuitsol(c); coussin(c,540,1760,1.2); wyeti(c,540,1620,0.7,yeux='closed'); zz(c,700,1400)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI RONFLE COMME UN YÉTI",W,1330,48); c.save('tague18.jpg')
SC18={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H18WANT: SC18[w]()
print('ok h18')
