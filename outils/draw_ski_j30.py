# Scènes ski Jour 30 (29/12 midi : vote égalité A @l_agridu01 / C @benjamin_mrll -> on fait les deux : le petit yéti débranche les fils de la Taupe (fil jaune, clic, elle s'arrête sous le chalet) + MUR EN BÉTON sous le chalet raclette 500 EUROS (bétonnière de mamie, grand yéti porte les sacs) ; 53 skieurs (+2), caisse 2840 ; écran du tableau de bord : TAUPE 1/3 -> deux autres Taupes sous la montagne ; J-2 avant l'inauguration. Vote Histoire 29 : A grand yéti écoute le sol / B aigle doré survole / C mamie suit les bips à la radio)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J30WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h28 import *
from draw_ski_h28 import bmamie, phares, tunnel, casque_lampe, petit_lampe, taupe, fleche, eclairs, vapeur, TERRE, SOMBRE, jour, nuit, bas, bg, petit, wyeti, bulldozer, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD
from draw_ski_j24 import aigle, ondes
import draw_ski as S
BETON=(165,165,170)
def fils(c,x,y,s=1.0,coupe=False):
    for k,col in enumerate([RED,BLUE,YEL,GRN,VIO]):
        yy=y-120*s+k*60*s
        if coupe and col==YEL:
            c.line([(x-300*s,yy),(x-30*s,yy+20*s)],col,int(16*SS*s)); c.line([(x+60*s,yy+60*s),(x+300*s,yy)],col,int(16*SS*s))
        else:
            c.line([(x-300*s,yy),(x-100*s,yy+40*s),(x+100*s,yy-30*s),(x+300*s,yy)],col,int(16*SS*s))
def betonniere(c,x,y,s=1.0):
    c.poly([(x-170*s,y-80*s),(x+120*s,y-200*s),(x+190*s,y+30*s),(x-110*s,y+120*s)],ORG,w=7*SS)
    for k in range(3): c.line([(x-100*s+k*90*s,y-90*s-k*30*s),(x-50*s+k*90*s,y+90*s-k*30*s)],(200,110,30),int(8*SS))
    c.line([(x-60*s,y+110*s),(x-120*s,y+260*s)],K,int(12*SS)); c.line([(x+120*s,y+50*s),(x+180*s,y+260*s)],K,int(12*SS))
    c.circ(x+170*s,y+270*s,40*s,(50,50,60),w=5*SS)
def sac(c,x,y,s=1.0):
    c.rect(x-90*s,y-60*s,x+90*s,y+60*s,(220,200,160),r=int(20*s),w=5*SS); c.text(x,y,"BÉTON",int(36*s),fill=K,stroke=0)
