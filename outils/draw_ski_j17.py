# Scènes ski Jour 17 (badge = maire de la vallée, il vient à midi, l'acte doit être signé par le grand yéti qui hiberne, hôtel igloo)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J17WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h15 import *
from draw_ski_h15 import nuit, sol_n, talkie, petit, bulldozer, goudron, wyeti, demi, RED, BLUE, VIO, ORG, GRN, CHOC, bas, bg, badge, neige_n, gsapin, madame, OR
from draw_ski_j2 import tableau
from draw_ski_hist10 import grotte
import draw_ski as S
NOIR=(35,35,45); PEAU=(255,214,172)
def badge_nom(c,x,y,s=1.0):
    c.glow(x,y,260*s,(255,230,120),140)
    pts=[(x+math.cos(math.pi/2+k*math.pi/5)*(250 if k%2==0 else 140)*s, y-math.sin(math.pi/2+k*math.pi/5)*(250 if k%2==0 else 140)*s) for k in range(10)]
    c.poly(pts,OR)
    c.text(x,y-30*s,"MAIRE",int(58*s),fill=K,stroke=0); c.text(x,y+30*s,"DE LA",int(40*s),fill=K,stroke=0); c.text(x,y+80*s,"VALLÉE",int(52*s),fill=K,stroke=0)
def maire(c,x,y,s=1.0,mechant=False,plans=True):
    # y = pieds
    c.rect(x-70*s,y-260*s,x-15*s,y,NOIR,r=8,w=5*SS); c.rect(x+15*s,y-260*s,x+70*s,y,NOIR,r=8,w=5*SS)
    c.rect(x-130*s,y-620*s,x+130*s,y-240*s,(60,60,75),r=int(40*s),w=6*SS)
    # écharpe tricolore
    for k,col in enumerate(((40,70,170),(250,250,250),(210,40,50))):
        o=k*34*s; c.poly([(x-130*s,y-600*s+o),(x-130*s,y-566*s+o),(x+130*s,y-306*s+o),(x+130*s,y-340*s+o)],col,w=3*SS)
    hy=y-730*s
    c.circ(x,hy,110*s,PEAU,w=6*SS)
    c.d.arc(P(x-110*s,hy-120*s,x+110*s,hy+20*s),200,340,fill=K,width=int(10*SS))  # mèche
    c.circ(x-38*s,hy-15*s,11*s,K,w=0); c.circ(x+38*s,hy-15*s,11*s,K,w=0)
    if mechant:
        c.line([(x-70*s,hy-60*s),(x-15*s,hy-35*s)],K,int(9*SS)); c.line([(x+70*s,hy-60*s),(x+15*s,hy-35*s)],K,int(9*SS))
        c.d.arc(P(x-60*s,hy+5*s,x+60*s,hy+75*s),10,170,fill=K,width=int(8*SS))
    c.d.ellipse(P(x-75*s,hy+15*s,x+75*s,hy+55*s),fill=(90,60,40),outline=K,width=int(3*SS))  # moustache
    if plans:
        c.rect(x+120*s,y-520*s,x+300*s,y-260*s,(170,210,250),r=10,w=5*SS)
        for k in range(4): c.rect(x+140*s+k*38*s,y-480*s,x+165*s+k*38*s,y-300*s,W,w=0)
def voiture(c,x,y,s=1.0):
    c.rect(x-300*s,y-170*s,x+300*s,y-40*s,NOIR,r=int(40*s),w=6*SS)
    c.poly([(x-170*s,y-170*s),(x+150*s,y-170*s),(x+100*s,y-290*s),(x-120*s,y-290*s)],NOIR,w=6*SS)
    c.poly([(x-140*s,y-180*s),(x+120*s,y-180*s),(x+85*s,y-270*s),(x-105*s,y-270*s)],(120,140,170),w=3*SS)
    for dx in (-190,190): c.circ(x+dx*s,y-30*s,60*s,(30,30,30),w=6*SS); c.circ(x+dx*s,y-30*s,25*s,(160,160,170),w=0)
    c.circ(x+285*s,y-110*s,22*s,YEL,w=3*SS)
