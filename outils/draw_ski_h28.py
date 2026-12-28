# Scènes ski Histoire 28 (28/12 soir : vote A @l_agridu01 -> mamie descend en bulldozer dans le tunnel, sauve le petit yéti ; duel bulldozer contre Taupe 3000 de Goudron, BOUM ; Goudron s'enfuit, enveloppe : ticket parking souterrain place n°1 réservée au maire + inauguration 1er janvier minuit J-3 ; 51 skieurs ; la Taupe redémarre seule et creuse vers le chalet raclette. Vote Jour 30 : A mur en béton / B grand yéti bloque la Taupe / C petit yéti débranche les fils)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H28WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j29 import *
from draw_ski_j29 import tunnel, casque_lampe, petit_lampe, taupe, fleche, foreuse, eclairs, porte, TERRE, SOMBRE, jour, nuit, bas, bg, petit, wyeti, mamie_cab, bulldozer, flocons, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD, goudron
from draw_ski_h27 import vapeur
import draw_ski as S
def bmamie(c,x,y,s=1.0):
    bulldozer(c,x,y,s); mamie_cab(c,x,y,s)
    c.circ(x-50*s,y-176*s,12*s,RED,w=2*SS)  # pompon
def phares(c,x,y,s=1.0):
    for dx in (-90,90):
        c.glow(x+dx*s,y,140*s,(255,250,200),150); c.circ(x+dx*s,y,48*s,(255,252,215),w=5*SS)
def scene_hook28():
    c=Canvas(); c.grad(0,0,1080,1920,(3,3,8),(18,14,14)); petit_lampe(c,540,1920,0.8,on=False)
    c.text(860,1480,"?!",110,fill=W,stroke=9)
    c.text(540,1060,"TOUT NOIR !",140,fill=W,stroke=11); bas(c,"LA LAMPE S'ÉTEINT",YEL,1250,64); c.save('hook28.jpg')
def scene_vroum28():
    c=Canvas(); tunnel(c); bmamie(c,520,1720,2.0)
    for k in range(4): c.line([(60,1500+k*70),(200,1500+k*70)],W,int(8*SS))
    c.text(540,1060,"VROUM !",160,fill=YEL,stroke=12); bas(c,"MAMIE FONCE",W,1250,80); c.save('vroum28.jpg')
def scene_tremble28():
    c=Canvas(); tunnel(c)
    for i,(x,y,a) in enumerate([(250,1450,1.2),(700,1580,1.0),(450,1800,0.9),(880,1820,0.8)]): fleche(c,x,y,a)
    for k in range(10): x=80+k*100; c.line([(x,1330+(k%3)*30),(x+30,1380+(k%3)*30)],(140,110,80),int(8*SS))
    c.text(540,1060,"ÇA TREMBLE !",130,fill=W,stroke=11); bas(c,"LES FLÈCHES TOMBENT",YEL,1250,60); c.save('tremble28.jpg')
def scene_phares28():
    c=Canvas(); c.grad(0,0,1080,1920,(3,3,8),(18,14,14)); phares(c,700,1500,1.3); petit_lampe(c,250,1920,0.65,on=False)
    c.text(540,1060,"DEUX GROS PHARES",104,fill=YEL,stroke=11); c.save('phares28.jpg')
def scene_sauve28():
    c=Canvas(); tunnel(c); bmamie(c,420,1760,1.9); petit(c,820,1720,0.3,casque=False,bras=True)
    c.text(540,1060,"SAUVÉ !",170,fill=GRN,stroke=12); bas(c,"DANS LA PELLE",W,1250,76); c.save('sauve28.jpg')
def scene_demitour28():
    c=Canvas(); tunnel(c); c.glow(540,1600,420,(255,220,140),100); taupe(c,580,1880,0.85); goudron(c,330,1640,0.5,lampe=True)
    c.text(540,1060,"GOUDRON !",150,fill=RED,stroke=12); bas(c,"AUX MANETTES",W,1250,74); c.save('demitour28.jpg')
def scene_dents28():
    c=Canvas(); tunnel(c); taupe(c,300,1900,1.2); eclairs(c,660,1700,260,340,YEL)
    c.text(540,1060,"PLUS VITE...",140,fill=ORG,stroke=11); bas(c,"LES DENTS TOURNENT",W,1250,62); c.save('dents28.jpg')
