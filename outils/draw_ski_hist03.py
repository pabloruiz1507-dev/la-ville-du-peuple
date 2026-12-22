# Scènes ski HISTOIRE 3 (M. Goudron démasqué en costume de yéti, puis la vraie famille yéti revient).
# usage: SKIEURS=20 HIER=19 python3 draw_ski_hist03.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
import draw_ski_hist02 as H2
from draw_ski_hist01 import *
from draw_ski import touffes, chalet
from draw_ski_j4 import tasse, cabane
FUR=(225,228,240)
def costume(c,x,y,s=1.0,tete='yeti',pale=False):
    # corps poilu
    touffes(c,x,y,110*s,170*s,16,FUR,int(46*s)); c.rect(x-110*s,y-170*s,x+110*s,y+170*s,FUR,r=int(80*s),w=0)
    c.line([(x,y-150*s),(x,y+150*s)],(150,150,160),int(8*SS*s))
    for k in range(9): c.rect(x-10*s,y-140*s+k*32*s,x+10*s,y-124*s+k*32*s,(190,190,200),r=2,w=2*SS)
    # bras
    for sx in (-1,1): c.line([(x+sx*100*s,y-110*s),(x+sx*170*s,y+30*s)],FUR,int(55*SS*s))
    # chaussures de ville
    for sx in (-1,1):
        c.line([(x+sx*50*s,y+160*s),(x+sx*55*s,y+250*s)],FUR,int(50*SS*s))
        c.rect(x+sx*55*s-50*s,y+240*s,x+sx*55*s+60*s,y+285*s,(30,25,25),r=int(18*s),w=4*SS)
    hy=y-250*s
    if tete=='yeti':
        touffes(c,x,hy,70*s,70*s,12,FUR,int(36*s)); c.circ(x,hy,85*s,FUR,w=0)
        for sx in (-1,1): c.circ(x+sx*30*s,hy-10*s,14*s,K,w=0)
        c.d.arc(P(x-30*s,hy+15*s,x+30*s,hy+50*s),0,180,fill=K,width=int(6*SS))
    else:
        skin=(245,240,235) if pale else (250,205,170)
        c.circ(x,hy,80*s,skin,w=5*SS)
        c.rect(x-90*s,hy-95*s,x+90*s,hy-55*s,(250,200,40),r=10,w=4*SS); c.d.chord(P(x-75*s,hy-150*s,x+75*s,hy-20*s),180,360,fill=(250,200,40),outline=K,width=4*SS)
        for sx in (-1,1): c.circ(x+sx*28*s,hy-5*s,11*s,K,w=0)
        c.d.ellipse(P(x-45*s,hy+18*s,x+45*s,hy+42*s),fill=(90,60,40),outline=K,width=3*SS)
        if pale: c.d.ellipse(P(x-18*s,hy+48*s,x+18*s,hy+78*s),fill=K)
def scene_silhouette():
    c=Canvas(); nuit(c); sol(c,1350,True)
    cabane(c,140,1700,520,330)
    c.glow(760,1450,260,(255,255,200),90)
    costume(c,800,1500,0.9)
    c.poly([(640,1380),(980,1330),(960,1560),(660,1600)],(60,110,200),w=6*SS)
    c.text(540,1830,"QUI EST LÀ ?",76,fill=YEL,stroke=8)
    c.save('silhouette.jpg')
def scene_tete():
    c=Canvas(); nuit(c); sol(c,1350,True); c.glow(540,1400,320,(255,255,200),90)
    costume(c,540,1480,0.95,tete='homme')
    touffes(c,860,1180,55,55,12,FUR,30); c.circ(860,1180,70,FUR,w=0)
    for sx in (-1,1): c.circ(860+sx*25,1170,12,K,w=0)
    c.text(540,1840,"LA TÊTE S'ENLÈVE !",70,fill=YEL,stroke=8)
    c.save('tete.jpg')
def scene_goudron():
    c=Canvas(); nuit(c); sol(c,1350,True); c.glow(540,1400,320,(255,255,200),90)
    costume(c,540,1500,0.95,tete='homme')
    c.rect(200,1830-55,880,1830+55,(220,60,50),r=24,w=6*SS); c.text(540,1830,"M. GOUDRON !",76,stroke=8)
    c.save('goudron.jpg')
def scene_goudron_blanc():
    c=Canvas(); nuit(c); sol(c,1350,True)
    costume(c,540,1500,0.95,tete='homme',pale=True)
    c.rect(130,1780,950,1890,W,r=24,w=6*SS); c.text(540,1835,"« CE N'EST PAS MOI ! »",58,fill=K,stroke=0)
    c.save('goudron_blanc.jpg')
def scene_detectives():
    c=Canvas(); c.grad(0,0,1080,1920,(40,50,110),(110,60,140))
    c.text(540,1100,"VOUS AVIEZ RAISON",70,fill=YEL,stroke=8)
    for i,(p,t) in enumerate([("benjamin_mrll","« C MR GOUDRON »"),("ethan.grph","« M GOUDRON 😂 »")]):
        y=1250+i*270
        c.shadow((110,y+10,990,y+230),120,10,shape='rect',r=30); c.rect(100,y,980,y+220,W,r=30,w=6*SS)
        c.circ(200,y+110,60,(60,110,200),w=5*SS); c.text(200,y+110,p[0].upper(),56,stroke=0)
        c.text(600,y+70,"@"+p,46,fill=(60,60,80),stroke=0); c.text(600,y+150,t.replace(' 😂',''),48,fill=K,stroke=0)
    c.text(540,1830,"DÉTECTIVES DE LA MONTAGNE",54,fill=W,stroke=7)
    c.save('detectives.jpg')
def scene_vaisselle():
    c=Canvas(); nuit(c); sol(c,1350,True)
    c.rect(180,1560,900,1640,(140,95,60),r=10,w=6*SS)
    c.d.ellipse(P(240,1500,560,1590),fill=(160,200,230),outline=K,width=5*SS)
    for k in range(5): c.circ(300+k*55,1500-(k%2)*30,22,(250,250,255),w=3*SS)
    costume(c,700,1300,0.7,tete='homme')
    for k in range(3): tasse(c,330+k*130,1720,0.5)
    c.text(540,1860,"PUNI : LA VAISSELLE",64,fill=YEL,stroke=8)
    c.save('vaisselle.jpg')
def scene_vote():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1100,"LA FAMILLE YÉTI ?",76,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · ON LES INVITE",(60,150,90)),("B · ON LES LAISSE TRANQUILLES",(150,80,210))]):
        y=1260+i*240
        c.shadow((150,y+12,950,y+172),120,8,shape='rect',r=30)
        c.rect(140,y,940,y+160,col,r=30,w=7*SS); c.text(540,y+80,t,56 if len(t)<18 else 42,stroke=7)
    c.text(540,1800,"RÉPONDS EN COMMENTAIRE",50,fill=W,stroke=6)
    c.save('vote.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
import draw_ski as S, draw_ski_hist01 as H1
for w in WANT:
    if w in SC: SC[w]()
    elif hasattr(H2,'scene_'+w): getattr(H2,'scene_'+w)()
    elif hasattr(H1,'scene_'+w): getattr(H1,'scene_'+w)()
    else: getattr(S,'scene_'+w)()
print('ok hist03')
