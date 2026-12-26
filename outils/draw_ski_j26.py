# Scènes ski Jour 26 (25/12 midi, Noël : aucun vote -> C mamie met Gontran à l'épreuve : garder les clés toute la matinée ; le maire tente hélico en or + bûche, Gontran refuse ; piste de luge géante 350 € ; midi épreuve réussie mais clés fausses, les vraies (dans la pelote de mamie) ont disparu : traces de bottes + plume dorée)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J26WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h24 import *
from draw_ski_h24 import gontran_noel, pull, cadeau, grosapin, meme, gontran, couronne, jour, bulle, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, wyeti, maire, nuitsol, FURD, helico
from draw_ski_hist06 import cle
from draw_ski_j20 import pelote
from draw_ski_j14 import luge
import draw_ski as S
def trousseau(c,x,y,s=1.0,col=GOLD):
    c.circ(x,y,60*s,None if False else (200,200,210),w=6*SS); c.circ(x,y,44*s,(40,60,110),w=0)
    for k,a in enumerate((-40,10,60)): cle(c,x+math.cos(math.radians(a))*60*s,y+math.sin(math.radians(a))*60*s,0.9*s,col)
def buche(c,x,y,s=1.0):
    c.rect(x-220*s,y-110*s,x+220*s,y,(110,60,30),r=int(50*s),w=6*SS); c.circ(x+220*s,y-55*s,55*s,(150,90,50),w=6*SS); c.circ(x+220*s,y-55*s,25*s,(110,60,30),w=3*SS)
    for k in range(4): c.line([(x-190*s+k*100*s,y-100*s),(x-150*s+k*100*s,y-15*s)],(80,40,20),int(5*SS))
    c.circ(x-60*s,y-130*s,26*s,RED,w=4*SS); c.circ(x-20*s,y-140*s,26*s,RED,w=4*SS)
def traineau(c,x,y,s=1.0):
    c.poly([(x-260*s,y-160*s),(x+200*s,y-160*s),(x+260*s,y-40*s),(x-220*s,y-40*s)],RED,w=6*SS)
    c.line([(x-300*s,y),(x+300*s,y)],GOLD,int(12*SS)); c.d.arc(P(x+250*s,y-80*s,x+350*s,y+5*s),270,90,fill=GOLD,width=int(12*SS))
    for dx in (-180,150): c.line([(x+dx*s,y-40*s),(x+dx*s,y)],GOLD,int(9*SS))
def plume(c,x,y,s=1.0,ang=-30):
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a); nx,ny=-dy,dx
    pts=[(x-dx*150*s,y-dy*150*s),(x+nx*45*s,y+ny*45*s),(x+dx*150*s,y+dy*150*s),(x-nx*45*s,y-ny*45*s)]
    c.poly(pts,GOLD,w=5*SS); c.line([(x-dx*190*s,y-dy*190*s),(x+dx*150*s,y+dy*150*s)],(180,130,20),int(5*SS))
def sacatricot(c,x,y,s=1.0):
    c.d.chord(P(x-200*s,y-260*s,x+200*s,y+60*s),0,180,fill=(170,60,90),outline=K,width=int(6*SS)); c.rect(x-200*s,y-110*s,x+200*s,y-90*s,(170,60,90),w=0)
    c.d.arc(P(x-120*s,y-330*s,x+120*s,y-60*s),180,360,fill=(120,40,60),width=int(12*SS))
def scene_hook26():
    c=Canvas(); jour(c); grosapin(c,240,1780,0.5); sacatricot(c,700,1780,1.0)
    c.text(700,1560,"?",200,fill=RED,stroke=12)
    c.text(540,1060,"LES CLÉS VOLÉES !",110,fill=RED,stroke=11); bas(c,"LE JOUR DE NOËL",W,1250,64); c.save('hook26.jpg')
def scene_choixC26():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · L'ÉPREUVE",80,stroke=8); bas(c,"MAMIE TESTE GONTRAN",W,1700,60); c.save('choixC26.jpg')
def scene_epreuve26():
    c=Canvas(); jour(c); S.mamie(c,280,1650); gontran_noel(c,780,1880,0.6); trousseau(c,470,1400,1.1)
    c.text(540,1060,"GARDER LES CLÉS",110,fill=W,stroke=11); bas(c,"TOUTE LA MATINÉE",YEL,1250,60); c.save('epreuve26.jpg')
def scene_serre26():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,60),(150,90,120)); gontran_noel(c,540,1900,1.0); trousseau(c,540,1790,1.1)
    c.text(540,1060,"PAS UN POIL",140,fill=W,stroke=12); bas(c,"NE BOUGE",YEL,1250,60); c.save('serre26.jpg')
