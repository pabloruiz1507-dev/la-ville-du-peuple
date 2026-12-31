# Scènes ski Jour 32 (31/12 midi : vote C @l_agridu01 -> PORTE BLINDÉE EN ACIER 600 EUROS devant le parking souterrain (100 boulons, 3 cadenas, code de mamie) ; le maire/Bitume/Goudron échouent ; 54 skieurs, caisse 2910 ; à midi un hélico lâche une caisse : 100 fusées dorées + carte « ce soir à minuit mon feu d'artifice ouvrira votre porte. Le maire ». Vote Histoire 31 : A grand yéti gèle les mèches / B petit yéti tourne les fusées vers le ciel / C mamie remplace les fusées par des pelotes)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J32WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h30 import *
from draw_ski_h30 import SC30, barriere, fil, coffre, grotte, ruban, maire, tunnel, eclairs, jour, nuit, bas, bg, petit, wyeti, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD, SOMBRE, ACIER, bitume, goudron, ciseaux, pelote, LAINE
from draw_ski_h22 import helico
import draw_ski as S
def porte(c,x,y,s=1.0,cad=True):  # y = bas
    c.rect(x-260*s,y-620*s,x+260*s,y,ACIER,r=int(20*s),w=9*SS)
    c.rect(x-220*s,y-580*s,x+220*s,y-40*s,(150,160,175),r=int(14*s),w=5*SS)
    for yy in range(-560,0,90):
        for xx in (-235,235): c.circ(x+xx*s,y+yy*s,12*s,(90,95,105),w=3*SS)
    c.circ(x,y-330*s,80*s,(80,85,95),w=6*SS)
    for a in range(0,360,45):
        r=math.radians(a); c.line([(x,y-330*s),(x+math.cos(r)*110*s,y-330*s+math.sin(r)*110*s)],K,int(10*SS*s))
    if cad:
        for k,yy in enumerate((-480,-180,-90)):
            cx=x+150*s; cy=y+yy*s; c.d.arc(P(cx-30*s,cy-70*s,cx+30*s,cy-5*s),180,360,fill=GRIS,width=int(10*SS*s)); c.rect(cx-40*s,cy-30*s,cx+40*s,cy+40*s,GOLD,r=8,w=4*SS)
    c.text(x,y-560*s+50*s,"ACIER",int(48*s),fill=W,stroke=5)
def fusee(c,x,y,s=1.0,ang=0,feu=False):
    a=math.radians(ang); R=lambda px,py:(x+(px*math.cos(a)-py*math.sin(a))*s,y+(px*math.sin(a)+py*math.cos(a))*s)
    c.poly([R(-28,-120),R(28,-120),R(28,90),R(-28,90)],GOLD,w=5*SS)
    c.poly([R(-28,-120),R(0,-190),R(28,-120)],RED,w=5*SS)
    c.poly([R(-28,40),R(-60,100),R(-28,90)],RED,w=4*SS); c.poly([R(28,40),R(60,100),R(28,90)],RED,w=4*SS)
    c.line([R(0,90),R(10,150),R(-5,190)],K,int(5*SS))
    if feu: c.glow(*R(-5,195),40*s,(255,200,80),200)
def caisse_bois(c,x,y,s=1.0,ouverte=False):
    c.rect(x-260*s,y-300*s,x+260*s,y,(190,140,80),r=int(10*s),w=7*SS)
    for k in range(1,4): c.line([(x-260*s,y-k*75*s),(x+260*s,y-k*75*s)],(130,90,50),int(5*SS))
    c.line([(x-260*s,y-300*s),(x+260*s,y)],(130,90,50),int(8*SS))
    if not ouverte:
        c.rect(x-25*s,y-300*s,x+25*s,y,RED,w=0); c.rect(x-260*s,y-175*s,x+260*s,y-125*s,RED,w=0)
        for sx in (-1,1): c.d.ellipse(P(x+sx*80*s-75*s,y-385*s,x+sx*80*s+75*s,y-305*s),fill=RED,outline=K,width=int(5*SS))
def tas(c,x,y,s=1.0):
    for k in range(14):
        rr=random.Random(k); c.line([(x+rr.randint(-300,300)*s,y-rr.randint(0,150)*s),(x+rr.randint(-300,300)*s,y-rr.randint(0,200)*s),(x+rr.randint(-300,300)*s,y-rr.randint(0,120)*s)],LAINE[k%len(LAINE)],int(14*SS))
def scene_hook32():
    c=Canvas(); grotte(c); porte(c,540,1900,0.95)
    for k,x in enumerate((140,940)): fusee(c,x,1720,1.0,ang=(60 if k==0 else -60),feu=True)
    c.text(540,1060,"ÇA VA EXPLOSER !",120,fill=RED,stroke=11); c.save('hook32.jpg')
def scene_tas32():
    c=Canvas(); grotte(c); tas(c,540,1880,1.3); S.mamie(c,880,1880)
    c.text(540,1060,"PLUS DE BARRIÈRE...",104,fill=W,stroke=11); bas(c,"UN TAS DE LAINE",YEL,1200,60); c.save('tas32.jpg')
def scene_epaisse32():
    c=Canvas(); bg(c,True); porte(c,540,1900,1.0,cad=False)
    c.rect(560,1150,1040,1290,W,r=30,w=7*SS); c.text(800,1220,"30 CM !",80,fill=RED,stroke=0)
    c.text(540,1060,"LA PLUS ÉPAISSE",116,fill=W,stroke=11); c.save('epaisse32.jpg')
