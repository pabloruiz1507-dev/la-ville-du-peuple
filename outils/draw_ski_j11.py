# Scènes ski Jour 11 (lundi : langue du petit yéti décollée, location de motoneiges de Mathys, mamie saute le mur).
# usage: python3 draw_ski_j11.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J11WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist09 import *
from draw_ski_hist09 import casserole, CHOC, CHOCG, wyeti, buvette, sol_nuit, trou_n, bas, mur
from draw_ski_hist07 import bulldo_nuit
from draw_ski_j2 import tableau, bg
RED=(200,60,55); BLUE=(60,110,200); VIO=(150,80,210)
def motoneige(c,x,y,s=1.0,col=RED):
    c.line([(x-230*s,y),(x+200*s,y),(x+260*s,y-40*s)],K,12*SS)           # ski
    c.rect(x-200*s,y-90*s,x+60*s,y-20*s,(50,50,60),r=20,w=5*SS)          # chenille
    for k in range(5): c.circ(x-170*s+k*55*s,y-55*s,18*s,(120,120,130),w=3*SS)
    c.poly([(x-220*s,y-90*s),(x+120*s,y-90*s),(x+230*s,y-60*s),(x+150*s,y-170*s),(x-60*s,y-170*s),(x-220*s,y-140*s)],col,w=6*SS)
    c.rect(x-200*s,y-205*s,x-20*s,y-160*s,(40,40,45),r=18,w=4*SS)       # selle
    c.line([(x+60*s,y-170*s),(x+40*s,y-260*s)],K,10*SS); c.line([(x-10*s,y-265*s),(x+90*s,y-255*s)],K,10*SS)
    c.poly([(x+90*s,y-170*s),(x+150*s,y-170*s),(x+120*s,y-240*s)],(180,220,255),w=4*SS)  # pare-brise
    c.circ(x+205*s,y-110*s,16*s,(255,250,190),w=3*SS)
def scene_hook11():
    c=Canvas(); bg(c,True); mur(c,30,1050,1250,1640,trou=True)
    for x in (650,800): c.glow(x,1450,120,(255,250,190),200); c.circ(x,1450,40,(255,255,220),w=5*SS)
    c.text(540,1080,"C'EST LUNDI...",96,fill=YEL,stroke=9); bas(c,"LES BULLDOZERS ARRIVENT ?",W,1850,48)
    c.save('hook11.jpg')
def scene_langue11():
    c=Canvas(); nuit(c); sol_nuit(c,1650)
    c.rect(560,1300,1040,1700,CHOCG,r=30,w=6*SS)
    wyeti(c,360,1640,0.45); c.rect(430,1430,600,1460,(240,110,140),r=14,w=4*SS)
    c.text(540,1090,"HIER SOIR...",92,fill=YEL,stroke=9); bas(c,"LA LANGUE COLLÉE AU BOUCHON",(255,150,200),1850,44)
    c.save('langue11.jpg')
def scene_choixA11():
    c=Canvas(); nuit(c); sol_nuit(c,1500)
    c.text(540,1080,"PERSONNE N'A VOTÉ",66,fill=W,stroke=8)
    c.shadow((110,1222,970,1372),120,8,shape='rect',r=30); c.rect(90,1210,990,1360,RED,r=30,w=7*SS)
    c.text(540,1285,"A · DÉCOLLER LA LANGUE",50,stroke=7)
    bas(c,"CHOIX D'YVON",YEL,1840,64); c.save('choixA11.jpg')
def scene_tiede():
    c=Canvas(); bg(c,True); S.mamie(c,300,1560)
    c.rect(560,1350,1040,1700,CHOCG,r=30,w=6*SS); wyeti(c,700,1700,0.4)
    c.rect(450,1300,560,1400,W,r=12,w=5*SS); c.line([(500,1400),(640,1520)],CHOC,12*SS)
    c.text(540,1080,"SLURP !",130,fill=(255,150,200),stroke=9); bas(c,"UNE TASSE DE CHOCOLAT TIÈDE",W,1850,44)
    c.save('tiede.jpg')
def scene_choco():
    c=Canvas(); bg(c,True); wyeti(c,540,1750,0.6,bras_haut=True)
    random.seed(3)
    for k in range(14): c.circ(540+random.randint(-170,170),1350+random.randint(-60,200),random.randint(14,26),CHOC,w=0)
    c.text(540,1080,"IL VA BIEN !",100,fill=YEL,stroke=9); bas(c,"DU CHOCOLAT JUSQU'AUX OREILLES",W,1860,40)
    c.save('choco.jpg')
