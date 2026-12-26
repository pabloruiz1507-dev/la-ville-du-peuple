# Scènes ski Jour 5 (piste de luge pour le yéti + invitation). usage: python3 draw_ski_j5.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_j2 as J
from draw_ski_j2 import *
from draw_ski_j4 import cabane
BROWN=(120,70,40); WOOD=(190,140,85); STRAW=(235,200,90)
def com(c,pseudo,l1,l2,col,bas):
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.poly([(220,1430),(200,1540),(320,1436)],W,w=0); c.line([(220,1440),(200,1540),(320,1440)],K,LW)
    c.circ(190,1180,50,col,w=5*SS); c.text(190,1180,pseudo[0].upper(),50,fill=W,stroke=0)
    c.text(570,1180,"@"+pseudo,46,fill=(60,60,80),stroke=0)
    c.text(540,1300,l1,64 if len(l1)<16 else 50,fill=(200,60,55),stroke=6)
    c.text(540,1385,l2,64 if len(l2)<16 else 50,fill=(200,60,55),stroke=6)
    c.text(540,1650,bas,50,fill=W,stroke=6)
def scene_invitation():
    c=Canvas(); bg(c,True)
    sapin(c,540,1700,2.0,True)
    c.circ(560,1420,12,(90,90,100),w=3*SS)  # clou
    c.poly([(560,1430),(600,1470),(570,1480)],W,w=4*SS)  # bout de papier arraché
    c.text(780,1300,"?",150,fill=YEL,stroke=9)
    c.rect(170,1010,910,1130,W,r=20,w=6*SS); c.text(540,1070,"L'INVITATION A DISPARU",48,fill=K,stroke=0)
    c.save('invitation.jpg')
def scene_vote():
    c=Canvas(); bg(c,True); com(c,"ethan.grph","ON LES","INVITE !!",(60,110,200),"VOTE D'HIER SOIR")
    c.save('vote.jpg')
def scene_carton():
    c=Canvas(); bg(c,True)
    c.shadow((170,1090,920,1660),130,12,shape='rect',r=20)
    c.rect(160,1070,910,1640,(255,250,235),r=20,w=7*SS)
    c.text(535,1150,"INVITATION",70,fill=(200,60,55),stroke=0)
    for i,l in enumerate(["CHÈRE FAMILLE YÉTI","CE SOIR, 3 H","À LA BUVETTE","CHOCOLAT OFFERT"]):
        c.text(535,1260+i*90,l,48,fill=K,stroke=0)
    c.text(535,1590,"SIGNÉ : YVON",40,fill=(60,110,200),stroke=0)
    c.save('carton.jpg')
def scene_compteur():
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ","21",(130,230,110),"HIER MIDI : 19")
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210),(240,200,60),(80,190,200)]
    for i in range(10): skieur(c,70+i*105,1560+(i%2)*60,cols[i%7],0.7)
    c.save('compteur.jpg')
