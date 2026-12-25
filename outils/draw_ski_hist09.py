# Scènes ski HISTOIRE 9 (chocolat qui gèle dans le tunnel, le petit yéti lèche le bouchon, Goudron au talkie).
# usage: python3 draw_ski_hist09.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H9WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist08 import *
from draw_ski_hist08 import sol_nuit, trou_n, boules, goudron, thermos, gant, bas, mur, pelle, ICE
from draw_ski_hist04 import wyeti
from draw_ski_j8 import buvette
CHOC=(110,60,30); CHOCG=(150,95,60)
def casserole(c,x,y,s=1.0):
    c.rect(x-90*s,y-70*s,x+90*s,y+50*s,(150,150,160),r=14,w=5*SS); c.line([(x+90*s,y-40*s),(x+200*s,y-60*s)],K,10*SS)
    c.d.ellipse(P(x-80*s,y-85*s,x+80*s,y-55*s),fill=CHOC)
def scene_hook9():
    c=Canvas(); nuit(c); sol_nuit(c,1450); trou_n(c,540,1650,190,65)
    for k in range(4): casserole(c,250+k*190,1300+(k%2)*60,0.8)
    for k in range(4): c.line([(250+k*190,1330),(540,1620)],CHOC,12*SS)
    c.text(540,1090,"10 CASSEROLES",96,fill=YEL,stroke=9); bas(c,"DANS LE TUNNEL !",W,1840,70)
    c.save('hook9.jpg')
def scene_compteur50():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"50",170,fill=W,stroke=8)
    c.rect(760,1040,1010,1150,(60,170,80),r=20,w=5*SS); c.text(885,1095,"+ 1",70,stroke=6)
    bas(c,"BIENVENUE À TOI !",YEL,1830,60); c.save('compteur50.jpg')
def scene_idee9():
    c=Canvas(); bg(c,True)
    c.rect(100,1090,980,1450,W,r=40,w=7*SS)
    c.text(540,1180,"@cupdom._suisse",44,fill=(60,60,80),stroke=0)
    c.text(540,1300,"BOUCHONS-LA",62,fill=(200,60,55),stroke=5); c.text(540,1385,"DE CHOCOLAT CHAUD",50,fill=(200,60,55),stroke=5)
    bas(c,"VOTE B : ON LE FAIT",YEL,1830,56); c.save('idee9.jpg')
def scene_casserole9():
    c=Canvas(); nuit(c); sol_nuit(c,1600); S.mamie(c,330,1500); casserole(c,700,1560,1.6)
    for k in range(3): c.line([(640+k*60,1400),(620+k*60,1300)],(240,240,250),6*SS)
    c.text(540,1100,"10 FOIS DE SUITE",86,fill=YEL,stroke=9); bas(c,"LA CASSEROLE GÉANTE",W,1850,56)
    c.save('casserole9.jpg')
def scene_glou():
    c=Canvas(); nuit(c); sol_nuit(c,1450); trou_n(c,540,1620,200,70)
    casserole(c,420,1320,1.2); c.line([(500,1360),(540,1600)],CHOC,30*SS)
    c.rect(720,1180,1020,1300,(60,110,200),r=20,w=5*SS); c.text(870,1240,"- 10 °C",60,stroke=6)
    c.text(540,1090,"GLOU GLOU GLOU",90,fill=W,stroke=9); bas(c,"ÇA DESCEND...",YEL,1840,66)
    c.save('glou.jpg')
def scene_crac():
    c=Canvas(); nuit(c); sol_nuit(c,1450); c.d.ellipse(P(330,1550,750,1690),fill=CHOCG,outline=K,width=6*SS)
    for k in range(5): c.line([(380+k*80,1580),(420+k*80,1650)],(240,240,255),4*SS)
    c.text(540,1100,"CRAC !",150,fill=(120,200,255),stroke=10); bas(c,"LE TUNNEL EST BOUCHÉ",YEL,1840,60)
    c.save('crac.jpg')
def scene_coinces():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.rect(80,1180,1000,1720,CHOCG,r=40,w=8*SS)
    for x in (330,750): bulldozer(c,x,1600,0.9)
    for k in range(6): c.line([(120+k*160,1200),(200+k*160,1700)],(230,240,255),3*SS)
    c.text(540,1090,"COINCÉS !",110,fill=YEL,stroke=9); bas(c,"UN GLAÇON AU CHOCOLAT",W,1840,52)
    c.save('coinces.jpg')
def scene_danse():
    c=Canvas(); nuit(c); sol_nuit(c,1700); buvette(c,540,1700); S.mamie(c,540,1260)
    c.text(540,1080,"VICTOIRE !",110,fill=YEL,stroke=9); bas(c,"SUR LE TOIT DE LA BUVETTE",W,1860,48)
    c.save('danse.jpg')
