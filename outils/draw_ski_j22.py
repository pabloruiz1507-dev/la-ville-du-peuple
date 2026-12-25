# Scènes ski Jour 22 (21/12 : aucun vote -> C petit yéti allume les phares des 11 bulldozers ; minuit piste pleine, pas de parking ; 10 projecteurs 400 € ; bulldozer doré reste, gant noir « Bitume travaille pour moi »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J22WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h20 import *
from draw_ski_h20 import lampe, noir, npiste, LN
from draw_ski_j21 import pylone, telecab, montee, bitume, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, tableau, LAINE, bdore, piste, collier, cle, skieur, GOLD, matin, route, bulldozer, voiture
from draw_ski_h18 import nuitsol
import draw_ski as S
LIGHT=(255,250,190)
def faisceau(c,x,y,tx,ty,w=90): c.poly([(x,y),(tx-w,ty),(tx+w,ty)],LIGHT,w=0)
def projo(c,x,y,s=1.0,on=True):
    c.line([(x,y),(x,y+260*s)],GRIS,int(12*SS*s)); c.rect(x-60*s,y-45*s,x+60*s,y+45*s,(60,60,70),r=int(12*s),w=4*SS)
    c.circ(x,y,32*s,LIGHT if on else (90,90,90),w=3*SS)
def gant(c,x,y,s=1.0):
    c.circ(x+10*s,y-10*s,190*s,(255,230,150),w=0)
    c.d.rounded_rectangle(P(x-55*s,y-40*s,x+55*s,y+90*s),radius=int(25*s*SS),fill=NOIR,outline=K,width=int(4*SS))
    for k in range(4): c.d.rounded_rectangle(P(x-52*s+k*28*s,y-130*s,x-30*s+k*28*s,y-20*s),radius=int(11*s*SS),fill=NOIR,outline=K,width=int(3*SS))
    c.d.rounded_rectangle(P(x+45*s,y-10*s,x+105*s,y+20*s),radius=int(14*s*SS),fill=NOIR,outline=K,width=int(3*SS))
def phares_piste(c):
    nuitsol(c); piste(c,1380)
    for k in range(5):
        x=60+k*240; faisceau(c,x,1900,540+(x-540)*0.3,1400,120)
    piste(c,1380)
    for k in range(5): bulldozer(c,60+k*240,1880,0.35)
def scene_hook22():
    c=Canvas(); noir(c); faisceau(c,640,1620,250,1300,140); bdore(c,640,1680,1.0,bouton=True)
    c.text(540,1060,"MINUIT MOINS UNE",100,fill=YEL,stroke=10); bas(c,"IL MONTE !",GOLD,1880,80); c.save('hook22.jpg')
def scene_choixC22():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · LES PHARES",76,stroke=8); bas(c,"DES 11 BULLDOZERS",W,1700,62); c.save('choixC22.jpg')
def scene_court22():
    c=Canvas(); noir(c); S.montagnes(c,1150,True)
    for k in range(4): c.line([(250,1560+k*45),(380,1560+k*45)],W,int(6*SS))
    petit(c,540,1780,0.8,casque=True,bras=True); collier(c,540,1570,0.8)
    for k in range(4): a=math.radians(40+k*30); cle(c,540+120*math.cos(a)-20,1570+120*math.sin(a)+25,0.4)
    c.text(540,1060,"IL COURT !",140,fill=YEL,stroke=11); c.save('court22.jpg')
def scene_contact22():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(50,40,80)); cle(c,380,1560,1.6)
    c.circ(700,1560,120,GRIS,w=6*SS); c.circ(700,1560,40,K,w=0)
    c.text(540,1060,"CONTACT !",140,fill=YEL,stroke=11); bas(c,"11 FOIS EN 30 SECONDES",W,1860,52); c.save('contact22.jpg')
def scene_phares22():
    c=Canvas(); phares_piste(c); c.text(540,1060,"LUMIÈRE !",150,fill=YEL,stroke=12); c.save('phares22.jpg')
def scene_pleine22():
    c=Canvas(); phares_piste(c); random.seed(22)
    for k in range(12):
        t=0.05+k/13; y=1410+t*380; x=540+random.uniform(-1,1)*(100+180*t); skieur(c,x,y,[RED,BLUE,VIO,ORG,GRN][k%5],0.3+t*0.4)
    c.text(540,1060,"MINUIT PILE",130,fill=YEL,stroke=11); bas(c,"PISTE PLEINE !",W,1260,72); c.save('pleine22.jpg')