def scene_caisse255():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","255 EUROS",(130,230,110),"45 EUROS + 21 SKIEURS x 10 EUROS")
    for i in range(21):
        x=60+(i%10)*97; y=1470+(i//10)*95
        c.rect(x,y,x+88,y+70,(120,200,120),r=8,w=4*SS); c.text(x+44,y+35,"10",26,fill=W,stroke=3)
    c.save('caisse255.jpg')
def scene_commentaire():
    c=Canvas(); bg(c,True); com(c,"benjamin_mrll","UNE PISTE DE LUGE","POUR LE YÉTI !!!",(60,150,90),"COMMENTAIRE DU JOUR")
    c.save('commentaire.jpg')
def etiquette(c,txt):
    c.rect(200,1700,880,1800,W,r=16,w=6*SS); c.text(540,1750,txt,44 if len(txt)<24 else 36,fill=K,stroke=0)
def pelle(c,x,y,a=0):
    c.line([(x,y),(x+200,y-330)],WOOD,22*SS); c.line([(x,y),(x+200,y-330)],K,3*SS)
    c.poly([(x-70,y-10),(x+40,y+50),(x+10,y+190),(x-110,y+130)],(150,155,170),w=6*SS)
    c.rect(x+170,y-370,x+260,y-330,WOOD,r=10,w=4*SS)
def scene_pelle():
    c=Canvas(); bg(c,True)
    c.poly([(0,1380),(1080,1180),(1080,1260),(0,1460)],(225,235,250),w=4*SS)
    pelle(c,520,1420)
    etiquette(c,"PELLE : 15 EUROS"); c.text(540,1100,"ON TRACE LA PISTE",72,fill=W,stroke=8)
    c.save('pelle.jpg')
def plateau(c,x,y,col,s=1.0):
    c.rect(x-110*s,y-60*s,x+110*s,y+60*s,col,r=20*s,w=5*SS)
    c.rect(x-80*s,y-35*s,x-10*s,y+30*s,light(col,0.3),r=10*s,w=3*SS)
    c.rect(x+10*s,y-35*s,x+80*s,y+30*s,light(col,0.3),r=10*s,w=3*SS)
def scene_luges():
    c=Canvas(); bg(c,True)
    for i,col in enumerate([(230,140,40),(60,110,200),(60,150,90),(200,60,55)]):
        plateau(c,290+(i%2)*500,1250+(i//2)*230,col,1.4)
    etiquette(c,"4 PLATEAUX DE CANTINE : 8 EUROS"); c.text(540,1050,"LES LUGES",80,fill=W,stroke=8)
    c.save('luges.jpg')
def scene_porte():
    c=Canvas(); bg(c,True)
    c.poly([(170,1180),(910,1120),(940,1520),(200,1580)],(170,110,60),w=7*SS)
    for k in range(1,5): c.line([(170+k*148,1180-k*12),(200+k*148,1580-k*12)],(130,80,40),5*SS)
    c.line([(185,1380),(925,1320)],(130,80,40),5*SS)
    c.circ(860,1350,16,(90,90,100),w=3*SS)
    etiquette(c,"PORTE DE GRANGE : 30 EUROS"); c.text(540,1050,"LUGE TAILLE YÉTI",76,fill=W,stroke=8)
    c.save('porte.jpg')
def botte(c,x,y):
    c.rect(x-120,y-80,x+120,y+80,STRAW,r=14,w=5*SS)
    for k in range(5): c.line([(x-100+k*50,y-70),(x-110+k*50,y+70)],(200,160,60),4*SS)
    c.line([(x-120,y-30),(x+120,y-30)],(160,60,40),6*SS); c.line([(x-120,y+30),(x+120,y+30)],(160,60,40),6*SS)
def scene_paille():
    c=Canvas(); bg(c,True)
    for r in range(2):
        for i in range(3-r): botte(c,270+i*270+r*135,1500-r*165)
    etiquette(c,"BOTTES DE PAILLE : 40 EUROS"); c.text(540,1080,"POUR FREINER",80,fill=W,stroke=8)
    c.save('paille.jpg')
def scene_panneau():
    c=Canvas(); bg(c,True)
    c.poly([(0,1450),(1080,1250),(1080,1330),(0,1530)],(225,235,250),w=4*SS)
    for i in range(3): botte(c,860+(i%2)*60-60,1640-i*100) if i<2 else None
    panneau(c,200,1080,620,200,"PISTE DE LUGE",68,col=(60,110,200))
    plateau(c,300,1520,(230,140,40),1.0)
    etiquette(c,"PANNEAU : 7 EUROS")
    c.save('panneau.jpg')
def scene_essai():
    c=Canvas(); bg(c,True)
    cabane(c,560,1720,440,300)
    c.poly([(0,1330),(560,1560),(560,1640),(0,1410)],(225,235,250),w=4*SS)
    J.S.mamie(c,360,1430)
    c.poly([(220,1520),(500,1600),(490,1650),(210,1570)],(170,110,60),w=5*SS)
    for k in range(4): c.line([(120-k*30,1440+k*30),(20-k*30,1400+k*30)],W,8*SS)
    c.text(780,1180,"BOUM !",110,fill=YEL,stroke=9)
    c.text(540,1840,"PREMIER ESSAI : MAMIE",56,fill=W,stroke=7)
    c.save('essai.jpg')
def scene_caisse155():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","155 EUROS",(255,200,80),"255 EUROS - 100 EUROS")
    c.save('caisse155.jpg')
def scene_rire():
    c=Canvas(); c.grad(0,0,1080,1920,(40,50,100),(150,120,170))
    montagnes(c,1150,True); sol(c,1350,True)
    for x,y,s in [(180,1650,1.6),(420,1600,1.3),(700,1680,1.7),(930,1620,1.4)]: sapin(c,x,y,s,True)
    for x in (640,700): c.circ(x,1440,12,(255,240,120),w=0)
    c.shadow((560,1060,980,1250),120,8,shape='rect',r=60)
    c.rect(560,1050,970,1230,W,r=60,w=6*SS); c.text(765,1140,"HI HI HI",70,fill=(150,80,210),stroke=0)
    c.text(540,1840,"DERRIÈRE LES SAPINS...",58,fill=W,stroke=7)
    c.save('rire.jpg')
def scene_choix():
    c=Canvas(); sky(c); cloud(c,700,520,0.8); montagnes(c,1100,True); sol(c,1300,True)
    for i,(t,col) in enumerate([("CABINE EN CADDIE ?",(60,110,200)),("PATINOIRE ?",(200,60,55)),("TA PROPRE IDÉE ?",(150,80,210))]):
        y=990+i*240; x=120+(i%2)*80
        c.shadow((x+10,y+12,x+760,y+182),120,8,shape='rect',r=30)
        c.rect(x,y,x+750,y+170,col,r=30,w=7*SS); c.text(x+375,y+85,t,60,stroke=7)
    c.save('choix.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT: SC[w]()
print('ok j5')
