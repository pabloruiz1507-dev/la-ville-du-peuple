# Scènes ski Jour 25 (24/12 midi : aucun vote -> C la vieille sage-femme MÉMÉ FLOCON (102 ans) et son carnet des naissances : grand yéti 1/1 minuit, Gontran 2/1 midi = grand yéti plus vieux de 36 h, certificat faux, montagne sauvée ; grand sapin de Noël illuminé 300 € ; à midi un cadeau doré « ne pas ouvrir avant minuit. G. » qui fait tic-tac)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J25WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h23 import *
from draw_ski_h23 import stylo, epouv, certif, aigle, gontran, papier, couronne, jour, patinoire, bulle, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, wyeti, maire, nuitsol, FURD, tremplin
from draw_ski_j19 import cabine
from draw_ski_j2 import tableau
import draw_ski as S
VIEUX=(225,225,232)
def meme(c,x,y,s=1.0):
    wyeti(c,x,y,s,col=VIEUX)
    hy=y-230*s
    for sx in (-1,1): c.circ(x+sx*28*s,hy,24*s,(200,230,255),w=5*SS)
    c.line([(x-4*s,hy),(x+4*s,hy)],K,int(4*SS))
    c.poly([(x-140*s,y-120*s),(x+140*s,y-120*s),(x,y+60*s)],(170,60,90),w=5*SS)
    c.d.chord(P(x-100*s,hy-110*s,x+100*s,hy+20*s),180,360,fill=(170,60,90),outline=K,width=int(4*SS))
    c.line([(x+170*s,y+80*s),(x+190*s,y+240*s)],(120,80,50),int(12*SS*s)); c.d.arc(P(x+150*s,y+40*s,x+210*s,y+100*s),180,360,fill=(120,80,50),width=int(10*SS*s))
def carnet(c,x,y,s=1.0,ouvert=False):
    if not ouvert:
        c.rect(x-200*s,y-150*s,x+200*s,y+150*s,(130,50,40),r=int(18*s),w=6*SS); c.rect(x-200*s,y+120*s,x+200*s,y+150*s,(240,230,200),r=4,w=3*SS)
        c.text(x,y-40*s,"NAISSANCES",int(56*s),fill=GOLD,stroke=5); c.text(x,y+40*s,"YÉTIS",int(56*s),fill=GOLD,stroke=5)
    else:
        c.poly([(x-460*s,y-260*s),(x,y-230*s),(x,y+260*s),(x-460*s,y+230*s)],(245,235,205),w=6*SS)
        c.poly([(x+460*s,y-260*s),(x,y-230*s),(x,y+260*s),(x+460*s,y+230*s)],(245,235,205),w=6*SS)
def page(c,nom,date,heure,col,petitmot):
    c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); carnet(c,540,1520,1.0,True)
    c.text(540,1100,"CARNET DE MÉMÉ FLOCON",54,fill=W,stroke=8)
    c.text(310,1400,nom,58 if len(nom)<10 else 46,fill=col,stroke=0); c.text(310,1500,date,44,fill=K,stroke=0)
    c.text(770,1430,heure,72,fill=RED,stroke=0); c.text(770,1560,petitmot,46,fill=(90,60,40),stroke=0)
def cadeau(c,x,y,s=1.0,etiq=True):
    c.rect(x-200*s,y-300*s,x+200*s,y,GOLD,r=int(14*s),w=6*SS); c.rect(x-230*s,y-360*s,x+230*s,y-290*s,GOLD,r=int(12*s),w=6*SS)
    c.rect(x-28*s,y-360*s,x+28*s,y,RED,w=0); c.rect(x-230*s,y-345*s,x+230*s,y-305*s,RED,w=0)
    for sx in (-1,1): c.d.ellipse(P(x+sx*90*s-80*s,y-450*s,x+sx*90*s+80*s,y-370*s),fill=RED,outline=K,width=int(5*SS))
    c.circ(x,y-380*s,30*s,RED,w=5*SS)
    if etiq: c.rect(x+150*s,y-260*s,x+330*s,y-160*s,W,r=10,w=4*SS); c.text(x+240*s,y-210*s,"G.",int(54*s),fill=GOLD,stroke=0)
