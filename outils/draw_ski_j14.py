# Scènes ski Jour 14 (luge-fusée du petit yéti, tour de guet, poursuite, acte déchiré en deux)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J14WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h12 import *
from draw_ski_h12 import bonhomme, lignes_mvt, coffre, congere, gaufre, RED, BLUE, VIO, wyeti, sol_nuit, bas, grotte, goudron, bg, papier, motoneige, nuit, SNOW2, tableau
import draw_ski as S
ORG=(240,140,40); GRN=(130,230,110)
def luge(c,x,y,s=1.0,feu=False):
    # skis
    for dy in (0,40*s):
        c.rect(x-230*s,y+dy,x+230*s,y+dy+18*s,(200,60,55),r=int(9*s),w=4*SS)
        c.d.arc(P(x+200*s,y+dy-40*s,x+260*s,y+dy+18*s),270,90,fill=K,width=int(5*SS))
    # plateau (porte de grange)
    c.rect(x-200*s,y-70*s,x+190*s,y-5*s,(170,110,60),r=8,w=5*SS)
    for k in range(4): c.line([(x-160*s+k*100*s,y-65*s),(x-160*s+k*100*s,y-10*s)],(120,75,40),4*SS)
    # guidon de vélo
    c.line([(x+150*s,y-70*s),(x+190*s,y-190*s)],(80,80,90),int(10*SS*s)); c.line([(x+150*s,y-200*s),(x+230*s,y-180*s)],K,int(12*SS*s))
    # fusée
    c.rect(x-330*s,y-120*s,x-180*s,y-60*s,RED,r=int(25*s),w=5*SS); c.poly([(x-180*s,y-120*s),(x-130*s,y-90*s),(x-180*s,y-60*s)],YEL,w=4*SS)
    c.line([(x-330*s,y-90*s),(x-380*s,y-110*s)],K,int(5*SS))
    if feu:
        for k,col in enumerate([(255,90,40),ORG,YEL]):
            r=(110-k*30)*s; c.poly([(x-330*s,y-120*s),(x-330*s-r*2.4,y-90*s),(x-330*s,y-60*s)],col,w=0)
def petit(c,x,y,s=0.3,casque=True,bras=False):
    wyeti(c,x,y,s,bras_haut=bras)
    if casque: c.d.chord(P(x-100*s,y-345*s,x+100*s,y-170*s),180,360,fill=(60,110,200),outline=K,width=int(4*SS))
def tour_guet(c,x,y,s=1.0):
    for sx in (-1,1): c.line([(x+sx*150*s,y),(x+sx*90*s,y-520*s)],(150,100,60),int(22*SS*s))
    for k in range(4):
        yy=y-60*s-k*120*s; c.line([(x-140*s+k*14*s,yy),(x+140*s-k*14*s,yy-60*s)],(120,80,45),int(10*SS*s))
    c.rect(x-170*s,y-640*s,x+170*s,y-520*s,(190,130,70),w=6*SS)
    for k in range(5): c.line([(x-170*s+k*85*s,y-640*s),(x-170*s+k*85*s,y-520*s)],(140,95,55),4*SS)
    c.poly([(x-200*s,y-640*s),(x,y-760*s),(x+200*s,y-640*s)],RED,w=6*SS)
def jumelles(c,x,y,s=1.0):
    for sx in (-1,1): c.circ(x+sx*45*s,y,40*s,(40,40,50),w=5*SS); c.circ(x+sx*45*s,y,22*s,(120,180,230),w=0)
    c.rect(x-15*s,y-20*s,x+15*s,y+20*s,(40,40,50),w=4*SS)
def demi(c,x,y,w,h,haut,lignes,col=(245,240,220)):
    # moitié de papier avec bord déchiré (haut=True: bord déchiré en bas)
    pts=[(x,y),(x+w,y)] if haut else [(x,y+h),(x+w,y+h)]
    zz=[]; n=10
    for k in range(n+1):
        zx=x+w-k*w/n if haut else x+k*w/n; zy=(y+h if haut else y)+(-18 if k%2 else 18)
        zz.append((zx,zy))
    poly=[(x,y),(x+w,y)]+zz if haut else [(x,y+h),(x+w,y+h)]+zz[::-1]
    c.poly(poly,col,w=6*SS)
    for i,(t,sz,cc) in enumerate(lignes): c.text(x+w//2,y+70+i*(sz+34),t,sz,fill=cc,stroke=0)
def tampon(c,x,y,s=1.0):
    c.circ(x,y,80*s,None if False else (245,240,220),w=0); c.d.ellipse(P(x-80*s,y-80*s,x+80*s,y+80*s),outline=RED,width=int(9*SS))
    c.text(x,y,"OFFICIEL",int(30*s),fill=RED,stroke=0)
def scene_hook14():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); S.montagnes(c,1150,True); congere(c,1450)
    luge(c,330,1700,0.8,feu=True); petit(c,330,1560,0.22)
    motoneige(c,800,1760,0.8)
    c.text(540,1380,"VS",150,fill=YEL,stroke=11)
    c.text(540,1090,"QUI GAGNE ?",110,fill=W,stroke=10); c.save('hook14.jpg')
def scene_patte():
    c=Canvas(); bg(c,True); petit(c,540,1640,0.55,casque=False,bras=True)
    c.text(540,1100,"MOI ! MOI !",120,fill=YEL,stroke=10); bas(c,"PERSONNE N'A VOTÉ",W,1880,60)
    c.save('patte.jpg')
