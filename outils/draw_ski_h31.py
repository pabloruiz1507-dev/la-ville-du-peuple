# Scènes ski Histoire 31 (31/12 soir, réveillon : vote A @l_agridu01 -> le grand yéti gèle les 100 mèches ; à minuit le briquet en or du maire fait pschitt ; mamie dégèle une fusée et tire un feu d'artifice vers le ciel, bonne année ; mais le maire sort une 101e fusée pas gelée qui file vers la tour de guet : coffre de glace éclate, l'acte de propriété s'envole et brûle. Vote Jour 33 : A aigle doré rattrape l'acte / B grand yéti souffle de la neige / C filet de sauvetage (construction))
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H31WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j32 import *
from draw_ski_j32 import porte, fusee, caisse_bois, SC32
from draw_ski_h26 import vent as vent26, flocons as flocons26
from draw_ski_h27 import eclairs
from draw_ski_h18 import coussin
from draw_ski_j14 import tour_guet
from draw_ski_j18 import coffre_glace, acte2, ICE
from draw_ski_j24 import aigle
import draw_ski as S
def meche_gelee(c,x,y,s=1.0):
    c.poly([(x-14*s,y),(x+14*s,y),(x,y+70*s)],ICE,w=3*SS); c.circ(x,y,16*s,(225,245,255),w=3*SS)
