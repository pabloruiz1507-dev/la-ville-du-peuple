# Scènes ski Jour 15 (Goudron tape 1985, moitié dans le casque, piège à Goudron au chocolat)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J15WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h13 import *
from draw_ski_h13 import bureau_nuit, table, coffre_code, petit, demi, tampon, RED, BLUE, VIO, wyeti, bas, goudron, bg, papier, tableau, ORG, GRN, bulldozer
from draw_ski_hist09 import CHOC
import draw_ski as S
def casque(c,x,y,s=1.0):
    c.d.chord(P(x-120*s,y-90*s,x+120*s,y+90*s),180,360,fill=(250,210,40),outline=K,width=int(6*SS))
    c.rect(x-140*s,y-8*s,x+140*s,y+14*s,(250,210,40),r=6,w=5*SS); c.line([(x,y-88*s),(x,y-10*s)],(220,170,20),int(10*SS*s))
def gcasque(c,x,y,s=0.5):
    goudron(c,x,y,s,lampe=False); casque(c,x,y-372*s,s*1.25)
def filet(c,x0,y0,x1,y1):
    for k in range(9):
        xx=x0+k*(x1-x0)/8; c.line([(xx,y0),(xx+(k-4)*8,y1)],(90,70,50),5*SS)
    for k in range(7):
        yy=y0+k*(y1-y0)/6; c.line([(x0-k*4,yy),(x1+k*4,yy)],(90,70,50),5*SS)
def grande_tasse(c,x,y,s=1.0):
    c.rect(x-220*s,y-260*s,x+220*s,y+200*s,(240,90,80),r=int(40*s),w=7*SS)
    c.d.ellipse(P(x-220*s,y-300*s,x+220*s,y-220*s),fill=CHOC,outline=K,width=int(6*SS))
    c.d.arc(P(x+150*s,y-170*s,x+340*s,y+90*s),-90,90,fill=K,width=int(30*SS*s))
    for k in range(3): c.text(x-100*s+k*100*s,y-360*s,"~",int(80*s),fill=W,stroke=5)
def scene_hook15():
    c=Canvas(); bureau_nuit(c); coffre_code(c,540,1500,1.1)
    c.text(540,1080,"4 CHIFFRES",120,fill=YEL,stroke=10); bas(c,"1 SEULE CHANCE",RED,1870,72); c.save('hook15.jpg')
def scene_cache15():
    c=Canvas(); bureau_nuit(c,False); table(c,1560)
    c.rect(720,1600,940,1880,(70,80,90),r=12,w=6*SS); c.rect(700,1580,960,1630,(90,100,110),r=10,w=5*SS)
    for ex in (800,860): c.circ(ex,1560,14,W,w=3*SS); c.circ(ex+3,1562,6,K,w=0)
    for ex in (300,360): c.circ(ex,1700,14,W,w=3*SS); c.circ(ex+3,1702,6,K,w=0)
    for k in range(3): c.text(250+k*120,1150+k*50,"~",80,fill=W,stroke=6)
    c.text(540,1100,"CHUT !",140,fill=YEL,stroke=10); bas(c,"QUELQU'UN SIFFLE...",W,1300,60); c.save('cache15.jpg')
def scene_goudron15():
    c=Canvas(); bureau_nuit(c); gcasque(c,540,1720,0.75)
    c.text(540,1080,"GOUDRON !",130,fill=ORG,stroke=10); c.save('goudron15.jpg')
def scene_code1985():
    c=Canvas(); bureau_nuit(c)
    c.rect(170,1150,910,1550,(95,100,112),r=24,w=8*SS); c.rect(230,1250,850,1450,(30,40,35),r=14,w=6*SS)
    c.text(540,1350,"1 9 8 5",140,fill=(120,255,140),stroke=0)
    c.text(540,1080,"BIP BIP BIP BIP",80,fill=W,stroke=8); bas(c,"IL TAPE LE CODE !",YEL,1700,70); c.save('code1985.jpg')
def scene_mariage():
    c=Canvas(); bureau_nuit(c)
    c.rect(150,1080,930,1700,(200,160,90),r=10,w=8*SS); c.rect(200,1130,880,1650,(190,225,250),w=5*SS)
    gcasque(c,360,1560,0.45); bulldozer(c,700,1600,1.3)
    c.d.chord(P(560,1270,700,1360),180,360,fill=W,outline=K,width=4*SS)
    for x in (560,620): c.text(x,1180,"♥",60,fill=RED,stroke=0) if False else c.circ(x,1190,18,RED,w=3*SS)
    c.text(540,1760,"MARIÉ EN 1985...",72,fill=YEL,stroke=8); bas(c,"AVEC SON BULLDOZER",W,1860,60); c.save('mariage.jpg')
def scene_casque15():
    c=Canvas(); bureau_nuit(c)
    demi(c,330,1120,420,330,False,[("",10,K)]); tampon(c,540,1300,1.2)
    casque(c,540,1640,1.6)
    for k in range(3): c.line([(540,1480-k*0),(540,1520)],YEL,6*SS)
    c.text(540,1830,"DANS SON CASQUE !",76,fill=YEL,stroke=8); c.save('casque15.jpg')