def scene_freine22():
    c=Canvas(); nuitsol(c); bdore(c,740,1650,1.0,bouton=False); bitume(c,280,1880,0.75)
    c.rect(130,1080,950,1250,RED,r=30,w=7*SS); c.text(540,1165,"TOUT ROUGE !",90,stroke=8); c.save('freine22.jpg')
def scene_joie22():
    c=Canvas(); phares_piste(c)
    for k in range(40): random.seed(k); c.circ(random.randint(40,1040),random.randint(1300,1880),12,[RED,BLUE,YEL,GRN,VIO][k%5],w=0)
    c.rect(90,1060,990,1260,GRN,r=36,w=8*SS); c.text(540,1160,"PAS DE PARKING !",86,stroke=8); c.save('joie22.jpg')
def scene_reparti22():
    c=Canvas(); matin(c); route(c); voiture(c,820,1820,0.8)
    for i,x in enumerate((140,330)): bulldozer(c,x,1640+i*50,0.55)
    c.text(540,1060,"BITUME S'EN VA",110,fill=YEL,stroke=10); bas(c,"SANS SES BULLDOZERS",W,1250,56); c.save('reparti22.jpg')
def scene_skieurs22():
    c=Canvas(); bg(c); tableau(c,"AUJOURD'HUI","50 SKIEURS",BLUE,"x 10 EUROS = 500 EUROS")
    for i in range(50):
        x=50+(i%12)*82; y=1450+(i//12)*85; col=(250,200,60) if i==49 else (120,200,120)
        c.rect(x,y,x+74,y+64,col,r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs22.jpg')
def scene_achat22():
    c=Canvas(); bg(c,True)
    for k in range(5): projo(c,130+k*205,1480+(k%2)*60,0.9)
    c.rect(160,1070,920,1260,(30,80,190),r=24,w=7*SS); c.text(540,1130,"10 PROJECTEURS",60,stroke=6); c.text(540,1205,"400 EUROS",64,fill=YEL,stroke=6)
    c.save('achat22.jpg')
def scene_branche22():
    c=Canvas(); bg(c,True); pylone(c,820,1900,560,0.8); projo(c,820,1380,0.9)
    petit(c,560,1880,0.6,casque=True,bras=True); S.mamie(c,240,1640)
    pts=[(330,1600)]+[(330+k*40,1640+25*math.sin(k)) for k in range(1,6)]; c.line(pts,LN,int(14*SS))
    c.text(540,1060,"BRANCHÉS !",140,fill=YEL,stroke=11); bas(c,"+ LA RALLONGE DE MAMIE",W,1260,52); c.save('branche22.jpg')
def scene_caisse1490():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","1490 EUROS",GRN,"1890 - 400 = 1490"); c.save('caisse1490.jpg')
def scene_reste22():
    c=Canvas(); bg(c,True); piste(c,1500); bdore(c,560,1700,1.3,bouton=True)
    for k in range(3): c.circ(820+k*50,1520-k*60,25+k*10,(200,200,210),w=3*SS)
    c.text(540,1060,"TOUJOURS LÀ...",120,fill=GOLD,stroke=10); bas(c,"MOTEUR ALLUMÉ",W,1250,66); c.save('reste22.jpg')
def scene_porte22():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,30),(170,60,50))
    c.rect(180,1330,900,1920,GOLD,r=30,w=7*SS); c.rect(240,1380,700,1920,(40,30,30),r=20,w=5*SS)
    c.rect(700,1380,840,1920,GOLD,r=10,w=5*SS); gant(c,520,1650,1.3)
    c.text(540,1060,"MIDI PILE",140,fill=YEL,stroke=11); bas(c,"COUCOU...",W,1250,80); c.save('porte22.jpg')
def scene_voix22():
    c=Canvas(); c.grad(0,0,1080,1920,(15,10,20),(50,30,40)); gant(c,540,1650,1.6)
    c.rect(80,1060,1000,1280,W,r=30,w=7*SS); c.text(540,1130,"« BITUME TRAVAILLE",56,fill=K,stroke=0); c.text(540,1210,"POUR MOI ! »",64,fill=RED,stroke=0)
    c.save('voix22.jpg')
def scene_vote22():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,30),(170,60,50)); bdore(c,540,1880,0.6,bouton=True)
    c.text(540,1060,"QUI CONDUIT ?",100,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · GOUDRON",RED),("B · MADAME GOUDRON",BLUE),("C · LE MAIRE DE LA VALLÉE",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 54,stroke=7)
    c.save('vote22.jpg')
def scene_tague22():
    c=Canvas(); noir(c); lampe(c,540,1700,1.6,on=True)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI DORT AVEC LA LUMIÈRE",W,1330,50); c.save('tague22.jpg')
SC22={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J22WANT: SC22[w]()
print('ok j22')