def grosapin(c,x,y,s=1.0):
    c.rect(x-40*s,y-90*s,x+40*s,y,(130,85,50),w=5*SS)
    for i,(w,h) in enumerate([(380,260),(300,230),(210,210),(120,180)]):
        yy=y-80*s-i*170*s; c.poly([(x-w*s,yy),(x,yy-h*s-60*s),(x+w*s,yy)],(40,140,80),w=6*SS)
    random.seed(25)
    for k in range(34):
        t=random.random(); yy=y-110*s-t*640*s; ww=(380-t*300)*s*0.85
        c.circ(x+random.uniform(-ww,ww),yy,16*s,[RED,YEL,BLUE,W,VIO][k%5],w=3*SS)
    c.poly([(x+math.cos(math.radians(a))*(70 if j%2==0 else 30)*s,y-850*s-math.sin(math.radians(a))*(70 if j%2==0 else 30)*s) for j,a in enumerate(range(90,450,36))],YEL,w=5*SS)
def scene_hook25():
    c=Canvas(); jour(c); papier(c,300,1500,0.6,-12); c.line([(170,1360),(430,1640)],RED,int(16*SS)); c.line([(430,1360),(170,1640)],RED,int(16*SS))
    meme(c,780,1700,0.6); c.text(540,1060,"CERTIFICAT TRUQUÉ",96,fill=RED,stroke=11); bas(c,"UNE MONTAGNE À SAUVER",W,1880,58); c.save('hook25.jpg')
def scene_choixC25():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · LA SAGE-FEMME",70,stroke=8); bas(c,"DES YÉTIS",W,1700,66); c.save('choixC25.jpg')
def scene_meme25():
    c=Canvas(); c.grad(0,0,1080,1920,(60,70,110),(140,150,190)); c.d.ellipse(P(-100,1250,1180,2100),fill=(70,60,60))
    meme(c,540,1640,0.95); c.text(540,1060,"MÉMÉ FLOCON",130,fill=W,stroke=11); c.rect(700,1150,1020,1290,RED,r=30,w=6*SS); c.text(860,1220,"102 ANS",58,stroke=6); c.save('meme25.jpg')
def scene_telecab25():
    c=Canvas(); jour(c); c.line([(0,1250),(1080,1550)],(60,60,70),int(8*SS)); cabine(c,540,1560,3.2)
    petit(c,450,1600,0.28,casque=False); meme(c,630,1590,0.28)
    carnet(c,540,1820,0.35); c.text(540,1060,"EN TÉLÉCABINE !",110,fill=YEL,stroke=11); c.save('telecab25.jpg')
def scene_carnet25():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); carnet(c,540,1560,1.5)
    for k in range(8): a=math.radians(k*45); c.line([(540+math.cos(a)*380,1560+math.sin(a)*300),(540+math.cos(a)*470,1560+math.sin(a)*370)],YEL,int(8*SS))
    c.text(540,1060,"TOUS LES BÉBÉS",110,fill=W,stroke=11); c.save('carnet25.jpg')
def scene_pages25():
    c=Canvas(); jour(c); maire(c,250,1860,0.7,mechant=True,plans=False); gontran(c,820,1780,0.65)
    for k in range(4): c.d.ellipse(P(940+k*25,1330+k*45,965+k*25,1370+k*45),fill=(150,200,255),outline=K,width=int(3*SS))
    c.text(540,1060,"TRÈS... LENTEMENT",104,fill=W,stroke=11); bas(c,"GONTRAN TRANSPIRE",YEL,1250,60); c.save('pages25.jpg')
def scene_naissy25():
    c=Canvas(); page(c,"GRAND YÉTI","1ER JANVIER","MINUIT",BLUE,"gros bébé calme"); c.save('naissy25.jpg')
def scene_naissg25():
    c=Canvas(); page(c,"GONTRAN","2 JANVIER","MIDI",(200,140,0),"déjà couic !"); c.save('naissg25.jpg')
