# Scènes ski Jour 34 (2/1 midi : vote B @l_agridu01 -> l'aigle doré vole le piolet en or, le maire glisse en luge sur les fesses, le grand yéti casse la glace d'un coup ; REFUGE DU GLACIER avec poêle 400 EUROS ; 54 skieurs, caisse 3240 ; à midi le 2e acte : « la montagne appartiendra pour toujours à la station qui réunira 100 skieurs » (il en manque 46) ; le maire arrive avec un bus de 100 skieurs EN CARTON. Vote Histoire 33 : A grand yéti souffle / B petit yéti compte / C chocolat de mamie)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J34WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h32 import *
from draw_ski_h32 import glacier, bloc, piolet, foret_nuit, SC32H
from draw_ski_j24 import aigle
from draw_ski_j23 import jour
from draw_ski_j25 import meme
import draw_ski as S
BEIGE=(205,165,110); BEIGE2=(160,120,75)
def refuge(c,x,base,s=1.0):
    S.chalet(c,x,base,w=420*s,h=280*s,col=(150,95,55))
    c.rect(x+90*s,base-330*s,x+140*s,base-200*s,(90,90,100),w=5*SS)
    for k in range(3): c.circ(x+115*s+k*25*s,base-370*s-k*45*s,22*s+k*8*s,(230,230,235),w=3*SS)
    c.glow(x,base-110*s,110*s,(255,200,90),150)
def carton(c,x,y,s=1.0):  # skieur en carton, y = pieds
    c.rect(x-45*s,y-230*s,x+45*s,y-60*s,BEIGE,r=10,w=5*SS)
    c.circ(x,y-280*s,50*s,BEIGE,w=5*SS)
    c.circ(x-17*s,y-288*s,7*s,K,w=0); c.circ(x+17*s,y-288*s,7*s,K,w=0); c.line([(x-18*s,y-258*s),(x+18*s,y-258*s)],K,int(4*SS))
    c.line([(x-25*s,y-60*s),(x-25*s,y)],BEIGE2,int(14*SS*s)); c.line([(x+25*s,y-60*s),(x+25*s,y)],BEIGE2,int(14*SS*s))
    c.line([(x-80*s,y+5*s),(x+80*s,y+5*s)],RED,int(10*SS*s))
    c.line([(x-30*s,y-150*s),(x+30*s,y-120*s)],BEIGE2,int(4*SS))
def bus(c,x,y,s=1.0):  # y = bas des roues
    c.rect(x-380*s,y-330*s,x+380*s,y-60*s,GOLD,r=30,w=7*SS)
    for k in range(5): c.rect(x-340*s+k*140*s,y-300*s,x-240*s+k*140*s,y-200*s,(180,220,250),r=10,w=4*SS)
    for k in range(5): c.circ(x-290*s+k*140*s,y-250*s,28*s,BEIGE,w=3*SS)
    c.text(x,y-120*s,"BUS DU MAIRE",int(50*s),fill=K,stroke=0)
    for wx in (-240,240): c.circ(x+wx*s,y-50*s,55*s,(50,50,60),w=6*SS); c.circ(x+wx*s,y-50*s,20*s,(180,180,190),w=3*SS)
def parchemin(c,x,y,w,h):
    c.rect(x,y,x+w,y+h,(245,235,205),r=14,w=6*SS)
    for yy in (y,y+h): c.circ(x,yy,26,(220,200,160),w=5*SS); c.circ(x+w,yy,26,(220,200,160),w=5*SS)
def scene_hook34():
    c=Canvas(); glacier(c,1300); aigle(c,540,1500,0.9,cert=False); piolet(c,700,1560,0.7,ang=60)
    c.text(540,1060,"LE PIOLET A DISPARU !",100,fill=GOLD,stroke=11); c.save('hook34.jpg')
def scene_dernier34():
    c=Canvas(); glacier(c,1300); maire(c,330,1910,0.42,mechant=True,plans=False); piolet(c,470,1700,0.9,ang=-10); bloc(c,620,1500,400,300,fissure=3)
    c.text(540,1060,"LE DERNIER COUP...",110,fill=RED,stroke=11); c.save('dernier34.jpg')
def scene_plonge34():
    c=Canvas(); glacier(c,1500); aigle(c,560,1380,0.9,cert=False)
    for k in range(4): c.line([(200+k*60,1120+k*30),(330+k*60,1250+k*30)],W,int(8*SS))
    c.text(540,1060,"WHOOSH !",200,fill=GOLD,stroke=12); c.save('plonge34.jpg')
def scene_griffes34():
    c=Canvas(); glacier(c,1500); aigle(c,560,1330,0.8,cert=False); piolet(c,520,1600,0.8,ang=80); maire(c,540,1910,0.35,mechant=True,plans=False)
    c.text(540,1060,"ATTRAPÉ !",180,fill=W,stroke=12); c.save('griffes34.jpg')
def scene_luge34():
    c=Canvas(); glacier(c,1250); maire(c,560,1900,0.42,mechant=True,plans=False)
    for k in range(5): c.line([(140+k*40,1500+k*70),(330+k*40,1500+k*70)],W,int(7*SS))
    c.text(540,1060,"COMME UNE LUGE !",110,fill=W,stroke=11); bas(c,"AÏE AÏE AÏE !",RED,1240,70); c.save('luge34.jpg')
