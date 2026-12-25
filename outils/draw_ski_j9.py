# Scènes ski Jour 9 (mur de neige anti-bulldozer, bulldozer repeint en dameuse, toboggan du petit yéti, trou derrière le mur).
# usage: python3 draw_ski_j9.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J9WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist06 import *
import draw_ski as S
from draw_ski_j2 import bg, tableau, W, NAVY, YEL
from draw_ski_j7 import com7, frigo
from draw_ski_j8 import buvette
from draw_ski_hist04 import wyeti
from draw_ski_hist05 import bulldozer
from draw_ski_hist01 import nuit
def bas(c,t,col=W,y=1840,size=60): c.text(540,y,t,size if len(t)<20 else (48 if len(t)<28 else 40),fill=col,stroke=8)
ICE=(225,240,255); ICE2=(185,215,240)
def mur(c,x0,x1,top,base,trou=False):
    c.rect(x0,top,x1,base,ICE,r=10,w=6*SS)
    rows=int((base-top)/60)
    for r in range(rows):
        y=top+r*60; off=0 if r%2 else 45
        c.line([(x0,y),(x1,y)],ICE2,4*SS)
        for x in range(x0+off,x1,90): c.line([(x,y),(x,y+60)],ICE2,4*SS)
    if trou: c.d.ellipse(P(x0+(x1-x0)//2-70,base-110,x0+(x1-x0)//2+70,base+10),fill=(25,25,35))
def seau(c,x,y,col):
    c.poly([(x-40,y-50),(x+40,y-50),(x+30,y+40),(x-30,y+40)],col); c.d.arc(P(x-40,y-90,x+40,y-10),180,360,fill=K,width=4*SS)
def pelle(c,x,y,a=0):
    c.line([(x,y),(x+20,y-220)],(150,100,60),12*SS); c.poly([(x-40,y),(x+40,y),(x+30,y+80),(x-30,y+80)],(150,150,160))
def scene_hook9():
    c=Canvas(); bg(c,True); mur(c,60,1020,1300,1700)
    c.text(540,1080,"UN MUR DE NEIGE",86,fill=YEL,stroke=9); c.text(540,1190,"CONTRE LES BULLDOZERS",52,fill=W,stroke=7)
    bas(c,"3 M DE HAUT",W,1840,64)
    c.save('hook9.jpg')
def scene_combenj():
    c=Canvas(); nuit(c); com7(c,"benjamin_mrll","A : ON LE REPEINT","EN DAMEUSE",(60,150,90),"VOTE GAGNÉ")
    c.save('combenj.jpg')
def scene_dameuse():
    c=Canvas(); bg(c,True); bulldozer(c,600,1620,1.2)
    c.rect(330,1330,870,1430,W,r=20,w=6*SS); c.text(600,1380,"LA DAMEUSE",56,fill=(200,60,55),stroke=0)
    S.mamie(c,170,1560); c.line([(230,1500),(330,1330)],(150,100,60),10*SS); c.rect(300,1300,370,1340,W,r=10,w=4*SS)
    c.text(540,1100,"PEINTURE BLANCHE",64,fill=YEL,stroke=8); c.text(540,1200,"40 EUROS",70,fill=W,stroke=8)
    bas(c,"BULLDOZER N°3 = DAMEUSE",W,1850,48)
    c.save('dameuse.jpg')
def scene_compteur48():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"48",170,fill=W,stroke=8)
    c.rect(760,1040,1010,1150,(120,120,130),r=20,w=5*SS); c.text(885,1095,"+ 0",70,stroke=6)
    bas(c,"PERSONNE PARTI, PERSONNE ARRIVÉ",W,1830,40)
    c.save('compteur48.jpg')
def scene_caisse845():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","845 EUROS",(130,230,110),"365 + 48 SKIEURS x 10 EUROS")
    for i in range(48):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse845.jpg')
def scene_choixA():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"PERSONNE N'A VOTÉ",66,fill=W,stroke=8)
    c.shadow((150,1222,950,1372),120,8,shape='rect',r=30); c.rect(110,1210,970,1360,(200,60,55),r=30,w=7*SS)
    c.text(540,1285,"A · MUR DE NEIGE",64,stroke=7)
    c.rect(170,1460,910,1570,NAVY,r=20,w=6*SS); c.text(540,1515,"BULLDOZERS : LUNDI",56,fill=YEL,stroke=0)
    bas(c,"CHOIX D'YVON",YEL,1840,64)
    c.save('choixA.jpg')
