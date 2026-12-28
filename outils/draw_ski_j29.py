# Scènes ski Jour 29 (28/12 midi : vote B @l_agridu01 -> le petit yéti explore le tunnel ; kit explorateur casque-lampe + corde 200 m = 150 EUROS ; flèches « parking par ici », salle avec la Taupe 3000 pilotée par Goudron ; plan : tunnel sous le chalet raclette ; calendrier 1er janvier J-4 ; 51 skieurs, caisse 2810 ; atchoum, Goudron coupe la corde, petit yéti seul, lampe qui clignote. Vote Histoire 28 : A mamie bulldozer / B grand yéti creuse / C suivre l'odeur de raclette)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J29WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h27 import *
from draw_ski_h27 import foreuse, eclairs, porte, TERRE, SOMBRE, jour, nuit, bas, bg, petit, wyeti, mamie_cab, bulldozer, flocons, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD
from draw_ski_hist08 import goudron
from draw_ski_h18 import ciseaux
import draw_ski as S
def tunnel(c,lum=(255,240,170)):
    c.grad(0,0,1080,1920,(8,8,14),(45,36,30))
    for k in range(6): c.d.ellipse(P(540-480+k*70,1240+k*45,540+480-k*70,1910-k*20),outline=(90,75,60),width=int(6*SS))
def casque_lampe(c,x,y,s=1.0,on=True):
    if on: c.poly([(x+40*s,y-60*s),(x+520*s,y-260*s),(x+520*s,y+140*s)],(255,245,180),w=0)
    c.d.chord(P(x-120*s,y-130*s,x+120*s,y+110*s),180,360,fill=(240,190,40),outline=K,width=int(6*SS))
    c.circ(x+40*s,y-60*s,34*s,(255,250,200) if on else (110,110,90),w=4*SS)
def corde(c,x,y,s=1.0):
    for k in range(5): c.d.ellipse(P(x-150*s+k*8,y-90*s+k*6,x+150*s-k*8,y+90*s-k*6),outline=(200,150,80),width=int(14*SS*s))
def petit_lampe(c,x,y,s=0.38,on=True):
    petit(c,x,y,s,casque=False,bras=False); casque_lampe(c,x,y-300*s,s*1.1,on)
def taupe(c,x,y,s=1.0):
    c.rect(x-330*s,y-330*s,x+200*s,y,(240,140,40),r=int(40*s),w=7*SS)
    c.rect(x-300*s,y-470*s,x-80*s,y-330*s,(120,170,220),r=int(20*s),w=6*SS)
    c.circ(x+300*s,y-170*s,170*s,GRIS,w=7*SS)
    for a in range(0,360,40):
        r=math.radians(a); c.poly([(x+300*s+math.cos(r)*150*s,y-170*s+math.sin(r)*150*s),(x+300*s+math.cos(r+0.25)*230*s,y-170*s+math.sin(r+0.25)*230*s),(x+300*s+math.cos(r+0.5)*150*s,y-170*s+math.sin(r+0.5)*150*s)],(220,225,235),w=4*SS)
    for k in (-230,-20): c.circ(x+k*s,y,70*s,(50,50,60),w=6*SS)
    c.text(x-65*s,y-170*s,"3000",int(70*s),fill=W,stroke=6)
def fleche(c,x,y,s=1.0):
    c.poly([(x-120*s,y-30*s),(x+40*s,y-30*s),(x+40*s,y-70*s),(x+130*s,y),(x+40*s,y+70*s),(x+40*s,y+30*s),(x-120*s,y+30*s)],YEL,w=5*SS)
def scene_hook29():
    c=Canvas(); tunnel(c); petit_lampe(c,300,1900,0.8)
    for x in (760,860): c.circ(x,1560,22,(255,220,60),w=0); c.circ(x,1560,9,K,w=0)
    c.text(540,1060,"TOUT NOIR...",130,fill=W,stroke=11); bas(c,"SOUS LA MONTAGNE",YEL,1250,66); c.save('hook29.jpg')
