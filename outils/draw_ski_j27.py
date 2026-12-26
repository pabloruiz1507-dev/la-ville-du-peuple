# Scènes ski Jour 27 (26/12 midi : aucun vote -> C le grand yéti s'assoit sur la grue : elle se plie, tremplin + nid + aigle retombent, maire pendu par l'écharpe ; nichoir doré 260 € ; l'aigle = gardien ; midi la neige fond : tuyau de chauffage « propriété du maire »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J27WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h25 import *
from draw_ski_h25 import nid, sardine, grue, nuit, trousseau, plume, gontran_noel, maire, wyeti, petit, jour, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, couronne, tremplin, aigle, pelote
import draw_ski as S
JAUNE=(230,180,30)
def grue_pliee(c,x,y,s=1.0):
    c.rect(x-140*s,y-120*s,x+140*s,y,JAUNE,r=14,w=6*SS)
    for k in (-90,90): c.circ(x+k*s,y,40*s,K,w=0)
    a=(x,y-120*s); b=(x-200*s,y-480*s); e=(x-330*s,y-160*s)
    c.line([a,b],JAUNE,int(30*SS)); c.line([b,e],JAUNE,int(30*SS))
    for p,q in ((a,b),(b,e)):
        for k in range(1,5):
            t=k/5; c.line([(p[0]+(q[0]-p[0])*t-12*s,p[1]+(q[1]-p[1])*t),(p[0]+(q[0]-p[0])*t+12*s,p[1]+(q[1]-p[1])*t)],K,int(4*SS))
    return b
def crochet(c,x,y,s=1.0):
    c.d.arc(P(x-50*s,y-50*s,x+50*s,y+50*s),0,200,fill=GRIS,width=int(14*SS))
def maire_pendu(c,x,y,s=1.0):
    # suspendu TÊTE EN BAS par l'écharpe accrochée au crochet (x,y)
    c.line([(x,y-400*s),(x,y-50*s)],K,int(5*SS)); crochet(c,x,y,s)
    for k,col in enumerate(((40,70,170),(250,250,250),(210,40,50))): c.line([(x-20*s+k*20*s,y+30*s),(x-20*s+k*20*s,y+260*s)],col,int(14*SS))
    c.rect(x-75*s,y+60*s,x-20*s,y+300*s,NOIR,r=8,w=5*SS); c.rect(x+20*s,y+60*s,x+75*s,y+300*s,NOIR,r=8,w=5*SS)
    c.rect(x-130*s,y+280*s,x+130*s,y+640*s,(60,60,75),r=int(40*s),w=6*SS)
    for sx in (-1,1): c.line([(x+sx*125*s,y+560*s),(x+sx*190*s,y+760*s)],(60,60,75),int(30*SS*s))
    hx=x; hy=y+740*s
    c.circ(hx,hy,105*s,PEAU,w=6*SS)
    c.d.ellipse(P(hx-70*s,hy-60*s,hx+70*s,hy-20*s),fill=(90,60,40),outline=K,width=int(3*SS))
    c.circ(hx-36*s,hy+15*s,11*s,K,w=0); c.circ(hx+36*s,hy+15*s,11*s,K,w=0)
    c.d.arc(P(hx-105*s,hy-10*s,hx+105*s,hy+130*s),20,160,fill=K,width=int(10*SS))
def nichoir(c,x,y,s=1.0):
    c.rect(x-150*s,y-260*s,x+150*s,y,GOLD,r=10,w=6*SS)
    c.poly([(x-200*s,y-250*s),(x,y-420*s),(x+200*s,y-250*s)],RED,w=6*SS)
    c.circ(x,y-140*s,60*s,(60,40,20),w=5*SS); c.line([(x,y),(x,y+200*s)],(150,100,60),int(16*SS))
