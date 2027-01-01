# Scènes ski Histoire 32 (1/1 soir : vote C @l_agridu01 -> Mémé Flocon ; carnet, dessin 1924 du grand-père yéti avec 2 actes, le 2e caché « là où la neige ne fond jamais » = GLACIER ; boîte en bois prise dans la glace, papier roulé ruban rouge ; hélico doré, le maire avec un PIOLET EN OR creuse, à 2 coups du 2e acte. Vote Jour 34 : A mamie fait fondre au chocolat / B aigle doré vole le piolet / C foreuse à glace)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H32WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j33 import *
from draw_ski_j33 import loupe, gateau
from draw_ski_j25 import meme, carnet, VIEUX
from draw_ski_h22 import helico
from draw_ski_h20 import lampe
from draw_ski_h27 import eclairs
import draw_ski as S
GLACE=(170,215,240); GLACE2=(120,180,225)
def glacier(c,y0=1350):
    c.grad(0,0,1080,1920,(10,20,50),(40,60,110))
    for k in range(60):
        random.seed(k); c.circ(random.randint(0,1080),random.randint(0,1000),random.choice((3,4,6)),W,w=0)
    c.poly([(0,y0+150),(300,y0-120),(540,y0-40),(820,y0-160),(1080,y0+80),(1080,1920),(0,1920)],GLACE,w=6*SS)
    for x in (150,420,700,950): c.line([(x,y0+200),(x+60,y0+400),(x+20,y0+560)],GLACE2,6*SS)
def bloc(c,x,y,w,h,brille=True,fissure=0):
    if brille: c.glow(x+w/2,y+h/2,w*0.5,(255,220,120),120)
    c.rect(x,y,x+w,y+h,(185,225,245),r=20,w=7*SS)
    bx,by,bw,bh=x+w*0.25,y+h*0.3,w*0.5,h*0.4
    c.rect(bx,by,bx+bw,by+bh,(150,95,50),r=10,w=5*SS)
    c.line([(bx,by+bh*0.5),(bx+bw,by+bh*0.5)],(100,60,30),5*SS)
    c.rect(bx+bw*0.2,by+bh*0.2,bx+bw*0.8,by+bh*0.38,(245,235,205),r=20,w=3*SS)
    c.rect(bx+bw*0.47,by+bh*0.15,bx+bw*0.53,by+bh*0.43,RED,w=2*SS)
    for k in range(fissure):
        sx=x+w*(0.2+0.3*k); c.line([(sx,y),(sx+40,y+h*0.3),(sx-20,y+h*0.55),(sx+30,y+h*0.8)],K,6*SS)
def piolet(c,x,y,s=1.0,ang=-30):
    a=math.radians(ang); ex,ey=x+math.sin(a)*300*s,y-math.cos(a)*300*s
    c.line([(x,y),(ex,ey)],(120,80,45),int(18*SS*s))
    px,py=math.cos(a)*110*s,math.sin(a)*110*s
    c.poly([(ex-px,ey-py),(ex+px*1.3,ey+py*1.3+30*s),(ex+px,ey+py-20*s),(ex-px*0.6,ey-py*0.6-20*s)],GOLD,w=5*SS)
def cabane(c,x,y):
    S.chalet(c,x,y,w=380,h=250); c.glow(x,y-100,120,(255,220,120),140)
def foret_nuit(c):
    c.grad(0,0,1080,1920,(10,20,50),(40,60,110)); c.rect(0,1500,1080,1920,(200,210,235),w=0)
    for x in (90,260,830,1000): S.sapin(c,x,1700,1.2,snow=True)
def scene_hook32():
    c=Canvas(); glacier(c); bloc(c,290,1380,500,360)
    c.text(540,1060,"LE 2E ACTE EST LÀ !",108,fill=GOLD,stroke=11); c.save('hook32.jpg')
def scene_montee32():
    c=Canvas(); foret_nuit(c); cabane(c,540,1560); S.mamie(c,250,1880); petit(c,860,1880,0.3)
    c.text(540,1060,"20 H 00",160,fill=W,stroke=11); c.save('montee32.jpg')
def scene_meme32():
    c=Canvas(); foret_nuit(c); meme(c,540,1620,1.0)
    c.text(540,1060,"MÉMÉ FLOCON, 102 ANS",86,fill=W,stroke=11); c.save('meme32.jpg')
def scene_carnet32():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); carnet(c,540,1520,1.0)
    c.text(540,1060,"LA DERNIÈRE PAGE...",100,fill=W,stroke=11); c.save('carnet32.jpg')
def scene_dessin32():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); carnet(c,540,1520,1.0,True)
    wyeti(c,300,1660,0.55,col=VIEUX,bras_haut=True)
    c.rect(130,1250,240,1380,(245,235,205),w=4*SS); c.rect(370,1250,480,1380,(245,235,205),w=4*SS)
    c.text(770,1380,"1924",110,fill=RED,stroke=0); c.text(770,1520,"2 ACTES !",60,fill=K,stroke=0)
    c.text(540,1060,"LE GRAND-PÈRE YÉTI",96,fill=GOLD,stroke=11); c.save('dessin32.jpg')
