# Scènes ski Jour 20 (aucun vote -> C câble neuf 900 € + chaussette anti-ciseaux de mamie 45 € ; barrière + pancarte PARKING ouverture demain 8h ; « Ce soir, je ne viens pas seul »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J20WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h18 import *
from draw_ski_h18 import pylone, cabine, telecab, montee, bitume, voiture, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, com_card, papier, GRIS, ciseaux, coussin
from draw_ski_h17 import route, barriere
from draw_ski_j2 import tableau
import draw_ski as S
LAINE=[(230,80,120),(250,190,60),(90,170,230),(120,200,120)]
def chaussette(c,a,b,ep=34):
    # câble tricoté : bandes de laine colorées entre a et b
    n=14
    for k in range(n):
        t0=k/n; t1=(k+1)/n
        x0=a[0]+(b[0]-a[0])*t0; y0=a[1]+(b[1]-a[1])*t0; x1=a[0]+(b[0]-a[0])*t1; y1=a[1]+(b[1]-a[1])*t1
        c.line([(x0,y0),(x1,y1)],K,int((ep+8)*SS)); c.line([(x0,y0),(x1,y1)],LAINE[k%4],int(ep*SS))
def pelote(c,x,y,r,col):
    c.circ(x,y,r,col,w=5*SS)
    for k in range(3): c.d.arc(P(x-r*0.8,y-r*0.6+k*r*0.35,x+r*0.8,y+r*0.2+k*r*0.35),200,340,fill=dark(col) if 'dark' in globals() else K,width=int(3*SS))
def aiguilles(c,x,y,s=1.0):
    c.line([(x-120*s,y+80*s),(x+60*s,y-120*s)],(200,200,210),int(8*SS)); c.line([(x+120*s,y+80*s),(x-60*s,y-120*s)],(200,200,210),int(8*SS))
    c.circ(x+60*s,y-120*s,12*s,RED,w=3*SS); c.circ(x-60*s,y-120*s,12*s,RED,w=3*SS)
def camion(c,x,y,s=1.0):
    c.rect(x-300*s,y-220*s,x+120*s,y,(230,170,40),r=10,w=6*SS)
    c.rect(x+120*s,y-170*s,x+280*s,y,(200,60,55),r=14,w=6*SS); c.rect(x+150*s,y-150*s,x+250*s,y-90*s,(170,220,250),r=6,w=4*SS)
    for wx in (x-200*s,x+40*s,x+200*s): c.circ(wx,y+10*s,48*s,(40,40,45),w=5*SS); c.circ(wx,y+10*s,18*s,GRIS,w=0)
    c.text(x-90*s,y-110*s,"BITUME",int(52*s),fill=K,stroke=0)
def pancarte(c,y=1150):
    for x in (250,830): c.rect(x-18,y+200,x+18,y+520,(120,80,45),w=5*SS)
    c.rect(90,y,990,y+300,(30,80,190),r=20,w=7*SS)
    c.text(540,y+75,"PARKING",96,stroke=8); c.text(540,y+165,"DU MONT ABONNÉ",56,stroke=6)
    c.text(540,y+250,"OUVERTURE DEMAIN 8H",44,fill=YEL,stroke=5)
def scene_hook20():
    c=Canvas(); c.grad(0,0,1080,1920,(60,70,110),(140,150,190))
    c.rect(-20,1480,380,1560,(40,40,45),r=10,w=0); c.rect(700,1480,1100,1560,(40,40,45),r=10,w=0)
    for x in (380,700): c.poly([(x-30,1480),(x+30,1500),(x-30,1520),(x+30,1540),(x-30,1560)],(40,40,45),w=0)
    c.line([(380,1520),(700,1520)],(200,180,60),int(4*SS))
    c.text(540,1060,"À UN FIL...",130,fill=YEL,stroke=11); bas(c,"ET DEMAIN, DIMANCHE !",W,1760,60); c.save('hook20.jpg')
def scene_choixC20():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1330,VIO,r=30,w=7*SS); c.text(540,1240,"C · CÂBLE NEUF",72,stroke=8)
    c.text(540,1060,"CHOIX D'YVON",100,fill=YEL,stroke=10); bas(c,"PAS DE VOTE CETTE NUIT",W,1620,56); c.save('choixC20.jpg')
def scene_skieurs20():
    c=Canvas(); bg(c)
    tableau(c,"AUJOURD'HUI","48 SKIEURS",BLUE,"x 10 EUROS = 480 EUROS")
    for i in range(48):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs20.jpg')
def scene_cable20():
    c=Canvas(); bg(c,True); c.line([(0,1560),(1080,1380)],K,int(40*SS)); c.line([(0,1560),(1080,1380)],(70,70,80),int(30*SS))
    wyeti(c,840,1700,0.6,bras_haut=True)
    c.rect(160,1110,920,1250,GRN,r=30,w=7*SS); c.text(540,1180,"CÂBLE NEUF : 900 EUROS",56,stroke=7)
    bas(c,"PLUS ÉPAIS QU'UN BRAS DE YÉTI",W,1860,44); c.save('cable20.jpg')
