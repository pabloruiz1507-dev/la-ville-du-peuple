# Scènes ski Jour 18 (chatouilles + plongeon patinoire -> grand yéti réveillé signe tout ; coffre en glace ; réveil géant ; voiture noire « le maire n'est pas le vrai chef »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J18WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h16 import *
from draw_ski_h16 import maire, voiture, grotte, nuit, sol_n, petit, wyeti, bas, bg, neige_n, RED, BLUE, VIO, ORG, GRN, OR, NOIR, zz, phare
from draw_ski_j16 import patinoire, GLACE
from draw_ski_j14 import tour_guet
from draw_ski_j2 import tableau
from draw_ski_hist09 import casserole
import draw_ski as S
ICE=(215,238,255); BLEUS=(40,60,170)
def acte2(c,x,y,w,h,sig=None,ok=False):
    c.rect(x,y,x+w,y+h,(250,248,235),r=10,w=6*SS)
    c.text(x+w/2,y+70,"ACTE DE PROPRIÉTÉ",44,fill=RED,stroke=0); c.text(x+w/2,y+140,"LA MONTAGNE = YÉTIS",38,fill=K,stroke=0)
    c.line([(x+60,y+h-90),(x+w-60,y+h-90)],K,4*SS); c.text(x+w/2,y+h-50,"SIGNATURE",30,fill=(120,120,120),stroke=0)
    if sig: c.text(x+w/2,y+h-160,sig,90,fill=BLEUS,stroke=0)
    if ok:
        c.d.ellipse(P(x+w-260,y+170,x+w-40,y+330),outline=GRN,width=int(9*SS)); c.text(x+w-150,y+250,"VALABLE",40,fill=GRN,stroke=0)
def splash(c,x,y,s=1.0):
    for k in range(9):
        a=math.pi+k*math.pi/8; r=200*s
        c.line([(x+60*s*math.cos(a),y+40*s*math.sin(a)),(x+r*math.cos(a),y-abs(r*math.sin(a))-40*s)],(150,200,240),int(14*SS))
        c.circ(x+(r+30*s)*math.cos(a),y-abs((r+30*s)*math.sin(a))-50*s,18*s,(200,230,255),w=3*SS)
def trou(c,y=1650):
    patinoire(c,y,guirl=True)
    c.d.ellipse(P(330,y-90,750,y+90),fill=(40,90,150),outline=K,width=int(6*SS))
    for a in (0.3,1.4,2.6,3.6,4.8,5.7):
        c.line([(540+210*math.cos(a),y+90*math.sin(a)),(540+380*math.cos(a),y+150*math.sin(a))],K,4*SS)
def tete_eau(c,y=1650,yeux_ouverts=False):
    c.circ(540,y-60,170,FUR,w=6*SS)
    for sx in (-1,1):
        if yeux_ouverts: c.circ(540+sx*60,y-100,45,W,w=5*SS); c.circ(540+sx*60,y-95,20,K,w=0)
        else: c.line([(510+sx*60-30,y-100),(510+sx*60+30+ (0),y-100)],K,6*SS)
    c.rect(330,y-20,750,y+90,(40,90,150),w=0)
def coffre_glace(c,x,y,s=1.0,acte_in=False):
    c.rect(x-220*s,y-260*s,x+220*s,y,ICE,r=20,w=7*SS)
    c.rect(x-220*s,y-260*s,x+220*s,y-190*s,(190,225,250),r=20,w=6*SS)
    if acte_in: c.rect(x-120*s,y-170*s,x+120*s,y-30*s,(250,248,235),r=6,w=4*SS); c.text(x,y-100*s,"ACTE",int(44*s),fill=RED,stroke=0)
    c.circ(x+170*s,y-110*s,26*s,OR,w=4*SS)
    for k in range(4): c.line([(x-190*s+k*20*s,y-240*s),(x-150*s+k*20*s,y-200*s)],W,3*SS)
