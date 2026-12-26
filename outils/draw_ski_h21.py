# Scènes ski Histoire 21 (21/12 soir : aucun vote -> C le maire de la vallée conduit le bulldozer doré ; gant noir puis gant doré, « je ne suis que le chauffeur » ; il fonce sur la tour de guet, la pelle touche le coffre de glace, CRAC ; 10 secondes)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H21WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j22 import *
from draw_ski_j22 import faisceau, gant, phares_piste, LIGHT, noir, lampe
from draw_ski_j21 import bdore, piste, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, skieur, wyeti
from draw_ski_j17 import maire
from draw_ski_j14 import tour_guet
from draw_ski_j18 import coffre_glace, ICE
from draw_ski_h16 import zz
from draw_ski_h18 import nuitsol
import draw_ski as S
def gantc(c,x,y,s,col,halo=True):
    if halo: c.circ(x+10*s,y-10*s,190*s,(255,230,150),w=0)
    c.d.rounded_rectangle(P(x-55*s,y-40*s,x+55*s,y+90*s),radius=int(25*s*SS),fill=col,outline=K,width=int(4*SS))
    for k in range(4): c.d.rounded_rectangle(P(x-52*s+k*28*s,y-130*s,x-30*s+k*28*s,y-20*s),radius=int(11*s*SS),fill=col,outline=K,width=int(3*SS))
    c.d.rounded_rectangle(P(x+45*s,y-10*s,x+105*s,y+20*s),radius=int(14*s*SS),fill=col,outline=K,width=int(3*SS))
def bulle(c,l1,l2,col=K):
    c.rect(70,1060,1010,1290,W,r=36,w=7*SS); c.text(540,1130,l1,56,fill=col,stroke=0); c.text(540,1215,l2,60,fill=RED,stroke=0)
def pelle_bdore(c,x,y,s=1.0):
    bdore(c,x,y,s,bouton=True)
    c.line([(x+60*s,y-20*s),(x+230*s,y-330*s)],(90,90,95),int(22*SS*s))
    c.poly([(x+170*s,y-380*s),(x+330*s,y-420*s),(x+300*s,y-280*s),(x+200*s,y-280*s)],(230,190,60))
def scene_hook21():
    c=Canvas(); noir(c); nuitsol(c); faisceau(c,540,1900,540,1350,260); bdore(c,600,1720,1.3,bouton=True)
    c.text(470,1500,"?",160,fill=W,stroke=10)
    c.text(540,1060,"QUI EST DEDANS ?",96,fill=GOLD,stroke=10); bas(c,"ON OUVRE LA PORTE",W,1250,62); c.save('hook21.jpg')
def scene_choixC21():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · LE MAIRE",80,stroke=8); bas(c,"DE LA VALLÉE",W,1700,66); c.save('choixC21.jpg')
def scene_poignee21():
    c=Canvas(); nuitsol(c); bdore(c,700,1750,1.4,bouton=False); petit(c,300,1830,0.7,casque=True,bras=True)
    c.line([(380,1560),(560,1580)],W,int(8*SS))
    c.text(540,1060,"GRIIIINCE...",120,fill=YEL,stroke=11); c.save('poignee21.jpg')
def scene_maire21():
    c=Canvas(); c.grad(0,0,1080,1920,(90,70,20),(200,160,50))
    c.rect(120,1330,960,1920,(40,30,30),r=30,w=7*SS); maire(c,540,2350,1.25,mechant=True,plans=False)
    gantc(c,830,1700,0.9,NOIR,halo=False)
    c.text(540,1060,"LE MAIRE !",150,fill=W,stroke=12); bas(c,"AVEC UN GANT NOIR",YEL,1250,62); c.save('maire21.jpg')
def scene_mamie21():
    c=Canvas(); nuitsol(c); S.mamie(c,300,1620); bdore(c,800,1800,0.9,bouton=False)
    bulle(c,"« ALORS C'EST VOUS","LE VRAI CHEF ? »"); c.save('mamie21.jpg')
def scene_gantor21():
    c=Canvas(); c.grad(0,0,1080,1920,(20,15,30),(60,50,30)); gantc(c,300,1650,1.1,NOIR,halo=False)
    c.poly([(470,1640),(560,1640),(560,1610),(620,1660),(560,1710),(560,1680),(470,1680)],W)
    gantc(c,800,1650,1.1,GOLD)
    c.text(540,1060,"DESSOUS ?",130,fill=W,stroke=11); bas(c,"UN GANT DORÉ !",GOLD,1250,80); c.save('gantor21.jpg')
