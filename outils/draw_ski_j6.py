# Scènes ski Jour 6 (patinoire + 2e empreinte taille 90). usage: python3 draw_ski_j6.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_j2 as J
from draw_ski_j2 import *
from draw_ski_j4 import cabane, tasse
import draw_ski_hist01 as H1
ICE=(190,225,250); ICE2=(150,200,240); TIRE=(45,45,52)
def bas(c,t,col=W,y=1840,size=60): c.text(540,y,t,size if len(t)<20 else 48,fill=col,stroke=8)
def etiquette(c,txt):
    c.rect(170,1700,910,1800,W,r=16,w=6*SS); c.text(540,1750,txt,44 if len(txt)<26 else 34,fill=K,stroke=0)
def com(c,pseudo,l1,l2,col,b):
    c.shadow((110,1110,990,1460),130,12,shape='rect',r=40)
    c.rect(100,1090,980,1440,W,r=40,w=7*SS)
    c.poly([(220,1430),(200,1540),(320,1436)],W,w=0); c.line([(220,1440),(200,1540),(320,1440)],K,LW)
    c.circ(190,1180,50,col,w=5*SS); c.text(190,1180,pseudo[0].upper(),50,fill=W,stroke=0)
    c.text(570,1180,"@"+pseudo,46,fill=(60,60,80),stroke=0)
    c.text(540,1300,l1,64 if len(l1)<16 else 50,fill=(200,60,55),stroke=6)
    c.text(540,1385,l2,64 if len(l2)<16 else 50,fill=(200,60,55),stroke=6)
    c.text(540,1650,b,50,fill=W,stroke=6)
def scene_empreintes():
    c=Canvas(); c.grad(0,0,1080,1920,(170,200,235),(235,245,255)); sol(c,1050,True)
    cabane(c,250,1250,380,240)
    H1.pied(c,560,1440,2.2,(150,165,200)); H1.pied(c,860,1700,2.2,(150,165,200))
    c.rect(600,1060,1000,1150,(200,60,55),r=20,w=5*SS); c.text(800,1105,"ET DE DEUX",56,stroke=6)
    bas(c,"TAILLE 90... ENCORE",YEL,1870,56)
    c.save('empreintes.jpg')
def scene_vote():
    c=Canvas(); bg(c,True); com(c,"benjamin_mrll","ON L'INVITE","COMME D'HAB",(60,150,90),"VOTE D'HIER SOIR")
    c.save('vote.jpg')
def scene_carton():
    c=Canvas(); bg(c,True)
    c.shadow((170,1090,920,1660),130,12,shape='rect',r=20)
    c.rect(160,1070,910,1640,(255,250,235),r=20,w=7*SS)
    c.text(535,1150,"INVITATION",70,fill=(200,60,55),stroke=0)
    for i,l in enumerate(["CHER GRAND YÉTI","TAILLE 90","CE SOIR, 3 H, BUVETTE"]):
        c.text(535,1240+i*70,l,44,fill=K,stroke=0)
    tasse(c,535,1575,0.85)
    c.text(535,1840,"TRÈS GRANDE TASSE",60,fill=W,stroke=8)
    c.save('carton.jpg')
def scene_compteur():
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ","22",(130,230,110),"HIER MIDI : 21")
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210),(240,200,60),(80,190,200)]
    for i in range(11): J.skieur(c,60+i*96,1560+(i%2)*60,cols[i%7],0.68)
    c.save('compteur.jpg')
