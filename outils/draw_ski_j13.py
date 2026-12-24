# Scènes ski Jour 13 (retour après 18 jours de tempête, Gérard moniteur, coffre sous la grotte, ski cross)
# usage: python3 draw_ski_j13.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J13WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j12 import *
from draw_ski_j12 import comcard, caravane, gaufre, boule, zzz, RED, BLUE, VIO, casserole, wyeti, buvette, sol_nuit, bas, grotte, goudron, bulldozer, tableau, bg, mur_bois, plancher
from draw_ski_j9 import pelle
from draw_ski_hist11 import cave
import draw_ski as S
SNOW2=(236,243,255)
def congere(c,y):
    random.seed(3)
    c.rect(0,y,1080,1920,SNOW2,w=0)
    for i in range(9): c.circ(60+i*120,y+random.randint(-30,10),110,SNOW2,w=0)
def coffre(c,x,y,s=1.0):
    c.rect(x-200*s,y-150*s,x+200*s,y+120*s,(110,115,125),r=18,w=7*SS)
    c.rect(x-200*s,y-150*s,x+200*s,y-60*s,(140,145,155),r=18,w=7*SS)
    for xx in (x-150*s,x+150*s): c.rect(xx-14*s,y-150*s,xx+14*s,y+120*s,(80,80,90),w=4*SS)
    c.rect(x-45*s,y-60*s,x+45*s,y+30*s,(230,190,60),r=10,w=5*SS); c.d.arc(P(x-30*s,y-110*s,x+30*s,y-40*s),180,360,fill=K,width=int(9*SS))
    c.circ(x,y-15*s,10*s,K,w=0)
def scene_hook13():
    c=Canvas(); S.sky(c,(150,160,180),(220,225,235)); congere(c,1250)
    c.rect(330,1350,750,1650,(170,110,60),w=6*SS); c.rect(470,1430,610,1650,(110,65,40),w=5*SS)
    c.poly([(300,1360),(540,1170),(780,1360)],SNOW2,w=6*SS)
    c.rect(0,1600,1080,1920,SNOW2,w=0); S.flocons(c,90,5)
    c.text(540,1090,"18 JOURS",130,fill=YEL,stroke=10); bas(c,"SOUS LA NEIGE !",W,1830,80)
    c.save('hook13.jpg')
def scene_tempete():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); congere(c,1350)
    for x in (250,560,850): c.circ(x,1450,120,W,w=5*SS)
    S.flocons(c,160,8)
    c.text(540,1090,"TEMPÊTE !",120,fill=W,stroke=10); bas(c,"TOUT EST RECOUVERT",YEL,1840,64)
    c.save('tempete.jpg')
def scene_buvette13():
    c=Canvas(); mur_bois(c); plancher(c,1550)
    for i in range(8): casserole(c,150+(i%4)*240,1350+(i//4)*90,0.6)
    S.mamie(c,250,1650); wyeti(c,620,1880,0.35); wyeti(c,880,1880,0.2)
    c.text(540,1090,"COINCÉS !",120,fill=YEL,stroke=10); bas(c,"100 CASSEROLES DE CHOCOLAT",W,1870,44)
    c.save('buvette13.jpg')
def scene_voix13():
    c=Canvas(); bg(c,True); wyeti(c,540,1880,0.5,bras_haut=True)
    c.rect(110,1060,970,1260,RED,r=30,w=7*SS); c.text(540,1160,"NOUVELLE VOIX !",86,stroke=8)
    c.text(540,1350,"TU L'AIMES ?",70,fill=YEL,stroke=8)
    c.save('voix13.jpg')
def scene_commbenj13():
    c=Canvas(); bg(c,True); comcard(c,"benjamin_mrll","IL DEVIENT MONITEUR","ET ON CREUSE")
    bas(c,"A + C : ACCORDÉ !",YEL,1830,62); c.save('commbenj13.jpg')
def scene_moniteur():
    c=Canvas(); bg(c,True); goudron(c,760,1820,0.6,lampe=False); S.mamie(c,280,1560)
    c.rect(130,1060,950,1220,W,r=30,w=6*SS); c.text(540,1140,"GÉRARD MONITEUR",76,fill=RED,stroke=0)
    bas(c,"MAMIE L'A DOUBLÉ",YEL,1880,62); c.save('moniteur.jpg')
def scene_creuse13():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); congere(c,1350); grotte(c,540,1560,0.8)
    for i in range(6): pelle(c,150+i*160,1720,(-1)**i*20)
    wyeti(c,850,1880,0.2,bras_haut=True)
    c.text(540,1090,"ON CREUSE !",110,fill=YEL,stroke=10); bas(c,"20 PELLES",W,1850,70)
    c.save('creuse13.jpg')
def scene_clong():
    c=Canvas(); cave(c); c.rect(0,1500,1080,1920,(120,95,75),w=0); coffre(c,540,1700,0.7)
    for k in range(10): a=k*math.pi/5; c.line([(540+120*math.cos(a),1560+60*math.sin(a)),(540+200*math.cos(a),1560+100*math.sin(a))],YEL,8*SS)
    c.text(540,1150,"CLONG !",150,fill=YEL,stroke=11); bas(c,"À DEUX MÈTRES",W,1880,64)
    c.save('clong.jpg')
def scene_coffre13():
    c=Canvas(); cave(c); coffre(c,540,1650,1.1)
    c.rect(100,1060,980,1260,W,r=30,w=6*SS); c.text(540,1125,"PROPRIÉTÉ DE LA",56,fill=RED,stroke=0); c.text(540,1205,"FAMILLE YÉTI",70,fill=RED,stroke=0)
    bas(c,"UN COFFRE + UN CADENAS",YEL,1880,50); c.save('coffre13.jpg')
def scene_disparu():
    c=Canvas(); mur_bois(c); plancher(c,1500); bulldozer(c,540,1640,1.0)
    for i in range(7): c.d.ellipse(P(560+(i%2)*80,1880-i*55,600+(i%2)*80,1910-i*55),fill=W)
    c.text(540,1090,"PLUS DE GOUDRON !",86,fill=YEL,stroke=9); bas(c,"DES TRACES DE PEINTURE BLANCHE",W,1300,38)
    c.save('disparu.jpg')
def scene_compteur49():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"49",170,fill=W,stroke=8)
    bas(c,"REVIENS, ON A DU CHOCOLAT !",YEL,1830,46); c.save('compteur49.jpg')
