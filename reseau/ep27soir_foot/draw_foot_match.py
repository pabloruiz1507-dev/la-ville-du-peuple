# Scènes foot JOUR DE MATCH. usage: python3 draw_foot_match.py HANDLE DOSSIER/scenes/ CONFIG.json scene...
# CONFIG: {"adv":"as.pas.de.bol","dom":"real.madrimanche","score":[1,2],
#  "buts":[{"min":45,"club":"real.madrimanche","num":10,"nom":"faye_7_sn","txt":"BUT !"},...],
#  "spectateurs":84,"classement":[["fc.genou.en.vrac",3,1],...] (club, pts, diff),
#  "prochain":["MARDI","olympique.de.la.sieste"], "coup_envoi":"COUP D'ENVOI"}
# scènes: score, but1..butN, recette, classement, prochain, coupenvoi, mitemps
import sys, os, json, math, random
CFG=json.load(open(sys.argv[3])); WANT=sys.argv[4:]
sys.argv=sys.argv[:3]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import draw_foot as F
from draw_foot import *
YEL=(255,214,60); NAVY=(25,28,40); GREEN=(120,230,110); RED=(255,80,70)
def court(p,n=13): return p if len(p)<=n else p[:n-1]+'.'
def cols(h):
    cc=CLUBS[h]; return tuple(cc['c1']),tuple(cc['c2']),tuple(cc['c3'])
def maillot_club(c,h,x,y,num,txt,s=1.0):
    c1,c2,c3=cols(h); bord=c2 if c2!=c1 else c3
    pts=[(x-70*s,y),(x-30*s,y-10*s),(x,y+15*s),(x+30*s,y-10*s),(x+70*s,y),(x+100*s,y+45*s),(x+70*s,y+70*s),(x+60*s,y+50*s),(x+60*s,y+190*s),(x-60*s,y+190*s),(x-60*s,y+50*s),(x-70*s,y+70*s),(x-100*s,y+45*s)]
    c.poly(pts,c1,w=5*SS); c.line([(x-30*s,y-8*s),(x,y+15*s),(x+30*s,y-8*s)],bord,8*SS)
    c.text(x,y+95*s,str(num),int(60*s),fill=bord if sum(bord)<600 else c3,stroke=5)
    c.rect(x-62*s,y+140*s,x+62*s,y+178*s,WHITE,r=6,w=3*SS); c.text(x,y+159*s,txt,int((16 if len(txt)>6 else 22)*s),fill=K,stroke=0)
def ballon(c,x,y,r=60):
    c.circ(x,y,r,WHITE,w=5*SS)
    c.poly([(x+r*0.35*math.cos(a*2*math.pi/5-math.pi/2),y+r*0.35*math.sin(a*2*math.pi/5-math.pi/2)) for a in range(5)],K,w=0)
    for a in range(5):
        ang=a*2*math.pi/5-math.pi/2
        c.line([(x+r*0.35*math.cos(ang),y+r*0.35*math.sin(ang)),(x+r*0.95*math.cos(ang),y+r*0.95*math.sin(ang))],K,4*SS)
def nuit_stade(c):
    c.grad(0,0,1080,1920,(15,20,55),(50,60,110)); random.seed(7)
    for _ in range(60): c.circ(random.randint(0,1080),random.randint(0,900),2,(255,255,230),w=0)
    tribunes(c,1250); pelouse(c,1250)
    for x in (120,960): c.rect(x-10,700,x+10,1250,(90,90,100)); c.glow(x,700,140,(255,255,220),120); c.rect(x-50,660,x+50,720,(230,230,200),r=8,w=4*SS)
def scene_score():
    d,e=CFG['dom'],CFG['ext_']; a,b=CFG['score']
    c=Canvas(); nuit_stade(c)
    c.shadow((90,1080,1000,1700),150,14,shape='rect',r=30)
    c.rect(80,1060,1000,1690,NAVY,r=30,w=8*SS)
    c.text(540,1120,"SCORE FINAL",50,fill=YEL,stroke=0)
    ecusson(c,250,1330,0.62,d); ecusson(c,830,1330,0.62,e)
    c.text(540,1350,f"{a} - {b}",150,fill=WHITE,stroke=8)
    lines=[]
    for g in CFG['buts']: lines.append((g['club'],f"{g['min']}' {court(g['nom'],14).upper()}"))
    ld=[t for h,t in lines if h==d]; le=[t for h,t in lines if h==e]
    for i,t in enumerate(ld): c.text(290,1540+i*42,t,30,fill=WHITE,stroke=0)
    for i,t in enumerate(le): c.text(790,1540+i*42,t,30,fill=WHITE,stroke=0)
    c.text(540,1790,(CFG['journee'] if isinstance(CFG.get('journee'),str) else f"LIGUE DU PEUPLE · JOURNÉE {CFG.get('journee',1)}"),44,fill=WHITE,stroke=6)
    c.save('score.jpg')
def scene_but(i):
    g=CFG['buts'][i]; h=g['club']; mine=(h==HANDLE)
    c=Canvas()
    if mine: c.grad(0,0,1080,1920,(255,190,60),(255,120,60))
    else: c.grad(0,0,1080,1920,(70,75,95),(40,42,55))
    random.seed(i+3)
    if mine:
        for _ in range(60): c.rect(*(lambda x,y:(x,y,x+18,y+30))(random.randint(0,1060),random.randint(0,1900)),random.choice([C1,C2,C3,YEL]),r=4,w=0)
    but(c,170,1080,740,330)
    ballon(c,640,1300,70)
    c.text(540,1540,g.get('txt',"BUT !") ,130 if mine else 100,fill=YEL if mine else (220,220,230),stroke=10)
    maillot_club(c,h,300,1620,g['num'],court(g['nom']),0.95)
    c.rect(560,1660,940,1780,NAVY,r=24,w=6*SS); c.text(750,1720,f"{g['min']}e MINUTE",50,fill=WHITE,stroke=0)
    c.save(f'but{i+1}.jpg')
