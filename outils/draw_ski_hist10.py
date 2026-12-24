# Scènes ski HISTOIRE 10 (lundi : bulldozer 1 sort dans la buvette avec Goudron, bulldozer 2 fonce vers la grotte des yétis).
# usage: python3 draw_ski_hist10.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H10WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist09 import *
from draw_ski_hist09 import casserole, CHOC, CHOCG, sol_nuit, trou_n, goudron, bas, ICE
from draw_ski_hist04 import wyeti
from draw_ski_j8 import buvette
from draw_ski_hist05 import bulldozer
from draw_ski_j10 import catapulte
PLANCHER=(170,115,70)
def plancher(c,y=1450):
    c.rect(0,y,1080,1920,PLANCHER,w=0)
    for k in range(8): c.line([(0,y+60*k),(1080,y+60*k)],(130,85,50),4*SS)
def mur_bois(c): c.grad(0,0,1080,1920,(90,55,35),(60,35,25))
def phare(c,x,y,r=45): c.glow(x,y,150,(255,250,190),180); c.circ(x,y,r,(255,255,220),w=5*SS)
def grotte(c,x,y,s=1.0):
    c.d.chord(P(x-260*s,y-300*s,x+260*s,y+200*s),180,360,fill=(110,110,125),outline=K,width=6*SS)
    c.d.chord(P(x-150*s,y-170*s,x+150*s,y+150*s),180,360,fill=(20,20,30),outline=K,width=5*SS)
def scene_hook10():
    c=Canvas(); mur_bois(c); plancher(c,1500)
    c.poly([(380,1500),(700,1500),(640,1390),(440,1390)],(130,130,140)); c.line([(380,1500),(440,1390),(640,1390),(700,1500)],K,6*SS)
    for k in range(6): c.line([(400+k*55,1500),(380+k*60,1560)],K,5*SS)
    c.text(540,1100,"DANS LA BUVETTE !",88,fill=YEL,stroke=9); bas(c,"UNE PELLE DE BULLDOZER",W,1840,56)
    c.save('hook10.jpg')
def scene_moitie10():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.circ(540,1450,400,(40,35,40),w=8*SS); c.d.pieslice(P(230,1140,850,1760),90,270,fill=CHOCG)
    wyeti(c,760,1640,0.35); c.d.ellipse(P(700,1470,820,1510),fill=CHOC)
    c.text(540,1090,"LA MOITIÉ DU BOUCHON",72,fill=YEL,stroke=9); bas(c,"DANS LE VENTRE DU PETIT",W,1850,52)
    c.save('moitie10.jpg')
def scene_creuse():
    c=Canvas(); mur_bois(c); plancher(c,1400)
    for i,(x,y) in enumerate([(260,1560),(560,1700),(820,1580)]): c.text(x,y,"TOC",70,fill=ORANGE,stroke=7)
    c.text(540,1100,"20 H",130,fill=YEL,stroke=9); bas(c,"ÇA CREUSE SOUS NOS PIEDS",W,1850,50)
    c.save('creuse.jpg')
def scene_oreille():
    c=Canvas(); mur_bois(c); plancher(c,1560); S.mamie(c,540,1360)
    c.rect(130,1060,950,1200,W,r=30,w=6*SS); c.text(540,1130,"ILS SONT LÀ.",80,fill=(200,60,55),stroke=0)
    bas(c,"MAMIE ÉCOUTE LE PLANCHER",YEL,1860,46); c.save('oreille.jpg')
def scene_sortie():
    c=Canvas(); mur_bois(c); plancher(c,1500)
    bulldozer(c,520,1560,1.4); casserole(c,420,1250,0.9)
    for k in range(8): a=k*math.pi/4; c.line([(540+300*math.cos(a),1600+120*math.sin(a)),(540+380*math.cos(a),1600+160*math.sin(a))],(130,85,50),10*SS)
    c.text(540,1090,"CRAC !",140,fill=YEL,stroke=10); bas(c,"LA CASSEROLE SUR LA TÊTE",W,1860,50)
    c.save('sortie.jpg')
def scene_moustache():
    c=Canvas(); mur_bois(c); plancher(c,1700)
    goudron(c,540,1760,0.75,lampe=True)
    c.d.chord(P(470,1430,610,1490),0,180,fill=CHOC,outline=K,width=4*SS)
    c.text(540,1090,"M. GOUDRON",100,fill=ORANGE,stroke=9); bas(c,"MOUSTACHE EN CHOCOLAT",W,1860,50)
    c.save('moustache.jpg')
def scene_lundi10():
    c=Canvas(); bg(c,True)
    c.rect(280,1100,800,1560,W,r=30,w=8*SS); c.rect(280,1100,800,1240,(200,60,55),r=30,w=8*SS)
    c.text(540,1170,"AUJOURD'HUI",62,stroke=6); c.text(540,1400,"LUNDI",150,fill=K,stroke=0)
    bas(c,"« LE PARKING COMMENCE ! »",ORANGE,1800,50); c.save('lundi10.jpg')
def scene_tasse10():
    c=Canvas(); mur_bois(c); plancher(c,1650); S.mamie(c,330,1470); goudron(c,800,1760,0.6,lampe=False)
    c.rect(600,1420,680,1500,W,r=10,w=4*SS); c.d.ellipse(P(605,1415,675,1435),fill=CHOC)
    c.text(540,1090,"« MERCI MADAME »",80,fill=YEL,stroke=9); bas(c,"POLI, QUAND MÊME",W,1860,60)
    c.save('tasse10.jpg')