def tuyau(c,y,s=1.0):
    c.rect(-20,y-50*s,1100,y+50*s,(170,170,180),r=int(40*s),w=6*SS)
    for k in range(4): c.rect(120+k*260,y-62*s,150+k*260,y+62*s,(120,120,130),r=6,w=4*SS)
    for k in range(5):
        x=150+k*200
        for j in range(3): c.d.arc(P(x-20+j*0,y-150-j*70,x+20,y-90-j*70),90 if j%2 else 270,270 if j%2 else 90,fill=(240,120,60),width=int(6*SS))
def goutte(c,x,y,s=1.0): c.poly([(x,y-40*s),(x+25*s,y+10*s),(x,y+30*s),(x-25*s,y+10*s)],(150,200,255),w=3*SS)
def scene_hook27():
    c=Canvas(); nuit(c); grue_pliee(c,760,1880,1.0); wyeti(c,560,1340,0.45)
    c.text(540,1060,"CRAC !",170,fill=RED,stroke=12); bas(c,"LA GRUE DU MAIRE",W,1250,64); c.save('hook27.jpg')
def scene_choixC27():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,BLUE,r=40,w=7*SS); c.text(540,1470,"C · LE GRAND YÉTI",76,stroke=8); bas(c,"S'ASSOIT SUR LA GRUE",W,1700,58); c.save('choixC27.jpg')
def scene_crochet27():
    c=Canvas(); jour(c); grue(c,860,1880,1.0); tremplin(c,40,1900,520,1560); nid(c,600,1550,0.35); maire(c,980,1880,0.35,mechant=True,plans=False)
    c.text(540,1060,"IL TIRE, TIRE...",116,fill=W,stroke=11); bas(c,"LE TREMPLIN DÉCOLLE",YEL,1250,56); c.save('crochet27.jpg')
def scene_assis27():
    c=Canvas(); jour(c); grue(c,820,1880,1.0); wyeti(c,400,1520,0.42,yeux='closed')
    c.text(320,1290,"Z z z",70,fill=W,stroke=7)
    c.text(540,1060,"LE GRAND YÉTI",120,fill=W,stroke=11); bas(c,"S'ASSOIT DESSUS",YEL,1250,64); c.save('assis27.jpg')
def scene_crac27():
    c=Canvas(); c.grad(0,0,1080,1920,(200,60,50),(250,170,90))
    b=grue_pliee(c,700,1880,1.1); wyeti(c,b[0],b[1]-150,0.4)
    for a in range(0,360,40): c.line([(b[0]+math.cos(math.radians(a))*120,b[1]+math.sin(math.radians(a))*120),(b[0]+math.cos(math.radians(a))*200,b[1]+math.sin(math.radians(a))*200)],YEL,int(8*SS))
    c.text(540,1060,"PLIÉE EN DEUX !",120,fill=W,stroke=11); bas(c,"COMME UNE PAILLE",YEL,1250,64); c.save('crac27.jpg')
def scene_retombe27():
    c=Canvas(); jour(c); tremplin(c,60,1900,780,1450); nid(c,880,1440,0.55); aigle(c,880,1360,0.4,cert=False)
    for k in range(6): c.circ(200+k*150,1880-random.Random(k).randint(0,60),40,W,w=3*SS)
    c.text(540,1060,"PLOUF ! INTACT !",116,fill=GRN,stroke=11); bas(c,"LE NID ET L'AIGLE",W,1250,60); c.save('retombe27.jpg')
def scene_pendu27():
    c=Canvas(); jour(c); maire_pendu(c,540,1240,0.68)
    c.text(540,1060,"LA TÊTE EN BAS !",112,fill=RED,stroke=11); c.save('pendu27.jpg')
def scene_chatouille27():
    c=Canvas(); jour(c); maire_pendu(c,320,1240,0.65); aigle(c,800,1550,0.6,cert=False); plume(c,560,1500,0.9,ang=20)
    c.text(860,1300,"HA HA HA",64,fill=YEL,stroke=8)
    c.text(540,1060,"GUILI GUILI !",130,fill=GOLD,stroke=11); c.save('chatouille27.jpg')
