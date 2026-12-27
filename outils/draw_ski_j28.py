# Scènes ski Jour 28 (27/12 midi : aucun vote -> C canon à neige géant 450 € (moteur du bulldozer de mamie, 300 boules du petit yéti, froid du grand yéti) ; midi chaudière à fond, gadoue ; bouton vert ne marche pas, coup de luge BANG, tempête de neige, la montagne gagne ; 50 skieurs, caisse 2450 ; le canon surchauffe, BOUM, boule de neige géante dévale vers la mairie et la chaudière)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J28WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h26 import *
from draw_ski_h26 import tuyau2, flocons, vent, chaudiere, mairie, goutte, maire, wyeti, petit, jour, nuit, bas, bg, luge, bulldozer, boule, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, GLACE
import draw_ski as S
BOUE=(130,95,60); VERT=(60,180,80)
def canon(c,x,y,s=1.0,col=(70,120,200),ang=35,chaud=False):
    # affût + roues + gros tube incliné ; renvoie la bouche
    a=math.radians(ang); L=520*s; R=95*s
    dx,dy=math.cos(a),-math.sin(a); nx,ny=-dy,dx
    b0=(x,y-120*s); m=(b0[0]+dx*L,b0[1]+dy*L)
    tc=(220,70,50) if chaud else col
    c.poly([(b0[0]+nx*R,b0[1]+ny*R),(m[0]+nx*R*1.25,m[1]+ny*R*1.25),(m[0]-nx*R*1.25,m[1]-ny*R*1.25),(b0[0]-nx*R,b0[1]-ny*R)],tc,w=7*SS)
    for k in (0.3,0.6): p=(b0[0]+dx*L*k,b0[1]+dy*L*k); c.line([(p[0]+nx*R*1.1,p[1]+ny*R*1.1),(p[0]-nx*R*1.1,p[1]-ny*R*1.1)],GOLD,int(14*SS))
    c.circ(m[0],m[1],R*1.2,(40,45,60),w=6*SS); c.circ(m[0],m[1],R*0.8,(230,240,255),w=0)
    c.rect(x-230*s,y-170*s,x+160*s,y-30*s,(240,190,40),r=int(20*s),w=6*SS)
    for k in (-150,90): c.circ(x+k*s,y-10*s,75*s,(60,60,70),w=6*SS); c.circ(x+k*s,y-10*s,25*s,GRIS,w=3*SS)
    return m
def bouton(c,x,y,s=1.0,col=VERT):
    c.rect(x-70*s,y-30*s,x+70*s,y+40*s,GRIS,r=12,w=5*SS); c.circ(x,y-30*s,55*s,col,w=6*SS)
def jet(c,m,ang=35,n=80,seed=2,long=900):
    R=random.Random(seed); a=math.radians(ang)
    for k in range(n):
        d=R.uniform(60,long); sp=R.uniform(-0.35,0.35)
        c.circ(m[0]+math.cos(a+sp)*d,m[1]-math.sin(a+sp)*d,R.randint(7,20),W,w=0)
def grosse(c,x,y,r):
    c.circ(x,y,r,(245,248,255),w=8*SS); c.d.arc(P(x-r*0.8,y-r*0.8,x+r*0.8,y+r*0.8),200,280,fill=(200,215,235),width=int(14*SS))
    R=random.Random(int(r))
    for k in range(6): c.circ(x+R.uniform(-.6,.6)*r,y+R.uniform(-.6,.6)*r,r*0.08,(215,225,240),w=0)
def pente(c,col=W):
    c.poly([(-20,1100),(1100,1700),(1100,1940),(-20,1940)],col,w=6*SS)
def scene_hook28():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,20),(200,80,40)); chaudiere(c,300,1900,0.6)
    for k in range(7): goutte(c,600+(k%3)*140,1400+k*70,1.3)
    c.text(820,1750,"12:00",90,fill=YEL,stroke=9)
    c.text(540,1060,"MIDI PILE !",140,fill=W,stroke=12); bas(c,"NOTRE NEIGE FOND",YEL,1250,66); c.save('hook28.jpg')
