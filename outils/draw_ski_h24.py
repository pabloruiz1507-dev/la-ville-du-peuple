# Scènes ski Histoire 24 (24/12 soir, réveillon : aucun vote -> B le petit yéti regarde par un trou : un œil le regarde ; réveil + ventre qui gargouille ; minuit le cadeau s'ouvre : Gontran en pull de Noël demande pardon, photo des 2 cousins bébés ; au fond un 2e papier du maire « je prends les clés de la station »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H24WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j25 import *
from draw_ski_j25 import cadeau, grosapin, meme, carnet, gontran, couronne, jour, bulle, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, wyeti, maire, nuitsol, FURD, helico, papier
import draw_ski as S
def oeil(c,x,y,s=1.0,col=FURD):
    c.d.ellipse(P(x-120*s,y-80*s,x+120*s,y+80*s),fill=W,outline=K,width=int(7*SS)); c.circ(x,y,45*s,(60,110,40),w=4*SS); c.circ(x,y,20*s,K,w=0); c.circ(x+12*s,y-14*s,8*s,W,w=0)
def trou(c,x,y,s=1.0): c.d.ellipse(P(x-40*s,y-30*s,x+40*s,y+30*s),fill=K)
def pull(c,x,y,s=1.0):
    c.rect(x-110*s,y-190*s,x+110*s,y-40*s,RED,r=int(30*s),w=5*SS)
    for k in range(5): c.poly([(x-90*s+k*45*s,y-120*s),(x-70*s+k*45*s,y-150*s),(x-50*s+k*45*s,y-120*s)],W,w=0)
def gontran_noel(c,x,y,s=1.0):
    wyeti(c,x,y,s,col=FURD,bras_haut=True); pull(c,x,y,s)
    hy=y-230*s
    c.poly([(x-90*s,hy-70*s),(x+90*s,hy-70*s),(x+20*s,hy-230*s)],RED,w=5*SS); c.rect(x-100*s,hy-90*s,x+100*s,hy-55*s,W,r=int(14*s),w=4*SS); c.circ(x+20*s,hy-235*s,30*s,GOLD,w=4*SS)
def boite_ouverte(c,x,y,s=1.0):
    c.rect(x-260*s,y-260*s,x+260*s,y,GOLD,r=int(14*s),w=6*SS); c.rect(x-30*s,y-260*s,x+30*s,y,RED,w=0)
    c.poly([(x-260*s,y-260*s),(x-420*s,y-420*s),(x-380*s,y-470*s),(x-220*s,y-310*s)],GOLD,w=5*SS)
    c.poly([(x+260*s,y-260*s),(x+420*s,y-420*s),(x+380*s,y-470*s),(x+220*s,y-310*s)],GOLD,w=5*SS)
def reveil2(c,x,y,s=1.0):
    c.circ(x,y,90*s,RED,w=6*SS); c.circ(x,y,70*s,W,w=4*SS)
    for sx in (-1,1): c.circ(x+sx*70*s,y-85*s,30*s,GOLD,w=4*SS)
    c.line([(x,y),(x,y-55*s)],K,int(7*SS)); c.line([(x,y),(x+40*s,y)],K,int(7*SS))
def scene_hook24():
    c=Canvas(); nuitsol(c); grosapin(c,230,1750,0.5); cadeau(c,700,1880,0.9,False); trou(c,700,1700,1.2); oeil(c,700,1700,0.33)
    c.text(540,1060,"TIC... TAC...",130,fill=GOLD,stroke=11); bas(c,"UN ŒIL NOUS REGARDE",W,1250,64); c.save('hook24.jpg')
def scene_choixB24():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,BLUE,r=40,w=7*SS); c.text(540,1470,"B · PAR UN TROU",76,stroke=8); bas(c,"LE PETIT YÉTI REGARDE",W,1700,60); c.save('choixB24.jpg')
def scene_dent24():
    c=Canvas(); nuitsol(c); cadeau(c,640,1900,1.0,False); petit(c,300,1880,0.5,casque=False,bras=True); trou(c,560,1700,0.6)
    c.text(540,1060,"UNE SEULE DENT",116,fill=W,stroke=11); bas(c,"UN TOUT PETIT TROU",YEL,1250,60); c.save('dent24.jpg')
def scene_oeil24():
    c=Canvas(); c.grad(0,0,1080,1920,(150,110,20),(230,180,60)); trou(c,540,1560,8.0); oeil(c,540,1560,2.6)
    c.text(540,1060,"UN AUTRE ŒIL !",126,fill=W,stroke=12); c.save('oeil24.jpg')
def scene_hurle24():
    c=Canvas(); nuitsol(c); petit(c,200,1850,0.45,casque=False,bras=True); S.mamie(c,820,1640); wyeti(c,520,1700,0.55,bras_haut=True)
    for k in range(6): c.line([(540+math.cos(math.radians(k*60))*330,1450+math.sin(math.radians(k*60))*120),(540+math.cos(math.radians(k*60))*420,1450+math.sin(math.radians(k*60))*160)],YEL,int(8*SS))
    c.text(540,1060,"AAAAAH !",160,fill=RED,stroke=12); bas(c,"ET TOUJOURS TIC-TAC",W,1250,60); c.save('hurle24.jpg')