def scene_chenilles():
    c=Canvas(); mur_bois(c); plancher(c,1450); c.d.ellipse(P(200,1480,880,1760),fill=(15,15,25),outline=K,width=6*SS)
    bulldozer(c,540,1560,1.1)
    for x in (300,780): c.text(x,1380,"VRRR",64,fill=W,stroke=7)
    c.text(540,1100,"RETOMBÉ DANS LE TROU",72,fill=YEL,stroke=9); bas(c,"LES CHENILLES DANS LE VIDE",W,1860,46)
    c.save('chenilles.jpg')
def scene_deuxieme():
    c=Canvas(); nuit(c); sol_nuit(c,1450); mur(c,0,1450) if False else c.rect(0,1300,1080,1450,(225,232,248),w=4*SS)
    bulldozer(c,560,1650,1.1); phare(c,780,1620,30)
    for x,y in [(300,1500),(850,1480),(420,1780)]: c.circ(x,y,40,(235,240,250),w=4*SS)
    c.text(540,1100,"LE DEUXIÈME !",100,fill=YEL,stroke=9); bas(c,"DERRIÈRE LE MUR DE NEIGE",W,1860,48)
    c.save('deuxieme.jpg')
def scene_grotte():
    c=Canvas(); nuit(c); sol_nuit(c,1700); grotte(c,800,1700,0.9)
    bulldozer(c,280,1760,0.6); phare(c,410,1740,20)
    c.line([(420,1600),(640,1500)],YEL,10*SS); c.poly([(640,1470),(690,1490),(640,1530)],YEL)
    c.text(540,1100,"VERS LA GROTTE",92,fill=YEL,stroke=9); bas(c,"DE LA FAMILLE YÉTI",W,1860,60)
    c.save('grotte.jpg')
def scene_dodo10():
    c=Canvas(); nuit(c); sol_nuit(c,1750)
    wyeti(c,330,1760,0.75,yeux='closed'); wyeti(c,800,1760,0.4)
    c.text(330,1180,"Z Z Z",80,fill=W,stroke=7); c.text(800,1420,"AÏE",60,fill=(255,150,200),stroke=6)
    c.text(540,1090,"PERSONNE N'AIDE",86,fill=YEL,stroke=9); bas(c,"TROP DE CHOCOLAT",W,1870,56)
    c.save('dodo10.jpg')
def scene_dameuse10():
    c=Canvas(); nuit(c); sol_nuit(c,1600)
    c.rect(220,1400,700,1640,W,r=20,w=6*SS); c.rect(300,1260,520,1400,W,r=14,w=6*SS); c.rect(320,1280,500,1370,(170,220,250),r=6,w=3*SS)
    c.rect(200,1620,720,1720,(50,50,55),r=40,w=5*SS); c.text(460,1520,"DAMEUSE",56,fill=(60,110,200),stroke=0)
    S.mamie(c,830,1470)
    c.text(540,1100,"MAMIE AU VOLANT",86,fill=YEL,stroke=9); bas(c,"LE BULLDOZER N°3",W,1860,60)
    c.save('dameuse10.jpg')
def scene_cle10():
    c=Canvas(); bg(c,True); cle(c,540,1380,2.2)
    c.text(540,1100,"CLIC...",120,fill=W,stroke=9); bas(c,"RIEN. PAS DE MOTEUR.",(200,60,55),1830,62)
    c.save('cle10.jpg')
def scene_phares10():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,15),(20,20,35)); grotte(c,540,1700,1.3)
    phare(c,330,1600); phare(c,750,1600)
    c.rect(100,1060,980,1220,W,r=30,w=6*SS); c.text(540,1140,"« ON COMMENCE PAR ICI »",50,fill=(200,60,55),stroke=0)
    bas(c,"DEVANT LA GROTTE...",YEL,1860,60); c.save('phares10.jpg')
def scene_comms10():
    c=Canvas(); bg(c,True)
    for i,(p,t) in enumerate([("@mathis74643","A : MON RESTAURANT"),("@gbn.thlmn","SKI CROSS + MÉGA SAUTS")]):
        y=1080+i*300; c.rect(80,y,1000,y+250,W,r=36,w=6*SS)
        c.text(540,y+70,p,42,fill=(60,60,80),stroke=0); c.text(540,y+165,t,48,fill=(200,60,55),stroke=4)
    bas(c,"C'EST NOTÉ !",YEL,1850,70); c.save('comms10.jpg')
def scene_vote10():
    c=Canvas(); nuit(c); sol_nuit(c,1500)
    c.text(540,1080,"ON SAUVE LA GROTTE COMMENT ?",48,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · ON POUSSE LA DAMEUSE",(200,60,55)),("B · RÉVEILLER LE GRAND YÉTI",(60,110,200)),("C · LA CATAPULTE",(150,80,210))]):
        y=1170+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,42,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote10.jpg')
def scene_tague10():
    c=Canvas(); bg(c,True); c.rect(0,1500,1080,1920,SNOW,w=0)
    bulldozer(c,600,1760,0.8); c.text(560,1560,"Z",60,fill=W,stroke=6)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI CONDUIT EN PYJAMA",W,1870,52)
    c.save('tague10.jpg')
SC10={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H10WANT: SC10[w]()