def scene_deux32():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90))
    c.rect(60,1130,1020,1330,W,r=40,w=7*SS); c.text(540,1200,"ACTE 1 :",60,fill=BLUE,stroke=0); c.text(540,1280,"DONNÉ À LA FAMILLE",54,fill=K,stroke=0)
    c.rect(60,1390,1020,1720,GOLD,r=40,w=7*SS); c.text(540,1460,"ACTE 2 : CACHÉ",64,fill=RED,stroke=0); c.text(540,1560,"LÀ OÙ LA NEIGE",58,fill=K,stroke=0); c.text(540,1650,"NE FOND JAMAIS",58,fill=K,stroke=0)
    c.text(540,1060,"DEUX ACTES !",140,fill=W,stroke=11); c.save('deux32.jpg')
def scene_glacier32():
    c=Canvas(); glacier(c,1250)
    c.rect(200,1500,880,1650,W,r=40,w=7*SS); c.text(540,1575,"TOUT EN HAUT",70,fill=BLUE,stroke=0)
    c.text(540,1060,"LE GLACIER !",160,fill=ICE,stroke=12); c.save('glacier32.jpg')
def scene_skieurs32():
    c=Canvas(); foret_nuit(c); c.rect(100,1120,980,1350,W,r=40,w=7*SS); c.text(540,1190,"54 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1290,"CE SOIR",60,fill=GRN,stroke=0)
    c.rect(100,1420,980,1570,GOLD,r=40,w=7*SS); c.text(540,1495,"MERCI À VOUS !",60,fill=K,stroke=0); c.save('skieurs32.jpg')
def scene_grimpe32():
    c=Canvas(); glacier(c,1300); wyeti(c,300,1880,0.7); S.mamie(c,680,1880); petit(c,900,1880,0.3)
    for x in (470,820): lampe(c,x,1560,0.5)
    c.text(540,1060,"22 H 00",160,fill=W,stroke=11); c.save('grimpe32.jpg')
def scene_glisse32():
    c=Canvas(); glacier(c,1300); c.glow(300,1700,150,(255,220,120),170); petit(c,720,1860,0.35)
    c.text(720,1530,"OUPS !",80,fill=W,stroke=8)
    c.text(540,1060,"ÇA BRILLE !",160,fill=GOLD,stroke=12); c.save('glisse32.jpg')
def scene_boite32():
    c=Canvas(); glacier(c,1300); bloc(c,140,1250,800,580)
    c.text(540,1060,"UNE BOÎTE DANS LA GLACE",80,fill=W,stroke=11); c.save('boite32.jpg')
def scene_bong32():
    c=Canvas(); glacier(c,1300); wyeti(c,300,1880,0.75,bras_haut=True); bloc(c,580,1450,420,330,brille=False)
    c.text(540,1060,"BONG !",220,fill=ICE,stroke=12); bas(c,"DURE COMME DU BÉTON",W,1880,56); c.save('bong32.jpg')
def scene_nuit32():
    c=Canvas(); glacier(c,1300); S.mamie(c,540,1870)
    c.text(540,1060,"TOUTE LA NUIT ?!",130,fill=W,stroke=11); c.save('nuit32.jpg')
def scene_lumiere32():
    c=Canvas(); glacier(c,1300); c.glow(540,1350,420,(255,210,80),190); c.glow(540,1350,200,(255,240,170),230)
    for x,y in ((200,1300),(880,1350)): eclairs(c,x,y,40,90,YEL)
    c.text(540,1060,"VROUM VROUM...",120,fill=GOLD,stroke=11); c.save('lumiere32.jpg')
def scene_helico32():
    c=Canvas(); glacier(c,1500); helico(c,470,1330,1.0); maire(c,540,1910,0.4,mechant=True,plans=False); piolet(c,760,1800,0.8,ang=20)
    c.text(540,1060,"LE PIOLET EN OR !",112,fill=GOLD,stroke=11); c.save('helico32.jpg')
def scene_tac32():
    c=Canvas(); glacier(c,1300); maire(c,300,1910,0.42,mechant=True,plans=False); piolet(c,470,1760,0.9,ang=40); bloc(c,620,1500,400,300,fissure=1)
    c.text(540,1060,"TAC ! TAC ! TAC !",120,fill=W,stroke=11); bas(c,"CETTE BOÎTE EST À MOI !",RED,1880,52); c.save('tac32.jpg')
def scene_craque32():
    c=Canvas(); glacier(c,1300); bloc(c,140,1200,800,580,fissure=3)
    c.rect(150,1820,930,1900,RED,r=30,w=6*SS); c.text(540,1860,"ENCORE 2 COUPS...",52,fill=W,stroke=5)
    c.text(540,1060,"LA GLACE CRAQUE !",112,fill=RED,stroke=11); c.save('craque32.jpg')
def scene_vote32():
    c=Canvas(); glacier(c,1300); bloc(c,420,1660,240,200,fissure=2)
    c.text(540,1060,"DEMAIN MIDI ?",130,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · CHOCOLAT DE MAMIE",ORG),("B · L'AIGLE VOLE LE PIOLET",VIO),("C · FOREUSE À GLACE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,48,stroke=7)
    c.save('vote32.jpg')
def scene_tague32():
    c=Canvas(); glacier(c,1300); bloc(c,420,1620,240,220)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague32.jpg')
SC32H={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H32WANT: (SC32H.get(w) or SC33.get(w))()
print('ok h32')