def fusees_gelees(c,y=1700,n=7,x0=200,dx=110,s=0.8):
    for k in range(n): fusee(c,x0+k*dx,y,s,ang=(k-n//2)*5); meche_gelee(c,x0+k*dx+(k-n//2)*1.5,y+120*s,s)
def briquet(c,x,y,s=1.0,flamme=False):
    c.rect(x-90*s,y-120*s,x+90*s,y+160*s,GOLD,r=int(20*s),w=6*SS); c.rect(x-90*s,y-170*s,x+60*s,y-110*s,GRIS,r=8,w=5*SS)
    c.circ(x+70*s,y-150*s,34*s,(110,110,120),w=5*SS)
    if flamme: c.glow(x-20*s,y-230*s,70*s,(255,190,60),230)
def fumee(c,x,y,s=1.0):
    for k,(dx,dy,r) in enumerate(((0,0,40),(40,-60,55),(-30,-130,65),(20,-210,50))): c.circ(x+dx*s,y+dy*s,r*s,(200,200,205),w=3*SS)
def larmes(c,x,y,s=1.0):
    for sx in (-1,1): c.d.ellipse(P(x+sx*40*s-12*s,y,x+sx*40*s+12*s,y+40*s),fill=(120,190,255),outline=K,width=2*SS)
def flammes(c,x,y,s=1.0):
    for k,(dx,col) in enumerate(((-80,ORG),(0,RED),(80,YEL),(-40,YEL),(40,ORG))):
        c.poly([(x+dx*s-40*s,y),(x+dx*s,y-(150+30*(k%2))*s),(x+dx*s+40*s,y)],col,w=4*SS)
def ciel_nuit(c):
    nuit(c)
def scene_hook31():
    c=Canvas(); grotte(c); porte(c,540,1900,0.9)
    for k,x in enumerate((150,930)): fusee(c,x,1720,1.0,ang=(60 if k==0 else -60))
    c.text(540,1060,"CE SOIR, MINUIT !",120,fill=GOLD,stroke=11); c.save('hook31.jpg')
def scene_penche31():
    c=Canvas(); ciel_nuit(c); wyeti(c,540,1450,1.0,bras_haut=True); caisse_bois(c,540,1920,1.0,ouverte=True)
    for k in range(7): fusee(c,330+k*70,1610-(k%2)*30,0.7,ang=(k-3)*6)
    c.text(540,1060,"23 H 00",150,fill=W,stroke=11); c.save('penche31.jpg')
def scene_souffle31():
    c=Canvas(); ciel_nuit(c); wyeti(c,250,1550,0.9); vent26(c,420,1450,n=6,long=620,dy=70,col=ICE); flocons26(c,40,seed=7,y0=1150,y1=1800)
    c.text(540,1060,"MOINS 50 DEGRÉS !",104,fill=ICE,stroke=11); c.save('souffle31.jpg')
def scene_ding31():
    c=Canvas(); ciel_nuit(c); fusees_gelees(c,1640); petit(c,900,1900,0.3)
    c.text(540,1060,"DING !",210,fill=ICE,stroke=12); bas(c,"100 MÈCHES GELÉES",W,1880,60); c.save('ding31.jpg')
def scene_choco31():
    c=Canvas(); ciel_nuit(c); wyeti(c,320,1550,0.85); S.mamie(c,800,1840); c.rect(580,1500,700,1640,(140,85,50),r=16,w=6*SS); c.circ(715,1570,40,(140,85,50),w=6*SS); vent26(c,600,1440,n=3,long=0,dy=30,col=W); c.text(640,1450,'CHOCO',40,fill=W,stroke=5)
    c.text(540,1060,"BRAVO MON GRAND !",108,fill=GOLD,stroke=11); c.save('choco31.jpg')
def scene_skieurs31():
    c=Canvas(); ciel_nuit(c); c.rect(100,1120,980,1350,W,r=40,w=7*SS); c.text(540,1190,"54 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1290,"POUR LE RÉVEILLON",56,fill=GRN,stroke=0)
    for x,y,col in ((230,1600,YEL),(850,1650,RED)): eclairs(c,x,y,40,90,col)
    c.save('skieurs31.jpg')
def scene_trio31():
    c=Canvas(); grotte(c); maire(c,540,1910,0.45,mechant=True,plans=False); bitume(c,170,1830,0.5); goudron(c,920,1900,0.4,lampe=True)
    c.text(540,1060,"23 H 59",160,fill=RED,stroke=11); c.save('trio31.jpg')
def scene_briquet31():
    c=Canvas(); grotte(c); briquet(c,540,1550,1.3)
    c.text(540,1060,"10... 9... 8...",130,fill=GOLD,stroke=11); bas(c,"LE BRIQUET EN OR",YEL,1880,60); c.save('briquet31.jpg')
def scene_pschitt31():
    c=Canvas(); grotte(c); fusee(c,540,1650,1.3,ang=0); meche_gelee(c,540,1850,1.3); fumee(c,640,1500,1.2)
    c.text(540,1060,"PSCHITT !",170,fill=W,stroke=12); c.save('pschitt31.jpg')
def scene_cent31():
    c=Canvas(); grotte(c); fusees_gelees(c,1640,8,160,110,0.75)
    for x in (260,540,820): fumee(c,x,1400,0.8)
    c.text(540,1060,"RIEN NE MARCHE !",116,fill=RED,stroke=11); c.save('cent31.jpg')
def scene_pleure31():
    c=Canvas(); grotte(c); coussin(c,540,1880,1.3); bitume(c,540,1800,0.9)
    c.text(540,1060,"PAS D'INAUGURATION !",90,fill=W,stroke=11); c.save('pleure31.jpg')
def scene_tasse31():
    c=Canvas(); ciel_nuit(c); S.mamie(c,700,1840); fusee(c,330,1500,1.1,ang=0,feu=True)
    c.text(540,1060,"VERS LE CIEL !",130,fill=GOLD,stroke=11); c.save('tasse31.jpg')
def scene_feu31():
    c=Canvas(); ciel_nuit(c)
    for x,y,col in ((200,1250,YEL),(860,1300,RED),(540,1450,GOLD),(300,1700,GRN),(800,1720,VIO)): eclairs(c,x,y,60,140,col)
    c.text(540,1060,"BONNE ANNÉE !",150,fill=GOLD,stroke=12); bas(c,"À TOUS LES SKIEURS",W,1880,60); c.save('feu31.jpg')
def scene_poche31():
    c=Canvas(); grotte(c); maire(c,700,1910,0.48,mechant=True,plans=False); fusee(c,280,1560,1.0,ang=-10); c.glow(280,1560,160,(255,220,120),120)
    c.text(540,1060,"FUSÉE NUMÉRO 101",100,fill=RED,stroke=11); c.save('poche31.jpg')
def scene_file31():
    c=Canvas(); ciel_nuit(c); tour_guet(c,820,1900,0.9); fusee(c,280,1600,1.0,ang=60,feu=True)
    vent26(c,60,1700,n=3,long=200,dy=40,col=YEL)
    c.text(540,1060,"VERS LA TOUR !",130,fill=RED,stroke=11); c.save('file31.jpg')
def scene_coffre31():
    c=Canvas(); ciel_nuit(c); tour_guet(c,540,1920,1.0); coffre_glace(c,540,1280,0.7,acte_in=True)
    c.text(540,1060,"L'ACTE EST LÀ-HAUT",100,fill=W,stroke=11); c.save('coffre31.jpg')
def scene_brule31():
    c=Canvas(); ciel_nuit(c); eclairs(c,540,1250,60,140,ICE)
    acte2(c,240,1350,600,420); flammes(c,540,1790,1.4)
    c.text(540,1060,"IL BRÛLE !",170,fill=ORG,stroke=12); c.save('brule31.jpg')
def scene_vote31():
    c=Canvas(); ciel_nuit(c); acte2(c,390,1650,300,230); flammes(c,540,1880,0.6)
    c.text(540,1060,"DEMAIN, ON FAIT QUOI ?",68,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · L'AIGLE RATTRAPE",VIO),("B · SOUFFLE DE NEIGE",ORG),("C · FILET DE SAUVETAGE",BLUE)]):
        y=1130+i*160; c.rect(40,y,1040,y+135,col,r=30,w=7*SS); c.text(540,y+68,t,52,stroke=7)
    c.save('vote31.jpg')
def scene_tague31():
    c=Canvas(); ciel_nuit(c); eclairs(c,540,1750,60,130,GOLD)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague31.jpg')
SC31H={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H31WANT: SC31H[w]()
print('ok h31')