def scene_caisse375():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","375 EUROS",(130,230,110),"155 + 22 SKIEURS x 10 EUROS")
    for i in range(22):
        x=60+(i%11)*88; y=1470+(i//11)*95
        c.rect(x,y,x+80,y+70,(120,200,120),r=8,w=4*SS); c.text(x+40,y+35,"10",26,fill=W,stroke=3)
    c.save('caisse375.jpg')
def scene_patinoire():
    c=Canvas(); sky(c); cloud(c,700,520,0.8); montagnes(c,1100,True); sol(c,1300,True)
    c.rect(140,1040,940,1240,(200,60,55),r=30,w=7*SS); c.text(540,1140,"PATINOIRE !",96,stroke=8)
    c.d.ellipse(P(160,1400,920,1700),fill=ICE,outline=K,width=6*SS)
    for k in range(4): c.line([(300+k*130,1480+k*20),(380+k*130,1460+k*20)],W,7*SS)
    bas(c,"PERSONNE N'A VOTÉ : YVON CHOISIT",W,1840,44)
    c.save('patinoire.jpg')
def scene_mare():
    c=Canvas(); c.grad(0,0,1080,1920,(120,160,220),(200,225,250)); montagnes(c,1100,True); sol(c,1300,True)
    J.S.chalet(c,90,1380,300,200)
    c.d.ellipse(P(160,1420,920,1720),fill=ICE,outline=K,width=6*SS)
    for k in range(5): c.line([(260+k*120,1520),(320+k*120,1500)],W,6*SS)
    c.rect(640,1000,1000,1110,NAVY,r=20,w=5*SS); c.text(820,1055,"- 10 °C",64,fill=(150,220,255),stroke=0)
    etiquette(c,"LA MARE A GELÉ : GRATUIT")
    c.save('mare.jpg')
def pneu(c,x,y,s=1.0):
    c.d.ellipse(P(x-70*s,y-45*s,x+70*s,y+45*s),fill=TIRE,outline=K,width=4*SS)
    c.d.ellipse(P(x-30*s,y-18*s,x+30*s,y+18*s),fill=ICE2,outline=K,width=3*SS)
def scene_pneus():
    c=Canvas(); bg(c,True)
    c.d.ellipse(P(160,1300,920,1650),fill=ICE,outline=K,width=6*SS)
    for i in range(20):
        a=i/20*2*math.pi; pneu(c,540+400*math.cos(a),1475+190*math.sin(a),0.8)
    c.text(540,1100,"LES BORDS",80,fill=W,stroke=8)
    etiquette(c,"20 VIEUX PNEUS : 40 EUROS")
    c.save('pneus.jpg')
def patin(c,x,y,col,s=1.0):
    c.rect(x-60*s,y-120*s,x+20*s,y+10*s,col,r=18*s,w=5*SS)
    c.rect(x-60*s,y-20*s,x+90*s,y+30*s,col,r=18*s,w=5*SS)
    for k in range(3): c.line([(x-40*s,y-95*s+k*28*s),(x+5*s,y-95*s+k*28*s)],W,4*SS)
    c.line([(x-70*s,y+55*s),(x+110*s,y+55*s)],(190,195,205),10*SS); c.line([(x+110*s,y+55*s),(x+120*s,y+35*s)],(190,195,205),8*SS)
def scene_patins():
    c=Canvas(); bg(c,True)
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210)]
    for i in range(10): patin(c,170+(i%5)*190,1300+(i//5)*240,cols[i%5],1.0)
    c.text(540,1080,"10 PAIRES DE PATINS",68,fill=W,stroke=8)
    etiquette(c,"8 EUROS LA PAIRE : 80 EUROS")
    c.save('patins.jpg')
def scene_serpilliere():
    c=Canvas(); bg(c,True)
    c.d.ellipse(P(60,1380,1020,1700),fill=ICE,outline=K,width=6*SS)
    J.S.mamie(c,420,1330)
    c.line([(330,1480),(140,1560)],(150,100,55),12*SS)
    c.rect(40,1530,200,1620,(150,170,200),r=20,w=5*SS)
    for k in range(5): c.line([(60+k*30,1610),(50+k*30,1670)],(150,170,200),10*SS)
    c.text(540,1080,"LA SURFACEUSE",80,fill=W,stroke=8)
    etiquette(c,"SERPILLIÈRE + MAMIE : 15 EUROS")
    c.save('serpilliere.jpg')
def scene_guirlande():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); montagnes(c,1100,True); sol(c,1300,True)
    c.d.ellipse(P(160,1420,920,1700),fill=ICE,outline=K,width=6*SS)
    pts=[(80+k*46,1200+40*math.sin(k*0.7)) for k in range(22)]
    c.line(pts,(40,80,40),5*SS)
    cols=[(255,80,80),(255,220,60),(90,200,255),(120,240,120)]
    for k,(x,y) in enumerate(pts): c.circ(x,y+18,14,cols[k%4],w=3*SS)
    c.text(540,1050,"POUR LE SOIR",76,fill=W,stroke=8)
    etiquette(c,"GUIRLANDE DE NOËL : 12 EUROS")
    c.save('guirlande.jpg')
def scene_pirouette():
    c=Canvas(); bg(c,True)
    c.d.ellipse(P(60,1350,1020,1700),fill=ICE,outline=K,width=6*SS)
    for i in range(7): pneu(c,700+(i%3)*110,1520+(i//3)*60,0.9)
    J.S.mamie(c,780,1300)
    for r in (90,140,190): c.d.arc(P(300-r,1450-r*0.4,300+r,1450+r*0.4),200,520,fill=W,width=6*SS)
    c.text(540,1080,"3 PIROUETTES",86,fill=YEL,stroke=9)
    bas(c,"ET DANS LES PNEUS",W,1840,58)
    c.save('pirouette.jpg')
def scene_caisse228():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","228 EUROS",(255,200,80),"375 EUROS - 147 EUROS")
    c.save('caisse228.jpg')
def scene_crac():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); montagnes(c,1100,True); sol(c,1300,True)
    c.d.ellipse(P(160,1420,920,1700),fill=ICE,outline=K,width=6*SS)
    c.line([(540,1430),(500,1500),(580,1550),(520,1620),(560,1690)],K,8*SS)
    c.line([(500,1500),(380,1530)],K,6*SS); c.line([(580,1550),(720,1580)],K,6*SS)
    c.text(540,1100,"CRAC !",150,fill=YEL,stroke=10)
    bas(c,"TOUTE SEULE...",W,1840,60)
    c.save('crac.jpg')
def scene_empreinte2():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,70),(70,70,130)); sol(c,1050,True)
    c.d.ellipse(P(-200,1100,400,1400),fill=ICE,outline=K,width=6*SS)
    H1.pied(c,620,1400,2.0,(130,145,190)); H1.pied(c,880,1650,2.0,(130,145,190))
    c.line([(700,1880),(1040,1500)],YEL,10*SS); c.poly([(1040,1500),(990,1520),(1020,1560)],YEL,w=0)
    c.rect(500,1080,1010,1170,W,r=20,w=5*SS); c.text(755,1125,"VERS LA BUVETTE",50,fill=K,stroke=0)
    c.save('empreinte2.jpg')
def scene_choix():
    c=Canvas(); sky(c); cloud(c,700,520,0.8); montagnes(c,1100,True); sol(c,1300,True)
    for i,(t,col) in enumerate([("CABINE EN CADDIE ?",(60,110,200)),("CANON À NEIGE MAISON ?",(200,60,55)),("TA PROPRE IDÉE ?",(150,80,210))]):
        y=990+i*240; x=100+(i%2)*60
        c.shadow((x+10,y+12,x+830,y+182),120,8,shape='rect',r=30)
        c.rect(x,y,x+820,y+170,col,r=30,w=7*SS); c.text(x+410,y+85,t,60 if len(t)<20 else 50,stroke=7)
    c.save('choix.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT: SC[w]()
print('ok j6')
