# Scènes ski Jour 12 (catapulte sur le bulldozer 2, bulldozer 1 repeint en blanc avec Goudron, restaurant de Mathis).
# usage: python3 draw_ski_j12.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J12WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j11 import *
from draw_ski_j11 import motoneige, RED, BLUE, VIO, casserole, CHOC, CHOCG, wyeti, buvette, sol_nuit, bas, mur
from draw_ski_hist10 import grotte, phare, plancher, mur_bois
from draw_ski_hist09 import goudron
from draw_ski_hist05 import bulldozer
from draw_ski_j10 import catapulte
from draw_ski_j2 import tableau, bg
def zzz(c,x,y):
    for i,s in enumerate((40,54,70)): c.text(x+i*45,y-i*60,"Z",s,fill=W,stroke=5)
def boule(c,x,y,r=40): c.circ(x,y,r,(240,245,255),w=5*SS)
def caravane(c,x,y,s=1.0):
    c.rect(x-300*s,y-330*s,x+300*s,y-60*s,(245,240,225),r=60,w=7*SS)
    c.rect(x-300*s,y-200*s,x+300*s,y-160*s,(200,60,55),w=0)
    c.rect(x-220*s,y-290*s,x-60*s,y-210*s,(170,210,240),r=10,w=5*SS)
    c.rect(x+40*s,y-300*s,x+180*s,y-70*s,(150,100,60),r=8,w=5*SS)
    for xx in (x-180*s,x+220*s): c.circ(xx,y-50*s,45*s,(50,50,60),w=5*SS)
def gaufre(c,x,y,s=1.0):
    c.rect(x-60*s,y-40*s,x+60*s,y+40*s,(230,180,90),r=10,w=4*SS)
    for k in range(1,3):
        c.line([(x-60*s+k*40*s,y-40*s),(x-60*s+k*40*s,y+40*s)],(180,130,60),4*SS)
    c.line([(x-60*s,y),(x+60*s,y)],(180,130,60),4*SS)
def comcard(c,pseudo,l1,l2):
    c.rect(100,1090,980,1450,W,r=40,w=7*SS)
    c.text(540,1180,"@"+pseudo,44,fill=(60,60,80),stroke=0)
    c.text(540,1300,l1,52 if len(l1)<20 else 42,fill=RED,stroke=4); c.text(540,1385,l2,52 if len(l2)<20 else 42,fill=RED,stroke=4)
def scene_hook12():
    c=Canvas(); nuit(c); sol_nuit(c,1550); grotte(c,830,1650,0.7)
    catapulte(c,230,1700,0.6); bulldozer(c,560,1720,0.7)
    c.d.arc(P(200,1050,700,1700),200,330,fill=W,width=6*SS); boule(c,560,1330)
    c.text(540,1080,"BOUM !",130,fill=YEL,stroke=10); bas(c,"MAMIE VISE LE BULLDOZER",W,1860,48)
    c.save('hook12.jpg')
def scene_grotte12():
    c=Canvas(); nuit(c); sol_nuit(c,1650); grotte(c,760,1700,0.9)
    bulldozer(c,300,1760,0.6); phare(c,430,1730,22); wyeti(c,760,1690,0.25,yeux='closed') if True else None
    c.text(540,1090,"HIER SOIR...",92,fill=YEL,stroke=9); bas(c,"DEVANT LA GROTTE DES YÉTIS",W,1860,48)
    c.save('grotte12.jpg')
def scene_commcup():
    c=Canvas(); bg(c,True); comcard(c,"cupdom._suisse","LA CATAPULTE","C !")
    bas(c,"VOTE C : ACCORDÉ !",YEL,1830,60); c.save('commcup.jpg')
def scene_vise():
    c=Canvas(); bg(c,True); catapulte(c,620,1720,0.9); S.mamie(c,260,1580)
    for i,t in enumerate(("3","2","1")): c.text(300+i*240,1150,t,140,fill=YEL,stroke=10)
    bas(c,"MAMIE VISE...",W,1860,64); c.save('vise.jpg')
def scene_boum():
    c=Canvas(); nuit(c); sol_nuit(c,1600); bulldozer(c,540,1700,1.2)
    boule(c,330,1330,55)
    for k in range(10): a=k*math.pi/5; c.line([(330+70*math.cos(a),1330+70*math.sin(a)),(330+120*math.cos(a),1330+120*math.sin(a))],YEL,8*SS)
    c.text(540,1090,"MOTEUR CALÉ !",96,fill=YEL,stroke=9); bas(c,"PILE DANS LE POT D'ÉCHAPPEMENT",W,1860,42)
    c.save('boum.jpg')
def scene_unmetre():
    c=Canvas(); nuit(c); sol_nuit(c,1650); grotte(c,760,1700,0.9); bulldozer(c,330,1760,0.7)
    wyeti(c,770,1690,0.3,yeux='closed'); zzz(c,830,1350)
    c.text(540,1090,"À UN MÈTRE !",100,fill=YEL,stroke=9); bas(c,"LE GRAND YÉTI DORT TOUJOURS",W,1860,46)
    c.save('unmetre.jpg')