def reveil(c,x,y,s=1.0):
    c.circ(x,y,230*s,(230,60,60),w=8*SS); c.circ(x,y,185*s,W,w=5*SS)
    for k in range(12):
        a=k*math.pi/6; c.line([(x+160*s*math.cos(a),y+160*s*math.sin(a)),(x+180*s*math.cos(a),y+180*s*math.sin(a))],K,5*SS)
    c.line([(x,y),(x,y-130*s)],K,9*SS); c.line([(x,y),(x+90*s,y+30*s)],K,9*SS)
    casserole(c,x-200*s,y-230*s,0.8*s); casserole(c,x+170*s,y-230*s,0.8*s)
    for sx in (-1,1): c.line([(x+sx*120*s,y+190*s),(x+sx*180*s,y+280*s)],K,14*SS)
def com_card(c,pseudo,txt,y=1110):
    c.rect(100,y,980,y+330,W,r=40,w=7*SS)
    c.circ(190,y+90,50,(70,120,200),w=5*SS)
    c.text(580,y+90,pseudo,50,fill=(60,60,80),stroke=0); c.text(540,y+230,txt,150,fill=VIO,stroke=8)
def scene_hook18():
    c=Canvas(); nuit(c); sol_n(c,1450); trou(c,1700); tete_eau(c,1700,True); splash(c,540,1560,1.3)
    c.text(540,1080,"PLOUF !",150,fill=YEL,stroke=12); bas(c,"ET IL A SIGNÉ !",W,1290,72); c.save('hook18.jpg')
def scene_comC18():
    c=Canvas(); bg(c,True); com_card(c,"@gabin.aubenas","C")
    bas(c,"UN SEUL COMMENTAIRE",W,1600,56); c.save('comC18.jpg')
def scene_deuxC():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1290,VIO,r=30,w=7*SS); c.text(540,1220,"C · CHATOUILLES",56,stroke=7)
    c.rect(70,1330,1010,1470,VIO,r=30,w=7*SS); c.text(540,1400,"C · PLONGEON PATINOIRE",50,stroke=7)
    c.text(540,1070,"DEUX C...",100,fill=W,stroke=9); bas(c,"ON FAIT LES DEUX !",YEL,1800,72); c.save('deuxC.jpg')
def scene_chatouille():
    c=Canvas(); nuit(c); sol_n(c,1500); neige_n(c,1650)
    c.d.ellipse(P(80,1500,840,1800),fill=FUR,outline=K,width=6*SS); c.circ(160,1560,120,FUR,w=6*SS)
    for k in range(2): c.d.ellipse(P(820,1580+k*110,960,1680+k*110),fill=(150,150,160),outline=K,width=5*SS)
    petit(c,900,1560,0.35,casque=False,bras=True)
    c.text(540,1080,"GUILI GUILI !",120,fill=YEL,stroke=10); bas(c,"IL RIT EN DORMANT",W,1300,60); c.save('chatouille.jpg')
def scene_roule18():
    c=Canvas(); bg(c,True); grotte(c,180,1650,1.0); patinoire(c,1780,rx=360,ry=110)
    c.circ(560,1560,150,FUR,w=6*SS)
    for k in range(3): c.d.arc(P(330-k*60,1440-k*20,560-k*60,1680+k*20),120,240,fill=W,width=int(6*SS))
    c.text(540,1080,"IL ROULE...",120,fill=YEL,stroke=10); bas(c,"VERS LA PATINOIRE",W,1280,60); c.save('roule18.jpg')
def scene_crac18():
    c=Canvas(); bg(c,True); trou(c,1650)
    c.text(540,1080,"CRAC !",160,fill=RED,stroke=12); bas(c,"LA GLACE CÈDE",W,1300,66); c.save('crac18.jpg')
def scene_plouf18():
    c=Canvas(); c.grad(0,0,1080,1920,(30,70,130),(90,160,220)); trou(c,1700); tete_eau(c,1700); splash(c,540,1560,1.5)
    c.text(540,1080,"PLOUF !",160,fill=W,stroke=12); bas(c,"3 MÈTRES DE YÉTI",YEL,1290,66); c.save('plouf18.jpg')
def scene_reveil18():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(30,30,55))
    for sx in (-1,1):
        c.circ(540+sx*200,1450,170,W,w=7*SS); c.circ(540+sx*200,1450,55,K,w=0); c.circ(560+sx*200,1420,20,W,w=0)
    for k in range(7): c.poly([(240+k*100,1640),(270+k*100,1640),(255+k*100,1760)],(200,230,255),w=3*SS)
    c.text(540,1080,"RÉVEILLÉ !",140,fill=GRN,stroke=11); bas(c,"COMPLÈTEMENT",W,1860,66); c.save('reveil18.jpg')
