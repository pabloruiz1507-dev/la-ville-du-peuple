# Scènes ski HISTOIRE 17 (voiture noire = MONSIEUR BITUME patron des parkings, route achetée 1 euro, barrière dimanche ; vote comment monter)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H17WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j18 import *
from draw_ski_j18 import voiture, grotte, nuit, sol_n, petit, wyeti, bas, bg, neige_n, RED, BLUE, VIO, ORG, GRN, OR, NOIR, acte2, com_card
from draw_ski_j2 import tableau
from draw_ski_j9 import pelle
import draw_ski as S
GRIS=(130,135,145)
def bitume(c,x,y,s=1.0):
    # tout petit monsieur en costume gris sur un énorme coussin rouge
    c.d.ellipse(P(x-260*s,y-40*s,x+260*s,y+130*s),fill=(200,50,60),outline=K,width=int(6*SS))
    c.rect(x-70*s,y-200*s,x+70*s,y-10*s,GRIS,r=int(25*s),w=5*SS)
    c.poly([(x-15*s,y-195*s),(x+15*s,y-195*s),(x,y-90*s)],RED,w=3*SS)
    c.circ(x,y-260*s,62*s,(255,214,172),w=5*SS)
    c.d.chord(P(x-64*s,y-330*s,x+64*s,y-250*s),180,360,fill=(40,40,45),outline=K,width=int(4*SS))
    for sx in (-1,1): c.circ(x+sx*24*s,y-262*s,9*s,K,w=0)
    c.d.arc(P(x-30*s,y-245*s,x+30*s,y-215*s),200,340,fill=K,width=int(5*SS))
    c.line([(x-50*s,y-232*s),(x-20*s,y-238*s)],K,int(4*SS)); c.line([(x+50*s,y-232*s),(x+20*s,y-238*s)],K,int(4*SS))
def route(c,y0=1350):
    c.poly([(480,y0),(600,y0),(1000,1920),(80,1920)],(80,80,90),w=5*SS)
    for k in range(6):
        yy=y0+40+k*95; c.rect(530,yy,550,yy+50,W,w=0)
def barriere(c,y=1650):
    for x in (180,900): c.rect(x-25,y-160,x+25,y+120,(90,90,100),w=5*SS)
    c.rect(130,y-130,950,y-40,W,r=10,w=6*SS)
    for k in range(6): c.poly([(160+k*140,y-130),(230+k*140,y-130),(190+k*140,y-40),(120+k*140,y-40)],RED,w=0)
    c.rect(130,y-130,950,y-40,None,r=10,w=6*SS) if False else None
def papier(c,x,y,w,h,lignes):
    c.rect(x,y,x+w,y+h,(250,248,235),r=10,w=6*SS)
    for i,(t,sz,col) in enumerate(lignes): c.text(x+w/2,y+80+i*95,t,sz,fill=col,stroke=0)
def scene_hookh17():
    c=Canvas(); bg(c,True); voiture(c,540,1800,1.4)
    c.poly([(540+0,1800-170*1.4),(540+210,1800-170*1.4-30),(540+210,1800-60),(540,1800-40*1.4)],NOIR,w=6*SS)
    bitume(c,430,1640,0.55)
    c.text(540,1080,"LE VRAI CHEF !",120,fill=YEL,stroke=11); bas(c,"DANS LA VOITURE NOIRE",W,1260,60); c.save('hookh17.jpg')
def scene_aucun17():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1440,W,r=40,w=7*SS)
    c.text(540,1200,"COMMENTAIRES",56,fill=(60,60,80),stroke=0); c.text(540,1340,"0",150,fill=VIO,stroke=8)
    bas(c,"PERSONNE N'A OSÉ...",W,1620,60); c.save('aucun17.jpg')
def scene_toctoc():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,55),(80,80,100))
    c.rect(80,1150,1000,1850,NOIR,r=40,w=7*SS); c.rect(150,1220,930,1700,(120,140,170),r=20,w=5*SS)
    c.circ(700,1480,130,FUR,w=6*SS)
    for k in range(3): c.text(330,1300+k*130,"TOC",80,fill=YEL,stroke=8)
    c.text(540,1060,"TOC TOC TOC !",110,fill=YEL,stroke=10); c.save('toctoc.jpg')
def scene_porte17():
    c=Canvas(); bg(c,True); voiture(c,540,1800,1.4)
    c.poly([(600,1562),(860,1500),(860,1760),(600,1744)],(70,70,85),w=6*SS); c.poly([(630,1580),(830,1530),(830,1640),(630,1660)],(120,140,170),w=4*SS)
    for k in range(5): c.line([(560+k*20,1400-k*40),(600+k*30,1380-k*40)],YEL,6*SS)
    c.text(540,1080,"ELLE S'OUVRE...",110,fill=YEL,stroke=10); bas(c,"TOUTE SEULE",W,1260,60); c.save('porte17.jpg')
def scene_bitume():
    c=Canvas(); c.grad(0,0,1080,1920,(60,55,70),(120,110,130))
    c.rect(60,1120,1020,1900,(40,40,50),r=40,w=7*SS); bitume(c,540,1700,1.6)
    c.text(540,1060,"UN TOUT PETIT MONSIEUR",68,fill=YEL,stroke=8); c.save('bitume.jpg')
