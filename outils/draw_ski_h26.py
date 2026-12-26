# Scènes ski Histoire 26 (26/12 soir : aucun vote -> C le grand yéti souffle de la neige : tempête, piste blanche ; le tuyau rougit ; 2e souffle -> le tuyau gèle et se fend ; plan secret du maire : chaudière géante sous la mairie, demain midi toute la neige fondue)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H26WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j27 import *
from draw_ski_j27 import tuyau, goutte, maire, wyeti, petit, jour, nuit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD
import draw_ski as S
GLACE=(150,210,250)
def tuyau2(c,y,col,s=1.0,x0=-20,x1=1100,gap=None):
    segs=[(x0,x1)] if gap is None else [(x0,gap-30),(gap+30,x1)]
    for a,b in segs: c.rect(a,y-50*s,b,y+50*s,col,r=int(40*s),w=6*SS)
def flocons(c,n=70,seed=1,y0=100,y1=1900,r=(6,16)):
    R=random.Random(seed)
    for k in range(n): c.circ(R.randint(10,1070),R.randint(y0,y1),R.randint(*r),W,w=0)
def vent(c,x,y,n=5,long=500,dy=60,col=W):
    for k in range(n):
        yy=y+(k-n//2)*dy; c.line([(x,yy),(x+long,yy+((k%2)*2-1)*20)],col,int(10*SS))
def chaudiere(c,x,y,s=1.0,feu=True):
    c.rect(x-220*s,y-520*s,x+220*s,y,(90,90,100),r=int(30*s),w=7*SS)
    c.rect(x-150*s,y-300*s,x+150*s,y-80*s,NOIR,r=int(20*s),w=6*SS)
    if feu:
        for k,col in enumerate(((240,80,40),(250,160,40),(255,230,90))):
            r=(3-k)*40*s; c.poly([(x-r,y-90*s),(x,y-90*s-r*2.2),(x+r,y-90*s)],col,w=0)
    c.circ(x+120*s,y-430*s,45*s,W,w=5*SS); c.line([(x+120*s,y-430*s),(x+150*s,y-460*s)],RED,int(6*SS))
    c.rect(x-40*s,y-760*s,x+40*s,y-520*s,(120,120,130),r=10,w=5*SS)
def mairie(c,x,y,s=1.0):
    c.rect(x-260*s,y-380*s,x+260*s,y,(240,225,200),r=8,w=6*SS)
    c.poly([(x-300*s,y-380*s),(x,y-560*s),(x+300*s,y-380*s)],(120,70,60),w=6*SS)
    for k in (-150,0,150): c.rect(x+k*s-45*s,y-300*s,x+k*s+45*s,y-170*s,(120,170,230),r=6,w=4*SS)
    c.rect(x-60*s,y-140*s,x+60*s,y,(120,80,50),r=6,w=4*SS)
    c.rect(x-200*s,y-370*s,x+200*s,y-320*s,(40,70,170),r=6,w=0); c.text(x,y-345*s,"MAIRIE",int(40*s),stroke=4)
def rouleau(c,x,y,s=1.0):
    c.rect(x-200*s,y-60*s,x+200*s,y+60*s,(250,240,210),r=int(55*s),w=6*SS)
    c.circ(x+200*s,y,60*s,(235,220,180),w=6*SS); c.circ(x+200*s,y,20*s,(200,180,140),w=3*SS)
    c.line([(x-60*s,y-60*s),(x-60*s,y+60*s)],RED,int(12*SS))
def pelle_charbon(c,x,y,s=1.0):
    c.line([(x,y),(x+260*s,y-260*s)],(150,100,60),int(18*SS)); c.poly([(x-60*s,y-20*s),(x+30*s,y+70*s),(x-40*s,y+140*s),(x-130*s,y+50*s)],GRIS,w=5*SS)
    for k in range(4): c.circ(x-50*s+k*25*s,y+40*s-(k%2)*25*s,22*s,NOIR,w=0)
def scene_hook26():
    c=Canvas(); jour(c); tuyau2(c,1830,(230,90,50),0.9); [goutte(c,120+k*120,1500+(k%3)*90,1.2) for k in range(8)]
    wyeti(c,540,1450,0.42)
    c.text(540,1060,"IL VA SOUFFLER !",120,fill=W,stroke=11); bas(c,"LA NEIGE FOND",YEL,1250,70); c.save('hook26.jpg')
def scene_choixC26():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,BLUE,r=40,w=7*SS); c.text(540,1470,"C · LE GRAND YÉTI",76,stroke=8); bas(c,"SOUFFLE DE LA NEIGE",W,1700,58); c.save('choixC26.jpg')
def scene_chauffe26():
    c=Canvas(); jour(c); tuyau(c,1500,1.0); [goutte(c,100+k*110,1650+(k%2)*60,1.3) for k in range(9)]
    c.d.ellipse(P(80,1780,1000,1900),fill=(120,170,230),outline=K,width=int(5*SS))
    c.text(540,1060,"TOUT FOND !",130,fill=RED,stroke=11); bas(c,"JUSQU'À LA BUVETTE",W,1250,60); c.save('chauffe26.jpg')
