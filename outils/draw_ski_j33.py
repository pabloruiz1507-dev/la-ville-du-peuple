# Scènes ski Jour 33 (1/1 midi : pas de vote -> C FILET DE SAUVETAGE 350 EUROS entre 2 pylônes ; l'acte tombe dedans, flammes éteintes, coin noirci, signature intacte ; anniversaire du grand yéti ; 54 skieurs, caisse 3100 ; à midi la loupe de mamie : encre invisible au dos « il existe un 2e acte, celui qui le trouve = propriétaire », le maire lit aux jumelles. Vote Histoire 32 : A sous le grand sapin / B grotte du grand yéti / C Mémé Flocon)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J33WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h31 import *
from draw_ski_h31 import flammes, ciel_nuit, SC31H
from draw_ski_j15 import filet
from draw_ski_j19 import pylone
from draw_ski_j14 import jumelles
from draw_ski_j18 import acte2
from draw_ski_j25 import grosapin
from draw_ski_j29 import corde
from draw_ski_h26 import vent as vent26
import draw_ski as S
def coin_noir(c,x,y,w):
    c.poly([(x+w-150,y),(x+w,y),(x+w,y+130)],(40,35,35),w=4*SS)
def papier_dos(c,x,y,w,h,lignes,glow=True):
    c.rect(x,y,x+w,y+h,(245,235,205),r=10,w=6*SS); coin_noir(c,x,y,w)
    if glow: c.glow(x+w/2,y+h/2,min(w,h)*0.55,(255,190,80),110)
    for i,(t,col) in enumerate(lignes): c.text(x+w/2,y+90+i*95,t,52,fill=col,stroke=0)
def loupe(c,x,y,r=110):
    c.line([(x+r*0.7,y+r*0.7),(x+r*1.8,y+r*1.8)],(120,80,45),int(22*SS)); c.circ(x,y,r,(200,230,250),w=12*SS)
def gateau(c,x,y,s=1.0):
    for i,(w,col) in enumerate(((260,(240,160,190)),(190,(250,240,230)),(120,(240,160,190)))):
        yy=y-i*110*s; c.rect(x-w*s,yy-110*s,x+w*s,yy,col,r=int(18*s),w=6*SS)
    for k in range(-2,3):
        c.rect(x+k*40*s-8*s,y-400*s,x+k*40*s+8*s,y-330*s,(120,190,255),w=3*SS); c.glow(x+k*40*s,y-420*s,22*s,(255,200,80),230)
def pylones_nuit(c,fil=True):
    pylone(c,170,1900,620,1.2); pylone(c,910,1900,620,1.2)
    if fil: filet(c,200,1330,880,1660)
def scene_hook33():
    c=Canvas(); ciel_nuit(c); acte2(c,300,1250,480,340); flammes(c,540,1730,1.1)
    c.text(540,1060,"10 SECONDES !",150,fill=ORG,stroke=12); bas(c,"L'ACTE TOMBE EN FEU",W,1880,60); c.save('hook33.jpg')
def scene_descend33():
    c=Canvas(); ciel_nuit(c)
    for x in (120,330,760,960): S.sapin(c,x,1900,1.3,snow=True)
    acte2(c,380,1150,320,230); flammes(c,540,1500,0.7); vent26(c,440,1420,n=3,long=0,dy=40,col=W)
    c.text(540,1060,"MINUIT ET 1 MINUTE",96,fill=W,stroke=11); c.save('descend33.jpg')
def scene_corde33():
    c=Canvas(); ciel_nuit(c); S.mamie(c,760,1840); corde(c,330,1640,1.2)
    c.text(540,1060,"300 MÈTRES DE CORDE !",86,fill=GOLD,stroke=11); c.save('corde33.jpg')
def scene_pylones33():
    c=Canvas(); ciel_nuit(c); pylones_nuit(c,fil=False); wyeti(c,540,1900,0.75,bras_haut=True); petit(c,820,1880,0.3)
    c.text(540,1060,"VITE, LES NŒUDS !",120,fill=W,stroke=11); c.save('pylones33.jpg')
def scene_filet33():
    c=Canvas(); ciel_nuit(c); pylones_nuit(c)
    c.rect(150,1700,930,1860,GOLD,r=40,w=7*SS); c.text(540,1780,"FILET : 350 EUROS",66,fill=K,stroke=0)
    c.text(540,1060,"PRÊT EN 8 SECONDES",100,fill=GRN,stroke=11); c.save('filet33.jpg')