def scene_h3625():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); wyeti(c,300,1700,0.6); gontran(c,800,1780,0.45)
    c.text(540,1060,"+ 36 HEURES",140,fill=YEL,stroke=12); bas(c,"LE GRAND YÉTI EST L'AÎNÉ",W,1250,52); c.save('h3625.jpg')
def scene_gagne25():
    c=Canvas(); jour(c); wyeti(c,540,1660,0.8,bras_haut=True); petit(c,220,1800,0.4,casque=False,bras=True); S.mamie(c,860,1640)
    for k in range(40): random.seed(900+k); c.circ(random.randint(30,1050),random.randint(1100,1500),10,[RED,BLUE,YEL,GRN,VIO][k%5],w=0)
    c.text(540,1060,"C'EST UN FAUX !",120,fill=RED,stroke=11); bas(c,"LA MONTAGNE EST SAUVÉE",YEL,1880,56); c.save('gagne25.jpg')
def scene_dechire25():
    c=Canvas(); bg(c,True); S.mamie(c,300,1650); papier(c,560,1450,0.4,-30); papier(c,700,1500,0.4,35)
    maire(c,880,1860,0.45,mechant=True,plans=False)
    for k in range(4): c.line([(960,1650+k*50),(1060,1650+k*50)],W,int(7*SS))
    c.text(540,1060,"CRAAAC !",150,fill=YEL,stroke=12); c.save('dechire25.jpg')
def scene_sapin25():
    c=Canvas(); nuitsol(c); grosapin(c,540,1900,1.05)
    c.rect(80,1060,560,1250,(30,80,190),r=24,w=7*SS); c.text(320,1120,"SAPIN DE NOËL",50,stroke=6); c.text(320,1200,"300 EUROS",58,fill=YEL,stroke=6); c.save('sapin25.jpg')
def scene_skieurs25():
    c=Canvas(); bg(c); tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"49 × 10 = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs25.jpg')
def scene_caisse25():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","2310 EUROS",GRN,"1820 + 490 = 2310")
    c.rect(140,1520,940,1720,W,r=30,w=7*SS); c.text(540,1580,"- SAPIN 300",54,fill=RED,stroke=0); c.text(540,1665,"RESTE 2010 EUROS",60,fill=GRN,stroke=0)
    c.save('caisse25.jpg')
def scene_cadeau25():
    c=Canvas(); jour(c); grosapin(c,250,1700,0.55); cadeau(c,680,1880,1.0)
    c.text(540,1060,"MIDI PILE",140,fill=YEL,stroke=11); bas(c,"UN CADEAU DORÉ !",GOLD,1250,70); c.save('cadeau25.jpg')
def scene_etiq25():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); c.rect(90,1120,990,1560,W,r=30,w=8*SS)
    c.text(540,1210,"NE PAS OUVRIR",76,fill=K,stroke=0); c.text(540,1320,"AVANT MINUIT",76,fill=RED,stroke=0); c.text(540,1460,"SIGNÉ : G.",70,fill=GOLD,stroke=0)
    c.text(540,1720,"TIC... TAC...",120,fill=W,stroke=11); c.save('etiq25.jpg')
def scene_vote25():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); cadeau(c,540,1900,0.35,False)
    c.text(540,1060,"ON FAIT QUOI CE SOIR ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · ON L'OUVRE TOUT DE SUITE",RED),("B · LE PETIT YÉTI REGARDE",BLUE),("C · DANS LA POUDREUSE",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,42 if len(t)>22 else 54,stroke=7)
    c.save('vote25.jpg')
def scene_like25():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE LE RÉVEILLON",54,fill=K,stroke=0)
    c.rect(130,1420,950,1600,RED,r=30,w=7*SS); c.text(540,1510,"TAGUE UN POTE",80,stroke=8); bas(c,"QUI SECOUE SES CADEAUX",VIO,1700,52); c.save('like25.jpg')
SC25={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J25WANT: SC25[w]()
print('ok j25')