def scene_choixC28():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(80,1360,1000,1580,BLUE,r=40,w=7*SS); c.text(540,1470,"C · CANON À NEIGE",76,stroke=8); bas(c,"GÉANT !",W,1700,80); c.save('choixC28.jpg')
def scene_atelier28():
    c=Canvas(); jour(c); S.mamie(c,240,1650); bulldozer(c,560,1820,0.8)
    petit(c,850,1880,0.35,casque=False,bras=True)
    for k in range(9): boule(c,700+(k%3)*80,1830-(k//3)*70,36)
    c.text(540,1060,"ON CONSTRUIT !",124,fill=W,stroke=11); bas(c,"300 BOULES DE NEIGE",YEL,1250,62); c.save('atelier28.jpg')
def scene_remplit28():
    c=Canvas(); c.grad(0,0,1080,1920,(120,170,230),(220,235,250)); wyeti(c,190,1640,0.36)
    canon(c,620,1880,0.6,ang=20); vent(c,330,1540,5,300,50,GLACE); flocons(c,30,4,1350,1700,(5,12))
    c.text(540,1060,"PLEIN DE FROID",120,fill=W,stroke=11); bas(c,"LE GRAND YÉTI SOUFFLE",YEL,1250,56); c.save('remplit28.jpg')
def scene_pret28():
    c=Canvas(); jour(c); canon(c,480,1880,1.0)
    c.rect(60,1380,480,1490,GOLD,r=30,w=6*SS); c.text(270,1435,"450 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"LE CANON GÉANT",116,fill=BLUE,stroke=11); bas(c,"EST PRÊT !",W,1250,74); c.save('pret28.jpg')
def scene_midi28():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,20),(200,80,40)); chaudiere(c,540,1900,1.05)
    c.text(860,1480,"GRRR",80,fill=YEL,stroke=8); c.text(220,1560,"VROUM",64,fill=YEL,stroke=7)
    c.text(540,1060,"MIDI SONNE...",124,fill=W,stroke=11); bas(c,"CHAUDIÈRE À FOND",YEL,1250,62); c.save('midi28.jpg')
def scene_gadoue28():
    c=Canvas(); jour(c); c.rect(-20,1600,1100,1940,BOUE,r=0,w=6*SS)
    R=random.Random(8)
    for k in range(7):
        x=90+k*150; y=1680+R.randint(0,90); c.circ(x,y,30,PEAU,w=4*SS); c.rect(x-28,y+28,x+28,y+90,[RED,BLUE,ORG,GRN,VIO][k%5],r=8,w=4*SS)
        c.d.ellipse(P(x-60,y+80,x+60,y+120),fill=(100,70,45),outline=K,width=int(3*SS))
    c.text(540,1460,"SPLATCH !",90,fill=BOUE,stroke=9)
    c.text(540,1060,"DE LA GADOUE !",124,fill=W,stroke=11); bas(c,"LA PISTE EST MOLLE",YEL,1250,62); c.save('gadoue28.jpg')
def scene_bouton28():
    c=Canvas(); jour(c); canon(c,660,1880,0.62,ang=30); S.mamie(c,200,1650); bouton(c,430,1830,0.9)
    c.text(700,1420,"... RIEN.",80,fill=(80,80,100),stroke=8)
    c.text(540,1060,"LE BOUTON VERT",116,fill=VERT,stroke=11); bas(c,"LE CANON TOUSSE",W,1250,64); c.save('bouton28.jpg')
def scene_bang28():
    c=Canvas(); c.grad(0,0,1080,1920,(250,200,80),(250,120,60)); canon(c,720,1880,0.58); petit(c,240,1880,0.42,casque=False,bras=True)
    luge(c,380,1580,0.7)
    for a in range(0,360,40): c.line([(470+math.cos(math.radians(a))*80,1620+math.sin(math.radians(a))*80),(470+math.cos(math.radians(a))*150,1620+math.sin(math.radians(a))*150)],W,int(8*SS))
    c.text(540,1060,"BANG !",170,fill=RED,stroke=12); bas(c,"UN COUP DE LUGE",W,1250,66); c.save('bang28.jpg')
def scene_tempete28():
    c=Canvas(); c.grad(0,0,1080,1920,(110,130,170),(200,215,235)); c.rect(-20,1780,1100,1940,W,r=0,w=6*SS); m=canon(c,230,1880,0.6,ang=40); jet(c,m,40,300,3,1000); flocons(c,60,11,1300,1900,(6,14))
    c.text(540,1060,"TEMPÊTE DE NEIGE !",92,fill=W,stroke=11); bas(c,"PISTE BLANCHE EN 1 MINUTE",YEL,1250,52); c.save('tempete28.jpg')
def scene_gagne28():
    c=Canvas(); c.grad(0,0,540,1920,(60,20,20),(200,80,40)); c.grad(540,0,1080,1920,(150,200,250),(240,250,255))
    chaudiere(c,270,1880,0.45); m=canon(c,780,1880,0.5,ang=50); jet(c,m,60,60,5,500)
    c.text(270,1400,"FOND",64,fill=YEL,stroke=7); c.text(810,1350,"X 2 !",80,fill=BLUE,stroke=8)
    c.text(540,1060,"LA MONTAGNE",130,fill=W,stroke=11); bas(c,"GAGNE !",GOLD,1250,90); c.save('gagne28.jpg')
def scene_skieurs28():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"50 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(130,1420,950,1620,GOLD,r=40,w=7*SS); c.text(540,1520,"CAISSE : 2450 EUROS",62,fill=K,stroke=0); c.save('skieurs28.jpg')
def scene_tremble28():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,250),(190,205,225)); canon(c,430,1880,0.78,chaud=True)
    for k in range(5):
        x=250+k*140
        for j in range(3): c.d.arc(P(x-20,1250-j*60,x+20,1310-j*60),90 if j%2 else 270,270 if j%2 else 90,fill=(240,120,60),width=int(6*SS))
    c.text(880,1480,"PSSSHHH",56,fill=RED,stroke=7)
    c.text(540,1060,"IL CHAUFFE TROP !",104,fill=RED,stroke=11); c.save('tremble28.jpg')