def scene_bouchon11():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.circ(540,1450,420,(40,35,40),w=8*SS); c.d.pieslice(P(210,1120,870,1780),90,270,fill=CHOCG)
    for x in (650,780): c.glow(x,1450,140,(255,250,190),200); c.circ(x,1450,45,(255,255,220),w=5*SS)
    c.text(540,1090,"À MOITIÉ MANGÉ",84,fill=YEL,stroke=9); bas(c,"DERRIÈRE : LES BULLDOZERS",W,1850,48)
    c.save('bouchon11.jpg')
def scene_caisse1500():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","1500 EUROS",(130,230,110),"1000 + 50 SKIEURS x 10 EUROS")
    for i in range(50):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse1500.jpg')
def scene_commathys():
    c=Canvas(); bg(c,True)
    c.rect(100,1090,980,1450,W,r=40,w=7*SS)
    c.text(540,1180,"@mathys_sanchez15",42,fill=(60,60,80),stroke=0)
    c.text(540,1300,"JE PEUX ÊTRE LE GÉRANT",46,fill=RED,stroke=4); c.text(540,1385,"DES MOTONEIGES ?",54,fill=RED,stroke=4)
    bas(c,"IDÉE C : ACCORDÉ !",YEL,1830,60); c.save('commathys.jpg')
def scene_pieces11():
    c=Canvas(); bg(c,True); motoneige(c,540,1560,0.9)
    c.text(540,1100,"450 EUROS",100,fill=(130,230,110),stroke=9)
    for i,l in enumerate(["MOTONEIGE D'OCCASION : 400","2 CASQUES : 40","PANNEAU : 10"]):
        c.text(540,1650+i*72,l,46,fill=W,stroke=6)
    c.save('pieces11.jpg')
def scene_gerant():
    c=Canvas(); bg(c,True); motoneige(c,640,1680,0.8); S.mamie(c,250,1580)
    c.rect(560,1080,1000,1300,(150,100,60),r=12,w=6*SS); c.text(780,1150,"LOCATION",46,fill=W,stroke=5); c.text(780,1235,"MOTONEIGES",44,fill=YEL,stroke=5)
    c.text(300,1120,"GÉRANT :",54,fill=W,stroke=7); c.text(300,1200,"MATHYS",64,fill=YEL,stroke=7)
    bas(c,"1ER CLIENT : MAMIE",W,1860,60); c.save('gerant.jpg')
def scene_saut():
    c=Canvas(); bg(c,True); mur(c,330,750,1560,1780)
    c.d.arc(P(0,1000,1080,1900),200,340,fill=W,width=6*SS)
    motoneige(c,560,1380,0.7)
    c.text(540,1080,"À FOND !",110,fill=YEL,stroke=9); bas(c,"PAR-DESSUS LE MUR DE NEIGE",W,1860,46)
    c.save('saut.jpg')
def scene_encore11():
    c=Canvas(); bg(c,True); buvette(c,700,1720); motoneige(c,300,1760,0.6); S.mamie(c,300,1560)
    c.rect(120,1060,960,1260,W,r=40,w=7*SS); c.poly([(300,1255),(280,1340),(380,1258)],W,w=0)
    c.text(540,1160,"ENCORE !",110,fill=RED,stroke=6)
    bas(c,"ATTERRIE DEVANT LA BUVETTE",YEL,1860,46); c.save('encore11.jpg')
def scene_caisse1050():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","1050 EUROS",(130,230,110),"1500 - 450 = 1050")
    c.save('caisse1050.jpg')
def scene_commathis():
    c=Canvas(); bg(c,True)
    c.rect(100,1090,980,1450,W,r=40,w=7*SS)
    c.text(540,1180,"@mathis74643",44,fill=(60,60,80),stroke=0)
    c.text(540,1320,"MON RESTAURANT",62,fill=RED,stroke=5)
    bas(c,"DANS LE PROCHAIN VOTE",YEL,1830,56); c.save('commathis.jpg')
def scene_cesoir11():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,25,30))
    c.rect(60,1250,1020,1750,CHOCG,r=40,w=8*SS)
    for x in (330,750): bulldozer(c,x,1680,0.8)
    c.text(540,1090,"CE SOIR 20 H",90,fill=YEL,stroke=9); bas(c,"QUE FONT LES BULLDOZERS ?",W,1850,48)
    c.save('cesoir11.jpg')
def scene_vote11():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · RESTAURANT DE MATHIS",RED),("B · HÔTEL IGLOO",BLUE),("C · CABINE EN CADDIE",VIO)]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,46,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote11.jpg')
def scene_tague11():
    c=Canvas(); bg(c,True); motoneige(c,560,1700,0.8)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI CONDUIT COMME MAMIE",W,1860,52); c.save('tague11.jpg')
def scene_compteur50():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"50",170,fill=W,stroke=8)
    bas(c,"COMME HIER SOIR",YEL,1830,60); c.save('compteur50.jpg')
SC11={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J11WANT: SC11[w]()
print('ok j11')
