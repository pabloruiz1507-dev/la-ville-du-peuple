# Scènes ski HISTOIRE 1 (le tire-fesses démarre seul la nuit). usage: python3 draw_ski_hist01.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import draw_ski as S
from draw_ski import *
_a=sys.argv; sys.argv=_a[:2]
from draw_ski_j2 import tableau, skieur, tondeuse, bg
sys.argv=_a
W=(255,255,255); NAVY=(25,30,62); YEL=(255,214,60)
def nuit(c,snow=True):
    c.grad(0,0,1080,1920,(10,15,45),(40,50,95)); random.seed(4)
    for _ in range(90): x=random.randint(0,1080); y=random.randint(0,1000); c.circ(x,y,random.choice([2,3,4]),(255,255,230),w=0)
    c.circ(860,820,70,(250,245,210),w=0); c.circ(890,800,62,(10,15,45),w=0)
def scene_nuit_tf():
    c=Canvas(); nuit(c)
    c.poly([(0,1920),(0,1700),(1080,1080),(1080,1920)],(200,210,235))
    for i in range(5): sapin(c,60+i*80,1640-i*40,0.6,True)
    c.rect(990,1000,1020,1140,(140,90,50),r=4); tondeuse(c,880,1000)
    c.rect(120,1600,150,1760,(140,90,50),r=4)
    c.line([(135,1620),(1000,1060)],(190,150,80),9*SS)
    for k in range(3): c.text(700+k*90,1180-k*70,"VROUM",40+k*6,fill=YEL,stroke=6)
    c.text(400,1800,"3 H DU MATIN",70,fill=W,stroke=8)
    c.save('nuit_tf.jpg')
def pied(c,x,y,s=1.0,col=(150,165,200)):
    c.d.ellipse(P(x-45*s,y-80*s,x+45*s,y+80*s),fill=col)
    for k,dx in enumerate((-40,-14,12,38)): c.circ(x+dx*s,y-100*s-(8 if k in (1,2) else 0)*s,17*s,col,w=0)
def scene_empreintes():
    c=Canvas(); nuit(c); c.grad(0,1050,1080,1920,(215,225,245),(185,195,225)); c.line([(0,1050),(1080,1050)],K,LW)
    for i,(x,y) in enumerate([(250,1800),(420,1640),(560,1490),(700,1360),(800,1240),(880,1130)]):
        pied(c,x,y,1.3-i*0.13)
    c.rect(600,1700,1020,1840,NAVY,r=24,w=6*SS); c.text(810,1770,"TAILLE 58",60,fill=YEL,stroke=0)
    c.save('empreintes.jpg')
def scene_mot():
    c=Canvas(); nuit(c); sol(c,1350,True)
    sapin(c,240,1500,1.5,True)
    c.shadow((430,1080,1020,1560),130,10,shape='rect',r=10)
    c.rect(420,1060,1010,1540,(250,245,225),r=10,w=6*SS)
    for i,l in enumerate(["MERCI POUR","LE TIRE-FESSES.","JE REVIENS","DEMAIN SOIR.","AVEC MA FAMILLE."]):
        c.text(715,1130+i*80,l,44,fill=(40,40,60),stroke=0)
    c.text(715,1520,"— ?",50,fill=(200,60,55),stroke=0)
    pied(c,880,1750,0.7)
    c.save('mot.jpg')
def scene_voiture():
    c=Canvas(); nuit(c); montagnes(c,1150,True)
    c.grad(0,1350,1080,1920,(70,70,85),(50,50,62)); c.line([(0,1350),(1080,1350)],K,LW)
    for x in range(60,1080,200): c.line([(x,1420),(x-60,1900)],(230,230,230),8*SS)
    x,y=540,1560
    c.rect(x-300,y-60,x+300,y+110,(40,40,48),r=40,w=6*SS); c.poly([(x-190,y-60),(x-120,y-170),(x+130,y-170),(x+200,y-60)],(40,40,48),w=6*SS)
    c.poly([(x-160,y-70),(x-110,y-150),(x-10,y-150),(x-10,y-70)],(120,150,190),w=4*SS)
    c.poly([(x+10,y-70),(x+10,y-150),(x+120,y-150),(x+170,y-70)],(120,150,190),w=4*SS)
    for wx in (x-180,x+180): c.circ(wx,y+110,62,(25,25,30)); c.circ(wx,y+110,26,(150,150,160))
    c.circ(x+290,y,26,(255,240,150),w=4*SS); c.glow(x+300,y,90,(255,240,150),90)
    c.rect(x-110,y+30,x+110,y+80,W,r=8,w=4*SS); c.text(x,y+55,"GOUDRON",34,fill=K,stroke=0)
    panneau(c,190,1030,700,170,"M. GOUDRON ?",64,col=(220,60,50))
    c.save('voiture.jpg')
def scene_skieurs():
    n=os.environ.get('SKIEURS','7'); h=os.environ.get('HIER','4')
    c=Canvas(); bg(c)
    tableau(c,"SKIEURS AU MONT ABONNÉ",n,(130,230,110),"CE MATIN : "+h)
    cols=[(200,60,55),(60,110,200),(60,150,90),(230,140,40),(150,80,210),(240,200,60),(80,200,210)]
    for i in range(int(n)): skieur(c,110+i*(860/max(1,int(n)-1)),1600+(i%2)*60,cols[i%7],0.85)
    c.save('skieurs.jpg')
def scene_enquete():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"QUI EST-CE ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("UN VRAI YÉTI ?",(60,110,200)),("M. GOUDRON DÉGUISÉ ?",(200,60,55)),("QUELQU'UN D'AUTRE ?",(150,80,210))]):
        y=1200+i*220; x=110+(i%2)*60
        c.shadow((x+10,y+12,x+810,y+172),120,8,shape='rect',r=30)
        c.rect(x,y,x+800,y+160,col,r=30,w=7*SS); c.text(x+400,y+80,t,56 if len(t)<16 else 46,stroke=7)
    c.save('enquete.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and v.__module__==__name__}
for w in sys.argv[2:]: SC[w]()
print('ok hist01')
