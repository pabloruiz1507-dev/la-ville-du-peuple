# Scènes ski HISTOIRE 19 (aucun vote -> B mamie bloque la route au bulldozer ; Bitume revient avec GOUDRON en dépanneuse ; crochet, mamie ne bouge pas ; 6h : 12 bulldozers montent)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H19WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j20 import *
from draw_ski_j20 import pylone, telecab, montee, bitume, voiture, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, papier, GRIS, route, barriere, tableau, aiguilles, pelote, LAINE
from draw_ski_h18 import nuitsol
from draw_ski_hist05 import bulldozer
from draw_ski_j16 import mamie_cab
from draw_ski_j15 import casque, gcasque
import draw_ski as S
def nroute(c):
    nuitsol(c); route(c,1250)
def depanneuse(c,x,y,s=1.0):
    c.rect(x-320*s,y-120*s,x+120*s,y,(245,200,40),r=10,w=6*SS)
    c.rect(x+120*s,y-200*s,x+300*s,y,(245,200,40),r=16,w=6*SS); c.rect(x+150*s,y-180*s,x+270*s,y-110*s,(170,220,250),r=6,w=4*SS)
    c.line([(x-60*s,y-120*s),(x-300*s,y-330*s)],(90,90,100),int(22*SS*s)); c.line([(x-300*s,y-330*s),(x-330*s,y-150*s)],K,int(5*SS))
    c.d.arc(P(x-370*s,y-170*s,x-300*s,y-100*s),0,200,fill=GRIS,width=int(10*SS*s))
    c.circ(x+200*s,y-215*s,18*s,ORG,w=3*SS)
    for wx in (x-220*s,x+20*s,x+210*s): c.circ(wx,y+10*s,46*s,(40,40,45),w=5*SS); c.circ(wx,y+10*s,18*s,GRIS,w=0)
def mbull(c,x,y,s=1.0):
    bulldozer(c,x,y,s); mamie_cab(c,x,y,s)
def scene_hookh19():
    c=Canvas(); nroute(c)
    for sx in (-1,1): c.poly([(300+sx*120,1640),(300+sx*360,1420),(300+sx*400,1560)],(255,250,190),w=0)
    voiture(c,300,1760,0.6); depanneuse(c,760,1820,0.8)
    c.text(540,1060,"PAS SEUL !",140,fill=YEL,stroke=11); c.save('hookh19.jpg')
def scene_choixB19():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,BLUE,r=40,w=7*SS); c.text(540,1470,"B · MAMIE",80,stroke=8); bas(c,"BLOQUE LA ROUTE",W,1700,66); c.save('choixB19.jpg')
def scene_garee19():
    c=Canvas(); nroute(c); barriere(c,1500); mbull(c,560,1760,1.4); aiguilles(c,860,1560,0.5)
    c.text(540,1060,"23 H 00",130,fill=YEL,stroke=10); c.save('garee19.jpg')
def scene_phares19():
    c=Canvas(); nroute(c)
    for sx in (-1,1): c.poly([(540+sx*200,1700),(540+sx*520,1450),(540+sx*560,1600)],(255,250,190),w=0)
    voiture(c,540,1820,1.2); c.text(540,1060,"MINUIT",140,fill=YEL,stroke=11); bas(c,"LA VOITURE NOIRE",W,1250,66); c.save('phares19.jpg')
def scene_depan19():
    c=Canvas(); nroute(c); depanneuse(c,600,1760,1.3)
    c.text(540,1060,"ET DERRIÈRE...",110,fill=YEL,stroke=10); bas(c,"UN CROCHET GÉANT",W,1860,58); c.save('depan19.jpg')
def scene_casque19():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(60,40,70)); casque(c,540,1560,2.2)
    c.text(540,1060,"UN CASQUE...",120,fill=YEL,stroke=10); bas(c,"DE CHANTIER",W,1850,66); c.save('casque19.jpg')
