# Scènes ski HISTOIRE 6 (hangar Goudron, 3 bulldozers, clés cachées, bulldozer qui monte sans clé).
# usage: python3 draw_ski_hist06.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H6WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j7 import *
import draw_ski as S
def hangar_fond(c):
    c.grad(0,0,1080,1920,(60,62,75),(35,36,45))
    for k in range(7): c.line([(k*180,950),(k*180,1920)],(75,78,92),6*SS)
    c.rect(0,1700,1080,1920,(80,80,88),w=0)
    c.glow(540,1000,260,(255,240,180),90)
def cle(c,x,y,s=1.0,col=(240,200,60)):
    c.circ(x,y,40*s,col,w=5*SS); c.circ(x,y,14*s,(60,62,75),w=3*SS)
    c.rect(x+35*s,y-10*s,x+170*s,y+10*s,col,r=4,w=4*SS)
    for k in range(2): c.rect(x+120*s+k*30*s,y+8*s,x+138*s+k*30*s,y+40*s,col,r=2,w=3*SS)
def scene_hook6():
    c=Canvas(); hangar_fond(c)
    for x,y,s in [(250,1500,0.85),(560,1640,1.0),(860,1500,0.8)]: bulldozer(c,x,y,s)
    c.text(540,1100,"3 BULLDOZERS",90,fill=YEL,stroke=9)
    c.text(540,1830,"QUI DORT DEDANS ?",70,fill=W,stroke=8)
    c.save('hook6.jpg')
def scene_compteur39():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"39",170,fill=W,stroke=8)
    c.rect(760,1030,1010,1140,(60,170,90),r=20,w=5*SS); c.text(885,1085,"+ 18",70,stroke=6)
    bas(c,"DE 21 À 39 !",W,1830,80)
    c.save('compteur39.jpg')
def scene_tele():
    c=Canvas(); bg(c,True); com7(c,"guiral15","UN","TÉLÉSIÈGE",(150,80,210),"BIENVENUE THIBAU !")
    c.save('tele.jpg')
def scene_traces():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1300,True)
    for k in range(9):
        y=1880-k*65; x=540+int(40*math.sin(k*0.7)); w=260-k*18
        for sx in (-1,1): c.rect(x+sx*w//2-28,y-18,x+sx*w//2+28,y+18,(150,160,190),r=6,w=0)
    S.mamie(c,240,1450)
    c.poly([(330,1380),(700,1300),(700,1500)],(255,250,190))
    bas(c,"DES TRACES DE CHENILLES",YEL,1100,52)
    c.save('traces.jpg')
def scene_hangar():
    c=Canvas(); nuit(c); sol(c,1500,True)
    c.poly([(120,1700),(120,1250),(540,1080),(960,1250),(960,1700)],(110,115,130))
    c.rect(330,1350,750,1700,(250,220,120),w=5*SS)
    for x,s in [(430,0.45),(560,0.5),(680,0.45)]: bulldozer(c,x,1610,s)
    c.rect(330,1180,750,1270,W,r=12,w=5*SS); c.text(540,1225,"GOUDRON T.P.",44,fill=(200,60,55),stroke=0)
    bas(c,"UN GRAND HANGAR",W)
    c.save('hangar.jpg')
def scene_dodo():
    c=Canvas(); hangar_fond(c)
    bulldozer(c,600,1600,1.6)
    costume(c,450,1330,0.45,tete='homme')
    for k,(x,y) in enumerate([(620,1120),(720,1060),(830,1000)]): c.text(x,y,"Z",50+k*20,fill=W,stroke=6)
    bas(c,"PYJAMA DE YÉTI",YEL)
    c.save('dodo.jpg')
def scene_carte():
    c=Canvas(); c.grad(0,0,1080,1920,(70,50,40),(120,85,60))
    papier(c,100,1060,880,640,[("PLAN DU PARKING",56,(60,60,140))])
    c.poly([(200,1600),(420,1300),(640,1600)],(200,210,230)); c.poly([(520,1600),(720,1260),(900,1600)],(190,200,225))
    c.rect(560,1480,700,1570,(170,110,60),w=4*SS); c.text(630,1525,"BUVETTE",22,fill=W,stroke=3)
    c.d.ellipse(P(520,1440,740,1610),outline=(220,40,40),width=12*SS)
    bas(c,"ENTOURÉE EN ROUGE",YEL)
    c.save('carte.jpg')
def scene_cles():
    c=Canvas(); hangar_fond(c)
    for k in range(3): cle(c,300,1200+k*170,1.4)
    S.mamie(c,820,1500)
    bas(c,"TOUT DOUCEMENT...",YEL)
    c.save('cles.jpg')
def scene_cachette():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,130),(120,170,230))
    c.glow(540,1400,330,(200,240,255),140)
    c.circ(540,1400,190,(245,250,255),w=7*SS)
    for k in range(3): cle(c,450+k*20,1340+k*50,0.8)
    c.text(540,1100,"CACHÉES DEDANS",70,fill=W,stroke=9)
    bas(c,"LA BOULE QUI NE FOND JAMAIS",YEL,1840,46)
    c.save('cachette.jpg')
def scene_remonte():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    S.mamie(c,420,1500); wyeti(c,700,1420,0.6)
    c.rect(170,1050,910,1180,(60,150,90),r=24,w=6*SS); c.text(540,1115,"MISSION RÉUSSIE",64,stroke=7)
    bas(c,"... ENFIN, PRESQUE",W)
    c.save('remonte.jpg')
def scene_vroum():
    c=Canvas(); nuit(c); montagnes(c,1150,True); sol(c,1350,True)
    cabane(c,280,1750,460,300)
    for k,(x,y) in enumerate([(250,1120),(560,1220),(830,1110)]): c.text(x,y,"VROUM",70+k*14,fill=YEL,stroke=9)
    bas(c,"3 H DU MATIN",W)
    c.save('vroum.jpg')
def scene_phares():
    c=Canvas(); nuit(c)
    c.poly([(0,1920),(0,1600),(1080,1150),(1080,1920)],(200,210,235))
    c.poly([(720,1480),(1080,1100),(1080,1500)],(255,250,190))
    bulldozer(c,520,1650,1.0)
    c.circ(735,1500,26,(255,250,160),w=4*SS)
    c.rect(140,1050,940,1170,(200,60,55),r=20,w=6*SS); c.text(540,1110,"SANS CLÉ !",80,stroke=8)
    c.save('phares.jpg')
def scene_petit():
    c=Canvas(); nuit(c); sol(c,1700,True)
    bulldozer(c,540,1650,2.0)
    c.circ(430,1310,55,(30,30,40),w=0)
    for k in range(10): a=k*math.pi/5; c.circ(430+55*math.cos(a),1310+55*math.sin(a),22,(30,30,40),w=0)
    c.circ(412,1300,9,(255,255,120),w=0); c.circ(448,1300,9,(255,255,120),w=0)
    c.text(540,1120,"QUI EST AU VOLANT ?",68,fill=YEL,stroke=9)
    c.text(540,1850,"TOUT PETIT... ET POILU",56,fill=W,stroke=8)
    c.save('petit.jpg')
def scene_vote6():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1100,"QUI CONDUIT ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LE PETIT YÉTI",(60,150,90)),("B · UN COMPLICE",(150,80,210)),("C · IL ROULE SEUL",(200,60,55))]):
        y=1210+i*190
        c.shadow((150,y+12,950,y+152),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote6.jpg')
SC6={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
ALL={**{k[6:]:v for k,v in globals().items() if k.startswith('scene_')}}
for w in H6WANT: (SC6.get(w) or ALL[w])()
print('ok hist06')