def scene_commcup2():
    c=Canvas(); bg(c,True); comcard(c,"cupdom._suisse","REPEIGNONS LES AUTRES","EN DAMEUSES")
    bas(c,"BONNE IDÉE !",YEL,1830,64); c.save('commcup2.jpg')
def scene_peinture():
    c=Canvas(); mur_bois(c); plancher(c,1500); bulldozer(c,560,1640,1.2)
    c.rect(150,1100,930,1450,(250,250,250),w=0) if False else None
    S.mamie(c,180,1560); c.line([(250,1420),(380,1300)],(150,100,60),12*SS); c.rect(360,1250,420,1310,W,r=8,w=4*SS)
    for k in range(12): c.circ(480+random.randint(0,400),1300+random.randint(0,300),random.randint(14,28),W,w=0)
    c.text(540,1090,"EN BLANC !",110,fill=W,stroke=10); bas(c,"AVEC GOUDRON DEDANS",YEL,1860,56)
    c.save('peinture.jpg')
def scene_goudronblanc():
    c=Canvas(); mur_bois(c); plancher(c,1700); goudron(c,540,1760,0.75,lampe=False)
    random.seed(7)
    for k in range(40): c.circ(540+random.randint(-170,170),1300+random.randint(0,420),random.randint(12,26),W,w=0)
    c.rect(130,1060,950,1200,W,r=30,w=6*SS); c.text(540,1130,"« PAS D'ACCORD ! »",70,fill=RED,stroke=0)
    bas(c,"M. GOUDRON TOUT BLANC",YEL,1860,56); c.save('goudronblanc.jpg')
def scene_compteur50b():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"50",170,fill=W,stroke=8)
    bas(c,"TOUJOURS CINQUANTE",YEL,1830,58); c.save('compteur50b.jpg')
def scene_caisse1550():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","1550 EUROS",(130,230,110),"1050 + 50 SKIEURS x 10 EUROS")
    for i in range(50):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse1550.jpg')
def scene_votes12():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"LE VOTE",90,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · @mathis74643 : 1 VOIX",RED),("C · @mathys_sanchez15 : 1 VOIX",VIO)]):
        y=1220+i*220
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,42,stroke=7)
    bas(c,"ÉGALITÉ !",W,1840,80); c.save('votes12.jpg')
def scene_restoA():
    c=Canvas(); bg(c,True); caravane(c,540,1760,1.0)
    c.rect(110,1060,970,1260,RED,r=30,w=7*SS); c.text(540,1120,"C'EST A :",56,stroke=6); c.text(540,1205,"LE RESTAURANT DE MATHIS",44,fill=YEL,stroke=6)
    c.save('restoA.jpg')
def scene_pieces12():
    c=Canvas(); bg(c,True); caravane(c,540,1560,0.8)
    c.text(540,1100,"410 EUROS",100,fill=(130,230,110),stroke=9)
    for i,l in enumerate(["CARAVANE : 300","GAUFRIER : 40","4 TABLES DE CAMPING : 60","PANNEAU : 10"]):
        c.text(540,1610+i*68,l,44,fill=W,stroke=6)
    c.save('pieces12.jpg')
def scene_gaufres():
    c=Canvas(); bg(c,True); wyeti(c,540,1780,0.55,bras_haut=True)
    for i in range(12): gaufre(c,180+(i%6)*145,1160+(i//6)*110,0.9)
    c.text(540,1420,"x 12",90,fill=YEL,stroke=9); bas(c,"LE PETIT YÉTI EN A MANGÉ DOUZE",W,1870,40)
    c.save('gaufres.jpg')
def scene_caisse1140():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","1140 EUROS",(130,230,110),"1550 - 410 = 1140")
    c.save('caisse1140.jpg')
def scene_cesoir12():
    c=Canvas(); nuit(c); sol_nuit(c,1600); grotte(c,700,1650,1.0); bulldozer(c,220,1720,0.5)
    for k in range(5): c.d.ellipse(P(330+k*70,1700-k*18,370+k*70,1725-k*18),fill=(60,60,80))
    c.text(540,1090,"CE SOIR 20 H",90,fill=YEL,stroke=9); bas(c,"QUI EST ENTRÉ DANS LA GROTTE ?",W,1860,42)
    c.save('cesoir12.jpg')
def scene_vote12():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · PISTE DE SKI CROSS",RED),("B · HÔTEL IGLOO",BLUE),("C · CABINE EN CADDIE",VIO)]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,46,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote12.jpg')
def scene_tague12():
    c=Canvas(); bg(c,True)
    for i in range(6): gaufre(c,230+i*125,1700,0.9)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI MANGE DOUZE GAUFRES",W,1860,52); c.save('tague12.jpg')
SC12={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J12WANT: SC12[w]()
print('ok j12')
