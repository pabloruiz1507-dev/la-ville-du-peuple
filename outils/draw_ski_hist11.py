# Scènes ski HISTOIRE 11 (traces dans la grotte, Gérard le neveu de Goudron, plan « trésor »).
# usage: python3 draw_ski_hist11.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H11WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist10 import *
from draw_ski_hist10 import grotte, phare, mur_bois, plancher
from draw_ski_hist09 import casserole, CHOC, CHOCG, sol_nuit, goudron, bas
from draw_ski_hist04 import wyeti
from draw_ski_hist05 import bulldozer
ROUGE=(200,60,55)
def cave(c):
    c.grad(0,0,1080,1920,(25,22,30),(55,48,55))
    random.seed(11)
    for _ in range(14):
        x=random.randint(0,1080); y=random.randint(0,900); c.poly([(x-30,y),(x+30,y),(x,y+random.randint(60,140))],(70,62,70),w=0)
    c.rect(0,1700,1080,1920,(70,62,68),w=0)
def lampe_rayon(c,x,y,x2,y2):
    c.poly([(x,y),(x2-160,y2),(x2+160,y2)],(255,245,170),w=0)
def tasse(c,x,y,s=1.0):
    c.rect(x-40*s,y-40*s,x+40*s,y+40*s,W,r=10,w=4*SS); c.circ(x+50*s,y,18*s,W,w=4*SS)
def botte(c,x,y,a=0):
    c.d.ellipse(P(x-22,y-40,x+22,y+40),fill=(60,50,45))
def scene_hook11():
    c=Canvas(); nuit(c); sol_nuit(c,1450); grotte(c,540,1500,1.1)
    for i in range(6): botte(c,540+(i%2)*60-30,1880-i*70)
    c.text(540,1100,"DANS LA GROTTE...",90,fill=YEL,stroke=9); bas(c,"DES TRACES DE PAS",W,1860,60)
    c.save('hook11.jpg')
def scene_porte11():
    c=Canvas(); nuit(c); sol_nuit(c,1650); bulldozer(c,540,1700,1.2)
    c.rect(560,1300,640,1460,(20,20,30),w=4*SS)
    c.text(540,1100,"PORTE OUVERTE",100,fill=YEL,stroke=9); bas(c,"PERSONNE AU VOLANT",W,1860,60)
    c.save('porte11.jpg')
def scene_blanc11():
    c=Canvas(); mur_bois(c); plancher(c,1650)
    c.rect(200,1350,880,1680,W,r=20,w=6*SS); c.rect(330,1220,620,1350,W,r=14,w=6*SS)
    goudron(c,475,1560,0.45,lampe=False)
    c.text(540,1100,"TOUJOURS COINCÉ",90,fill=YEL,stroke=9); bas(c,"M. GOUDRON TOUT BLANC",W,1860,52)
    c.save('blanc11.jpg')
def scene_lampe11():
    c=Canvas(); nuit(c); sol_nuit(c,1700); S.mamie(c,300,1500)
    lampe_rayon(c,380,1420,850,1760)
    c.text(540,1100,"QUI CONDUISAIT ?",96,fill=YEL,stroke=9); bas(c,"MAMIE ET SA LAMPE",W,1870,56)
    c.save('lampe11.jpg')
def scene_traces11():
    c=Canvas(); bg(c,True); c.rect(0,1250,1080,1920,SNOW,w=0)
    for i in range(7): botte(c,470+(i%2)*120,1850-i*90)
    wyeti(c,860,1870,0.22)
    c.rect(150,1060,930,1200,W,r=30,w=6*SS); c.text(540,1130,"TAILLE 36",86,fill=ROUGE,stroke=0)
    bas(c,"DES BOTTES DE CHANTIER",K,1260,44); c.save('traces11.jpg')
def scene_noir11():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,10),(15,12,18)); lampe_rayon(c,540,1920,540,1250)
    c.text(540,1100,"IL FAIT NOIR",100,fill=YEL,stroke=9); c.text(540,1450,"ÇA SENT LE",60,fill=(90,60,40),stroke=4); c.text(540,1540,"CHOCOLAT",80,fill=CHOC,stroke=5)
    bas(c,"DANS LA GROTTE",W,1860,60); c.save('noir11.jpg')
def scene_tremble11():
    c=Canvas(); cave(c); wyeti(c,360,1800,0.8,yeux='closed'); goudron(c,820,1800,0.45,lampe=False)
    c.text(330,1180,"RRRONF",70,fill=W,stroke=7)
    for k in range(3): c.line([(720-k*15,1450+k*40),(700-k*15,1470+k*40)],W,5*SS); c.line([(920+k*15,1450+k*40),(940+k*15,1470+k*40)],W,5*SS)
    c.text(540,1090,"QUELQU'UN TREMBLE",80,fill=YEL,stroke=9); bas(c,"À CÔTÉ DU GRAND YÉTI",W,1870,50)
    c.save('tremble11.jpg')
def scene_gilet11():
    c=Canvas(); cave(c); goudron(c,540,1820,0.75,lampe=False); tasse(c,700,1560,1.0)
    c.text(540,1100,"GILET ORANGE",100,fill=ORANGE,stroke=9); bas(c,"UNE TASSE VIDE",W,1870,60)
    c.save('gilet11.jpg')