def scene_plouf33():
    c=Canvas(); ciel_nuit(c); pylones_nuit(c); acte2(c,390,1380,300,220); flammes(c,540,1400,0.5)
    c.text(540,1060,"PLOUF !",200,fill=W,stroke=12); bas(c,"PILE AU MILIEU",YEL,1880,64); c.save('plouf33.jpg')
def scene_eteint33():
    c=Canvas(); ciel_nuit(c); wyeti(c,230,1600,0.8); vent26(c,420,1430,n=5,long=380,dy=60,col=ICE)
    acte2(c,560,1250,440,320); coin_noir(c,560,1250,440)
    c.text(540,1060,"FLAMMES ÉTEINTES !",100,fill=ICE,stroke=11); bas(c,"JUSTE UN COIN NOIRCI",W,1880,60); c.save('eteint33.jpg')
def scene_sauvee33():
    c=Canvas(); bg(c,True); acte2(c,140,1150,800,560,sig="Grand Yéti",ok=True); coin_noir(c,140,1150,800)
    c.text(540,1060,"MONTAGNE SAUVÉE !",104,fill=GOLD,stroke=11); c.save('sauvee33.jpg')
def scene_anniv33():
    c=Canvas(); bg(c,True); gateau(c,540,1880,1.1)
    for x,y,col in ((180,1250,YEL),(900,1300,RED)): eclairs(c,x,y,40,90,col)
    c.text(540,1060,"JOYEUX ANNIVERSAIRE",92,fill=GOLD,stroke=11); bas(c,"AU GRAND YÉTI !",W,1240,70); c.save('anniv33.jpg')
def scene_skieurs33():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"54 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"POUR COMMENCER 2027",54,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"MERCI À VOUS !",60,fill=K,stroke=0); c.save('skieurs33.jpg')
def scene_caisse33():
    c=Canvas(); bg(c,True); coffre(c,540,1880,0.55); c.rect(130,1150,950,1330,GOLD,r=40,w=7*SS); c.text(540,1240,"CAISSE : 3100 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"+10 PAR SKIEUR",112,fill=W,stroke=11); c.save('caisse33.jpg')
def scene_loupe33():
    c=Canvas(); bg(c,True); acte2(c,120,1200,560,400); loupe(c,420,1420,130); S.mamie(c,860,1840)
    c.text(540,1060,"À MIDI...",150,fill=W,stroke=11); c.save('loupe33.jpg')
def scene_dos33():
    c=Canvas(); bg(c,True); papier_dos(c,140,1150,800,500,[("~ ~ ~ ~ ~",ORG),("~ ~ ~ ~",ORG),("~ ~ ~ ~ ~ ~",ORG)])
    c.text(540,1060,"UNE ÉCRITURE CACHÉE",90,fill=ORG,stroke=11); c.save('dos33.jpg')
def scene_encre33():
    c=Canvas(); bg(c,True); papier_dos(c,120,1150,840,520,[("ENCRE INVISIBLE :",(150,90,30)),("IL EXISTE UN",RED),("DEUXIÈME ACTE",RED),("DE LA MONTAGNE",RED)])
    c.text(540,1060,"UN 2E ACTE ?!",150,fill=RED,stroke=12); c.save('encre33.jpg')
def scene_proprio33():
    c=Canvas(); bg(c,True); c.rect(80,1130,1000,1620,W,r=40,w=8*SS)
    c.text(540,1220,"CELUI QUI LE TROUVE",60,fill=K,stroke=0); c.text(540,1330,"LE PREMIER",72,fill=RED,stroke=0); c.text(540,1440,"= PROPRIÉTAIRE",66,fill=BLUE,stroke=0); c.text(540,1540,"DE LA STATION",56,fill=BLUE,stroke=0)
    c.text(540,1060,"LA COURSE COMMENCE",92,fill=GOLD,stroke=11); c.save('proprio33.jpg')
def scene_maire33():
    c=Canvas(); bg(c,True); maire(c,680,1910,0.45,mechant=True,plans=False); jumelles(c,680,1572,0.75); grosapin(c,200,1920,0.7)
    c.text(540,1060,"LE MAIRE A TOUT LU !",100,fill=RED,stroke=11); c.save('maire33.jpg')
def scene_vote33():
    c=Canvas(); bg(c,True); papier_dos(c,400,1660,280,200,[],glow=True)
    c.text(540,1060,"ON CHERCHE OÙ ?",110,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · SOUS LE GRAND SAPIN",GRN),("B · GROTTE DU GRAND YÉTI",VIO),("C · MÉMÉ FLOCON",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote33.jpg')
def scene_tague33():
    c=Canvas(); bg(c,True); acte2(c,390,1620,300,220)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague33.jpg')
SC33={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J33WANT: (SC33.get(w) or SC31H.get(w))()
print('ok j33')