def scene_helico26():
    c=Canvas(); jour(c); traineau(c,330,1880,0.8); maire(c,300,1730,0.6,mechant=True,plans=False); helico(c,760,1300,0.55)
    gontran_noel(c,860,1900,0.42)
    c.text(540,1060,"UN HÉLICO EN OR ?",104,fill=GOLD,stroke=11); bas(c,"NON !",RED,1880,100); c.save('helico26.jpg')
def scene_buche26():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); buche(c,540,1650,1.6)
    for k in range(3): c.d.ellipse(P(820+k*30,1180+k*60,850+k*30,1230+k*60),fill=(150,200,255),outline=K)
    c.text(540,1060,"UNE BÛCHE GÉANTE",110,fill=W,stroke=11); bas(c,"TOUJOURS NON !",RED,1880,84); c.save('buche26.jpg')
def scene_luge26():
    c=Canvas(); jour(c)
    for k in range(5):
        y=1480+k*90; c.poly([(80+k*30,y),(1000-k*30,y+40),(1000-k*30,y+90),(80+k*30,y+50)],(235,245,255),w=4*SS)
    luge(c,600,1560,0.6); petit(c,560,1550,0.3,casque=False,bras=True)
    c.text(540,1060,"PISTE DE LUGE",120,fill=W,stroke=11); bas(c,"350 EUROS",YEL,1300,80); c.save('luge26.jpg')
def scene_skieurs26():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"50 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"+1 CE MATIN",60,fill=GRN,stroke=0)
    c.rect(130,1420,950,1620,GOLD,r=40,w=7*SS); c.text(540,1520,"CAISSE : 2160 EUROS",62,fill=K,stroke=0); c.save('skieurs26.jpg')
def scene_midi26():
    c=Canvas(); jour(c); S.mamie(c,250,1650); gontran_noel(c,700,1900,0.55); wyeti(c,920,1900,0.5); trousseau(c,440,1420,0.9)
    c.text(540,1060,"ÉPREUVE RÉUSSIE !",104,fill=GRN,stroke=11); bas(c,"MIDI PILE",W,1250,60); c.save('midi26.jpg')
def scene_fausses26():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,60),(90,90,120)); trousseau(c,330,1550,1.4,(170,170,180)); c.text(330,1800,"FAUSSES",60,fill=RED,stroke=7)
    pelote(c,770,1550,170,(170,60,90)); cle(c,700,1550,1.0)
    c.text(540,1060,"LES VRAIES ?",130,fill=GOLD,stroke=12); bas(c,"DANS LA PELOTE",W,1250,60); c.save('fausses26.jpg')
def scene_vide26():
    c=Canvas(); jour(c); S.mamie(c,260,1650); sacatricot(c,720,1800,1.2)
    c.text(720,1580,"VIDE !",90,fill=RED,stroke=9)
    c.text(540,1060,"LA PELOTE A DISPARU",90,fill=RED,stroke=11); c.save('vide26.jpg')
def scene_traces26():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,250),(200,215,235))
    for i in range(8): c.d.ellipse(P(380+(i%2)*120,1880-i*110-45,380+(i%2)*120+50,1880-i*110+45),fill=(90,90,110))
    plume(c,800,1500,1.3)
    c.text(540,1060,"DES BOTTES...",116,fill=K,stroke=0); bas(c,"ET UNE PLUME DORÉE",GOLD,1250,60); c.save('traces26.jpg')
def scene_qui26():
    c=Canvas(); jour(c); gontran_noel(c,540,1880,0.7)
    for x in (160,920): c.text(x,1500,"?",180,fill=RED,stroke=10)
    c.text(540,1060,"PENDANT QU'ON",100,fill=W,stroke=11); bas(c,"LE REGARDAIT...",YEL,1250,64); c.save('qui26.jpg')
def scene_vote26():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); trousseau(c,540,1800,0.8)
    c.text(540,1060,"QUI A LES VRAIES CLÉS ?",62,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LE MAIRE",RED),("B · GONTRAN A MENTI",VIO),("C · L'AIGLE DORÉ",ORG)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,54,stroke=7)
    c.save('vote26.jpg')
def scene_like26():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE CE SOIR",60,fill=K,stroke=0)
    c.rect(130,1420,950,1600,RED,r=30,w=7*SS); c.text(540,1510,"TAGUE UN POTE",80,stroke=8); bas(c,"QUI PERD SES CLÉS",VIO,1700,56); c.save('like26.jpg')
SC26={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J26WANT: SC26[w]()
print('ok j26')