def igloo(c,x,y,s=1.0,lum=True):
    c.d.chord(P(x-300*s,y-300*s,x+300*s,y+300*s),180,360,fill=(240,248,255),outline=K,width=int(7*SS))
    for k in range(1,4):
        yy=y-k*75*s; ww=math.sqrt(max(0,(300*s)**2-(k*75*s)**2)); c.line([(x-ww,yy),(x+ww,yy)],(170,190,220),int(4*SS))
    c.d.chord(P(x-90*s,y-130*s,x+90*s,y+130*s),180,360,fill=(255,210,120) if lum else (30,30,40),outline=K,width=int(6*SS))
    for k in range(9):
        a=math.pi+k*math.pi/8; c.circ(x+310*s*math.cos(a),y+310*s*math.sin(a),12*s,[RED,YEL,GRN,BLUE][k%4],w=2*SS)
def scene_hook17():
    c=Canvas(); nuit(c); neige_n(c,1650); badge(c,540,1500,1.6)
    c.text(540,1080,"ON L'A RETOURNÉ...",96,fill=YEL,stroke=10); bas(c,"UN NOM GRAVÉ !",W,1860,72); c.save('hook17.jpg')
def scene_choixA17():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1300,RED,r=30,w=7*SS); c.text(540,1225,"A · LE MAIRE DE LA VALLÉE",50,stroke=7)
    c.text(540,1080,"AUCUN VOTE...",90,fill=W,stroke=9); bas(c,"YVON CHOISIT A",YEL,1850,72); c.save('choixA17.jpg')
def scene_badgenom():
    c=Canvas(); nuit(c); badge_nom(c,540,1500,1.3)
    c.text(540,1080,"J'AVAIS RAISON !",100,fill=YEL,stroke=10); c.save('badgenom.jpg')
def scene_voiture17():
    c=Canvas(); bg(c,True); voiture(c,540,1750,1.3)
    c.text(540,1080,"MIDI PILE",130,fill=YEL,stroke=10); bas(c,"UNE GROSSE VOITURE NOIRE",W,1300,52); c.save('voiture17.jpg')
def scene_maire17():
    c=Canvas(); bg(c,True); maire(c,450,1900,0.95)
    c.text(540,1080,"LE MAIRE !",130,fill=RED,stroke=11); c.save('maire17.jpg')
def scene_ruban17():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,160): c.line([(x,1420),(x-60,1900)],W,8*SS)
    c.rect(0,1560,1080,1610,RED,w=4*SS); c.d.ellipse(P(470,1540,610,1630),fill=RED,outline=K,width=4*SS)
    c.rect(150,1150,930,1330,W,r=30,w=7*SS); c.text(540,1240,"3000 PLACES",96,fill=(40,40,50),stroke=0)
    c.text(540,1060,"DIMANCHE...",90,fill=YEL,stroke=9); bas(c,"JE COUPE LE RUBAN !",YEL,1800,66); c.save('ruban17.jpg')
def scene_acte17():
    c=Canvas(); bg(c,True); S.mamie(c,170,1650)
    demi(c,330,1120,620,330,True,[("ACTE DE PROPRIÉTÉ",44,RED),("LA MONTAGNE = YÉTIS",40,K)])
    demi(c,330,1450,620,330,False,[("DEPUIS 1924",44,(60,60,140)),("TAMPON OFFICIEL",40,RED)])
    c.rect(300,1415,980,1475,(250,240,170),r=6,w=3*SS); c.text(640,1445,"SCOTCH",34,fill=(150,130,60),stroke=0)
    c.text(540,1040,"RECOLLÉ !",90,fill=YEL,stroke=9); c.save('acte17.jpg')
def scene_sourire17():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,70),(120,90,110)); maire(c,540,2500,1.6,mechant=True,plans=False)
    c.text(540,1100,"PAS GENTIL...",110,fill=YEL,stroke=10); c.save('sourire17.jpg')
def scene_signature():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    c.rect(120,1150,960,1820,(250,248,235),r=10,w=6*SS)
    c.text(540,1240,"SIGNATURE DU",56,fill=K,stroke=0); c.text(540,1320,"PROPRIÉTAIRE :",56,fill=K,stroke=0)
    c.line([(220,1520),(860,1520)],K,5*SS); c.text(540,1470,"?",90,fill=RED,stroke=0)
    c.text(540,1660,"LE GRAND YÉTI",72,fill=RED,stroke=0)
    c.text(540,1060,"SANS ÇA : RIEN !",96,fill=YEL,stroke=9); c.save('signature.jpg')