def scene_decroche27():
    c=Canvas(); jour(c); S.mamie(c,260,1650); petit(c,760,1880,0.45,casque=False,bras=True)
    for k in range(3): sardine(c,620+k*90,1450+k*70,0.7,GOLD)
    c.text(540,1060,"SARDINES CONFISQUÉES",84,fill=GOLD,stroke=11); bas(c,"ET MAIRE DÉCROCHÉ",W,1250,60); c.save('decroche27.jpg')
def scene_nichoir27():
    c=Canvas(); jour(c); tremplin(c,40,1900,600,1640); nichoir(c,780,1700,1.0); aigle(c,780,1440,0.35,cert=False)
    c.text(540,1060,"UN NICHOIR DORÉ",112,fill=GOLD,stroke=11); bas(c,"260 EUROS",YEL,1250,80); c.save('nichoir27.jpg')
def scene_gardien27():
    c=Canvas(); c.grad(0,0,1080,1920,(60,90,160),(150,190,240)); aigle(c,540,1650,1.0,cert=False)
    c.rect(330,1810,750,1890,RED,r=20,w=5*SS); c.text(540,1850,"GARDIEN",56,stroke=6)
    c.text(540,1060,"C'EST OFFICIEL !",116,fill=W,stroke=11); bas(c,"L'AIGLE DE GONTRAN",GOLD,1250,58); c.save('gardien27.jpg')
def scene_skieurs27():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"50 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(130,1420,950,1620,GOLD,r=40,w=7*SS); c.text(540,1520,"CAISSE : 2400 EUROS",62,fill=K,stroke=0); c.save('skieurs27.jpg')
def scene_fond27():
    c=Canvas(); jour(c); c.circ(900,250,110,(255,200,60),w=6*SS)
    for k in range(9): goutte(c,140+k*100,1500+(k%3)*120,1.3)
    c.d.ellipse(P(150,1760,930,1880),fill=(120,170,230),outline=K,width=int(5*SS))
    c.text(540,1060,"LA NEIGE FOND !",120,fill=RED,stroke=11); bas(c,"EN PLEIN HIVER",W,1250,64); c.save('fond27.jpg')
def scene_tuyau27():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,250),(190,205,225)); tuyau(c,1700,1.2); petit(c,200,1600,0.35,casque=False,bras=True)
    c.text(540,1060,"UN TUYAU CHAUD",116,fill=RED,stroke=11); bas(c,"SOUS LA PISTE",W,1250,64); c.save('tuyau27.jpg')
def scene_etiquette27():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,250),(190,205,225)); tuyau(c,1820,1.0)
    c.rect(150,1330,930,1680,(250,245,225),r=20,w=7*SS); c.text(540,1430,"CHAUFFAGE",90,fill=RED,stroke=0); c.text(540,1560,"PROPRIÉTÉ DU MAIRE",60,fill=K,stroke=0)
    c.text(540,1060,"L'ÉTIQUETTE...",120,fill=W,stroke=11); c.save('etiquette27.jpg')
def scene_montagne27():
    c=Canvas(); jour(c); maire(c,540,1880,0.6,mechant=True,plans=False)
    for k in range(5): goutte(c,140+k*200,1400+(k%2)*200,1.4)
    c.text(540,1060,"FAIRE FONDRE",130,fill=RED,stroke=11); bas(c,"TOUTE LA MONTAGNE ?!",W,1250,60); c.save('montagne27.jpg')
def scene_vote27():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); tuyau(c,1830,0.8)
    c.text(540,1060,"CE SOIR, ON FAIT QUOI ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · PELOTE DANS LE TUYAU",VIO),("B · SUIVRE LE TUYAU",ORG),("C · SOUFFLE DE NEIGE",BLUE)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote27.jpg')
SC27={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J27WANT: SC27[w]()
print('ok j27')
