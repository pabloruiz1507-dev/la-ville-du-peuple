# Scènes ski HISTOIRE 13 (bureau de Goudron la nuit, coffre-fort à code, quelqu'un arrive)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H13WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j14 import *
from draw_ski_j14 import petit, tour_guet, jumelles, demi, tampon, luge, RED, BLUE, VIO, wyeti, bas, goudron, bg, papier, tableau, coffre, SNOW2, ORG, GRN
from draw_ski_hist04 import interieur
from draw_ski_hist11 import tasse, botte, plan_papier
import draw_ski as S
def bureau_nuit(c,lum=True):
    c.grad(0,0,1080,1920,(45,40,60),(85,70,75))
    for yy in range(0,1920,140): c.line([(0,yy),(1080,yy)],(60,55,75),4*SS)
    c.rect(0,1560,1080,1920,(110,80,60),w=5*SS)
    if lum: c.glow(540,1250,420,(255,220,150),60)
def table(c,y=1560):
    c.rect(100,y-40,980,y+10,(150,100,60),r=8,w=6*SS)
    for x in (140,940): c.rect(x-15,y+10,x+15,y+300,(120,80,45),w=5*SS)
def coffre_code(c,x,y,s=1.0):
    c.rect(x-230*s,y-260*s,x+230*s,y+230*s,(95,100,112),r=24,w=8*SS)
    c.rect(x-190*s,y-220*s,x+190*s,y+190*s,(120,125,138),r=18,w=5*SS)
    c.circ(x,y-40*s,90*s,(200,200,210),w=6*SS); c.circ(x,y-40*s,30*s,(60,60,70),w=4*SS)
    for k in range(12): a=k*math.pi/6; c.line([(x+70*s*math.cos(a),y-40*s+70*s*math.sin(a)),(x+85*s*math.cos(a),y-40*s+85*s*math.sin(a))],K,3*SS)
    c.rect(x-150*s,y+80*s,x+150*s,y+160*s,(30,40,35),r=10,w=5*SS); c.text(x,y+120*s,"_ _ _ _",48*s,fill=(120,255,140),stroke=0)
def scene_hook13():
    c=Canvas(); S.sky(c,(20,25,55),(50,60,100)); S.montagnes(c,1150,True)
    c.rect(0,1450,1080,1920,(200,210,235),w=0); S.flocons(c,60,7)
    c.rect(300,1180,780,1600,(150,120,110),w=7*SS); c.poly([(260,1190),(540,1020),(820,1190)],(90,60,60),w=7*SS)
    c.rect(380,1260,520,1380,(255,220,120),w=5*SS); c.glow(450,1320,140,(255,230,150),90)
    c.rect(560,1260,700,1380,(30,30,50),w=5*SS); c.rect(470,1450,610,1600,(90,55,40),w=5*SS)
    c.rect(330,1400,750,1445,W,r=10,w=4*SS); c.text(540,1423,"GOUDRON T.P.",34,fill=RED,stroke=0)
    bas(c,"CHEZ GOUDRON, LA NUIT",YEL,1800,62); c.save('hook13.jpg')
def scene_lumiere():
    c=Canvas(); S.sky(c,(20,25,55),(50,60,100)); S.montagnes(c,1150,True); c.rect(0,1450,1080,1920,(200,210,235),w=0)
    tour_guet(c,300,1800,0.9); S.mamie(c,300,1180)
    c.circ(880,1400,30,(255,230,120),w=4*SS); c.glow(880,1400,120,(255,230,150),120)
    c.text(760,1250,"!",150,fill=YEL,stroke=9); bas(c,"UNE LUMIÈRE DANS LA VALLÉE",W,1860,48); c.save('lumiere.jpg')
def scene_allume():
    c=Canvas(); S.sky(c,(20,25,55),(50,60,100)); c.rect(0,1450,1080,1920,(200,210,235),w=0)
    c.rect(200,1100,880,1700,(150,120,110),w=7*SS); c.rect(300,1200,780,1500,(255,220,120),w=7*SS); c.glow(540,1350,300,(255,230,150),110)
    c.line([(540,1200),(540,1500)],K,5*SS); c.line([(300,1350),(780,1350)],K,5*SS)
    bas(c,"ALLUMÉ !",YEL,1820,90); c.save('allume.jpg')