def scene_bitume2():
    c=Canvas(); bg(c); tableau(c,"LE PATRON DES PARKINGS","M. BITUME",GRIS,"400 PARKINGS DANS LE PAYS")
    for i in range(8):
        x=90+i*115; c.rect(x,1500,x+95,1600,(60,90,200),r=10,w=4*SS); c.text(x+47,1550,"P",60,fill=W,stroke=4)
    bitume(c,540,1830,0.6); c.save('bitume2.jpg')
def scene_sourire17():
    c=Canvas(); bg(c,True); acte2(c,100,1120,880,560,"Grand Yéti",ok=True)
    c.rect(150,1720,930,1860,GRN,r=30,w=7*SS); c.text(540,1790,"« TRÈS BIEN »",72,stroke=8)
    c.text(540,1050,"IL SOURIT...",120,fill=YEL,stroke=10); c.save('sourire17.jpg')
def scene_route17():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c)
    c.rect(560,1400,1040,1540,RED,r=20,w=6*SS); c.text(800,1470,"ROUTE PRIVÉE",48,stroke=6)
    c.text(540,1080,"LA ROUTE...",120,fill=YEL,stroke=10); bas(c,"ELLE EST À LUI",W,1800,66); c.save('route17.jpg')
def scene_contrat17():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    papier(c,100,1150,880,620,[("VENTE",70,RED),("ROUTE DU MONT ABONNÉ",44,K),("PRIX : 1 EURO",60,BLUE),("ACHETEUR :",40,K),("M. BITUME",64,GRIS)])
    c.text(540,1060,"ACHETÉE HIER",100,fill=YEL,stroke=10); c.save('contrat17.jpg')
def scene_barriere17():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c); barriere(c,1700)
    c.rect(240,1420,840,1540,W,r=20,w=6*SS); c.text(540,1480,"FERMÉ DIMANCHE",52,fill=RED,stroke=0)
    c.text(540,1080,"PLUS UN SKIEUR",100,fill=YEL,stroke=10); bas(c,"NE POURRA MONTER",W,1230,56); c.save('barriere17.jpg')
def scene_parking17():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150); c.grad(0,1350,1080,1920,(90,90,100),(70,70,80))
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],W,8*SS)
    c.rect(380,1500,700,1680,(60,90,200),r=20,w=6*SS); c.text(540,1590,"P",120,fill=W,stroke=6)
    c.text(540,1080,"SANS SKIEURS...",100,fill=YEL,stroke=10); bas(c,"= PARKING",RED,1250,80); c.save('parking17.jpg')
def scene_klaxon17():
    c=Canvas(); bg(c,True); voiture(c,700,1800,1.2)
    for k in range(3): c.text(220,1350+k*140,"TUT !",90,fill=YEL,stroke=8)
    c.text(540,1080,"ELLE REPART...",110,fill=W,stroke=10); c.save('klaxon17.jpg')
def scene_mamie17():
    c=Canvas(); bg(c,True); S.mamie(c,300,1560)
    c.rect(500,1320,1040,1620,W,r=30,w=6*SS); c.text(770,1410,"IL NOUS FAUT",50,fill=K,stroke=0); c.text(770,1520,"UN AUTRE CHEMIN",46,fill=RED,stroke=0)
    c.text(540,1080,"MAMIE A UNE IDÉE",90,fill=YEL,stroke=9); c.save('mamie17.jpg')
def scene_petit17():
    c=Canvas(); bg(c,True); petit(c,420,1640,0.75,casque=True,bras=True); pelle(c,700,1780)
    c.text(540,1080,"JE CREUSE",110,fill=YEL,stroke=10); bas(c,"SUPER VITE !",W,1230,70); c.save('petit17.jpg')
def scene_grand17():
    c=Canvas(); bg(c,True); wyeti(c,540,1560,1.3,bras_haut=True)
    c.text(540,1060,"GROS BRAS !",120,fill=YEL,stroke=10); c.save('grand17.jpg')
def scene_j3b():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150); S.sol(c,1350,True); route(c); barriere(c,1750)
    c.rect(240,980,840,1330,W,r=30,w=7*SS); c.rect(240,980,840,1090,(200,60,55),r=30,w=7*SS)
    c.text(540,1035,"DIMANCHE 20",56,stroke=5); c.text(540,1215,"J - 3",130,fill=(40,40,50),stroke=0)
    bas(c,"CAISSE : 2675 EUROS",GRN,1480,60); c.save('j3b.jpg')
def scene_vote17():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"COMMENT MONTER ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · TÉLÉCABINE",RED),("B · TUNNEL DU PETIT YÉTI",BLUE),("C · TRAÎNEAU DU GRAND YÉTI",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 56,stroke=7)
    c.save('vote17.jpg')
def scene_tague17():
    c=Canvas(); bg(c,True); voiture(c,540,1850,1.0)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI SE PERD EN VOITURE",W,1330,50); c.save('tague17.jpg')
SC17={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H17WANT: SC17[w]()
print('ok h17')