def scene_pieces9():
    c=Canvas(); bg(c,True)
    for k in range(4): pelle(c,130+k*70,1450)
    for k,col in enumerate([(200,60,55),(60,110,200),(240,190,40),(60,150,90)]): seau(c,520+k*95,1480,col)
    c.rect(920,1400,1040,1500,(60,150,90),r=20,w=5*SS); c.line([(1040,1420),(1070,1380)],K,8*SS)
    for i,l in enumerate(["20 PELLES : 60","100 SEAUX DE PLAGE : 100","1 ARROSOIR : 10"]):
        c.text(540,1650+i*72,l,48,fill=W,stroke=6)
    c.text(540,1130,"170 EUROS",100,fill=(130,230,110),stroke=9)
    c.save('pieces9.jpg')
def scene_canon9():
    c=Canvas(); nuit(c); frigo(c,300,1560,1.0)
    random.seed(9)
    for k in range(120): c.circ(random.randint(380,1060),random.randint(1050,1700),random.randint(6,16),W,w=0)
    c.text(540,1100,"LA NEIGE ? GRATUITE",64,fill=YEL,stroke=8)
    bas(c,"LE CANON A SOUFFLÉ TOUTE LA NUIT",W,1850,40)
    c.save('canon9.jpg')
def scene_briques():
    c=Canvas(); bg(c,True)
    S.mamie(c,250,1560); seau(c,380,1600,(200,60,55))
    for k in range(5): c.rect(420+k*110,1560,520+k*110,1620,ICE,r=6,w=4*SS)
    mur(c,620,1000,1260,1560)
    wyeti(c,880,1450,0.9,bras_haut=True)
    c.text(540,1090,"MAMIE DÉMOULE",62,fill=YEL,stroke=8)
    bas(c,"YVON EMPILE",W,1850,64)
    c.save('briques.jpg')
def scene_mur():
    c=Canvas(); bg(c,True); mur(c,30,1050,1250,1680)
    c.line([(30,1720),(1050,1720)],K,6*SS); c.text(540,1770,"50 M",64,fill=W,stroke=7)
    c.line([(980,1250),(980,1680)],(200,60,55),8*SS); c.text(900,1460,"3 M",64,fill=(200,60,55),stroke=7)
    c.text(540,1100,"LE MUR EST FINI",76,fill=YEL,stroke=9)
    c.save('mur.jpg')
def scene_panneau9():
    c=Canvas(); bg(c,True); mur(c,30,1050,1350,1700)
    c.line([(540,1500),(540,1350)],(150,100,60),14*SS)
    c.circ(540,1180,170,W,w=8*SS); c.d.ellipse(P(380,1020,700,1340),outline=(200,60,55),width=24*SS)
    bulldozer(c,540,1220,0.45); c.line([(420,1300),(660,1060)],(200,60,55),20*SS)
    bas(c,"INTERDIT AUX BULLDOZERS",YEL,1850,48)
    c.text(860,1080,"15 EUROS",50,fill=W,stroke=6)
    c.save('panneau9.jpg')
def scene_toboggan():
    c=Canvas(); bg(c,True)
    c.poly([(40,1260),(700,1260),(1040,1700),(40,1700)],ICE); c.line([(700,1260),(1040,1700)],K,6*SS)
    wyeti(c,850,1420,0.6,bras_haut=True)
    for k in range(4): c.line([(760-k*30,1350+k*20),(700-k*30,1330+k*20)],W,5*SS)
    c.text(540,1090,"PROBLÈME",84,fill=(255,90,80),stroke=9)
    bas(c,"LE PETIT YÉTI EN A FAIT UN TOBOGGAN",W,1850,38)
    c.save('toboggan.jpg')
def scene_caisse620():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","620 EUROS",(130,230,110),"845 - 40 - 170 - 15")
    c.save('caisse620.jpg')
def scene_trou():
    c=Canvas(); bg(c,True); mur(c,30,1050,1250,1640,trou=True)
    for k,(x,y) in enumerate([(380,1600),(700,1590)]): c.circ(x,y,30,(240,240,245),w=4*SS)
    c.text(540,1090,"DERRIÈRE LE MUR...",70,fill=YEL,stroke=9)
    c.text(540,1730,"UN TROU TOUT ROND",60,fill=W,stroke=7)
    bas(c,"CE SOIR 20 H : QUI CREUSE ?",YEL,1850,48)
    c.save('trou.jpg')
def scene_vote9():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · CATAPULTE À NEIGE",(200,60,55)),("B · CABINE EN CADDIE",(60,110,200)),("C · TON IDÉE",(150,80,210))]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,50,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote9.jpg')
def scene_tague9():
    c=Canvas(); bg(c,True)
    c.poly([(40,1450),(600,1450),(1040,1750),(40,1750)],ICE)
    wyeti(c,700,1520,0.55,bras_haut=True)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI FAIT DE LA LUGE PARTOUT",W,1850,48)
    c.save('tague9.jpg')
SC9={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J9WANT: SC9[w]()
print('ok j9')