def scene_chauffeur21():
    c=Canvas(); c.grad(0,0,1080,1920,(90,70,20),(200,160,50)); maire(c,540,2350,1.25,mechant=False,plans=False)
    gantc(c,830,1700,0.9,GOLD,halo=False)
    bulle(c,"« JE NE SUIS QUE","LE CHAUFFEUR »"); c.save('chauffeur21.jpg')
def scene_tour21():
    c=Canvas(); nuitsol(c); tour_guet(c,540,1900,0.95); coffre_glace(c,540,1395,0.62,acte_in=True)
    c.text(540,1060,"NOTRE ACTE",120,fill=YEL,stroke=11); c.save('tour21.jpg')
def scene_parking21():
    c=Canvas(); c.grad(0,0,1080,1920,(110,110,120),(70,70,80))
    for k in range(6): c.rect(60+k*165,1450,80+k*165,1900,W,w=0)
    c.rect(330,1350,750,1770,(40,90,200),r=40,w=8*SS); c.text(540,1560,"P",300,fill=W,stroke=10)
    c.text(540,1060,"SANS L'ACTE...",110,fill=W,stroke=10); bas(c,"= UN PARKING",RED,1250,90); c.save('parking21.jpg')
def scene_bouton21():
    c=Canvas(); c.grad(0,0,1080,1920,(60,10,10),(140,30,30)); c.circ(540,1620,230,RED,w=10*SS); c.circ(540,1620,150,(255,90,90),w=0)
    gantc(c,700,1480,0.8,GOLD,halo=False)
    c.text(540,1060,"VROOOUM !",150,fill=YEL,stroke=12); c.save('bouton21.jpg')
def scene_fonce21():
    c=Canvas(); nuitsol(c); tour_guet(c,850,1900,0.9); coffre_glace(c,850,1330,0.55,acte_in=True)
    pelle_bdore(c,330,1800,1.0)
    for k in range(4): c.line([(60,1600+k*50),(150,1600+k*50)],W,int(6*SS))
    c.text(540,1060,"IL FONCE !",150,fill=YEL,stroke=12); c.save('fonce21.jpg')
def scene_panique21():
    c=Canvas(); nuitsol(c); wyeti(c,250,1600,0.55,yeux='closed'); zz(c,350,1580)
    S.mamie(c,620,1580)
    for k,col in enumerate((RED,BLUE,GRN)): skieur(c,850+k*60,1780-k*40,col,0.5)
    c.text(540,1060,"PANIQUE !",150,fill=RED,stroke=12); bas(c,"MAMIE EN PANTOUFLES",W,1250,52); c.save('panique21.jpg')
def scene_crac21():
    c=Canvas(); nuitsol(c); coffre_glace(c,600,1750,1.2,acte_in=True)
    for a,b in (((380,1450),(520,1600)),((520,1600),(470,1700)),((520,1600),(640,1660)),((640,1660),(700,1780))): c.line([a,b],K,int(8*SS))
    c.poly([(150,1300),(470,1350),(440,1470),(200,1460)],(230,190,60))
    c.text(540,1060,"CRAC !",200,fill=W,stroke=14); c.save('crac21.jpg')
def scene_dix21():
    c=Canvas(); c.grad(0,0,1080,1920,(20,15,30),(60,30,30)); c.circ(540,1620,260,RED,w=10*SS)
    c.text(540,1620,"10",280,fill=W,stroke=12)
    c.text(540,1060,"10 SECONDES",120,fill=YEL,stroke=11); bas(c,"AVANT LA CHUTE DE L'ACTE",W,1250,50); c.save('dix21.jpg')
def scene_vote21():
    c=Canvas(); nuitsol(c); pelle_bdore(c,540,1900,0.5)
    c.text(540,1060,"COMMENT L'ARRÊTER ?",80,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LE GRAND YÉTI S'ASSOIT",RED),("B · LA PELOTE DE MAMIE",BLUE),("C · LE BOUTON ROUGE",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 54,stroke=7)
    c.save('vote21.jpg')
def scene_like21():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE DEMAIN MIDI",54,fill=K,stroke=0)
    c.circ(540,1620,170,RED,w=8*SS); c.text(540,1620,"♥",160,fill=W,stroke=0) if False else c.text(540,1625,"LIKE",90,fill=W,stroke=6)
    c.save('like21.jpg')
def scene_tague21():
    c=Canvas(); nuitsol(c); bdore(c,540,1760,1.1,bouton=True)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI CONDUIT COMME ÇA",W,1330,54); c.save('tague21.jpg')
SC21={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H21WANT: SC21[w]()
print('ok h21')