def mur(c,x0,y0,x1,y1):
    c.rect(x0,y0,x1,y1,BETON,r=8,w=7*SS)
    for k in range(int((y1-y0)//70)):
        yy=y0+35+k*70; c.line([(x0,yy+35),(x1,yy+35)],(130,130,135),int(4*SS))
        for j in range(5): xx=x0+((j*170+(k%2)*85)%max(1,int(x1-x0))); c.line([(xx,yy),(xx,yy+35)],(130,130,135),int(4*SS))
def coupe(c):  # vue en coupe : neige + chalet au-dessus, terre en dessous
    c.grad(0,0,1080,1920,(110,180,240),(200,230,250)); c.rect(-20,1380,1100,1940,(110,85,60),r=0,w=0)
    c.rect(-20,1360,1100,1400,W,r=0,w=0); S.chalet(c,540,1365,300,190); c.text(540,1250,"RACLETTE",34,fill=W,stroke=4)
def ecran(c,x,y,s=1.0,txt="TAUPE 1/3"):
    c.rect(x-330*s,y-200*s,x+330*s,y+200*s,(40,40,50),r=int(30*s),w=8*SS)
    c.rect(x-280*s,y-150*s,x+280*s,y+150*s,(20,60,30),r=int(14*s),w=4*SS)
    c.text(x,y,txt,int(110*s),fill=(120,255,140),stroke=0)
def radio(c,x,y,s=1.0):
    c.rect(x-110*s,y-70*s,x+110*s,y+70*s,(150,60,60),r=int(20*s),w=6*SS); c.circ(x-45*s,y,40*s,(60,60,70),w=4*SS)
    c.line([(x+60*s,y-70*s),(x+110*s,y-200*s)],K,int(8*SS)); c.circ(x+110*s,y-200*s,14*s,RED,w=3*SS)
def scene_hook30():
    c=Canvas(); coupe(c); taupe(c,520,1800,0.9)
    for k in range(5): c.line([(860+k*30,1500),(900+k*30,1430)],W,int(8*SS))
    c.text(540,1060,"PAR EN DESSOUS !",112,fill=RED,stroke=11); bas(c,"LE CHALET RACLETTE",YEL,1180,60); c.save('hook30.jpg')
def scene_egalite30():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1290,W,r=40,w=7*SS); c.text(540,1200,"ÉGALITÉ : A = C",76,fill=(60,60,80),stroke=0)
    c.rect(80,1340,520,1560,VIO,r=40,w=7*SS); c.text(300,1450,"A · LE MUR",66,stroke=7)
    c.rect(560,1340,1000,1560,BLUE,r=40,w=7*SS); c.text(780,1450,"C · LES FILS",62,stroke=7)
    bas(c,"ON FAIT LES DEUX !",YEL,1720,80); c.save('egalite30.jpg')
def scene_redescend30():
    c=Canvas(); c.grad(0,0,1080,1920,(150,190,235),(230,240,250)); c.rect(-20,1500,1100,1940,W,r=0,w=0)
    c.d.ellipse(P(240,1250,840,1960),fill=SOMBRE,outline=K,width=int(8*SS)); petit_lampe(c,540,1920,0.75)
    c.text(540,1060,"IL REDESCEND !",126,fill=W,stroke=11); c.save('redescend30.jpg')
def scene_bip30():
    c=Canvas(); tunnel(c); c.glow(540,1600,420,(255,220,140),100); taupe(c,460,1850,1.0)
    for k,(x,y) in enumerate([(200,1350),(540,1300),(880,1350)]): c.text(x,y,"BIP",70,fill=RED,stroke=7)
    c.text(540,1060,"PERSONNE DEDANS",108,fill=W,stroke=11); c.save('bip30.jpg')
def scene_fils30():
    c=Canvas(); tunnel(c); c.rect(60,1250,1020,1880,(240,140,40),r=40,w=7*SS); fils(c,540,1560,1.4)
    petit_lampe(c,160,1920,0.5)
    c.text(540,1060,"PLEIN DE FILS !",124,fill=W,stroke=11); c.save('fils30.jpg')
def scene_lequel30():
    c=Canvas(); tunnel(c); fils(c,540,1460,1.3); petit_lampe(c,540,1930,0.55)
    for x,col in ((200,RED),(540,BLUE),(880,YEL)): c.text(x,1240,"?",130,fill=col,stroke=9)
    c.text(540,1060,"LEQUEL ?",150,fill=W,stroke=11); c.save('lequel30.jpg')
def scene_clic30():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,20),(25,20,10)); fils(c,540,1500,1.4,coupe=True); eclairs(c,560,1580,70,150,YEL)
    c.text(540,1060,"CLIC !",180,fill=YEL,stroke=12); bas(c,"LE FIL JAUNE",W,1800,74); c.save('clic30.jpg')
def scene_fumee30():
    c=Canvas(); coupe(c); taupe(c,500,1820,0.85); vapeur(c,600,1550,70)
    c.text(540,1060,"ELLE S'ARRÊTE !",116,fill=GRN,stroke=11); bas(c,"PILE SOUS LE CHALET",YEL,1180,60); c.save('fumee30.jpg')
def scene_mur30():
    c=Canvas(); coupe(c); mur(c,160,1440,920,1640)
    c.text(540,1060,"ON CONSTRUIT :",120,fill=W,stroke=11); bas(c,"UN MUR EN BÉTON",YEL,1180,72); c.save('mur30.jpg')
def scene_betonniere30():
    c=Canvas(); jour(c); S.mamie(c,220,1640); betonniere(c,560,1600,0.9); wyeti(c,880,1640,0.55)
    sac(c,880,1380,0.9); c.text(540,1060,"BÉTON MAISON !",120,fill=W,stroke=11); c.save('betonniere30.jpg')