def scene_duel28():
    c=Canvas(); tunnel(c); bmamie(c,260,1760,1.2)
    c.d.transpose if False else None
    taupe(c,790,1840,0.6)
    c.text(540,1500,"VS",150,fill=RED,stroke=12)
    c.text(540,1060,"BULLDOZER",130,fill=YEL,stroke=11); bas(c,"CONTRE TAUPE",ORG,1250,90); c.save('duel28.jpg')
def scene_boum28():
    c=Canvas(); tunnel(c); vapeur(c,540,1650,300,12,7); eclairs(c,540,1650,330,430,ORG)
    c.text(540,1060,"BOUM !",190,fill=RED,stroke=12); bas(c,"MAMIE GAGNE",GRN,1250,86); c.save('boum28.jpg')
def scene_escalier28():
    c=Canvas(); tunnel(c)
    for k in range(6): c.rect(560+k*80,1880-k*90,1100,1900-k*90+90,(110,90,70),r=0,w=4*SS)
    goudron(c,800,1700,0.42,lampe=False)
    c.rect(220,1760,440,1880,W,r=10,w=6*SS); c.poly([(220,1760),(330,1830),(440,1760)],(235,235,235),w=5*SS)
    c.text(540,1060,"IL S'ENFUIT !",134,fill=W,stroke=11); bas(c,"UNE ENVELOPPE TOMBE",YEL,1250,58); c.save('escalier28.jpg')
def scene_ticket28():
    c=Canvas(); tunnel(c); c.rect(90,1330,990,1860,(250,240,200),r=30,w=8*SS)
    c.rect(90,1330,990,1450,BLUE,r=30,w=8*SS); c.text(540,1390,"PARKING SOUTERRAIN",56,stroke=6)
    c.text(540,1560,"PLACE N°1",110,fill=K,stroke=0); c.text(540,1720,"RÉSERVÉE AU MAIRE",62,fill=RED,stroke=0)
    c.text(540,1060,"UN TICKET...",134,fill=W,stroke=11); c.save('ticket28.jpg')
def scene_minuit28():
    c=Canvas(); tunnel(c); c.rect(240,1320,840,1880,W,r=24,w=7*SS); c.rect(240,1320,840,1450,RED,r=24,w=7*SS)
    c.text(540,1385,"JANVIER",70,stroke=6); c.text(540,1610,"1",240,fill=K,stroke=0); c.text(540,1800,"MINUIT",70,fill=RED,stroke=0)
    c.text(540,1060,"PLUS QUE 3 JOURS",108,fill=RED,stroke=11); c.save('minuit28.jpg')
def scene_skieurs28():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"51 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"MERCI POUR LE VOTE !",52,fill=GRN,stroke=0)
    c.save('skieurs28.jpg')
def scene_bip28():
    c=Canvas(); c.grad(0,0,1080,1920,(30,5,5),(60,20,20)); taupe(c,460,1860,1.0)
    for x in (200,880): c.glow(x,1350,90,(255,40,40),160); c.circ(x,1350,40,RED,w=5*SS)
    c.text(540,1060,"BIP... BIP... BIP",110,fill=RED,stroke=11); bas(c,"ELLE REDÉMARRE SEULE",W,1250,58); c.save('bip28.jpg')
def scene_monte28():
    c=Canvas(); c.grad(0,0,1080,1920,(150,190,235),(230,240,250))
    c.rect(-20,1540,1100,1940,TERRE,r=0,w=0); c.rect(-20,1510,1100,1560,W,r=0,w=0)
    S.chalet(c,390,1520,300,180); c.rect(410,1240,670,1300,W,r=12,w=4*SS); c.text(540,1270,"RACLETTE",40,fill=RED,stroke=0)
    c.line([(60,1900),(330,1850),(470,1730)],SOMBRE,int(60*SS))
    taupe(c,450,1800,0.3)
    c.poly([(540,1680),(580,1600),(620,1680)],RED,w=5*SS)
    c.text(540,1060,"VERS LE CHALET !",112,fill=RED,stroke=11); c.save('monte28.jpg')
def scene_vote28():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,30),(70,60,60)); taupe(c,540,1900,0.45)
    c.text(540,1060,"DEMAIN MIDI, ON FAIT QUOI ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · MUR EN BÉTON",VIO),("B · LE GRAND YÉTI BLOQUE",ORG),("C · ON DÉBRANCHE LES FILS",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote28.jpg')
def scene_tague28():
    c=Canvas(); tunnel(c); bmamie(c,540,1840,1.0)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1560,GOLD,r=40,w=7*SS); c.text(540,1470,"TAGUE UN POTE !",72,fill=K,stroke=0); c.save('tague28.jpg')
SC28={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H28WANT: SC28[w]()
print('ok h28')
