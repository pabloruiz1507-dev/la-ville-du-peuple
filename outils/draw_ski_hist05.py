# Scènes ski HISTOIRE 5 (le grand yéti taille 90, la patinoire, le permis de parking de Goudron).
# usage: python3 draw_ski_hist05.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
MYWANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist04 import *
import draw_ski_hist04 as H4
from draw_ski_j6 import pneu, patin, ICE
from draw_ski_hist03 import costume
import draw_ski as S
WATER=(70,140,210)
def scene_tremble():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    for x,y,s in [(150,1700,1.3),(930,1720,1.4)]: sapin(c,x,y,s,True)
    for k,(x,y) in enumerate([(300,1120),(560,1230),(800,1110)]): c.text(x,y,"BOUM",80+k*12,fill=YEL,stroke=9)
    for k in range(6): c.line([(120+k*160,1500),(160+k*160,1470),(200+k*160,1500)],W,6*SS)
    bas(c,"TOUTE LA MONTAGNE TREMBLE",W,1840,50)
    c.save('tremble.jpg')
def scene_comm():
    c=Canvas(); nuit(c); sol(c,1350,True)
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.circ(190,1180,50,(60,150,90),w=5*SS); c.text(190,1180,"B",50,fill=W,stroke=0)
    c.text(560,1180,"@benjamin_mrll",46,fill=(60,60,80),stroke=0)
    c.text(540,1310,"ON L'INVITE",64,fill=(200,60,55),stroke=5); c.text(540,1390,"COMME D'HAB",58,fill=(200,60,55),stroke=5)
    bas(c,"VOTRE VOTE",YEL)
    c.save('comm.jpg')
def scene_geant():
    c=Canvas(); nuit(c); sol(c,1500,True)
    cabane(c,40,1760,420,300)
    sapin(c,560,1760,1.2,True)
    wyeti(c,820,1250,1.35)
    c.rect(60,1060,470,1150,(200,60,55),r=20,w=5*SS); c.text(265,1105,"TAILLE 90",58,stroke=6)
    bas(c,"PLUS HAUT QUE LE SAPIN",YEL,1860,50)
    c.save('geant.jpg')
def scene_paille():
    c=Canvas(); nuit(c); sol(c,1500,True)
    cabane(c,60,1780,560,380)
    c.rect(240,1500,420,1620,(255,220,150),r=8,w=5*SS)
    wyeti(c,860,1200,1.2)
    c.line([(330,1560),(760,1060)],(240,80,80),14*SS)
    tasse(c,330,1580,0.6)
    c.text(540,1100,"SLUUURP",86,fill=YEL,stroke=9)
    bas(c,"PAR LA FENÊTRE, À LA PAILLE",W,1860,46)
    c.save('paille.jpg')
def scene_yeux():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); sol(c,1300,True)
    c.d.ellipse(P(160,1450,920,1720),fill=ICE,outline=K,width=6*SS)
    for i in range(14):
        a=i/14*2*math.pi; pneu(c,540+400*math.cos(a),1585+150*math.sin(a),0.6)
    for sx in (-1,1):
        c.circ(540+sx*150,1180,95,W,w=6*SS); c.circ(540+sx*150,1190,45,K,w=0); c.circ(560+sx*150,1165,16,W,w=0)
        for k in range(4): c.line([(540+sx*150+120*math.cos(k*1.6),1180+120*math.sin(k*1.6)),(540+sx*150+150*math.cos(k*1.6),1180+150*math.sin(k*1.6))],YEL,6*SS)
    bas(c,"LA PATINOIRE...",YEL)
    c.save('yeux.jpg')
def scene_orteils():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130))
    c.d.ellipse(P(160,1250,920,1800),fill=ICE,outline=K,width=6*SS)
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210)]
    for k in range(5): patin(c,190+k*180,1500+(k%2)*60,cols[k],1.2)
    for k in range(5): patin(c,190+k*180,1700-(k%2)*40,cols[(k+2)%5],0.9)
    c.text(540,1080,"UN PATIN",86,fill=W,stroke=9); c.text(540,1180,"PAR ORTEIL",86,fill=YEL,stroke=9)
    bas(c,"LES 10 PAIRES !",W,1860,56)
    c.save('orteils.jpg')
def scene_plouf():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); sol(c,1300,True)
    c.d.ellipse(P(120,1400,960,1740),fill=WATER,outline=K,width=6*SS)
    for k in range(9):
        a=math.pi*(0.1+0.8*k/8); c.circ(540+330*math.cos(a),1420-260*math.sin(a),26,(150,200,250),w=3*SS)
    c.circ(540,1470,110,(235,238,248),w=5*SS); c.d.ellipse(P(480,1440,600,1530),fill=(150,170,210),outline=K,width=4*SS)
    c.text(540,1080,"PLOUF !",150,fill=YEL,stroke=10)
    bas(c,"LA PATINOIRE = PISCINE",W,1860,52)
    c.save('plouf.jpg')
def scene_sauvetage():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); sol(c,1300,True)
    c.d.ellipse(P(380,1450,1060,1740),fill=WATER,outline=K,width=6*SS)
    wyeti(c,760,1450,0.6)
    S.mamie(c,220,1330)
    c.line([(300,1470),(690,1420)],(190,150,80),10*SS)
    c.text(540,1100,"MAMIE AU SECOURS",70,fill=YEL,stroke=8)
    bas(c,"TIRE-FESSES + SERPILLIÈRE",W,1860,46)
    c.save('sauvetage.jpg')
