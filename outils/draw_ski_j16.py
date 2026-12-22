# Scènes ski Jour 16 (mamie conduit le bulldozer, ronds = patinoire, talkie-walkie : "le parking commence dimanche")
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J16WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h14 import *
from draw_ski_h14 import nuit, sol_n, buvette, filet, grande_tasse, casque, gcasque, goudron, petit, bulldozer, RED, BLUE, VIO, ORG, GRN, CHOC, bas, bg, tableau, wyeti
import draw_ski as S
GLACE=(190,230,250)
def mamie_cab(c,x,y,s):  # tête de mamie dans la cabine (x,y = bulldozer)
    c.circ(x-50*s,y-122*s,26*s,(255,214,172),w=3*SS); c.circ(x-50*s,y-148*s,22*s,(230,230,235),w=3*SS)
    c.circ(x-58*s,y-124*s,4*s,K,w=0); c.circ(x-42*s,y-124*s,4*s,K,w=0)
def patinoire(c,y=1650,rx=470,ry=170,guirl=True):
    c.d.ellipse(P(540-rx,y-ry,540+rx,y+ry),fill=GLACE,outline=K,width=int(7*SS))
    c.d.ellipse(P(540-rx+60,y-ry+30,540+rx-60,y+ry-30),fill=None,outline=(240,250,255),width=int(5*SS))
    if guirl:
        for k in range(13):
            a=math.pi+k*math.pi/12; x=540+(rx+20)*math.cos(a); yy=y+(ry+20)*math.sin(a)
            c.circ(x,yy,13,[RED,YEL,GRN,BLUE][k%4],w=2*SS)
def talkie(c,x,y,s=1.0):
    c.rect(x-90*s,y-160*s,x+90*s,y+160*s,(40,40,48),r=int(24*s),w=6*SS)
    c.line([(x+50*s,y-160*s),(x+50*s,y-300*s)],(40,40,48),int(16*SS*s)); c.circ(x+50*s,y-305*s,14*s,RED,w=3*SS)
    for k in range(4): c.line([(x-55*s,y-100*s+k*28*s),(x+55*s,y-100*s+k*28*s)],(120,120,130),int(5*SS*s))
    c.rect(x-60*s,y+20*s,x+60*s,y+110*s,(120,200,140),r=8,w=4*SS)
def scene_hook16():
    c=Canvas(); nuit(c); sol_n(c,1700); buvette(c,40,1880); bulldozer(c,720,1690,1.6)
    S.mamie(c,720,1330)
    c.text(540,1080,"MAMIE SAUTE !",130,fill=YEL,stroke=11); c.save('hook16.jpg')
def scene_choixA16():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1300,RED,r=30,w=7*SS); c.text(540,1225,"A · MAMIE SAUTE DEDANS",54,stroke=7)
    c.text(540,1080,"AUCUN VOTE...",90,fill=W,stroke=9); bas(c,"MAMIE CHOISIT A",YEL,1850,72); c.save('choixA16.jpg')
def scene_saut16():
    c=Canvas(); nuit(c); sol_n(c,1750); bulldozer(c,620,1730,1.8); mamie_cab(c,620,1730,1.8)
    for k in range(3): c.line([(150+k*40,1300+k*60),(330+k*40,1380+k*60)],W,6*SS)
    c.text(540,1100,"PILE SUR LE SIÈGE !",90,fill=YEL,stroke=9); c.save('saut16.jpg')
def scene_volant16():
    c=Canvas(); nuit(c)
    c.circ(540,1520,260,(60,60,70),w=8*SS); c.circ(540,1520,190,(20,25,50),w=6*SS)
    for a in (90,210,330): c.line([(540,1520),(540+190*math.cos(math.radians(a)),1520+190*math.sin(math.radians(a)))],(60,60,70),26*SS)
    c.circ(540,1520,50,(60,60,70),w=6*SS)
    for x in (300,780): c.circ(x,1520,55,(255,214,172),w=5*SS)
    c.text(540,1100,"À DEUX MAINS",120,fill=YEL,stroke=10); c.save('volant16.jpg')
def scene_ronds16():
    c=Canvas(); nuit(c); sol_n(c,1350)
    for k in range(4): c.d.ellipse(P(120+k*40,1480+k*25,960-k*40,1840-k*25),outline=(150,160,190),width=int(9*SS))
    bulldozer(c,800,1640,0.9); mamie_cab(c,800,1640,0.9)
    c.text(540,1080,"PAS DE FREIN !",120,fill=RED,stroke=10); c.save('ronds16.jpg')
def scene_miroir16():
    c=Canvas(); nuit(c); sol_n(c,1350); patinoire(c,1640,480,200,False)
    c.circ(860,1580,40,(250,245,210),w=0); c.circ(880,1570,36,GLACE,w=0)
    c.text(540,1100,"LISSE COMME",110,fill=W,stroke=10); c.text(540,1230,"UN MIROIR",120,fill=YEL,stroke=10); c.save('miroir16.jpg')