def scene_choixB29():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"VOUS AVEZ VOTÉ",64,fill=(60,60,80),stroke=0)
    c.rect(80,1360,1000,1580,ORG,r=40,w=7*SS); c.text(540,1470,"B · ON EXPLORE !",80,stroke=8); bas(c,"LE TUNNEL",W,1700,80); c.save('choixB29.jpg')
def scene_kit29():
    c=Canvas(); jour(c); casque_lampe(c,330,1640,1.2,on=False); corde(c,780,1700,1.2)
    c.text(780,1700,"200 M",60,fill=W,stroke=7)
    c.text(540,1060,"ON CONSTRUIT :",120,fill=W,stroke=11); bas(c,"LE KIT D'EXPLORATEUR",YEL,1250,58); c.save('kit29.jpg')
def scene_prix29():
    c=Canvas(); jour(c); S.mamie(c,250,1650); petit_lampe(c,820,1900,0.6,on=False)
    c.line([(330,1640),(560,1720),(700,1700)],(200,150,80),int(12*SS))
    c.rect(560,1380,1020,1490,GOLD,r=30,w=6*SS); c.text(790,1435,"150 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"MAMIE TIENT",126,fill=W,stroke=11); bas(c,"LA CORDE",YEL,1250,74); c.save('prix29.jpg')
def scene_entre29():
    c=Canvas(); c.grad(0,0,1080,1920,(150,190,235),(230,240,250)); c.rect(-20,1500,1100,1940,W,r=0,w=0)
    c.d.ellipse(P(240,1250,840,1960),fill=SOMBRE,outline=K,width=int(8*SS)); petit_lampe(c,540,1920,0.75)
    c.text(540,1060,"IL ENTRE...",140,fill=W,stroke=11); c.save('entre29.jpg')
def scene_ploc29():
    c=Canvas(); tunnel(c)
    for k in range(8): x=140+k*115; y=1300+(k*97)%400; c.poly([(x,y-40),(x-22,y+10),(x+22,y+10)],(120,170,230),w=3*SS); c.circ(x,y+10,22,(120,170,230),w=3*SS)
    c.text(540,1060,"PLOC... PLOC...",120,fill=(150,200,255),stroke=11); bas(c,"ÇA SENT LA TERRE",W,1250,64); c.save('ploc29.jpg')
def scene_fleches29():
    c=Canvas(); tunnel(c); fleche(c,300,1450,1.3); fleche(c,700,1650,1.0); fleche(c,500,1830,0.8)
    c.text(540,1060,"PARKING",150,fill=YEL,stroke=12); bas(c,"PAR ICI",W,1250,90); c.save('fleches29.jpg')
def scene_salle29():
    c=Canvas(); tunnel(c); c.glow(540,1650,380,(255,230,150),110); petit_lampe(c,200,1900,0.6)
    c.text(700,1600,"150 M",90,fill=W,stroke=8)
    c.text(540,1060,"UNE GRANDE SALLE",104,fill=W,stroke=11); c.save('salle29.jpg')
def scene_taupe29():
    c=Canvas(); tunnel(c); c.glow(540,1600,420,(255,220,140),110); taupe(c,460,1850,1.0)
    c.text(540,1060,"LA TAUPE 3000",124,fill=ORG,stroke=11); bas(c,"DES DENTS QUI TOURNENT",W,1250,56); c.save('taupe29.jpg')
def scene_goudron29():
    c=Canvas(); tunnel(c); taupe(c,620,1880,0.8); goudron(c,380,1600,0.5,lampe=True)
    c.text(540,1060,"GOUDRON !",150,fill=RED,stroke=12); bas(c,"IL AVAIT DISPARU",W,1250,66); c.save('goudron29.jpg')
def scene_plan29():
    c=Canvas(); tunnel(c); c.rect(90,1320,990,1880,(240,230,200),r=20,w=7*SS)
    c.poly([(140,1600),(420,1380),(700,1600)],W,w=5*SS); S.chalet(c,420,1600,220,140)
    c.text(420,1500,"RACLETTE",34,fill=W,stroke=4)
    c.line([(140,1780),(420,1720),(940,1760)],RED,int(16*SS)); c.circ(420,1720,40,RED,w=5*SS)
    c.text(720,1840,"TUNNEL",50,fill=RED,stroke=0)
    c.text(540,1060,"SOUS LE CHALET !",110,fill=W,stroke=11); bas(c,"LE CHALET RACLETTE",YEL,1250,60); c.save('plan29.jpg')
def scene_calendrier29():
    c=Canvas(); tunnel(c); c.rect(240,1320,840,1880,W,r=24,w=7*SS); c.rect(240,1320,840,1450,RED,r=24,w=7*SS)
    c.text(540,1385,"JANVIER",70,stroke=6); c.text(540,1640,"1",260,fill=K,stroke=0)
    c.d.ellipse(P(380,1500,700,1800),outline=RED,width=int(16*SS))
    c.text(540,1060,"PLUS QUE 4 JOURS",108,fill=RED,stroke=11); c.save('calendrier29.jpg')
def scene_skieurs29():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"51 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"+1 NOUVEAU !",60,fill=GRN,stroke=0)
    c.save('skieurs29.jpg')
def scene_caisse29():
    c=Canvas(); bg(c,True); c.rect(130,1420,950,1640,GOLD,r=40,w=7*SS); c.text(540,1530,"CAISSE : 2810 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"LA CAISSE MONTE",112,fill=W,stroke=11); c.save('caisse29.jpg')
def scene_atchoum29():
    c=Canvas(); tunnel(c); petit_lampe(c,260,1900,0.75); goudron(c,800,1650,0.45,lampe=False)
    c.text(300,1380,"ATCHOUM !",80,fill=YEL,stroke=8); c.text(820,1360,"?!",110,fill=RED,stroke=9)
    c.text(540,1060,"OUPS...",150,fill=W,stroke=11); bas(c,"GOUDRON SE RETOURNE",YEL,1250,60); c.save('atchoum29.jpg')
def scene_clac29():
    c=Canvas(); c.grad(0,0,1080,1920,(80,20,20),(30,10,10))
    c.line([(-20,1650),(440,1640)],(200,150,80),int(16*SS)); c.line([(640,1640),(1100,1660)],(200,150,80),int(16*SS))
    ciseaux(c,420,1650,1.4,ouvert=False); eclairs(c,540,1650,80,170,YEL)
    c.text(540,1060,"CLAC !",180,fill=RED,stroke=12); bas(c,"LA CORDE EST COUPÉE",W,1250,62); c.save('clac29.jpg')
def scene_seul29():
    c=Canvas(); c.grad(0,0,1080,1920,(3,3,8),(15,12,12)); petit_lampe(c,540,1920,0.8,on=False)
    c.glow(570,1630,90,(255,250,200),140); c.text(860,1500,"BZZT",64,fill=YEL,stroke=7)
    c.text(540,1060,"TOUT SEUL...",136,fill=W,stroke=11); bas(c,"SA LAMPE CLIGNOTE",YEL,1250,62); c.save('seul29.jpg')
def scene_vote29():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,30),(70,60,60)); petit_lampe(c,540,1930,0.5,on=False)
    c.text(540,1060,"CE SOIR, ON FAIT QUOI ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · MAMIE EN BULLDOZER",VIO),("B · LE GRAND YÉTI CREUSE",ORG),("C · L'ODEUR DE RACLETTE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote29.jpg')
def scene_tague29():
    c=Canvas(); tunnel(c); petit_lampe(c,540,1930,0.6,on=False)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1560,GOLD,r=40,w=7*SS); c.text(540,1470,"TAGUE UN POTE !",72,fill=K,stroke=0); c.save('tague29.jpg')
SC29={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J29WANT: SC29[w]()
print('ok j29')