def scene_gerardcle():
    c=Canvas(); S.sky(c,(20,25,55),(50,60,100)); c.rect(0,1450,1080,1920,(200,210,235),w=0)
    goudron(c,380,1820,0.7,lampe=False)
    from draw_ski_hist06 import cle; cle(c,760,1400,1.4)
    c.rect(560,1080,1010,1240,W,r=30,w=6*SS); c.text(785,1135,"CHUT !",70,fill=RED,stroke=0); c.text(785,1200,"PAS UN MOT À TONTON",30,fill=K,stroke=0)
    bas(c,"GÉRARD A LA CLÉ",YEL,1880,60); c.save('gerardcle.jpg')
def scene_chaussettes():
    c=Canvas(); bureau_nuit(c)
    wyeti(c,190,1830,0.55); S.mamie(c,430,1640); goudron(c,670,1840,0.5,lampe=False); petit(c,900,1850,0.32,casque=False)
    c.text(540,1120,"EN CHAUSSETTES",96,fill=YEL,stroke=9); c.text(540,1240,"CHHHHUT...",60,fill=W,stroke=7); c.save('chaussettes.jpg')
def scene_tasse13():
    c=Canvas(); bureau_nuit(c); table(c); tasse(c,540,1450,1.6)
    for k in range(3): c.d.arc(P(480+k*40,1230,540+k*40,1330),200,340,fill=W,width=6*SS)
    c.text(540,1100,"PERSONNE...",100,fill=W,stroke=9); bas(c,"CHOCOLAT ENCORE CHAUD",YEL,1840,52); c.save('tasse13.jpg')
def scene_plan13():
    c=Canvas(); bureau_nuit(c)
    c.rect(120,1100,960,1700,(240,235,215),r=10,w=6*SS); c.text(540,1160,"PROJET PARKING",60,fill=RED,stroke=0)
    for k in range(4):
        for j in range(3): c.rect(170+k*120,1240+j*120,260+k*120,1330+j*120,(180,180,190),w=3*SS)
    wyeti(c,800,1640,0.38); c.line([(690,1330),(910,1650)],RED,14*SS); c.line([(910,1330),(690,1650)],RED,14*SS)
    bas(c,"VEXANT.",YEL,1820,90); c.save('plan13.jpg')
def scene_coffre13():
    c=Canvas(); bureau_nuit(c); coffre_code(c,540,1450,1.1)
    c.text(540,1100,"CODE À 4 CHIFFRES",80,fill=YEL,stroke=9); c.save('coffre13.jpg')
def scene_oreille():
    c=Canvas(); bureau_nuit(c); coffre_code(c,380,1500,0.9); petit(c,780,1760,0.4,casque=False)
    c.text(700,1150,"CRRR... CRRR...",70,fill=W,stroke=7); bas(c,"LA MOITIÉ EST LÀ !",YEL,1880,60); c.save('oreille.jpg')
def scene_zero():
    c=Canvas(); bureau_nuit(c); coffre_code(c,540,1430,0.9)
    c.rect(400,1490,680,1570,(30,40,35),w=0); c.text(540,1530,"0 0 0 0",50,fill=(255,90,80),stroke=0)
    c.text(540,1120,"RATÉ !",150,fill=RED,stroke=10); S.mamie(c,900,1700); c.save('zero.jpg')
def scene_date():
    c=Canvas(); bureau_nuit(c); goudron(c,300,1840,0.6,lampe=False)
    c.rect(500,1150,1030,1400,W,r=30,w=6*SS); c.text(765,1220,"MON ONCLE MET",44,fill=K,stroke=0); c.text(765,1280,"TOUJOURS UNE",44,fill=K,stroke=0); c.text(765,1340,"DATE IMPORTANTE",44,fill=RED,stroke=0)
    bas(c,"UNE DATE ?",YEL,1820,90); c.save('date.jpg')