def scene_pouf16():
    c=Canvas(); nuit(c); sol_n(c,1600)
    c.rect(500,1350,1080,1700,(235,240,250),r=10,w=6*SS); bulldozer(c,520,1650,1.2)
    S.mamie(c,250,1560)
    c.text(540,1080,"POUF !",150,fill=YEL,stroke=11); bas(c,"ENCORE !",YEL,1860,96); c.save('pouf16.jpg')
def scene_skieurs16():
    c=Canvas(); bg(c)
    tableau(c,"CE MATIN","49 SKIEURS",BLUE,"x 10 EUROS = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs16.jpg')
def scene_caisse2525():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","2525 EUROS",GRN,"2035 + 490 = 2525"); c.save('caisse2525.jpg')
def scene_patinoire16():
    c=Canvas(); bg(c,True); patinoire(c,1650)
    c.rect(240,1080,840,1240,VIO,r=30,w=7*SS); c.text(540,1160,"PATINOIRE !",80,stroke=8)
    c.save('patinoire16.jpg')
def scene_achats16():
    c=Canvas(); bg(c,True)
    items=[("BÂCHE","100"),("TUYAU","20"),("30 PAIRES DE PATINS","150"),("GUIRLANDES","30")]
    for i,(t,p) in enumerate(items):
        y=1080+i*150; c.rect(90,y,990,y+120,W,r=20,w=6*SS); c.text(420,y+60,t,46,fill=K,stroke=0); c.text(850,y+60,p,54,fill=GRN,stroke=0)
    bas(c,"300 EUROS",GRN,1800,110); c.save('achats16.jpg')
def scene_fesses16():
    c=Canvas(); bg(c,True); patinoire(c,1680)
    petit(c,560,1760,0.9,casque=False,bras=True)
    for k in range(3): c.line([(200+k*30,1650+k*30),(380+k*30,1650+k*30)],W,6*SS)
    c.text(540,1080,"1ER TOUR...",110,fill=YEL,stroke=10); c.text(540,1210,"SUR LES FESSES",90,fill=W,stroke=9); c.save('fesses16.jpg')
def scene_talkie16():
    c=Canvas(); bg(c,True); bulldozer(c,280,1700,1.0); talkie(c,700,1560,1.2)
    c.text(700,1250,"KSSSHHH...",70,fill=W,stroke=8)
    c.text(540,1080,"UN TALKIE-WALKIE",86,fill=YEL,stroke=9); c.save('talkie16.jpg')
def scene_voix16():
    c=Canvas(); bg(c,True); talkie(c,540,1650,1.0)
    c.rect(80,1080,1000,1340,W,r=40,w=7*SS)
    c.text(540,1160,"« LE PARKING",64,fill=RED,stroke=0); c.text(540,1250,"COMMENCE DIMANCHE »",58,fill=RED,stroke=0)
    c.save('voix16.jpg')
def scene_blanc16():
    c=Canvas(); bg(c,True); goudron(c,540,1840,0.85,lampe=False)
    c.circ(540,1625,66,(252,252,252),w=5*SS); c.circ(515,1615,12,K,w=0); c.circ(565,1615,12,K,w=0); c.circ(540,1670,16,K,w=0)
    filet(c,260,1250,820,1860)
    c.text(540,1080,"TOUT BLANC",130,fill=W,stroke=11); c.save('blanc16.jpg')
def scene_parking5():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"DIMANCHE 20",56,stroke=5); c.text(540,1215,"J - 5",130,fill=(40,40,50),stroke=0)
    bas(c,"IL N'EST PAS SEUL...",YEL,1700,64); c.save('parking5.jpg')
def scene_vote16():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"QUI PARLE DANS LE TALKIE ?",56,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · MADAME GOUDRON",RED),("B · LE MAIRE DE LA VALLÉE",BLUE),("C · LE GRAND YÉTI",VIO)]):
        y=1190+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote16.jpg')
def scene_idee16():
    c=Canvas(); bg(c,True); patinoire(c,1720,380,120)
    c.text(540,1100,"DEMAIN ON",100,fill=W,stroke=9); c.text(540,1230,"CONSTRUIT QUOI ?",90,fill=YEL,stroke=9)
    bas(c,"LE + LIKÉ GAGNE",W,1400,60); c.save('idee16.jpg')
def scene_tague16():
    c=Canvas(); bg(c,True); patinoire(c,1720,380,120); petit(c,540,1800,0.6,casque=False,bras=True)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI PATINE SUR LES FESSES",W,1330,44); c.save('tague16.jpg')
SC16={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J16WANT: SC16[w]()
print('ok j16')
