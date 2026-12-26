# Scènes ski Jour 8 (bulldozer garé devant la buvette, 48 skieurs, télésiège maison, mamie suspendue).
# usage: python3 draw_ski_j8.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J8WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist06 import *
import draw_ski as S
import draw_ski_j2 as J
from draw_ski_j2 import bg, tableau
from draw_ski_j6 import etiquette
def buvette(c,x,base):
    c.rect(x,base-260,x+380,base,(140,95,60),w=6*SS)
    c.poly([(x-40,base-250),(x+190,base-360),(x+420,base-250)],(170,180,190))
    c.rect(x+40,base-200,x+200,base-100,(255,220,150),r=8,w=5*SS)
    c.rect(x+60,base-330,x+320,base-275,W,r=10,w=4*SS); c.text(x+190,base-302,"BUVETTE",34,fill=K,stroke=0)
def chaise(c,x,y,col=(60,150,90),s=1.0):
    c.rect(x-60*s,y-30*s,x+60*s,y,col,r=int(8*s),w=4*SS)
    c.rect(x-60*s,y-130*s,x-40*s,y,col,r=int(6*s),w=4*SS)
    c.line([(x-50*s,y),(x-60*s,y+70*s)],K,6*SS); c.line([(x+50*s,y),(x+60*s,y+70*s)],K,6*SS)
def echafaudage(c,x,y0,y1):
    for xx in (x-40,x+40): c.line([(xx,y0),(xx,y1)],(120,120,130),10*SS)
    yy=y0
    while yy<y1-60: c.line([(x-40,yy),(x+40,yy+60)],(150,150,160),6*SS); yy+=60
def mob(c,x,y):
    for wx in (x-90,x+90): c.circ(wx,y+60,55,(40,40,45),w=6*SS); c.circ(wx,y+60,18,(180,180,190),w=3*SS)
    c.rect(x-90,y-30,x+90,y+20,(200,60,55),r=14,w=5*SS); c.line([(x+90,y-10),(x+120,y-110)],K,8*SS); c.line([(x+90,y-110),(x+160,y-110)],K,8*SS)
    c.rect(x-80,y-70,x+10,y-40,(40,40,45),r=10,w=4*SS)
def scene_bulldo8():
    c=Canvas(); bg(c,True); buvette(c,80,1700); bulldozer(c,760,1640,1.3)
    c.text(540,1080,"CE MATIN...",80,fill=YEL,stroke=9)
    c.text(860,1300,"MOTEUR CHAUD",40,fill=(255,90,80),stroke=6)
    bas(c,"UN BULLDOZER DEVANT LA BUVETTE",W,1860,40)
    c.save('bulldo8.jpg')
def scene_tasse():
    c=Canvas(); c.grad(0,0,1080,1920,(240,190,40),(200,150,30))
    c.rect(240,1300,840,1500,(60,60,65),r=40,w=7*SS); c.rect(240,1050,340,1320,(60,60,65),r=30,w=6*SS)
    c.rect(500,1190,620,1300,W,r=14,w=5*SS); c.d.arc(P(600,1210,670,1280),-90,90,fill=K,width=6*SS)
    random.seed(8)
    for k in range(40):
        x=random.randint(260,830); y=random.randint(1310,1490); c.line([(x,y),(x+random.randint(-25,25),y+random.randint(10,30))],(240,240,245),4*SS)
    c.text(540,1100,"SUR LE SIÈGE",62,fill=W,stroke=8)
    bas(c,"UNE TASSE VIDE + DES POILS",W,1820,48)
    c.save('tasse.jpg')
def scene_vote():
    c=Canvas(); nuit(c); com7(c,"benjamin_mrll","A : LE PETIT","YÉTI CONDUIT",(60,150,90),"A-T-IL RAISON ?")
    c.save('vote.jpg')
def scene_cesoir():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    c.rect(150,1060,930,1300,(200,60,55),r=30,w=7*SS); c.text(540,1130,"CE SOIR, 20 H",76,stroke=7); c.text(540,1230,"HISTOIRE 7",66,fill=YEL,stroke=6)
    bas(c,"LA RÉPONSE",W,1840,60)
    c.save('cesoir.jpg')
def scene_compteur48():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"48",170,fill=W,stroke=8)
    c.rect(760,1040,1010,1150,(60,150,90),r=20,w=5*SS); c.text(885,1095,"+ 9",70,stroke=6)
    bas(c,"DEPUIS HIER SOIR",W,1830,60)
    c.save('compteur48.jpg')
def scene_thibau():
    c=Canvas(); c.grad(0,0,1080,1920,(120,85,60),(90,60,40))
    x=400; y=1080
    c.shadow((x+8,y+10,x+288,y+520),120,8,shape='rect',r=14); c.rect(x,y,x+280,y+510,(60,110,200),r=14)
    c.text(x+140,y+70,"2",70,stroke=5); c.circ(x+240,y+260,14,(230,230,235),w=4*SS)
    c.rect(x+15,y+380,x+265,y+460,W,r=8,w=4*SS); c.text(x+140,y+420,"thibau_d2012",30,fill=K,stroke=0)
    c.text(540,1720,"NOUVEAU CASIER",64,fill=YEL,stroke=8)
    bas(c,"BIENVENUE THIBAU",W,1840,56)
    c.save('thibau.jpg')