def scene_goudron19():
    c=Canvas(); nroute(c); gcasque(c,540,1880,0.6)
    c.text(540,1060,"GOUDRON !",150,fill=YEL,stroke=12); bas(c,"IL TRAVAILLE POUR BITUME",W,1250,52); c.save('goudron19.jpg')
def scene_crochet19():
    c=Canvas(); nroute(c); mbull(c,300,1720,1.1); depanneuse(c,800,1760,0.7)
    c.line([(470,1700),(560,1640)],K,int(8*SS))
    c.text(540,1060,"CLAC.",170,fill=W,stroke=12); c.save('crochet19.jpg')
def scene_essaie19():
    c=Canvas(); bg(c,True); S.mamie(c,330,1640); aiguilles(c,680,1520,1.1); pelote(c,820,1780,60,LAINE[2])
    c.rect(150,1080,930,1260,W,r=40,w=7*SS); c.text(540,1170,"« ESSAIE, POUR VOIR. »",58,fill=K,stroke=0); c.save('essaie19.jpg')
def scene_tire19():
    c=Canvas(); nroute(c); mbull(c,280,1720,1.1); depanneuse(c,800,1760,0.7); c.line([(450,1700),(540,1640)],K,int(8*SS))
    for k in range(4): c.line([(950,1560+k*40),(1060,1540+k*40)],W,int(5*SS))
    c.text(540,1060,"VRRRRRR !",130,fill=YEL,stroke=10); bas(c,"0 CENTIMÈTRE",W,1250,72); c.save('tire19.jpg')
def scene_frein19():
    c=Canvas(); bg(c,True); mbull(c,540,1640,1.8)
    for i,x in enumerate((240,400,690,850)): pelote(c,x,1830,55,LAINE[i])
    c.rect(130,1080,950,1230,RED,r=30,w=7*SS); c.text(540,1155,"FREIN À MAIN",80,stroke=8)
    bas(c,"+ PELOTES SOUS LES CHENILLES",W,1290,44); c.save('frein19.jpg')
def scene_rouge19():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,30),(170,60,50)); bitume(c,540,1700,1.0)
    c.text(540,1060,"« À HUIT HEURES...",84,fill=W,stroke=9); bas(c,"TOUTE MA FLOTTE ! »",YEL,1240,72); c.save('rouge19.jpg')
def scene_six19():
    c=Canvas(); c.grad(0,0,1080,1920,(60,60,110),(240,160,120)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c)
    c.text(540,1060,"6 H 00",150,fill=YEL,stroke=11); bas(c,"UN GRONDEMENT...",W,1250,66); c.save('six19.jpg')
def scene_flotte19():
    c=Canvas(); c.grad(0,0,1080,1920,(60,60,110),(240,160,120)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c)
    for k in range(12):
        t=k/11; x=540+(t-0.5)*0; y=1420+t*420; s=0.25+t*0.45
        bulldozer(c,540+(-1)**k*(40+t*200),y,s)
    c.text(540,1060,"12 BULLDOZERS !",110,fill=YEL,stroke=10); c.save('flotte19.jpg')
def scene_h2():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=4)
    c.rect(240,1080,840,1430,W,r=30,w=7*SS); c.rect(240,1080,840,1190,(200,60,55),r=30,w=7*SS)
    c.text(540,1135,"PARKING À 8H",54,stroke=5); c.text(540,1315,"2 H",140,fill=(40,40,50),stroke=0); c.save('h2.jpg')
def scene_vote19():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"SAUVER LA STATION ?",80,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · GRAND YÉTI SUR LA ROUTE",RED),("B · TOUS EN TÉLÉCABINE",BLUE),("C · PETIT YÉTI VOLE LES CLÉS",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 56,stroke=7)
    c.save('vote19.jpg')
def scene_tague19():
    c=Canvas(); bg(c,True); mbull(c,540,1720,1.5)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"AUSSI TÊTU QUE MAMIE",W,1330,52); c.save('tague19.jpg')
SC19={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H19WANT: SC19[w]()
print('ok h19')