def scene_dort15():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,60),(60,60,100))
    c.rect(120,1550,960,1720,(170,110,60),r=20,w=7*SS); c.rect(140,1480,420,1570,W,r=30,w=5*SS)
    c.rect(380,1450,940,1600,(80,120,200),r=30,w=6*SS)
    c.circ(300,1420,80,(255,214,172),w=6*SS); casque(c,300,1370,0.85)
    for k in range(3): c.text(460+k*90,1250-k*80,"Z",70+k*20,fill=W,stroke=7)
    c.text(540,1080,"JAMAIS ENLEVÉ",110,fill=YEL,stroke=10); bas(c,"MÊME POUR DORMIR",W,1850,64); c.save('dort15.jpg')
def scene_choixC15():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1300,VIO,r=30,w=7*SS); c.text(540,1225,"C · PIÈGE À GOUDRON",58,stroke=7)
    c.text(540,1080,"AUCUN VOTE...",90,fill=W,stroke=9); bas(c,"YVON CHOISIT C",YEL,1850,72); c.save('choixC15.jpg')
def scene_caisse2215():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","2215 EUROS",GRN,"1725 + 49 SKIEURS x 10 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse2215.jpg')
def scene_filet15():
    c=Canvas(); bg(c,True)
    filet(c,120,1450,520,1850); grande_tasse(c,800,1650,0.8)
    c.text(320,1400,"FILET 60",56,fill=W,stroke=7); c.text(800,1340,"TASSE 30",56,fill=W,stroke=7)
    c.text(540,1100,"LE PIÈGE",130,fill=YEL,stroke=10); c.save('filet15.jpg')
def scene_choco15():
    c=Canvas(); bg(c,True)
    for k in range(5):
        x=140+k*200; c.rect(x-70,1500,x+70,1780,(120,70,40),r=20,w=6*SS); c.rect(x-40,1460,x+40,1510,(90,50,30),w=4*SS); c.text(x,1640,"10 L",38,fill=W,stroke=5)
    c.rect(250,1150,830,1330,W,r=16,w=7*SS); c.text(540,1240,"CHOCOLAT GRATUIT",54,fill=RED,stroke=0)
    c.line([(540,1330),(540,1440)],(150,100,55),16*SS)
    bas(c,"80 + 10 EUROS",GRN,1860,70); c.save('choco15.jpg')
def scene_total180():
    c=Canvas(); bg(c,True); filet(c,300,950,780,1250)
    grande_tasse(c,540,1650,0.9); c.rect(700,1700,980,1820,W,r=12,w=5*SS); c.text(840,1760,"GRATUIT",40,fill=RED,stroke=0)
    c.text(540,1350,"180 EUROS",110,fill=GRN,stroke=10); c.save('total180.jpg')
def scene_mamie15():
    c=Canvas(); bg(c,True); filet(c,500,1000,1000,1300)
    grande_tasse(c,760,1680,0.75); S.mamie(c,250,1600)
    c.text(540,1380,"MAMIE TESTE...",90,fill=YEL,stroke=9); c.save('mamie15.jpg')
def scene_clac15():
    c=Canvas(); bg(c,True)
    c.line([(540,980),(540,1180)],(90,70,50),8*SS)
    c.d.ellipse(P(330,1160,750,1560),fill=None,outline=K,width=int(6*SS))
    S.mamie(c,540,1360); filet(c,340,1170,740,1560)
    grande_tasse(c,540,1830,0.55)
    c.text(540,1080,"CLAC !",150,fill=YEL,stroke=11); c.save('clac15.jpg')
def scene_encore15():
    c=Canvas(); bg(c,True); filet(c,300,1150,780,1500); S.mamie(c,540,1350)
    c.d.ellipse(P(470,1270,610,1330),fill=CHOC)
    c.text(540,1080,"ENCORE !",150,fill=YEL,stroke=11); bas(c,"ELLE A TOUT BU",W,1850,64); c.save('encore15.jpg')
def scene_parking6():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"20 DÉCEMBRE",56,stroke=5); c.text(540,1215,"J - 6",130,fill=(40,40,50),stroke=0)
    bas(c,"LE PIÈGE EST PRÊT",YEL,1700,64); c.save('parking6.jpg')
def scene_caisse2035():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","2035 EUROS",GRN,"2215 - 180 = 2035"); c.save('caisse2035.jpg')
def scene_vote15():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",66,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · L'HÔTEL IGLOO",RED),("B · UN VRAI TÉLÉSKI",BLUE),("C · UNE PATINOIRE",VIO)]):
        y=1190+i*170
        c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,54,stroke=7)
    c.save('vote15.jpg')
def scene_tague15():
    c=Canvas(); bg(c,True); grande_tasse(c,540,1700,0.8)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI CRAQUE POUR UN CHOCOLAT",W,1330,44); c.save('tague15.jpg')
SC15={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J15WANT: SC15[w]()
print('ok j15')
