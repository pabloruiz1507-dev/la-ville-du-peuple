# Scènes ski Histoire 22 (22/12 soir : aucun vote -> C le vrai chef = GONTRAN, cousin doré du grand yéti, hélicoptère doré ; acte : « la montagne revient à l'aîné de la famille » ; il vend à Bitume 1 € ; certificat de naissance « né le… » s'envole)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H22WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j23 import *
from draw_ski_j23 import couronne, enveloppe, jour, patinoire, splash, gantc, bulle, bdore, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, skieur, wyeti, maire, tour_guet, coffre_glace, nuitsol
from draw_ski_h17 import bitume
from draw_ski_hist04 import CHOC
import draw_ski as S
FURD=(240,200,80)
def gontran(c,x,y,s=1.0):
    wyeti(c,x,y,s,col=FURD,bras_haut=True)
    hy=y-230*s
    for sx in (-1,1): c.rect(x+sx*28*s-26*s,hy-18*s,x+sx*28*s+26*s,hy+18*s,K,r=int(8*s),w=0)
    c.line([(x-2*s,hy),(x+2*s,hy)],K,int(6*SS*s))
    couronne(c,x,hy-110*s,0.9*s)
def helico(c,x,y,s=1.0):
    c.d.ellipse(P(x-230*s,y-130*s,x+170*s,y+110*s),fill=GOLD,outline=K,width=int(7*SS))
    c.d.ellipse(P(x-160*s,y-90*s,x+10*s,y+20*s),fill=(170,220,250),outline=K,width=int(5*SS))
    c.rect(x+150*s,y-40*s,x+440*s,y+10*s,GOLD,r=int(14*s),w=6*SS)
    c.circ(x+450*s,y-15*s,55*s,(230,230,240),w=5*SS)
    c.line([(x-30*s,y-130*s),(x-30*s,y-175*s)],K,int(10*SS))
    c.line([(x-360*s,y-180*s),(x+300*s,y-170*s)],(60,60,70),int(14*SS))
    for dx in (-130,70): c.line([(x+dx*s,y+100*s),(x+dx*s,y+150*s)],K,int(8*SS))
    c.line([(x-220*s,y+150*s),(x+160*s,y+150*s)],K,int(10*SS))
    couronne(c,x+20*s,y+40*s,0.5*s)
def papier(c,x,y,s=1.0,ang=0,lignes=True):
    pts=[(-170,-220),(170,-200),(160,220),(-180,210)]
    a=math.radians(ang); R=lambda p:(x+(p[0]*math.cos(a)-p[1]*math.sin(a))*s,y+(p[0]*math.sin(a)+p[1]*math.cos(a))*s)
    c.poly([R(p) for p in pts],(235,215,150))
    for k in range(5 if lignes else 0): c.line([R((-120,-120+k*60)),R((120,-110+k*60))],(150,120,70),int(6*SS))
def vent(c,y0=1350):
    for k in range(6):
        yy=y0+k*90; c.line([(60+k*30,yy),(600+k*40,yy-30)],W,int(7*SS))
def scene_hook22():
    c=Canvas(); noir(c); nuitsol(c); c.glow(540,1550,420,(255,210,90),110); gontran(c,540,1640,1.05)
    c.text(540,1060,"LE VRAI CHEF",120,fill=GOLD,stroke=11); bas(c,"A DES POILS DORÉS",W,1250,62); c.save('hook22.jpg')
def scene_choixC22():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · LE COUSIN",80,stroke=8); bas(c,"DU GRAND YÉTI",W,1700,66); c.save('choixC22.jpg')
def scene_helico22():
    c=Canvas(); nuitsol(c); patinoire(c,1760,470,150,True); helico(c,520,1560,1.0); vent(c,1380)
    c.text(540,1060,"20H00",150,fill=YEL,stroke=12); bas(c,"UN HÉLICO DORÉ !",GOLD,1250,70); c.save('helico22.jpg')
def scene_gontran22():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); gontran(c,540,1660,1.15)
    c.text(540,1060,"IMMENSE !",150,fill=W,stroke=12); c.save('gontran22.jpg')
def scene_choc22():
    c=Canvas(); nuitsol(c); wyeti(c,330,1600,0.75); c.rect(620,1700,720,1800,(240,240,240),r=12,w=5*SS); c.circ(670,1690,40,CHOC,w=0)
    for k in range(3): c.circ(760+k*40,1760-k*60,14,CHOC,w=0)
    bulle(c,"« NON... PAS LUI...","MON COUSIN GONTRAN ! »"); c.save('choc22.jpg')
def scene_rire22():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,10),(180,130,40)); gontran(c,540,1720,0.95)
    c.text(200,1450,"HA",110,fill=YEL,stroke=9); c.text(880,1500,"HA",110,fill=YEL,stroke=9)
    bulle(c,"« BONSOIR","LA FAMILLE ! »"); c.save('rire22.jpg')
def scene_acte22():
    c=Canvas(); nuitsol(c); S.mamie(c,300,1640); c.rect(560,1360,960,1820,(245,235,200),r=20,w=7*SS)
    c.text(760,1430,"ACTE 1924",56,fill=K,stroke=0)
    for k in range(4): c.line([(610,1510+k*50),(910,1510+k*50)],(150,130,90),int(5*SS))
    c.text(760,1740,"Grand Yéti",54,fill=BLUE,stroke=0)
    c.text(540,1060,"C'EST SIGNÉ !",130,fill=GRN,stroke=11); c.save('acte22.jpg')