def scene_signe18():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60)); acte2(c,100,1150,880,680,"Grand Yéti")
    c.text(540,1060,"TOUT SIGNÉ !",110,fill=YEL,stroke=10); c.save('signe18.jpg')
def scene_valable18():
    c=Canvas(); bg(c,True); acte2(c,100,1120,880,560,"Grand Yéti",ok=True)
    c.rect(150,1720,930,1860,RED,r=30,w=7*SS); c.text(540,1790,"PAS DE PARKING !",72,stroke=8)
    c.text(540,1050,"VALABLE !",120,fill=GRN,stroke=10); c.save('valable18.jpg')
def scene_skieurs18():
    c=Canvas(); bg(c)
    tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"x 10 EUROS = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs18.jpg')
def scene_coffre18():
    c=Canvas(); bg(c,True); tour_guet(c,380,1950,1.0); coffre_glace(c,380,1310,0.45); coffre_glace(c,820,1850,0.9)
    c.text(540,1060,"EN HAUT DE LA TOUR",80,fill=YEL,stroke=9); c.rect(560,1120,1040,1260,BLUE,r=30,w=7*SS); c.text(800,1190,"COFFRE EN GLACE",42,stroke=6)
    c.save('coffre18.jpg')
def scene_coffre2():
    c=Canvas(); bg(c,True); coffre_glace(c,540,1800,1.7,acte_in=True)
    c.text(540,1080,"200 EUROS",120,fill=GRN,stroke=10); bas(c,"BIEN AU FRAIS",W,1230,66); c.save('coffre2.jpg')
def scene_reveilgeant():
    c=Canvas(); bg(c,True); reveil(c,540,1560,1.2)
    c.text(540,1080,"DRIIIIING !",120,fill=YEL,stroke=10); bas(c,"CASSEROLES DE MAMIE : 50 EUROS",W,1880,44); c.save('reveilgeant.jpg')
def scene_caisse2675():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","2675 EUROS",GRN,"2925 - 250 = 2675"); c.save('caisse2675.jpg')
def scene_voiture18():
    c=Canvas(); bg(c,True); voiture(c,540,1780,1.3)
    c.text(540,1080,"ELLE REVIENT...",110,fill=YEL,stroke=10); bas(c,"LA VOITURE NOIRE",W,1290,66); c.save('voiture18.jpg')
def scene_vitre18():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,55),(80,80,100))
    c.rect(80,1150,1000,1850,NOIR,r=40,w=7*SS); c.rect(150,1220,930,1700,(120,140,170),r=20,w=5*SS)
    c.rect(150,1220,930,1330,(15,15,20),r=20,w=0)
    for sx in (-1,1): c.circ(540+sx*70,1275,22,YEL,w=0)
    c.text(540,1060,"PSST...",110,fill=YEL,stroke=10)
    c.rect(100,1730,980,1880,W,r=30,w=6*SS); c.text(540,1790,"LE MAIRE N'EST PAS",50,fill=K,stroke=0); c.text(540,1850,"LE VRAI CHEF",50,fill=RED,stroke=0)
    c.save('vitre18.jpg')
def scene_j3():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"DIMANCHE 20",56,stroke=5); c.text(540,1215,"J - 3",130,fill=(40,40,50),stroke=0)
    bas(c,"QUI EST DANS LA VOITURE ?",YEL,1700,54); c.save('j3.jpg')
def scene_vote18():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"QUI EST DEDANS ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LE MAIRE DE LA VALLÉE",RED),("B · LE PATRON DES PARKINGS",BLUE),("C · MADAME GOUDRON",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 52,stroke=7)
    c.save('vote18.jpg')
def scene_tague18():
    c=Canvas(); c.grad(0,0,1080,1920,(30,70,130),(90,160,220)); trou(c,1750); tete_eau(c,1750,True)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI SE RÉVEILLE À L'EAU FROIDE",W,1330,44); c.save('tague18.jpg')
SC18={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J18WANT: SC18[w]()
print('ok j18')