def scene_prix30():
    c=Canvas(); coupe(c); mur(c,80,1430,1000,1890)
    c.line([(60,1500),(60,1860)],RED,int(8*SS)); c.text(540,1560,"3 MÈTRES",90,fill=W,stroke=8)
    c.rect(270,1680,810,1800,GOLD,r=30,w=6*SS); c.text(540,1740,"500 EUROS",66,fill=K,stroke=0)
    c.text(540,1060,"3 MÈTRES D'ÉPAIS",110,fill=W,stroke=11); c.save('prix30.jpg')
def scene_bloque30():
    c=Canvas(); coupe(c); mur(c,80,1430,1000,1640); taupe(c,540,1910,0.6)
    c.rect(220,1480,860,1590,RED,r=24,w=6*SS); c.text(540,1535,"INTERDIT AUX TAUPES",44,stroke=5)
    c.text(540,1060,"PLUS AUCUNE TAUPE !",96,fill=W,stroke=11); c.save('bloque30.jpg')
def scene_skieurs30():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"53 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"+2 NOUVEAUX !",60,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"MERCI POUR LES VOTES !",48,fill=K,stroke=0); c.save('skieurs30.jpg')
def scene_caisse30():
    c=Canvas(); bg(c,True); c.rect(130,1420,950,1640,GOLD,r=40,w=7*SS); c.text(540,1530,"CAISSE : 2840 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"LA CAISSE MONTE",112,fill=W,stroke=11); c.save('caisse30.jpg')
def scene_tableau30():
    c=Canvas(); tunnel(c); c.glow(540,1600,380,(255,230,150),100); ecran(c,540,1560,0.9,"...")
    petit_lampe(c,170,1920,0.5); c.text(540,1060,"À MIDI...",150,fill=W,stroke=11); bas(c,"LE TABLEAU DE BORD",YEL,1250,62); c.save('tableau30.jpg')
def scene_ecran30():
    c=Canvas(); c.grad(0,0,1080,1920,(5,10,8),(20,30,22)); c.glow(540,1560,420,(120,255,140),90); ecran(c,540,1560,1.3)
    c.text(540,1060,"NUMÉRO 1 SUR 3",116,fill=W,stroke=11); c.save('ecran30.jpg')
def scene_deux30():
    c=Canvas(); c.grad(0,0,1080,1920,(110,180,240),(200,230,250)); S.montagnes(c,1250,True); c.rect(-20,1420,1100,1940,(90,70,50),r=0,w=0)
    taupe(c,300,1700,0.5); taupe(c,820,1860,0.5)
    for x,y in ((300,1520),(820,1680)): c.text(x,y,"?",100,fill=RED,stroke=8)
    c.text(540,1060,"DEUX AUTRES TAUPES",100,fill=RED,stroke=11); bas(c,"SOUS LA MONTAGNE",W,1180,62); c.save('deux30.jpg')
def scene_jmoins30():
    c=Canvas(); tunnel(c); c.rect(240,1320,840,1880,W,r=24,w=7*SS); c.rect(240,1320,840,1450,RED,r=24,w=7*SS)
    c.text(540,1385,"JANVIER",70,stroke=6); c.text(540,1640,"1",260,fill=K,stroke=0)
    c.d.ellipse(P(380,1500,700,1800),outline=RED,width=int(16*SS))
    c.text(540,1060,"PLUS QUE 2 JOURS",108,fill=RED,stroke=11); c.save('jmoins30.jpg')
def scene_vote30():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,30),(70,60,60)); taupe(c,540,1890,0.45)
    c.text(540,1060,"ON LES CHERCHE COMMENT ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LE YÉTI ÉCOUTE LE SOL",VIO),("B · L'AIGLE DORÉ SURVOLE",ORG),("C · MAMIE ET SA RADIO",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote30.jpg')
def scene_tague30():
    c=Canvas(); tunnel(c); fils(c,540,1750,0.9,coupe=True)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1560,GOLD,r=40,w=7*SS); c.text(540,1470,"TAGUE UN POTE !",72,fill=K,stroke=0); c.save('tague30.jpg')
SC30={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J30WANT: SC30[w]()
print('ok j30')