def scene_indices():
    c=Canvas(); bureau_nuit(c); table(c,1700)
    # photo mariage
    c.rect(70,1180,370,1540,W,w=6*SS); c.rect(95,1205,345,1450,(150,190,230),w=3*SS)
    c.circ(180,1300,35,(240,200,170),w=4*SS); c.circ(260,1300,35,(240,200,170),w=4*SS); c.poly([(260,1335),(215,1440),(305,1440)],W,w=4*SS); c.rect(150,1335,210,1440,K,w=0)
    c.text(220,1495,"1985",48,fill=K,stroke=0)
    # forfait 2012
    c.rect(400,1250,680,1450,(255,230,90),r=12,w=6*SS); c.text(540,1310,"FORFAIT",40,fill=RED,stroke=0); c.text(540,1390,"2012",64,fill=K,stroke=0)
    # acte 1924
    demi(c,710,1180,300,360,True,[("ACTE",40,RED),("1924",60,K)])
    c.text(540,1100,"3 INDICES",100,fill=YEL,stroke=9); c.text(220,1610,"A",80,fill=RED,stroke=7); c.text(540,1610,"B",80,fill=BLUE,stroke=7); c.text(860,1610,"C",80,fill=VIO,stroke=7)
    c.save('indices.jpg')
def scene_clic():
    c=Canvas(); bureau_nuit(c,False)
    c.rect(330,1100,750,1700,(110,70,45),r=10,w=7*SS); c.circ(690,1420,22,(230,190,60),w=4*SS)
    c.glow(540,1720,300,(255,230,150),90)
    c.text(540,1250,"CLIC !",170,fill=YEL,stroke=11); bas(c,"DES PAS DANS L'ESCALIER",W,1860,50); c.save('clic.jpg')
def scene_bottes():
    c=Canvas(); bureau_nuit(c,False);     c.rect(0,1600,1080,1920,(150,110,75),w=0); c.glow(540,1700,350,(255,230,150),80)
    for x,y in ((360,1720),(700,1660)):
        c.rect(x-70,y-200,x+40,y+20,(240,140,40),r=12,w=6*SS); c.rect(x-70,y-20,x+110,y+60,(60,50,45),r=20,w=6*SS)
        c.rect(x-70,y-120,x+40,y-90,(250,230,90),w=0)
    for k in range(3): c.text(560+k*110,1180+k*60,"~",80,fill=W,stroke=6)
    c.text(400,1150,"FIOUUU...",80,fill=W,stroke=8); bas(c,"BOTTES DE CHANTIER",ORG,1880,58); c.save('bottes.jpg')
def scene_noir():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(25,25,40))
    c.rect(700,1400,940,1800,(70,80,90),r=12,w=6*SS); c.rect(680,1380,960,1430,(90,100,110),r=10,w=5*SS)
    for ex in (790,850): c.circ(ex,1360,16,W,w=3*SS); c.circ(ex+3,1362,7,K,w=0)
    for ex,ey in ((250,1500),(320,1500),(450,1560),(510,1560)): c.circ(ex,ey,14,W,w=3*SS)
    c.text(540,1130,"NOIR TOTAL",110,fill=W,stroke=9); c.save('noir.jpg')
def scene_chance():
    c=Canvas(); bureau_nuit(c,False); coffre_code(c,540,1480,1.0)
    c.text(540,1110,"1 SEULE CHANCE",100,fill=RED,stroke=10); bas(c,"QUELLE DATE ON TAPE ?",YEL,1880,60); c.save('chance.jpg')
def scene_vote13():
    c=Canvas(); bureau_nuit(c)
    c.text(540,1080,"LE CODE DU COFFRE ?",70,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · 1985 (MARIAGE)",RED),("B · 2012 (FORFAIT)",BLUE),("C · 1924 (L'ACTE)",VIO)]):
        y=1190+i*170
        c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,58,stroke=7)
    c.save('vote13.jpg')
def scene_tague13():
    c=Canvas(); bureau_nuit(c); coffre_code(c,540,1620,0.7)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI OUBLIE SES CODES",W,1330,50); c.save('tague13.jpg')
SC13={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H13WANT: SC13[w]()
print('ok h13')