def scene_toit():
    c=Canvas(); nuit(c); sol(c,1500,True)
    c.rect(100,1500,700,1780,(140,95,60),w=6*SS)
    wyeti(c,400,1300,1.0,bras_haut=True)
    c.poly([(560,1080),(1000,1000),(1040,1110),(600,1190)],(70,120,200))
    c.text(820,1250,"OUPS",70,fill=YEL,stroke=8)
    bas(c,"LE TOIT EST PARTI",W)
    c.save('toit.jpg')
def papier(c,x,y,w,h,lignes,rot=False):
    c.shadow((x+10,y+14,x+w+10,y+h+14),110,10,shape='rect',r=10)
    c.rect(x,y,x+w,y+h,(245,240,220),r=10,w=6*SS)
    for k in range(5): c.circ(x+40+k*w//5,y+h-40-(k%2)*30,30,(200,215,235),w=0)
    for i,(t,s,col) in enumerate(lignes): c.text(x+w//2,y+80+i*(s+40),t,s,fill=col,stroke=0)
def scene_papier():
    c=Canvas(); interieur(c)
    wyeti(c,750,1450,0.8)
    papier(c,120,1150,440,420,[("???",90,(80,80,90)),("TOUT",60,(80,80,90)),("MOUILLÉ",60,(80,80,90))])
    bas(c,"UN PAPIER DANS SA FOURRURE",YEL,1860,46)
    c.save('papier.jpg')
def scene_permis():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    papier(c,110,1060,860,700,[("PERMIS DE CONSTRUIRE",54,(200,60,55)),("UN PARKING",80,K),("ICI MÊME",54,K),("SIGNÉ : M. GOUDRON",50,(60,60,140))])
    c.text(540,1850,"QUOI ?!",80,fill=YEL,stroke=9)
    c.save('permis.jpg')
def bulldozer(c,x,y,s=1.0):
    c.rect(x-150*s,y-80*s,x+90*s,y+30*s,(240,190,40),r=int(14*s),w=5*SS)
    c.rect(x-110*s,y-170*s,x+10*s,y-80*s,(240,190,40),r=int(10*s),w=5*SS)
    c.rect(x-90*s,y-150*s,x-10*s,y-95*s,(170,220,250),r=6,w=3*SS)
    c.rect(x-170*s,y+20*s,x+110*s,y+80*s,(50,50,55),r=int(30*s),w=5*SS)
    c.poly([(x+100*s,y-40*s),(x+200*s,y-60*s),(x+220*s,y+80*s),(x+110*s,y+70*s)],(130,130,140))
def scene_bulldozers():
    c=Canvas(); bg(c,True)
    for i,(x,y,s) in enumerate([(250,1500,0.9),(560,1620,1.0),(860,1480,0.85)]): bulldozer(c,x,y,s)
    c.rect(170,1060,910,1170,(200,60,55),r=20,w=6*SS); c.text(540,1115,"TRAVAUX : LUNDI",64,stroke=6)
    bas(c,"3 BULLDOZERS",YEL)
    c.save('bulldozers.jpg')
def scene_chantier():
    c=Canvas(); nuit(c); montagnes(c,1250,True); sol(c,1450,True)
    for k in range(6):
        x=150+k*150; c.poly([(x-30,1700),(x+30,1700),(x,1590)],(240,120,40)); c.line([(x-18,1660),(x+18,1660)],W,6*SS)
    c.rect(330,1060,750,1180,W,r=16,w=6*SS); c.text(540,1100,"CHANTIER",54,fill=K,stroke=0); c.text(540,1150,"GOUDRON T.P.",34,fill=(200,60,55),stroke=0)
    c.line([(540,1180),(540,1300)],(120,80,50),12*SS)
    bas(c,"EN HAUT DE LA MONTAGNE",W)
    c.save('chantier.jpg')
def scene_double():
    c=Canvas(); nuit(c); sol(c,1350,True)
    costume(c,540,1380,0.75,tete='homme')
    c.rect(150,1650,930,1740,W,r=14,w=5*SS); c.text(540,1695,"VAISSELLE LE JOUR...",46,fill=K,stroke=0)
    c.text(540,1100,"PARKING EN CACHETTE",62,fill=YEL,stroke=8)
    c.save('double.jpg')
def scene_compteur():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"22",170,fill=W,stroke=8)
    bas(c,"IL EN FAUT BEAUCOUP PLUS",W,1830,52)
    c.save('compteur22.jpg')
def scene_vote5():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1100,"ON FAIT QUOI ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LE YÉTI GARDE",(60,150,90)),("B · ON VA VOIR GOUDRON",(150,80,210))]):
        y=1260+i*240
        c.shadow((150,y+12,950,y+172),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+160,col,r=30,w=7*SS); c.text(540,y+80,t,50,stroke=7)
    c.text(540,1800,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote5.jpg')
def scene_tague():
    c=Canvas(); bg(c,True)
    for k in range(3): S.skieur(c,250+k*280,1550,1.0) if hasattr(S,'skieur') else None
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI DOIT VENIR SKIER ICI",W)
    c.save('tague.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in MYWANT: SC[w]()
print('ok hist05')
