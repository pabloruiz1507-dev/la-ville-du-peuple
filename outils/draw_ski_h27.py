# Scènes ski Histoire 27 (27/12 soir : vote C, la boule géante roule jusqu'à la mairie, avale sapin/bancs/voiture du maire, tombe dans la chaudière, PSCHHH éteinte pour toujours ; maire coincé (moustache) ; mamie thermos ; 50 skieurs ; derrière la chaudière porte secrète + tunnel sous la montagne, pancarte « Chantier Bitume, parking souterrain, ouverture 1er janvier », machine qui creuse. Vote Jour 29 : A mamie bouche au tricot / B petit yéti explore / C porte blindée)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H27WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j28 import *
from draw_ski_j28 import grosse, pente, chaudiere, mairie, maire, wyeti, petit, jour, nuit, bas, bg, bulldozer, boule, flocons, vent, pelle_charbon, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, GLACE
from draw_ski_j17 import voiture
from draw_ski_h18 import thermos
from draw_ski_j16 import mamie_cab
import draw_ski as S
TERRE=(110,80,55); SOMBRE=(35,30,30)
def vapeur(c,x,y,r,n=9,seed=4):
    R=random.Random(seed)
    for k in range(n): c.circ(x+R.uniform(-1,1)*r,y+R.uniform(-1,0.4)*r,R.uniform(0.35,0.6)*r,(235,238,242),w=4*SS)
def banc(c,x,y,s=1.0):
    c.rect(x-110*s,y-70*s,x+110*s,y-45*s,(150,100,60),r=6,w=4*SS); c.rect(x-110*s,y-120*s,x+110*s,y-95*s,(150,100,60),r=6,w=4*SS)
    for dx in (-90,90): c.line([(x+dx*s,y-45*s),(x+dx*s,y)],K,int(8*SS))
def porte(c,x,y,s=1.0,ouverte=True):
    c.rect(x-150*s,y-420*s,x+150*s,y,SOMBRE if ouverte else (120,80,50),r=int(20*s),w=7*SS)
    if ouverte: c.poly([(x+150*s,y-420*s),(x+250*s,y-460*s),(x+250*s,y+30*s),(x+150*s,y)],(120,80,50),w=6*SS)
def eclairs(c,x,y,r1=80,r2=160,col=W):
    for a in range(0,360,30): c.line([(x+math.cos(math.radians(a))*r1,y+math.sin(math.radians(a))*r1),(x+math.cos(math.radians(a))*r2,y+math.sin(math.radians(a))*r2)],col,int(8*SS))
def foreuse(c,x,y,s=1.0):
    c.rect(x-200*s,y-150*s,x+120*s,y,(240,190,40),r=int(20*s),w=6*SS)
    c.poly([(x+120*s,y-130*s),(x+330*s,y-75*s),(x+120*s,y-20*s)],GRIS,w=6*SS)
    for k in range(3): c.line([(x+150*s+k*55*s,y-120*s+k*14*s),(x+170*s+k*55*s,y-30*s-k*14*s)],K,int(5*SS))
    c.circ(x-60*s,y-75*s,35*s,RED,w=4*SS)
def scene_hook27():
    c=Canvas(); jour(c); mairie(c,800,1880,0.7); grosse(c,280,1620,260)
    for k in range(4): c.line([(-20,1480+k*70),(60,1480+k*70)],W,int(9*SS))
    c.text(540,1060,"PERSONNE",150,fill=W,stroke=12); bas(c,"NE L'ARRÊTE !",RED,1250,90); c.save('hook27.jpg')
def scene_devale27():
    c=Canvas(); jour(c); S.sapin(c,860,1880,1.1,True); banc(c,640,1890,0.9); voiture(c,820,1700,0.5)
    grosse(c,280,1660,250)
    c.rect(560,1380,1000,1500,W,r=30,w=6*SS); c.text(780,1440,"MIAM : SAPIN, BANCS",38,fill=K,stroke=0)
    c.text(540,1060,"ELLE AVALE TOUT",116,fill=W,stroke=11); bas(c,"MÊME LA VOITURE DU MAIRE",YEL,1250,50); c.save('devale27.jpg')
def scene_perron27():
    c=Canvas(); jour(c); mairie(c,540,1700,0.75); maire(c,300,1900,0.42); pelle_charbon(c,380,1720,0.6)
    c.rect(560,1720,1040,1860,W,r=30,w=6*SS); c.text(800,1790,"STOP ! STOP !",56,fill=RED,stroke=0)
    c.text(540,1060,"LE MAIRE CRIE",124,fill=W,stroke=11); c.save('perron27.jpg')
def scene_boum27():
    c=Canvas(); c.grad(0,0,1080,1920,(250,230,120),(250,140,60)); mairie(c,540,1880,0.8); grosse(c,540,1620,270); eclairs(c,540,1620,290,400,W)
    c.text(540,1060,"BOUM !",180,fill=RED,stroke=12); bas(c,"PILE DANS LA CHAUDIÈRE",W,1250,56); c.save('boum27.jpg')
def scene_vapeur27():
    c=Canvas(); c.grad(0,0,1080,1920,(170,180,195),(225,230,240)); chaudiere(c,540,1900,0.9,feu=False); vapeur(c,540,1560,260,12)
    c.text(540,1560,"PSCHHH...",100,fill=W,stroke=9)
    c.text(540,1060,"CHAUDIÈRE ÉTEINTE",100,fill=W,stroke=11); bas(c,"POUR TOUJOURS !",GRN,1250,74); c.save('vapeur27.jpg')