def scene_recette():
    n=CFG['spectateurs']
    c=Canvas(); sky(c); pelouse(c,1500); random.seed(11)
    c.poly([(0,1500),(0,1060),(1080,1060),(1080,1500)],(150,155,170),w=5*SS)
    k=0
    for r in range(6):
        for x in range(30,1080,60):
            if k>=n: break
            k+=1; col=random.choice([C1,C2,C3]); y=1100+r*70
            c.circ(x+(r%2)*25,y,24,(255,214,172),w=3*SS); c.rect(x-24+(r%2)*25,y+20,x+24+(r%2)*25,y+60,col,r=10,w=3*SS)
    c.shadow((110,1560,990,1860),150,12,shape='rect',r=26)
    c.rect(100,1540,980,1850,NAVY,r=26,w=7*SS)
    c.text(540,1610,"RECETTE DU MATCH",46,fill=YEL,stroke=0)
    c.text(540,1700,f"{n} SPECTATEUR{'S' if n>1 else ''} × 5 EUROS",56,fill=WHITE,stroke=0)
    c.text(540,1795,f"= {n*5} EUROS",86,fill=GREEN,stroke=6)
    c.save('recette.jpg')
def scene_classement():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,90),(40,90,170))
    c.shadow((80,1070,1010,1860),150,12,shape='rect',r=26)
    c.rect(70,1050,1000,1850,(250,248,240),r=26,w=7*SS)
    c.rect(70,1050,1000,1150,(210,60,60),r=26,w=7*SS); c.text(535,1100,"CLASSEMENT",60,stroke=6)
    for i,(h,pts,diff) in enumerate(CFG['classement']):
        y=1240+i*160; me=(h==HANDLE)
        if me: c.rect(90,y-70,980,y+70,(255,235,140),r=18,w=4*SS)
        c.text(150,y,str(i+1),70,fill=K,stroke=0)
        ecusson(c,250,y+5,0.3,h)
        c.text(560,y,CLUBS[h]['nom'].upper(),38 if len(CLUBS[h]['nom'])<16 else 32,fill=K,stroke=0)
        c.text(905,y,f"{pts} PT{'S' if pts>1 else ''}",44,fill=(40,140,60) if pts else (200,60,55),stroke=0)
    c.save('classement.jpg')
def scene_prochain():
    j,adv=CFG['prochain']
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,60),(80,40,110)); random.seed(5)
    for _ in range(40): c.glow(random.randint(0,1080),random.randint(0,1920),random.randint(20,50),(255,230,150),60)
    c.text(540,1095,"PROCHAIN MATCH",70,fill=YEL,stroke=8)
    ecusson(c,270,1380,0.85); ecusson(c,810,1380,0.85,adv)
    c.text(540,1350,"VS",110,fill=WHITE,stroke=10)
    c.text(540,1720,j,80,fill=WHITE,stroke=8)
    c.save('prochain.jpg')
def scene_coupenvoi():
    c=Canvas(); nuit_stade(c)
    ballon(c,540,1380,70)
    for sx in (-1,1):
        x=540+sx*260; col=cols(CFG['dom'] if sx<0 else CFG['ext_'])[0]
        c.rect(x-40,1440,x+40,1580,col,r=16); c.circ(x,1400,40,(255,214,172)); c.line([(x-20,1580),(x-25,1660)],K,12*SS); c.line([(x+20,1580),(x+25,1660)],K,12*SS)
    c.text(540,1800,CFG.get('coup_envoi',"COUP D'ENVOI"),70,fill=WHITE,stroke=8)
    c.save('coupenvoi.jpg')
def scene_mitemps():
    c=Canvas(); nuit_stade(c)
    F.panneau(c,190,1300,700,230,CFG.get('mitemps',"MI-TEMPS"),62,col=(200,60,55))
    c.save('mitemps.jpg')
def scene_achat():
    t=CFG.get('achat',["?","?","?"])
    c=Canvas(); c.grad(0,0,1080,1920,(60,70,60),(40,50,40))
    c.text(540,1130,f"{CFG.get('achat_total',CFG['spectateurs']*5)} EUROS : ON ACHÈTE QUOI ?",54,fill=YEL,stroke=7)
    for i,s in enumerate(t):
        y=1300+i*200; col=[(60,110,200),(210,60,60),(150,80,210)][i%3]
        c.shadow((150,y-60,940,y+80),120,8,shape='rect',r=30); c.rect(140,y-70,930,y+70,col,r=30,w=6*SS)
        c.text(535,y,f"{'ABC'[i]} · {s}",56 if len(s)<16 else 44,stroke=6)
    c.text(540,1880,"RÉPONDS EN COMMENTAIRE",44,fill=WHITE,stroke=6)
    c.save('achat.jpg')
SC={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in WANT:
    if w.startswith('but') and w[3:].isdigit(): scene_but(int(w[3:])-1)
    else: SC[w]()
print('ok match',HANDLE)
