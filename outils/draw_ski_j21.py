# Scènes ski Jour 21 (20/12, jour J : aucun vote -> C petit yéti vole 11 clés ; bulldozer doré de Bitume à bouton ; 1re piste « Piste des Abonnés » 600 € ; papier du maire : à minuit piste vide = parking)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J21WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h19 import *
from draw_ski_h19 import pylone, telecab, montee, bitume, voiture, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, papier, GRIS, route, barriere, tableau, aiguilles, pelote, LAINE, nroute, mbull, bulldozer, ciseaux
from draw_ski_h12 import collier
from draw_ski_hist06 import cle
from draw_ski_j13 import drapeau
from draw_ski_j2 import skieur
import draw_ski as S
GOLD=(245,200,50)
def matin(c): c.grad(0,0,1080,1920,(110,150,220),(250,200,150)); S.montagnes(c,1150,True); S.sol(c,1350,True)
def bdore(c,x,y,s=1.0,bouton=True):
    c.rect(x-150*s,y-80*s,x+90*s,y+30*s,GOLD,r=int(14*s),w=5*SS)
    c.rect(x-110*s,y-170*s,x+10*s,y-80*s,GOLD,r=int(10*s),w=5*SS)
    c.rect(x-90*s,y-150*s,x-10*s,y-95*s,(170,220,250),r=6,w=3*SS)
    c.rect(x-170*s,y+20*s,x+110*s,y+80*s,(50,50,55),r=int(30*s),w=5*SS)
    c.poly([(x+100*s,y-40*s),(x+200*s,y-60*s),(x+220*s,y+80*s),(x+110*s,y+70*s)],(230,190,60))
    for k in range(3): c.poly([(x-160*s+k*90*s,y-200*s),(x-150*s+k*90*s,y-180*s),(x-170*s+k*90*s,y-180*s)],W,w=0)
    if bouton: c.circ(x+40*s,y-30*s,22*s,RED,w=3*SS)
def piste(c,y0=1380):
    c.poly([(380,y0),(700,y0),(1080,1920),(0,1920)],(245,250,255),w=0)
    for k in range(6):
        t=k/5; y=y0+t*(1920-y0); xl=380-380*t; xr=700+380*t
        drapeau(c,xl+20,y,RED if k%2 else BLUE); drapeau(c,xr-20,y,BLUE if k%2 else RED)
def scene_hook21():
    c=Canvas(); matin(c); route(c)
    for k in range(12):
        t=k/11; bulldozer(c,540+(-1)**k*(40+t*200),1420+t*420,0.25+t*0.45)
    c.text(540,1060,"8 H 00 !",150,fill=YEL,stroke=12); c.save('hook21.jpg')
def scene_choixC21():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · PETIT YÉTI",76,stroke=8); bas(c,"VOLE LES CLÉS",W,1700,66); c.save('choixC21.jpg')
def scene_cafe21():
    c=Canvas(); matin(c); route(c)
    for i,x in enumerate((200,540,880)): bulldozer(c,x,1600+i*40,0.7)
    for i,x in enumerate((260,540,820)):
        c.rect(x-45,1760,x+45,1860,W,r=10,w=5*SS); c.d.arc(P(x+30,1780,x+80,1830),270,90,fill=K,width=int(5*SS))
        for k in range(2): c.d.arc(P(x-20+k*25,1690,x+5+k*25,1750),200,340,fill=W,width=int(4*SS))
    c.text(540,1060,"7 H 50",140,fill=YEL,stroke=11); bas(c,"PAUSE CAFÉ",W,1250,72); c.save('cafe21.jpg')
def scene_rampe21():
    c=Canvas(); matin(c)
    c.d.ellipse(P(300,1560,780,1760),fill=W,outline=K,width=int(5*SS))
    for x in (480,600): c.circ(x,1620,26,W,w=4*SS); c.circ(x+6,1624,12,K,w=0)
    bulldozer(c,880,1640,0.6)
    c.text(540,1060,"CHUUUT...",130,fill=YEL,stroke=11); bas(c,"PERSONNE NE LE VOIT",W,1860,56); c.save('rampe21.jpg')