def scene_blanche27():
    c=Canvas(); jour(c); flocons(c,50,7,1300,1900,(6,14)); petit(c,300,1880,0.38,casque=False,bras=True); wyeti(c,760,1880,0.42,bras_haut=True)
    c.text(540,1060,"PISTE TOUTE BLANCHE",92,fill=W,stroke=11); bas(c,"PLUS DE NEIGE FONDUE !",GRN,1250,58); c.save('blanche27.jpg')
def scene_moustache27():
    c=Canvas(); jour(c); grosse(c,540,1650,280)
    c.d.ellipse(P(465,1625,615,1670),fill=(90,60,40),outline=K,width=int(3*SS))
    c.circ(500,1600,9,K,w=0); c.circ(580,1600,9,K,w=0)
    c.rect(700,1340,1020,1440,W,r=30,w=6*SS); c.text(860,1390,"MMMF !",52,fill=K,stroke=0)
    c.text(540,1060,"LE MAIRE ?",140,fill=W,stroke=11); bas(c,"COINCÉ DANS LA NEIGE",YEL,1250,62); c.save('moustache27.jpg')
def scene_mamie27():
    c=Canvas(); jour(c); bulldozer(c,620,1880,0.85); S.mamie(c,220,1650); thermos(c,370,1780,0.7)
    c.rect(560,1330,1040,1450,W,r=30,w=6*SS); c.text(800,1390,"ÇA LUI APPRENDRA !",40,fill=K,stroke=0)
    c.text(540,1060,"MAMIE ARRIVE",124,fill=W,stroke=11); c.save('mamie27.jpg')
def scene_skieurs27():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"50 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(80,1420,1000,1640,BLUE,r=40,w=7*SS); c.text(540,1490,"MERCI POUR LE VOTE C",54,stroke=6); c.text(540,1575,"@L_AGRIDU01  @BENJAMIN_MRLL",36,fill=YEL,stroke=5); c.save('skieurs27.jpg')
def scene_remarque27():
    c=Canvas(); c.grad(0,0,1080,1920,(60,55,60),(120,110,110)); chaudiere(c,640,1880,0.75,feu=False)
    c.line([(560,1500),(700,1620)],K,int(8*SS)); c.line([(700,1620),(650,1720)],K,int(8*SS))
    petit(c,200,1880,0.4,casque=False); c.text(330,1380,"?",120,fill=YEL,stroke=9)
    c.text(540,1060,"MAIS LÀ...",150,fill=YEL,stroke=12); bas(c,"DERRIÈRE LA CHAUDIÈRE",W,1250,60); c.save('remarque27.jpg')
def scene_tunnel27():
    c=Canvas(); c.grad(0,0,1080,1920,(60,55,60),(110,100,100)); porte(c,450,1900,1.1)
    for k in range(5): c.d.ellipse(P(450-120+k*22,1560+k*35,450+120-k*22,1880-k*10),outline=(80,70,60),width=int(5*SS))
    petit(c,860,1880,0.34,casque=False)
    c.text(540,1060,"UNE PORTE SECRÈTE",96,fill=YEL,stroke=11); bas(c,"ET UN TUNNEL...",W,1250,74); c.save('tunnel27.jpg')
def scene_pancarte27():
    c=Canvas(); c.grad(0,0,1080,1920,(50,45,45),(100,90,85))
    for x in (250,830): c.rect(x-18,1700,x+18,1920,(120,80,45),w=5*SS)
    c.rect(60,1340,1020,1720,(240,190,40),r=20,w=7*SS)
    c.text(540,1410,"CHANTIER BITUME",70,fill=K,stroke=0); c.text(540,1510,"PARKING SOUTERRAIN",62,fill=RED,stroke=0)
    c.text(540,1625,"OUVERTURE LE 1ER JANVIER",48,fill=K,stroke=0)
    c.text(540,1060,"SUR LE MUR...",130,fill=W,stroke=11); c.save('pancarte27.jpg')
def scene_dessous27():
    c=Canvas(); c.grad(0,0,1080,1920,(110,180,240),(200,230,250))
    c.poly([(-20,1900),(540,1150),(1100,1900)],W,w=7*SS)
    c.poly([(-20,1900),(1100,1900),(1100,1940),(-20,1940)],TERRE,w=0)
    c.line([(80,1850),(700,1800),(820,1780)],SOMBRE,int(30*SS)); foreuse(c,780,1830,0.4)
    for k in range(4): c.circ(400+k*90,1640-k*80,22,RED if k%2 else BLUE,w=4*SS)
    c.text(540,1060,"PAS DESSUS...",124,fill=W,stroke=11); bas(c,"DESSOUS !",RED,1250,110); c.save('dessous27.jpg')
def scene_creuse27():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,15),(50,40,35))
    for k in range(6): c.d.ellipse(P(540-470+k*70,1250+k*45,540+470-k*70,1910-k*20),outline=(90,75,60),width=int(6*SS))
    c.circ(540,1680,60,(255,230,120),w=0); eclairs(c,540,1680,80,140,YEL)
    c.text(260,1480,"BRRRR",70,fill=YEL,stroke=8); c.text(830,1560,"BRRRR",70,fill=YEL,stroke=8)
    c.text(540,1060,"ÇA CREUSE...",130,fill=W,stroke=11); bas(c,"ENCORE ET ENCORE",YEL,1250,66); c.save('creuse27.jpg')
def scene_vote27():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,45),(90,80,90)); porte(c,540,1900,0.55)
    c.text(540,1060,"DEMAIN MIDI, ON FAIT QUOI ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · MAMIE BOUCHE AU TRICOT",VIO),("B · LE PETIT YÉTI EXPLORE",ORG),("C · UNE PORTE BLINDÉE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,48,stroke=7)
    c.save('vote27.jpg')
SC27={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H27WANT: SC27[w]()
print('ok h27')