def scene_inspire26():
    c=Canvas(); c.grad(0,0,1080,1920,(120,170,230),(220,235,250)); wyeti(c,540,1500,0.62)
    for sx in (-1,1): c.circ(540+sx*120,1440,55,(250,170,170),w=4*SS)
    c.text(540,1060,"INSPIRATION...",120,fill=W,stroke=11); bas(c,"TRÈS, TRÈS FORT",YEL,1250,68); c.save('inspire26.jpg')
def scene_tempete26():
    c=Canvas(); c.grad(0,0,1080,1920,(110,130,170),(200,215,235)); wyeti(c,170,1600,0.32)
    vent(c,330,1500,6,700,70); flocons(c,110,3,1300,1900,(8,20))
    c.text(540,1060,"TEMPÊTE DE FLOCONS",90,fill=W,stroke=11); bas(c,"EN 10 SECONDES",YEL,1250,68); c.save('tempete26.jpg')
def scene_blanche26():
    c=Canvas(); jour(c); c.rect(-20,1600,1100,1940,W,r=0,w=6*SS)
    R=random.Random(5)
    for k in range(10):
        x=80+k*100; y=1700+R.randint(0,120); c.circ(x,y,28,PEAU,w=4*SS); c.rect(x-26,y+26,x+26,y+90,[RED,BLUE,ORG,GRN,VIO][k%5],r=8,w=4*SS)
        c.line([(x-26,y+40),(x-60,y-10)],K,int(6*SS)); c.line([(x+26,y+40),(x+60,y-10)],K,int(6*SS))
    c.text(540,1460,"BRAVO !",90,fill=GOLD,stroke=9)
    c.text(540,1060,"PISTE BLANCHE !",116,fill=W,stroke=11); bas(c,"50 SKIEURS APPLAUDISSENT",YEL,1250,56); c.save('blanche26.jpg')
def scene_rouge26():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,250),(190,205,225)); tuyau2(c,1480,(220,40,40),1.2); tuyau2(c,1760,(250,150,40),1.2)
    for k in range(5):
        x=150+k*200
        for j in range(3): c.d.arc(P(x-20,1330-j*60,x+20,1390-j*60),90 if j%2 else 270,270 if j%2 else 90,fill=(240,120,60),width=int(6*SS))
    c.text(540,1060,"ROUGE... ORANGE...",100,fill=RED,stroke=11); bas(c,"ENCORE PLUS CHAUD !",W,1250,64); c.save('rouge26.jpg')
def scene_souffle26():
    c=Canvas(); c.grad(0,0,1080,1920,(120,170,230),(220,235,250)); wyeti(c,200,1640,0.36); tuyau2(c,1780,(220,60,40),1.0,x0=560)
    vent(c,360,1560,5,560,60,GLACE); flocons(c,40,7,1350,1750,(6,14))
    c.text(540,1060,"DEUXIÈME SOUFFLE !",96,fill=W,stroke=11); bas(c,"DROIT SUR LE TUYAU",YEL,1250,62); c.save('souffle26.jpg')