def scene_caisse1975():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","1975 EUROS",GRN,"1485 + 49 SKIEURS x 10 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse1975.jpg')
def scene_lugefusee():
    c=Canvas(); bg(c,True); luge(c,580,1700,1.0)
    c.rect(110,1060,970,1250,RED,r=30,w=7*SS); c.text(540,1155,"LUGE-FUSÉE",100,fill=YEL,stroke=8)
    for i,l in enumerate(["2 SKIS + GUIDON + CASQUE","+ 1 FUSÉE = 100 EUROS"]): c.text(540,1800+i*62,l,44,fill=W,stroke=6)
    c.save('lugefusee.jpg')
def scene_tour():
    c=Canvas(); bg(c,True); tour_guet(c,330,1900,1.0); jumelles(c,800,1500,1.6)
    c.text(540,1100,"TOUR DE GUET",104,fill=YEL,stroke=9); bas(c,"150 EUROS",GRN,1700,80)
    c.text(780,1830,"ANTI-BONHOMME",40,fill=W,stroke=6); c.text(780,1885,"DE NEIGE",40,fill=W,stroke=6)
    c.save('tour.jpg')
def scene_meche():
    c=Canvas(); bg(c,True); luge(c,620,1760,0.9); petit(c,620,1630,0.24); S.mamie(c,170,1560)
    c.circ(250,1690,16,YEL,w=0); c.circ(250,1690,30,ORG,w=3*SS)
    c.text(540,1130,"3... 2... 1...",120,fill=YEL,stroke=10); c.save('meche.jpg')
def scene_pschiit():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); S.montagnes(c,1150,True); congere(c,1450)
    luge(c,720,1700,1.0,feu=True); petit(c,720,1560,0.25)
    for k in range(5): c.line([(60,1450+k*70),(260,1450+k*70)],W,9*SS)
    c.text(540,1110,"PSCHIIIT !",130,fill=YEL,stroke=11); c.save('pschiit.jpg')
def scene_poursuite():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); S.montagnes(c,1150,True); congere(c,1400)
    for x in (120,960): S.sapin(c,x,1650,0.8,True)
    motoneige(c,720,1760,0.8); bonhomme(c,660,1600,0.3,oeil=True,goud=True)
    luge(c,330,1810,0.6,feu=True); petit(c,330,1720,0.15)
    c.text(540,1100,"IL LE DOUBLE !",110,fill=YEL,stroke=10); c.save('poursuite.jpg')
def scene_tire():
    c=Canvas(); bg(c,True); petit(c,250,1640,0.4,bras=True); goudron(c,830,1850,0.6,lampe=False)
    papier(c,380,1300,320,240,[("ACTE",60,RED)])
    for x0,x1 in ((310,380),(700,770)): c.line([(x0,1420),(x1,1420)],K,10*SS)
    c.text(540,1100,"ÇA TIRE !",120,fill=YEL,stroke=10); bas(c,"CHACUN DE SON CÔTÉ",W,1250,52)
    c.save('tire.jpg')
def scene_crac():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    demi(c,120,1220,380,330,True,[("ACTE",54,RED)]); demi(c,580,1320,380,330,False,[("",10,K)])
    tampon(c,770,1500,1.0)
    for k in range(10): a=k*math.pi/5; c.line([(540+60*math.cos(a),1420+60*math.sin(a)),(540+130*math.cos(a),1420+130*math.sin(a))],YEL,8*SS)
    c.text(540,1100,"CRAC !",160,fill=YEL,stroke=11); bas(c,"DÉCHIRÉ EN DEUX",W,1830,70)
    c.save('crac.jpg')
def scene_bravo():
    c=Canvas(); bg(c,True); petit(c,540,1600,0.45,bras=True)
    demi(c,640,1150,250,200,True,[("ACTE",44,RED)])
    for x in (130,950): S.mamie(c,x,1640)
    c.text(540,1100,"BRAVO !",130,fill=YEL,stroke=10); bas(c,"LA STATION APPLAUDIT",W,1880,56)
    c.save('bravo.jpg')
def scene_moitie():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    demi(c,60,1150,440,520,True,[("LA MONTAGNE",44,K),("= FAMILLE",44,K),("YÉTI",44,K)])
    demi(c,580,1150,440,520,False,[("",10,K)]); tampon(c,800,1420,1.3)
    c.text(280,1760,"NOUS",60,fill=W,stroke=7); c.text(800,1760,"GOUDRON",60,fill=W,stroke=7)
    c.text(540,1880,"SANS TAMPON = RIEN",64,fill=YEL,stroke=8); c.save('moitie.jpg')
def scene_parking7():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"20 DÉCEMBRE",56,stroke=5); c.text(540,1215,"J - 7",130,fill=(40,40,50),stroke=0)
    bas(c,"IL FAUT L'AUTRE MOITIÉ !",YEL,1700,60); c.save('parking7.jpg')
def scene_caisse1725():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","1725 EUROS",GRN,"1975 - 100 - 150 = 1725"); c.save('caisse1725.jpg')
def scene_vote14():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",66,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · L'HÔTEL IGLOO",RED),("B · UN VRAI TÉLÉSKI",BLUE),("C · PIÈGE À GOUDRON",VIO)]):
        y=1190+i*170
        c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,54,stroke=7)
    c.save('vote14.jpg')
def scene_tague14():
    c=Canvas(); bg(c,True); luge(c,560,1800,0.9,feu=True)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI PARTIRAIT SANS CASQUE",W,1330,46); c.save('tague14.jpg')
SC14={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J14WANT: SC14[w]()
print('ok j14')