def scene_boum28():
    c=Canvas(); c.grad(0,0,1080,1920,(250,230,120),(250,140,60)); m=canon(c,230,1880,0.55,ang=45,chaud=True)
    grosse(c,720,1480,300)
    for a in range(0,360,30): c.line([(m[0]+math.cos(math.radians(a))*90,m[1]+math.sin(math.radians(a))*90),(m[0]+math.cos(math.radians(a))*170,m[1]+math.sin(math.radians(a))*170)],W,int(8*SS))
    c.text(540,1060,"BOUM !",170,fill=RED,stroke=12); bas(c,"GROSSE COMME UNE MAISON",W,1250,54); c.save('boum28.jpg')
def scene_devale28():
    c=Canvas(); jour(c); pente(c)
    for k,(x,r) in enumerate(((180,60),(420,110),(760,200))):
        y=1100+(x+20)*600/1120-r+20; grosse(c,x,y+60,r)
    for k in range(4): c.line([(60+k*90,1300+k*40),(160+k*90,1340+k*40)],GRIS,int(6*SS))
    c.text(540,1060,"ELLE GROSSIT...",116,fill=W,stroke=11); c.save('devale28.jpg')
def scene_mairie28():
    c=Canvas(); jour(c); mairie(c,760,1880,0.75); chaudiere(c,960,1880,0.3)
    grosse(c,250,1640,230)
    for k in range(4): c.line([(-10,1520+k*60),(-10+0*k,1520+k*60)],W,1)
    for k in range(3): c.line([(0,1560+k*80),(30,1560+k*80)],W,int(8*SS))
    c.text(540,1060,"DROIT SUR LA MAIRIE !",86,fill=RED,stroke=11); bas(c,"ET LA CHAUDIÈRE",W,1250,62); c.save('mairie28.jpg')
def scene_vote28():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); grosse(c,540,1830,120)
    c.text(540,1060,"CE SOIR, ON FAIT QUOI ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · MAMIE AU BULLDOZER",VIO),("B · LE GRAND YÉTI L'ATTRAPE",ORG),("C · ON LA LAISSE ROULER",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,48,stroke=7)
    c.save('vote28.jpg')
SC28={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J28WANT: SC28[w]()
print('ok j28')