def scene_caisse1630():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","1630 EUROS",(130,230,110),"1140 + 49 SKIEURS x 10 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse1630.jpg')
def drapeau(c,x,y,col):
    c.line([(x,y),(x,y-160)],(60,60,70),8*SS); c.poly([(x,y-160),(x+80,y-135),(x,y-110)],col,w=4*SS)
def tremplin(c,x,y,s=1.0):
    c.poly([(x-200*s,y),(x+150*s,y-180*s),(x+200*s,y-180*s),(x+200*s,y)],(200,150,90),w=6*SS)
    for i in range(4): c.line([(x-150*s+i*90*s,y-10*s),(x-150*s+i*90*s+60*s,y-60*s-i*30*s)],(150,100,60),4*SS)
def scene_skicross():
    c=Canvas(); bg(c,True)
    for i in range(6): drapeau(c,140+i*160,1700-(i%2)*80,RED if i%2 else BLUE)
    tremplin(c,760,1860,0.8)
    c.rect(110,1060,970,1260,RED,r=30,w=7*SS); c.text(540,1120,"C'EST A :",56,stroke=6); c.text(540,1205,"PISTE DE SKI CROSS",54,fill=YEL,stroke=6)
    c.save('skicross.jpg')
def scene_pieces13():
    c=Canvas(); bg(c,True); tremplin(c,540,1560,0.9)
    c.text(540,1100,"145 EUROS",100,fill=(130,230,110),stroke=9)
    for i,l in enumerate(["PIQUETS : 40","TREMPLIN EN PALETTES : 60","CHRONOMÈTRE : 15","BANDEROLE : 30"]):
        c.text(540,1610+i*68,l,44,fill=W,stroke=6)
    c.save('pieces13.jpg')
def scene_vol13():
    c=Canvas(); bg(c,True); tremplin(c,220,1800,0.7); caravane(c,820,1820,0.6)
    c.d.arc(P(200,1150,900,1900),190,330,fill=W,width=6*SS); S.mamie(c,520,1300)
    for i in range(4): gaufre(c,700+(i%2)*120,1830-(i//2)*60,0.7)
    c.text(540,1090,"ELLE VOLE !",110,fill=YEL,stroke=10); bas(c,"ATTERRISSAGE DANS LES GAUFRES",W,1890,40)
    c.save('vol13.jpg')
def scene_caisse1485():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","1485 EUROS",(130,230,110),"1630 - 145 = 1485")
    c.save('caisse1485.jpg')
def scene_parking8():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150)
    c.grad(0,1350,1080,1920,(90,90,100),(70,70,80)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(255,255,255),8*SS)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"20 DÉCEMBRE",56,stroke=5); c.text(540,1215,"J - 8",130,fill=(40,40,50),stroke=0)
    bas(c,"SINON : PARKING !",YEL,1700,76); c.save('parking8.jpg')
def scene_vote13():
    c=Canvas(); cave(c); coffre(c,540,1830,0.4)
    c.text(540,1080,"QUI A LA CLÉ ?",86,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · M. GOUDRON",RED),("B · LE GRAND YÉTI",BLUE),("C · GÉRARD",VIO)]):
        y=1190+i*170
        c.rect(90,y,990,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote13.jpg')
def scene_tague13():
    c=Canvas(); bg(c,True)
    for i in range(6): gaufre(c,230+i*125,1700,0.9)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI ATTERRIT DANS LES GAUFRES",W,1860,44); c.save('tague13.jpg')
SC13={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J13WANT: SC13[w]()
print('ok j13')