def scene_slurp():
    c=Canvas(); nuit(c); sol_nuit(c,1450); trou_n(c,540,1650,190,65)
    c.text(540,1090,"3 H DU MATIN",86,fill=YEL,stroke=9)
    for i,(x,y) in enumerate([(300,1300),(560,1380),(800,1290)]): c.text(x,y,"SLURP",70,fill=(255,150,200),stroke=7)
    bas(c,"UN BRUIT BIZARRE...",W,1840,60); c.save('slurp.jpg')
def scene_leche():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.circ(540,1450,420,(40,35,40),w=8*SS); c.circ(540,1450,330,CHOCG,w=0)
    c.d.ellipse(P(420,1400,660,1560),fill=(60,40,30))
    c.text(540,1100,"DE L'INTÉRIEUR",90,fill=YEL,stroke=9); bas(c,"QUELQU'UN LÈCHE LE BOUCHON",W,1850,44)
    c.save('leche.jpg')
def scene_langue():
    c=Canvas(); nuit(c); sol_nuit(c,1650)
    c.rect(560,1300,1040,1700,CHOCG,r=30,w=6*SS)
    wyeti(c,360,1640,0.45); c.rect(430,1430,600,1460,(240,110,140),r=14,w=4*SS)
    c.glow(150,1200,180,(255,250,190),150)
    c.text(540,1090,"LE PETIT YÉTI !",92,fill=YEL,stroke=9); bas(c,"LA LANGUE COLLÉE",(255,150,200),1850,60)
    c.save('langue.jpg')
def scene_moitie():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.circ(540,1450,420,(40,35,40),w=8*SS); c.d.pieslice(P(210,1120,870,1780),90,270,fill=CHOCG)
    for x in (650,780): c.glow(x,1450,140,(255,250,190),200); c.circ(x,1450,45,(255,255,220),w=5*SS)
    c.text(540,1090,"LA MOITIÉ MANGÉE",80,fill=YEL,stroke=9); bas(c,"ET LES PHARES APPROCHENT",W,1850,48)
    c.save('moitie.jpg')
def scene_talkie9():
    c=Canvas(); nuit(c); sol_nuit(c,1700)
    c.rect(400,1250,680,1700,(40,40,45),r=30,w=6*SS); c.line([(460,1250),(460,1110)],K,14*SS)
    c.rect(440,1300,640,1450,(120,200,120),r=10,w=4*SS)
    for k in range(4): c.line([(450,1500+k*40),(630,1500+k*40)],(90,90,95),6*SS)
    c.rect(80,1060,1000,1220,W,r=30,w=6*SS)
    c.text(540,1110,"MERCI POUR LE CHOCOLAT",44,fill=K,stroke=0); c.text(540,1175,"ON ARRIVE.",52,fill=(200,60,55),stroke=0)
    bas(c,"SIGNÉ GOUDRON",ORANGE,1840,64); c.save('talkie9.jpg')
def scene_lundi9():
    c=Canvas(); bg(c,True)
    c.rect(280,1100,800,1620,W,r=30,w=8*SS); c.rect(280,1100,800,1240,(200,60,55),r=30,w=8*SS)
    c.text(540,1170,"DEMAIN",70,stroke=6); c.text(540,1420,"LUNDI",150,fill=K,stroke=0)
    bas(c,"LE PASSAGE EST PRESQUE OUVERT",YEL,1820,40); c.save('lundi9.jpg')
def scene_comms9():
    c=Canvas(); bg(c,True)
    for i,(p,t) in enumerate([("@mathys_sanchez15","LOCATION DE MOTONEIGES"),("@mathis74643","MON RESTAURANT")]):
        y=1080+i*300; c.rect(80,y,1000,y+250,W,r=36,w=6*SS)
        c.text(540,y+70,p,42,fill=(60,60,80),stroke=0); c.text(540,y+165,t,50,fill=(200,60,55),stroke=4)
    bas(c,"C'EST NOTÉ !",YEL,1850,70); c.save('comms9.jpg')
def scene_vote9():
    c=Canvas(); nuit(c); sol_nuit(c,1500)
    c.text(540,1080,"CETTE NUIT ON FAIT QUOI ?",52,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · DÉCOLLER LA LANGUE",(200,60,55)),("B · 10 CASSEROLES DE PLUS",(60,110,200)),("C · RÉVEILLER LE GRAND YÉTI",(150,80,210))]):
        y=1170+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,42,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote9.jpg')
def scene_tague9():
    c=Canvas(); bg(c,True); c.rect(0,1500,1080,1920,SNOW,w=0)
    c.rect(560,1560,800,1620,(120,120,140),r=10,w=4*SS); wyeti(c,420,1760,0.35); c.rect(470,1580,580,1600,(240,110,140),r=8,w=3*SS)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI LÈCHE TOUT CE QUI EST GELÉ",W,1860,40)
    c.save('tague9.jpg')
SC9={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H9WANT: SC9[w]()