def scene_caisse773():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","773 EUROS",(130,230,110),"293 + 48 SKIEURS x 10 EUROS")
    for i in range(48):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse773.jpg')
def scene_guiral():
    c=Canvas(); bg(c,True); com7(c,"guiral15","UN","TÉLÉSIÈGE",(150,80,210),"2 LIKES : VOTE GAGNÉ")
    c.save('guiral.jpg')
def scene_million():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,60),(80,40,110))
    c.text(540,1100,"UN VRAI TÉLÉSIÈGE",62,fill=W,stroke=8)
    c.text(540,1300,"1 000 000",130,fill=(255,90,80),stroke=9); c.text(540,1420,"EUROS",70,fill=(255,90,80),stroke=7)
    c.line([(150,1460),(930,1240)],(255,255,255),18*SS)
    bas(c,"ALORS : TÉLÉSIÈGE MAISON",YEL,1820,54)
    c.save('million.jpg')
def scene_pieces8():
    c=Canvas(); bg(c,True)
    for k in range(3): chaise(c,150+k*130,1450,[(60,150,90),(200,60,55),(60,110,200)][k],0.8)
    c.d.ellipse(P(560,1360,760,1520),outline=K,width=10*SS); c.d.ellipse(P(590,1390,730,1490),outline=(120,120,130),width=8*SS)
    echafaudage(c,900,1280,1540)
    for i,l in enumerate(["6 CHAISES DE JARDIN : 48","200 M DE CÂBLE : 150","3 ÉCHAFAUDAGES : 210"]):
        c.text(540,1650+i*72,l,46,fill=W,stroke=6)
    c.text(540,1130,"408 EUROS",100,fill=(130,230,110),stroke=9)
    c.save('pieces8.jpg')
def scene_moteur():
    c=Canvas(); bg(c,True); mob(c,540,1500)
    c.text(540,1100,"LE MOTEUR ?",80,fill=YEL,stroke=8)
    bas(c,"LA MOBYLETTE. ENCORE ELLE.",W,1840,48)
    c.save('moteur.jpg')
def scene_telesiege():
    c=Canvas(); bg(c,True)
    echafaudage(c,160,1300,1800); echafaudage(c,920,900,1500)
    c.line([(160,1300),(920,900)],K,8*SS)
    x,y=470,1137
    c.line([(x,y),(x,y+130)],K,6*SS); chaise(c,x,y+180,(200,60,55),0.9); S.mamie(c,x+10,y+150)
    c.text(540,1780,"ÇA MONTE... DOUCEMENT",52,fill=W,stroke=7)
    bas(c,"1ER ESSAI : MAMIE",YEL,1870,44)
    c.save('telesiege.jpg')
def scene_suspendue():
    c=Canvas(); bg(c,True)
    c.line([(0,1150),(1080,1000)],K,8*SS)
    x,y=540,1075
    c.line([(x,y),(x,y+150)],K,6*SS); chaise(c,x,y+200,(200,60,55),1.0); S.mamie(c,x+10,y+170)
    c.line([(x+60,y+260),(x+140,y+420)],(200,60,55),10*SS); c.circ(x+150,y+430,25,(200,60,55),w=4*SS)
    c.rect(130,1500,500,1600,(255,90,80),r=20,w=5*SS); c.text(315,1550,"MOTEUR CALÉ",44,stroke=5)
    c.text(800,1550,"10 M",80,fill=W,stroke=8)
    bas(c,"ELLE TRICOTE",YEL,1840,64)
    c.save('suspendue.jpg')
def scene_caisse365():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","365 EUROS",(130,230,110),"773 - 408")
    c.save('caisse365.jpg')
def scene_bulldo2():
    c=Canvas(); bg(c,True)
    bulldozer(c,280,1500,0.9); bulldozer(c,620,1560,0.9)
    c.rect(170,1060,910,1170,(200,60,55),r=20,w=6*SS); c.text(540,1115,"TRAVAUX : LUNDI",64,stroke=6)
    c.text(860,1460,"+ 1 ?",80,fill=YEL,stroke=8)
    bas(c,"LE 3E EST DEVANT LA BUVETTE",W,1840,44)
    c.save('bulldo2.jpg')
def scene_vote8():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · MUR ANTI-BULLDOZER",(200,60,55)),("B · CABINE EN CADDIE",(60,110,200)),("C · TON IDÉE",(150,80,210))]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,50,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote8.jpg')
def scene_tague8():
    c=Canvas(); bg(c,True)
    c.line([(0,1450),(1080,1300)],K,6*SS)
    for k,col in enumerate([(200,60,55),(60,110,200),(60,150,90)]):
        x=200+k*340; y=1430-k*48; c.line([(x,y),(x,y+100)],K,5*SS); chaise(c,x,y+150,col,0.8)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI A PEUR DES TÉLÉSIÈGES",W,1850,50)
    c.save('tague8.jpg')
SC8={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
ALL={k[6:]:v for k,v in globals().items() if k.startswith('scene_')}
for w in J8WANT: (SC8.get(w) or ALL[w])()
print('ok j8')