def scene_petit22():
    c=Canvas(); c.grad(0,0,1080,1920,(245,235,200),(225,210,170))
    for k in range(4): c.line([(120,1200+k*70),(960,1200+k*70)],(170,150,110),int(6*SS))
    c.circ(540,1640,250,(220,240,255),w=12*SS); c.line([(720,1820),(900,1960)],(120,80,40),int(40*SS))
    c.text(540,1600,"À L'AÎNÉ",80,fill=K,stroke=0); c.text(540,1690,"DE LA FAMILLE",54,fill=RED,stroke=0)
    c.text(540,1060,"EN TOUT PETIT...",110,fill=W,stroke=11); c.save('petit22.jpg')
def scene_aine22():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); gontran(c,300,1700,0.75)
    c.rect(560,1380,1010,1680,W,r=40,w=7*SS); c.text(785,1470,"+ 1 JOUR",80,fill=RED,stroke=0); c.text(785,1580,"= L'AÎNÉ",70,fill=K,stroke=0)
    c.text(540,1060,"L'AÎNÉ C'EST MOI !",100,fill=W,stroke=11); c.save('aine22.jpg')
def scene_rouge22():
    c=Canvas(); c.grad(0,0,1080,1920,(120,20,20),(220,80,60)); wyeti(c,540,1660,1.1,col=(255,190,190))
    for k in range(5): c.line([(380+k*80,1250),(400+k*80,1180)],W,int(8*SS))
    bulle(c,"« C'EST MOI","LE PLUS VIEUX ! »"); c.save('rouge22.jpg')
def scene_trio22():
    c=Canvas(); nuitsol(c); helico(c,640,1500,0.75); maire(c,300,2250,0.9,mechant=True,plans=False); bitume(c,800,1850,0.6)
    c.text(540,1060,"CLAC !",150,fill=YEL,stroke=12); bas(c,"LE MAIRE + BITUME",W,1250,62); c.save('trio22.jpg')
def scene_vente22():
    c=Canvas(); c.grad(0,0,1080,1920,(110,110,120),(70,70,80))
    for k in range(6): c.rect(60+k*165,1450,80+k*165,1900,GOLD,w=0)
    c.rect(330,1350,750,1770,GOLD,r=40,w=8*SS); c.text(540,1560,"P",300,fill=W,stroke=10)
    c.text(540,1060,"VENDUE 1 EURO",110,fill=W,stroke=10); bas(c,"= PARKING DORÉ",GOLD,1250,80); c.save('vente22.jpg')
def scene_certif22():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,20),(90,70,40)); papier(c,540,1620,1.4,-4,False)
    c.text(540,1460,"CERTIFICAT",62,fill=K,stroke=0); c.text(540,1560,"DE NAISSANCE",52,fill=K,stroke=0)
    c.text(540,1760,"NÉ LE ...",80,fill=RED,stroke=0)
    c.text(540,1060,"JE SUIS NÉ LE...",100,fill=YEL,stroke=10); c.save('certif22.jpg')
def scene_vent22():
    c=Canvas(); nuitsol(c)
    for k in range(5): S.sapin(c,90+k*230,1880,1.1,True)
    vent(c,1250); papier(c,780,1450,0.55,30)
    c.text(540,1060,"FFFFIOUU !",140,fill=W,stroke=12); bas(c,"LE PAPIER S'ENVOLE",YEL,1250,58); c.save('vent22.jpg')
def scene_course22():
    c=Canvas(); nuitsol(c)
    for k in range(4): S.sapin(c,780+k*90,1700+k*40,0.8,True)
    papier(c,900,1350,0.3,50); gontran(c,560,1700,0.45); maire(c,330,2080,0.55,mechant=True,plans=False); bitume(c,160,1840,0.35); petit(c,700,1840,0.45,casque=False,bras=True)
    c.text(540,1060,"TOUS DERRIÈRE !",110,fill=YEL,stroke=11); c.save('course22.jpg')
def scene_skieurs22():
    c=Canvas(); nuitsol(c); S.chalet(c,540,1800,560,320)
    for k,col in enumerate((RED,BLUE,GRN,ORG)): skieur(c,170+k*240,1870,col,0.45)
    c.text(540,1060,"49 SKIEURS",130,fill=W,stroke=11); bas(c,"QUI EST LE PLUS VIEUX ?",YEL,1250,52); c.save('skieurs22.jpg')
def scene_vote22():
    c=Canvas(); nuitsol(c); wyeti(c,250,1820,0.35); gontran(c,830,1820,0.35)
    c.text(540,1060,"QUI EST L'AÎNÉ ?",92,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · L'ALBUM DE MAMIE",RED),("B · LES POILS BLANCS",BLUE),("C · CONCOURS DE HURLEMENT",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 54,stroke=7)
    c.save('vote22.jpg')
def scene_like22():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE DEMAIN MIDI",54,fill=K,stroke=0)
    c.circ(540,1620,170,RED,w=8*SS); c.text(540,1625,"LIKE",90,fill=W,stroke=6); c.save('like22.jpg')
def scene_tague22():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,10),(180,130,40)); gontran(c,540,1780,0.7)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE TON COUSIN",72,stroke=8)
    bas(c,"QUI SE CROIT LE CHEF",W,1330,54); c.save('tague22.jpg')
SC22={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H22WANT: SC22[w]()
print('ok h22')