def scene_gerard11():
    c=Canvas(); cave(c); goudron(c,540,1820,0.7,lampe=False)
    c.rect(130,1060,950,1220,W,r=30,w=6*SS); c.text(540,1140,"GÉRARD",110,fill=ROUGE,stroke=0)
    bas(c,"LE NEVEU DE M. GOUDRON",YEL,1880,50); c.save('gerard11.jpg')
def scene_force11():
    c=Canvas(); cave(c); goudron(c,760,1820,0.6,lampe=False)
    c.rect(80,1080,1000,1360,W,r=30,w=6*SS); c.text(540,1160,"« MON ONCLE M'A FORCÉ.",52,fill=ROUGE,stroke=0)
    c.text(540,1270,"MOI, JE VEUX SKIER »",56,fill=ROUGE,stroke=0)
    c.save('force11.jpg')
def scene_pleure11():
    c=Canvas(); cave(c); S.mamie(c,300,1550); goudron(c,780,1820,0.6,lampe=False); tasse(c,640,1560,1.0)
    for k in range(4): c.circ(700+k*12,1440+k*30,10,(120,190,255),w=0)
    c.text(540,1100,"IL PLEURE DEDANS",90,fill=YEL,stroke=9); bas(c,"UN CHOCOLAT CHAUD",W,1880,56)
    c.save('pleure11.jpg')
def scene_comm11():
    c=Canvas(); bg(c,True); c.rect(80,1080,1000,1400,W,r=36,w=6*SS)
    c.text(540,1150,"@mathis74643",46,fill=(60,60,80),stroke=0); c.text(540,1250,"JE PEUX VENIR SKIER ?",50,fill=ROUGE,stroke=4); c.text(540,1330,"J'ADORE ÇA",50,fill=ROUGE,stroke=4)
    bas(c,"BIENVENUE MATHIS !",YEL,1840,70); c.save('comm11.jpg')
def plan_papier(c,cx,cy,s=1.0,croix=True):
    c.rect(cx-380*s,cy-300*s,cx+380*s,cy+300*s,(240,230,200),r=10,w=6*SS)
    c.text(cx,cy-240*s,"PARKING DU MONT ABONNÉ",int(40*s),fill=(60,60,120),stroke=0)
    for k in range(5): c.line([(cx-320*s+k*150*s,cy-180*s),(cx-320*s+k*150*s,cy+260*s)],(150,150,190),3*SS)
    grotte(c,cx+180*s,cy+180*s,0.5*s)
    if croix:
        c.line([(cx+80*s,cy-20*s),(cx+280*s,cy+180*s)],ROUGE,16*SS); c.line([(cx+280*s,cy-20*s),(cx+80*s,cy+180*s)],ROUGE,16*SS)
def scene_poche11():
    c=Canvas(); cave(c); goudron(c,300,1820,0.6,lampe=False); plan_papier(c,740,1500,0.5,croix=False)
    c.text(540,1100,"DANS SA POCHE...",96,fill=YEL,stroke=9); bas(c,"UN PLAN",W,1880,70)
    c.save('poche11.jpg')
def scene_plan11():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,30),(90,60,40)); plan_papier(c,540,1520,1.05)
    c.text(540,1100,"CROIX ROUGE",100,fill=YEL,stroke=9); c.save('plan11.jpg')
def scene_tresor11():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,30),(90,60,40)); plan_papier(c,540,1520,1.05)
    c.text(830,1350,"TRÉSOR",70,fill=ROUGE,stroke=6)
    c.text(540,1100,"UN SEUL MOT",100,fill=YEL,stroke=9); c.save('tresor11.jpg')
def scene_chuchote11():
    c=Canvas(); cave(c); goudron(c,780,1820,0.6,lampe=False)
    c.rect(60,1080,1020,1380,W,r=30,w=6*SS); c.text(540,1160,"« IL NE VEUT PAS UN PARKING.",44,fill=ROUGE,stroke=0)
    c.text(540,1280,"IL VEUT CE QU'IL Y A DESSOUS »",44,fill=ROUGE,stroke=0)
    c.save('chuchote11.jpg')
def scene_oeil11():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,10),(20,15,25))
    c.d.ellipse(P(240,1250,840,1650),fill=W,outline=K,width=8*SS); c.circ(540,1450,130,(200,40,40),w=0); c.circ(540,1450,60,K,w=0); c.circ(500,1410,25,W,w=0)
    c.text(540,1100,"IL A OUVERT UN ŒIL",84,fill=YEL,stroke=9); bas(c,"LE GRAND YÉTI...",W,1860,60)
    c.save('oeil11.jpg')
def scene_vote11():
    c=Canvas(); cave(c)
    c.text(540,1080,"ON FAIT QUOI DE GÉRARD ?",56,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · MONITEUR DE SKI",(200,60,55)),("B · ON LE REND À SON ONCLE",(60,110,200)),("C · ON CREUSE : LE TRÉSOR",(150,80,210))]):
        y=1170+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(90,y,990,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,42,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote11.jpg')
def scene_tague11():
    c=Canvas(); bg(c,True); c.rect(0,1500,1080,1920,SNOW,w=0); tasse(c,540,1680,2.0)
    for k in range(4): c.circ(520+k*14,1500+k*25,12,(120,190,255),w=0)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI PLEURE DANS SON CHOCOLAT",W,1870,44)
    c.save('tague11.jpg')
SC11={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H11WANT: SC11[w]()