def scene_accroche20():
    c=Canvas(); bg(c,True); pylone(c,170,1880,560,1.1); pylone(c,910,1700,420,0.9)
    c.line([(170,1300),(910,1260)],(40,40,45),int(9*SS)); petit(c,540,1760,0.5,casque=True,bras=True)
    c.text(540,1060,"ACCROCHÉ !",120,fill=YEL,stroke=10); c.save('accroche20.jpg')
def scene_tricot20():
    c=Canvas(); bg(c,True); S.mamie(c,250,1640); aiguilles(c,560,1500,1.2)
    for i,col in enumerate(LAINE): pelote(c,700+i*90,1800-(i%2)*40,55,col)
    c.text(540,1060,"MAMIE TRICOTE",110,fill=YEL,stroke=10); bas(c,"QUAND MÊME !",W,1240,66); c.save('tricot20.jpg')
def scene_chaussette20():
    c=Canvas(); bg(c,True); pylone(c,170,1880,560,1.1); pylone(c,910,1700,420,0.9)
    chaussette(c,(170,1300),(910,1260),44); ciseaux(c,600,1480,0.5,ouvert=False)
    c.rect(150,1100,930,1230,RED,r=30,w=7*SS); c.text(540,1165,"ANTI-CISEAUX",80,stroke=8)
    bas(c,"45 EUROS DE PELOTES",W,1860,58); c.save('chaussette20.jpg')
def scene_caisse1500():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","1500 EUROS",GRN,"2445 - 945 = 1500"); c.save('caisse1500.jpg')
def scene_essai20():
    c=Canvas(); bg(c,True); montee(c)
    pylone(c,120,1840,260,0.9); pylone(c,960,1290,260,0.9)
    a=(120,1580); b=(960,1030); chaussette(c,a,b,26)
    for k in range(1,5):
        t=k/5; x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t+70
        cabine(c,x,y,0.6); c.circ(x,y-5,26,W,w=3*SS); c.circ(x,y+30,32,W,w=3*SS)
    bas(c,"8 BONSHOMMES DE NEIGE",W,1860,52); c.save('essai20.jpg')
def scene_tient20():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=3)
    c.text(540,1060,"ÇA TIENT !",140,fill=GRN,stroke=12); bas(c,"DEMAIN : PAR LE CIEL",W,1240,60); c.save('tient20.jpg')
def scene_bip20():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c)
    camion(c,560,1700,1.1)
    for k in range(3): c.text(220+k*300,1300+k*30,"BIP",70,fill=YEL,stroke=8)
    c.text(540,1060,"MIDI, DANS LA VALLÉE...",72,fill=W,stroke=8); c.save('bip20.jpg')
def scene_camion20():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c); barriere(c,1750)
    camion(c,760,1500,0.6)
    c.text(540,1060,"UNE BARRIÈRE",110,fill=YEL,stroke=10); bas(c,"TOUTE NEUVE",W,1240,66); c.save('camion20.jpg')
def scene_pancarte20():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c)
    pancarte(c,1150); barriere(c,1820); c.save('pancarte20.jpg')
def scene_mot20():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    c.rect(90,1110,990,1340,(30,80,190),r=20,w=7*SS); c.text(540,1225,"PARKING · DEMAIN 8H",58,stroke=6)
    papier(c,190,1400,700,330,[("CE SOIR,",56,K),("JE NE VIENS",56,RED),("PAS SEUL.",56,RED)])
    c.text(540,1060,"EN TOUT PETIT...",90,fill=YEL,stroke=9); c.save('mot20.jpg')
def scene_j1():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=4)
    c.rect(240,1080,840,1430,W,r=30,w=7*SS); c.rect(240,1080,840,1190,(200,60,55),r=30,w=7*SS)
    c.text(540,1135,"DIMANCHE 20",56,stroke=5); c.text(540,1315,"J - 1",130,fill=(40,40,50),stroke=0)
    c.save('j1.jpg')
def scene_vote20():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"QUI GARDE CE SOIR ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · TOUS DANS LES CABINES",RED),("B · MAMIE BLOQUE LA ROUTE",BLUE),("C · LES 2 YÉTIS AU GUET",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 56,stroke=7)
    c.save('vote20.jpg')
def scene_tague20():
    c=Canvas(); bg(c,True); S.mamie(c,250,1700); aiguilles(c,620,1620,1.0); pelote(c,850,1780,60,LAINE[0])
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI TRICOTE DES CHAUSSETTES",W,1330,46); c.save('tague20.jpg')
SC20={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J20WANT: SC20[w]()
print('ok j20')