def scene_lache34():
    c=Canvas(); glacier(c,1500); aigle(c,760,1280,0.55,cert=False); wyeti(c,380,1780,0.8,bras_haut=True); piolet(c,380,1300,0.6,ang=10)
    c.text(540,1060,"POUR TOI, GRAND YÉTI !",94,fill=GOLD,stroke=11); c.save('lache34.jpg')
def scene_crac34():
    c=Canvas(); glacier(c,1300); bloc(c,140,1250,800,560,fissure=3)
    c.line([(540,1230),(500,1400),(580,1550),(520,1820)],K,int(14*SS))
    c.text(540,1060,"CRAC !",240,fill=ICE,stroke=12); c.save('crac34.jpg')
def scene_boite34():
    c=Canvas(); glacier(c,1300); S.mamie(c,540,1640)
    bx,by=620,1480; c.rect(bx,by,bx+240,by+160,(150,95,50),r=10,w=5*SS); c.rect(bx+110,by,bx+130,by+160,RED,w=2*SS)
    c.text(540,1060,"ON OUVRE DEMAIN MIDI",86,fill=W,stroke=11); c.save('boite34.jpg')
def scene_refuge34():
    c=Canvas(); glacier(c,1300); refuge(c,540,1800,1.2)
    c.rect(170,1130,910,1270,GOLD,r=40,w=7*SS); c.text(540,1200,"400 EUROS",80,fill=K,stroke=0)
    c.text(540,1060,"LE REFUGE DU GLACIER",86,fill=W,stroke=11); c.save('refuge34.jpg')
def scene_skieurs34():
    c=Canvas(); jour(c); c.rect(100,1120,980,1350,W,r=40,w=7*SS); c.text(540,1190,"54 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1290,"54 x 10 = 540 EUROS",56,fill=GRN,stroke=0)
    for x in (200,540,880): S.sapin(c,x,1800,1.1,snow=True)
    c.save('skieurs34.jpg')
def scene_caisse34():
    c=Canvas(); jour(c); c.rect(100,1150,980,1450,GOLD,r=40,w=7*SS); c.text(540,1230,"CAISSE",70,fill=K,stroke=0); c.text(540,1350,"3240 EUROS",110,fill=GRN,stroke=6)
    c.save('caisse34.jpg')
def scene_midi34():
    c=Canvas(); jour(c); refuge(c,540,1700,0.9); S.mamie(c,250,1700); petit(c,860,1880,0.3)
    c.text(540,1060,"MIDI PILE !",170,fill=W,stroke=12); c.save('midi34.jpg')
def scene_lit34():
    c=Canvas(); jour(c); meme(c,320,1860,0.8); parchemin(c,560,1400,420,320)
    c.text(770,1500,"ACTE 2",60,fill=RED,stroke=0); c.text(770,1600,"1924",56,fill=K,stroke=0)
    c.text(540,1060,"LE DEUXIÈME ACTE",110,fill=GOLD,stroke=11); c.save('lit34.jpg')
def scene_acte34():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); parchemin(c,90,1140,900,620)
    for i,(t,col) in enumerate([("LA MONTAGNE SERA",K),("POUR TOUJOURS À",K),("LA STATION QUI AURA",K),("100 SKIEURS",RED)]):
        c.text(540,1230+i*135,t,70 if i<3 else 110,fill=col,stroke=0)
    c.text(540,1060,"« ACTE 2 »",120,fill=W,stroke=11); c.save('acte34.jpg')
def scene_cent34():
    c=Canvas(); jour(c); c.rect(80,1130,1000,1290,W,r=40,w=7*SS); c.text(540,1210,"NOUS : 54",90,fill=BLUE,stroke=0)
    c.rect(80,1330,1000,1490,GOLD,r=40,w=7*SS); c.text(540,1410,"OBJECTIF : 100",90,fill=K,stroke=0)
    c.rect(80,1530,1000,1690,RED,r=40,w=7*SS); c.text(540,1610,"IL EN MANQUE 46 !",80,fill=W,stroke=6)
    c.text(540,1060,"100 SKIEURS ?!",130,fill=W,stroke=11); c.save('cent34.jpg')
def scene_bus34():
    c=Canvas(); jour(c); bus(c,540,1800,1.1)
    c.text(540,1060,"POUET POUET !",140,fill=GOLD,stroke=11); c.save('bus34.jpg')
def scene_carton34():
    c=Canvas(); jour(c)
    for k,x in enumerate((130,300,470,640,810,970)): carton(c,x,1860-(k%2)*60,0.9)
    maire(c,540,1520,0.3,mechant=True,plans=False)
    c.text(540,1060,"EN CARTON !",170,fill=BEIGE,stroke=12); c.save('carton34.jpg')
def scene_vote34():
    c=Canvas(); jour(c)
    for x in (200,540,880): carton(c,x,1900,0.6)
    c.text(540,1060,"CE SOIR ?",150,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LE GRAND YÉTI SOUFFLE",BLUE),("B · LE PETIT YÉTI COMPTE",VIO),("C · CHOCOLAT DE MAMIE",ORG)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,48,stroke=7)
    c.save('vote34.jpg')
def scene_tague34():
    c=Canvas(); jour(c)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0)
    c.rect(80,1550,1000,1670,GRN,r=40,w=7*SS); c.text(540,1610,"OBJECTIF 100 SKIEURS",58,fill=W,stroke=5); c.save('tague34.jpg')
SC34={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J34WANT: (SC34.get(w) or SC32H.get(w))()
print('ok j34')