def scene_grotte17():
    c=Canvas(); bg(c,True); grotte(c,540,1750,1.8)
    for k,(x,y,sz) in enumerate(((620,1500,70),(720,1400,90),(840,1290,110))): c.text(x,y,"Z",sz,fill=W,stroke=7)
    c.text(540,1080,"IL HIBERNE...",110,fill=YEL,stroke=10); bas(c,"JUSQU'AU PRINTEMPS",W,1860,60); c.save('grotte17.jpg')
def scene_ronfle17():
    c=Canvas(); bg(c,True)
    for k,x in enumerate((180,420,660,900)):
        S.sapin(c,x+(12 if k%2 else -12),1700,1.3,True)
        for j in range(3): c.line([(x-110-j*14,1450+j*30),(x-80-j*14,1450+j*30)],W,5*SS)
    c.text(540,1080,"RRRRONFL !",140,fill=YEL,stroke=11); bas(c,"LES SAPINS TREMBLENT",W,1290,56); c.save('ronfle17.jpg')
def scene_skieurs17():
    c=Canvas(); bg(c)
    tableau(c,"CE MATIN","49 SKIEURS",BLUE,"x 10 EUROS = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs17.jpg')
def scene_caisse2715():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","2715 EUROS",GRN,"2225 + 490 = 2715"); c.save('caisse2715.jpg')
def scene_igloo17():
    c=Canvas(); bg(c,True); igloo(c,540,1780,1.4)
    c.rect(200,1080,880,1240,VIO,r=30,w=7*SS); c.text(540,1160,"HÔTEL IGLOO !",76,stroke=8); c.save('igloo17.jpg')
def scene_achats17():
    c=Canvas(); bg(c,True)
    items=[("MOULE À BRIQUES","40"),("10 DUVETS","200"),("GUIRLANDES","30"),("PANNEAU","10")]
    for i,(t,p) in enumerate(items):
        y=1080+i*150; c.rect(90,y,990,y+120,W,r=20,w=6*SS); c.text(420,y+60,t,46,fill=K,stroke=0); c.text(850,y+60,p,54,fill=GRN,stroke=0)
    bas(c,"280 EUROS",GRN,1800,110); c.save('achats17.jpg')
def scene_trochaud():
    c=Canvas(); nuit(c); neige_n(c,1600); igloo(c,540,1880,1.3); petit(c,540,1880,0.45,casque=False,bras=True)
    c.text(540,1080,"1ÈRE NUIT...",110,fill=YEL,stroke=10); bas(c,"TROP CHAUD !",ORG,1290,90); c.save('trochaud.jpg')
def scene_parking4():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"DIMANCHE 20",56,stroke=5); c.text(540,1215,"J - 4",130,fill=(40,40,50),stroke=0)
    bas(c,"RÉVEILLER LE GRAND YÉTI !",YEL,1700,56); c.save('parking4.jpg')
def scene_vote17():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"COMMENT LE RÉVEILLER ?",60,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · CHOCOLAT CHAUD GÉANT",RED),("B · MAMIE CHANTE",BLUE),("C · LE PETIT YÉTI CHATOUILLE",VIO)]):
        y=1190+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>24 else 50,stroke=7)
    c.save('vote17.jpg')
def scene_idee17():
    c=Canvas(); bg(c,True); igloo(c,540,1850,0.9)
    c.text(540,1100,"DEMAIN ON",100,fill=W,stroke=9); c.text(540,1230,"CONSTRUIT QUOI ?",90,fill=YEL,stroke=9)
    bas(c,"LE + LIKÉ GAGNE",W,1400,60); c.save('idee17.jpg')
def scene_tague17():
    c=Canvas(); bg(c,True); grotte(c,540,1850,1.3); c.text(700,1560,"Z",90,fill=W,stroke=7)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI DORT COMME UN YÉTI",W,1330,48); c.save('tague17.jpg')
SC17={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J17WANT: SC17[w]()
print('ok j17')