def scene_porte32():
    c=Canvas(); bg(c,True); porte(c,640,1700,0.7,cad=False); wyeti(c,320,1900,0.6,bras_haut=True)
    c.rect(130,1130,950,1290,GOLD,r=40,w=7*SS); c.text(540,1210,"600 EUROS",90,fill=K,stroke=0)
    c.text(540,1060,"PORTE BLINDÉE",130,fill=W,stroke=11); c.save('porte32.jpg')
def scene_boum32():
    c=Canvas(); grotte(c); porte(c,540,1900,1.0,cad=False); eclairs(c,540,1880,120,260,YEL)
    c.text(540,1060,"BOUM !",200,fill=YEL,stroke=12); c.save('boum32.jpg')
def scene_boulons32():
    c=Canvas(); grotte(c); porte(c,540,1900,1.0); petit(c,140,1900,0.3)
    c.text(540,1060,"100 BOULONS",140,fill=W,stroke=11); bas(c,"3 CADENAS + CODE SECRET",YEL,1180,54); c.save('boulons32.jpg')
def scene_pasdefil32():
    c=Canvas(); grotte(c); porte(c,380,1900,0.8); maire(c,820,1910,0.42,mechant=True,plans=False); ciseaux(c,640,1350,0.8)
    c.text(540,1060,"PAS DE FIL !",150,fill=RED,stroke=11); c.save('pasdefil32.jpg')
def scene_pousse32():
    c=Canvas(); grotte(c); porte(c,540,1900,0.85); bitume(c,170,1830,0.5); goudron(c,920,1900,0.4,lampe=False)
    c.text(540,1060,"ÇA NE BOUGE PAS !",116,fill=W,stroke=11); c.save('pousse32.jpg')
def scene_bonne32():
    c=Canvas(); nuit(c); S.mamie(c,540,1760)
    for x,y,col in ((200,1300,YEL),(880,1350,RED),(700,1200,GRN)): eclairs(c,x,y,40,90,col)
    c.text(540,1060,"BONNE ANNÉE !",140,fill=GOLD,stroke=11); bas(c,"MONSIEUR LE MAIRE",W,1880,56) if False else None; c.save('bonne32.jpg')
def scene_skieurs32():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"54 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"UN DE PLUS !",60,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"MERCI POUR LE VOTE !",52,fill=K,stroke=0); c.save('skieurs32.jpg')
def scene_caisse32():
    c=Canvas(); bg(c,True); coffre(c,540,1880,0.55); c.rect(130,1150,950,1330,GOLD,r=40,w=7*SS); c.text(540,1240,"CAISSE : 2910 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"+10 PAR SKIEUR",112,fill=W,stroke=11); c.save('caisse32.jpg')
def scene_helico32():
    c=Canvas(); bg(c,True); helico(c,500,1350,0.9)
    c.text(540,1060,"À MIDI...",150,fill=W,stroke=11); bas(c,"UN HÉLICOPTÈRE !",YEL,1840,70); c.save('helico32.jpg')
def scene_caissebois32():
    c=Canvas(); bg(c,True); caisse_bois(c,540,1850,1.1)
    c.text(540,1060,"UNE CAISSE EN BOIS",100,fill=W,stroke=11); c.save('caissebois32.jpg')
def scene_fusees32():
    c=Canvas(); bg(c,True); caisse_bois(c,540,1900,1.0,ouverte=True)
    for k in range(9): fusee(c,260+k*70,1560-(k%2)*40,0.8,ang=(k-4)*6)
    petit(c,940,1900,0.28)
    c.text(540,1060,"100 FUSÉES DORÉES",104,fill=GOLD,stroke=11); c.save('fusees32.jpg')
def scene_carte32():
    c=Canvas(); bg(c,True); c.rect(110,1150,970,1620,W,r=30,w=8*SS)
    c.text(540,1230,"CE SOIR À MINUIT,",62,fill=K,stroke=0); c.text(540,1330,"MON FEU D'ARTIFICE",62,fill=RED,stroke=0); c.text(540,1430,"OUVRIRA VOTRE PORTE",60,fill=RED,stroke=0); c.text(540,1540,"SIGNÉ : LE MAIRE",52,fill=BLUE,stroke=0)
    c.text(540,1060,"UNE CARTE",140,fill=W,stroke=11); c.save('carte32.jpg')
def scene_visent32():
    c=Canvas(); grotte(c); porte(c,760,1900,0.75)
    for k in range(4): fusee(c,140+k*60,1500+k*110,0.7,ang=80)
    c.text(540,1060,"ELLES VISENT LA PORTE !",76,fill=RED,stroke=11); c.save('visent32.jpg')
def scene_vote32():
    c=Canvas(); nuit(c); porte(c,540,1920,0.4)
    c.text(540,1060,"CE SOIR, ON FAIT QUOI ?",66,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · GELER LES MÈCHES",VIO),("B · FUSÉES VERS LE CIEL",ORG),("C · DES PELOTES !",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote32.jpg')
def scene_tague32():
    c=Canvas(); nuit(c); fusee(c,540,1780,1.0,ang=0,feu=True)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague32.jpg')
SC32={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J32WANT: (SC32.get(w) or SC30.get(w) or SC31.get(w))()
print('ok j32')