def scene_oreille24():
    c=Canvas(); nuitsol(c); S.mamie(c,300,1650); cadeau(c,720,1900,0.8,False); reveil2(c,560,1330,0.8)
    c.text(860,1330,"GRRRR",64,fill=ORG,stroke=7)
    c.text(540,1060,"PAS UNE BOMBE",116,fill=GRN,stroke=11); c.save('oreille24.jpg')
def scene_attente24():
    c=Canvas(); nuitsol(c); grosapin(c,540,1720,0.6); wyeti(c,180,1880,0.4); S.mamie(c,890,1640); petit(c,370,1890,0.32,casque=False)
    c.rect(600,1780,820,1880,(250,210,120),r=20,w=5*SS); c.text(710,1830,"RACLETTE",30,fill=K,stroke=0)
    c.text(540,1060,"ON ATTEND MINUIT",104,fill=W,stroke=11); c.save('attente24.jpg')
def scene_minuit24():
    c=Canvas(); c.grad(0,0,1080,1920,(15,20,60),(60,60,120)); reveil2(c,540,1560,3.0)
    c.text(540,1060,"MINUIT PILE",130,fill=YEL,stroke=12); bas(c,"DRING !",RED,1880,90); c.save('minuit24.jpg')
def scene_gontran24():
    c=Canvas(); nuitsol(c); boite_ouverte(c,540,1900,1.1); gontran_noel(c,540,1720,0.75)
    for k in range(30): random.seed(400+k); c.circ(random.randint(30,1050),random.randint(1120,1500),9,[RED,GOLD,W,GRN][k%4],w=0)
    c.text(540,1060,"GONTRAN !",150,fill=GOLD,stroke=12); c.save('gontran24.jpg')
def scene_pardon24():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,60),(150,90,120)); gontran_noel(c,540,1820,1.15)
    c.text(540,1060,"PARDON...",150,fill=W,stroke=12); bas(c,"JE VOULAIS UNE FAMILLE",YEL,1250,58); c.save('pardon24.jpg')
def scene_photo24():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); c.rect(170,1150,910,1800,GOLD,r=20,w=8*SS); c.rect(220,1200,860,1750,(200,225,245),r=10,w=4*SS)
    wyeti(c,400,1700,0.5); wyeti(c,680,1700,0.5,col=FURD)
    c.text(540,1060,"LES DEUX BÉBÉS",116,fill=W,stroke=11); c.save('photo24.jpg')
def scene_larme24():
    c=Canvas(); nuitsol(c); wyeti(c,330,1800,0.75); c.d.ellipse(P(380,1250,410,1300),fill=(150,200,255),outline=K,width=int(3*SS))
    S.mamie(c,820,1640); c.d.polygon(P(640,1700,760,1700,700,1620) if False else [(640*SS,1720*SS),(780*SS,1720*SS),(720*SS,1640*SS)],fill=(120,70,40),outline=K)
    c.text(540,1060,"UNE LARME",140,fill=(150,200,255),stroke=12); bas(c,"ET UNE PART DE BÛCHE",YEL,1250,58); c.save('larme24.jpg')
def scene_papier24():
    c=Canvas(); nuitsol(c); boite_ouverte(c,540,1900,1.0); petit(c,540,1820,0.45,casque=False,bras=True); papier(c,700,1460,0.35,15)
    c.text(540,1060,"UN 2E PAPIER",130,fill=RED,stroke=12); bas(c,"AU FOND DE LA BOÎTE",W,1250,58); c.save('papier24.jpg')
def scene_mot24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,60),(90,90,120)); c.poly([(90,1100),(990,1120),(980,1820),(100,1800)],(240,235,215))
    for i,t in enumerate(["MERCI GONTRAN.","PENDANT QU'ILS","PLEURENT, JE PRENDS","LES CLÉS DE","LA STATION."]): c.text(540,1200+i*110,t,62,fill=(30,40,120),stroke=0)
    c.text(800,1760,"LE MAIRE",44,fill=RED,stroke=0); c.save('mot24.jpg')
def scene_pale24():
    c=Canvas(); nuitsol(c); wyeti(c,540,1800,0.8,col=(235,235,240),bras_haut=True); pull(c,540,1800,0.8)
    c.text(540,1060,"TOUT PÂLE",140,fill=W,stroke=12); bas(c,"« JAMAIS VU CE PAPIER ! »",YEL,1250,56); c.save('pale24.jpg')
def scene_vote24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); gontran_noel(c,540,1910,0.3)
    c.text(540,1060,"ON FAIT QUOI DE GONTRAN ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · ON LE CROIT, IL RESTE",GRN),("B · DANS SON HÉLICO !",RED),("C · L'ÉPREUVE DE MAMIE",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 54,stroke=7)
    c.save('vote24.jpg')
def scene_like24():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE NOËL",60,fill=K,stroke=0)
    c.rect(130,1420,950,1600,RED,r=30,w=7*SS); c.text(540,1510,"TAGUE UN POTE",80,stroke=8); bas(c,"QUI PLEURE À NOËL",VIO,1700,56); c.save('like24.jpg')
SC24={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H24WANT: SC24[w]()
print('ok h24')