def scene_cles21():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,110),(130,90,170))
    for i in range(11):
        x=110+(i%4)*240; y=1250+(i//4)*210; cle(c,x,y,0.8)
    c.text(540,1060,"11 CLÉS !",150,fill=YEL,stroke=12); c.save('cles21.jpg')
def scene_collier21():
    c=Canvas(); bg(c,True); petit(c,540,1900,1.0,casque=True,bras=True)
    collier(c,540,1660,1.0)
    for k in range(5):
        a=math.radians(35+k*27); cle(c,540+150*math.cos(a)-20,1660+150*math.sin(a)+30,0.45)
    c.text(540,1060,"LE COLLIER !",120,fill=YEL,stroke=10); c.save('collier21.jpg')
def scene_rien21():
    c=Canvas(); matin(c); route(c)
    for i,x in enumerate((180,540,900)): bulldozer(c,x,1560+i*30,0.6)
    bitume(c,540,1880,0.7)
    c.text(540,1060,"« DÉMARREZ ! »",110,fill=W,stroke=10); bas(c,"... RIEN.",YEL,1250,90); c.save('rien21.jpg')
def scene_dore21():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,30),(170,60,50)); bdore(c,540,1640,1.9)
    c.text(540,1060,"LE 12E...",130,fill=GOLD,stroke=11); bas(c,"UN BOUTON ROUGE",W,1880,62); c.save('dore21.jpg')
def scene_fonce21():
    c=Canvas(); matin(c); montee(c); bdore(c,620,1620,0.9)
    for k in range(4): c.line([(330,1560+k*40),(420,1560+k*40)],W,int(6*SS))
    c.text(540,1060,"VRRROOOM !",130,fill=YEL,stroke=11); bas(c,"VERS LE SOMMET",W,1250,66); c.save('fonce21.jpg')
def scene_piste21():
    c=Canvas(); bg(c,True); piste(c)
    c.text(540,1060,"PREMIÈRE PISTE !",110,fill=YEL,stroke=10); bas(c,"C'EST LE JOUR J",W,1250,66); c.save('piste21.jpg')
def scene_skieurs21():
    c=Canvas(); bg(c); tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"x 10 EUROS = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85; col=(250,200,60) if i==48 else (120,200,120)
        c.rect(x,y,x+74,y+64,col,r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs21.jpg')
def scene_achat21():
    c=Canvas(); bg(c,True); piste(c,1500)
    c.rect(200,1080,880,1260,(30,80,190),r=24,w=7*SS); c.text(540,1140,"PISTE",54,stroke=6); c.text(540,1210,"DES ABONNÉS",60,fill=YEL,stroke=6)
    c.line([(0,1430),(1080,1430)],RED,int(22*SS)); c.rect(470,1395,610,1465,RED,r=20,w=4*SS)
    bas(c,"600 EUROS",YEL,1860,80); c.save('achat21.jpg')
def scene_caisse1390():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","1390 EUROS",GRN,"1990 - 600 = 1390"); c.save('caisse1390.jpg')
def scene_ruban21():
    c=Canvas(); bg(c,True); c.line([(0,1450),(1080,1450)],RED,int(22*SS))
    S.mamie(c,300,1620); ciseaux(c,640,1430,0.7,ouvert=True)
    c.text(540,1060,"MIDI PILE",140,fill=YEL,stroke=11); bas(c,"CLIC !",W,1250,90); c.save('ruban21.jpg')
def scene_descente21():
    c=Canvas(); bg(c,True); piste(c,1380)
    cols=[RED,BLUE,VIO,ORG,GRN]; random.seed(21)
    for k in range(14):
        t=0.08+k/15; y=1400+t*480; x=540+random.uniform(-1,1)*(170+300*t)
        skieur(c,x,y,cols[k%5],0.35+t*0.5)
    c.text(540,1060,"OUVERTE !",150,fill=GRN,stroke=12); c.save('descente21.jpg')
def scene_papier21():
    c=Canvas(); bg(c,True); bdore(c,780,1640,0.8,bouton=False); bitume(c,330,1880,0.75)
    c.rect(130,1080,950,1260,W,r=30,w=7*SS); c.text(540,1140,"UN PAPIER",64,fill=K,stroke=0); c.text(540,1215,"SIGNÉ PAR LE MAIRE",50,fill=RED,stroke=0)
    c.save('papier21.jpg')
def scene_minuit21():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    papier(c,140,1160,800,560,[("À MINUIT,",66,K),("TOUTE PISTE VIDE",60,RED),("DEVIENT",60,K),("UN PARKING.",66,RED)])
    bas(c,"ET LA NUIT, ON DORT...",W,1860,58); c.save('minuit21.jpg')
def scene_vote21():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"PISTE PLEINE CETTE NUIT ?",66,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · SKI AUX LAMPES DE MAMIE",RED),("B · BONSHOMMES DE NEIGE",BLUE),("C · GRAND YÉTI SUR LA PISTE",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 56,stroke=7)
    c.save('vote21.jpg')
def scene_tague21():
    c=Canvas(); S.nuit(c) if hasattr(S,'nuit') else nroute(c); nroute(c); skieur(c,540,1640,BLUE,1.6)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI SKIE MÊME LA NUIT",W,1330,52); c.save('tague21.jpg')
SC21={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J21WANT: SC21[w]()
print('ok j21')