def scene_crac26():
    c=Canvas(); c.grad(0,0,1080,1920,(180,220,250),(240,250,255)); tuyau2(c,1600,GLACE,1.4,gap=540)
    for a in range(0,360,30): c.line([(540+math.cos(math.radians(a))*90,1600+math.sin(math.radians(a))*90),(540+math.cos(math.radians(a))*190,1600+math.sin(math.radians(a))*190)],YEL,int(8*SS))
    flocons(c,30,9,1350,1880,(5,12))
    c.text(540,1060,"CRAC !",170,fill=BLUE,stroke=12); bas(c,"LE TUYAU SE FEND",W,1250,66); c.save('crac26.jpg')
def scene_papier26():
    c=Canvas(); c.grad(0,0,1080,1920,(180,220,250),(240,250,255)); tuyau2(c,1820,GLACE,0.9,gap=540)
    rouleau(c,620,1560,1.0); petit(c,220,1880,0.35,casque=False,bras=True)
    c.text(540,1060,"UN PAPIER ROULÉ...",100,fill=W,stroke=11); bas(c,"LE PLAN SECRET",GOLD,1250,70); c.save('papier26.jpg')
def scene_vallee26():
    c=Canvas(); nuit(c); mairie(c,330,1700,0.8); chaudiere(c,820,1880,0.55)
    c.rect(-20,1560,700,1600,(170,170,180),r=18,w=5*SS); c.rect(660,1260,700,1600,(170,170,180),r=18,w=5*SS)
    c.text(540,1060,"SOUS LA MAIRIE",116,fill=W,stroke=11); bas(c,"UNE CHAUDIÈRE GÉANTE",YEL,1250,60); c.save('vallee26.jpg')
def scene_plan26():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,40),(120,100,80))
    c.rect(120,1150,960,1860,(250,240,210),r=30,w=7*SS)
    c.text(540,1260,"PLAN SECRET",72,fill=RED,stroke=0); c.text(540,1420,"DEMAIN MIDI :",64,fill=K,stroke=0)
    c.text(540,1540,"CHAUDIÈRE À FOND",64,fill=K,stroke=0); c.text(540,1680,"TOUTE LA NEIGE",64,fill=BLUE,stroke=0); c.text(540,1780,"FONDUE !",64,fill=BLUE,stroke=0)
    c.text(540,1060,"LE PLAN DU MAIRE",112,fill=GOLD,stroke=11); c.save('plan26.jpg')
def scene_chaudiere26():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,20),(200,80,40)); chaudiere(c,540,1900,1.05)
    c.text(860,1480,"GRRR",80,fill=YEL,stroke=8); c.text(220,1560,"GRRR",64,fill=YEL,stroke=7)
    c.text(540,1060,"ÇA GRONDE !",130,fill=W,stroke=11); bas(c,"DE PLUS EN PLUS FORT",YEL,1250,60); c.save('chaudiere26.jpg')
def scene_charbon26():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,20),(200,80,40)); chaudiere(c,800,1900,0.6); maire(c,330,1880,0.55,mechant=True,plans=False)
    pelle_charbon(c,560,1600,0.9); c.text(330,1420,"HÉ HÉ HÉ",64,fill=YEL,stroke=8)
    c.text(540,1060,"ENCORE DU CHARBON",96,fill=W,stroke=11); bas(c,"LE MAIRE RICANE",RED,1250,64); c.save('charbon26.jpg')
def scene_vote26():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); chaudiere(c,540,1920,0.35)
    c.text(540,1060,"DEMAIN MIDI, ON FAIT QUOI ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · HOUSSE DE GLACE",VIO),("B · DÉBRANCHER LA CHAUDIÈRE",ORG),("C · CANON À NEIGE GÉANT",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,48,stroke=7)
    c.save('vote26.jpg')
SC26={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H26WANT: SC26[w]()
print('ok h26')
