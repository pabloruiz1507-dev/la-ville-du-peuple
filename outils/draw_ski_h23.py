# Scènes ski Histoire 23 (23/12 soir : aucun vote -> C épouvantail tricoté par mamie = faux Gontran ; l'aigle lâche le certificat ; Gontran né 31/12 23h59, grand yéti 1/1 minuit = Gontran plus vieux d'1 minute ; mais l'encre est fraîche : faux écrit ce matin ; l'aigle vole le stylo du maire)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H23WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j24 import *
from draw_ski_j24 import tremplin, aigle, gontran, helico, papier, couronne, jour, patinoire, bulle, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, wyeti, maire, nuitsol, FURD
from draw_ski_h17 import bitume
import draw_ski as S
def stylo(c,x,y,s=1.0,ang=-30):
    a=math.radians(ang); dx,dy=math.cos(a)*150*s,math.sin(a)*150*s
    c.line([(x-dx,y-dy),(x+dx,y+dy)],GOLD,int(26*SS*s)); c.circ(x+dx,y+dy,10*s,K,w=0)
def epouv(c,x,y,s=1.0):
    c.line([(x,y),(x,y-520*s)],(150,100,60),int(18*SS)); c.line([(x-260*s,y-380*s),(x+260*s,y-380*s)],(150,100,60),int(16*SS))
    gontran(c,x,y-170*s,0.85*s)
    for k in range(6): c.line([(x-120*s+k*45*s,y-260*s),(x-100*s+k*45*s,y-230*s)],(170,120,40),int(5*SS))
    for k in range(5): c.line([(x-60*s+k*30*s,y-60*s),(x-70*s+k*30*s,y)],(220,190,90),int(6*SS))
def certif(c,t1,t2,t3,col=K):
    c.poly([(90,1080),(990,1100),(980,1800),(100,1780)],(235,215,150))
    c.text(540,1180,"CERTIFICAT",64,fill=(120,80,40),stroke=0); c.text(540,1340,t1,80,fill=col,stroke=0)
    c.text(540,1490,t2,62,fill=K,stroke=0); c.text(540,1640,t3,88,fill=RED,stroke=0)
def scene_hook23():
    c=Canvas(); jour(c); aigle(c,540,1330,0.8); wyeti(c,210,1800,0.55); gontran(c,870,1800,0.55)
    c.text(540,1060,"UN CERTIFICAT",120,fill=GOLD,stroke=11); bas(c,"DEUX YÉTIS",W,1880,70); c.save('hook23.jpg')
def scene_choixC23():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · ÉPOUVANTAIL",76,stroke=8); bas(c,"TRICOTÉ PAR MAMIE",W,1700,62); c.save('choixC23.jpg')
def scene_tricot23():
    c=Canvas(); c.grad(0,0,1080,1920,(120,70,40),(200,140,90)); S.mamie(c,380,1700)
    for k in range(4): c.circ(760+(k%2)*130,1560+(k//2)*130,60,GOLD,w=5*SS)
    c.line([(470,1600),(700,1560)],(200,200,210),int(8*SS)); c.line([(470,1640),(700,1520)],(200,200,210),int(8*SS))
    c.text(540,1060,"LAINE DORÉE",120,fill=GOLD,stroke=11); bas(c,"TOUTE L'APRÈS-MIDI",W,1250,60); c.save('tricot23.jpg')
def scene_faux23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); epouv(c,540,1900,1.25)
    c.text(540,1060,"UN FAUX GONTRAN",104,fill=W,stroke=11); bas(c,"PLUS VRAI QUE LE VRAI",YEL,1880,56); c.save('faux23.jpg')
def scene_plante23():
    c=Canvas(); jour(c); tremplin(c,300,1900,1000,1500); aigle(c,880,1330,0.45); epouv(c,220,1900,0.75)
    c.text(540,1060,"L'AIGLE REGARDE...",100,fill=GOLD,stroke=11); c.save('plante23.jpg')
def scene_plonge23():
    c=Canvas(); jour(c); epouv(c,300,1900,0.7); aigle(c,760,1350,0.6,cert=False); papier(c,600,1560,0.35,25)
    for k in range(4): c.line([(900+k*30,1150+k*20),(1000+k*30,1100+k*20)],W,int(7*SS))
    c.text(540,1060,"IL OUVRE LE BEC !",104,fill=YEL,stroke=11); c.save('plonge23.jpg')
def scene_attrape23():
    c=Canvas(); jour(c); patinoire(c,1700); petit(c,540,1720,0.6,casque=False,bras=True); papier(c,540,1330,0.45,-8)
    for k in range(5): c.line([(160+k*40,1700+k*25),(320+k*40,1700+k*25)],W,int(7*SS))
    c.text(540,1060,"ATTRAPÉ !",150,fill=GRN,stroke=12); c.save('attrape23.jpg')
def scene_rends23():
    c=Canvas(); c.grad(0,0,1080,1920,(120,20,20),(220,80,60)); gontran(c,540,1720,0.85)
    for k in range(4): c.line([(120,1500+k*80),(300,1500+k*80)],W,int(8*SS))
    bulle(c,"« RENDS-MOI ÇA,","C'EST À MOI ! »"); c.save('rends23.jpg')
def scene_lit23():
    c=Canvas(); bg(c,True); S.mamie(c,300,1700); papier(c,700,1520,0.9,6)
    c.circ(255,1395,26,(200,230,255),w=5*SS); c.circ(325,1395,26,(200,230,255),w=5*SS)
    c.text(540,1060,"MAMIE LIT...",130,fill=W,stroke=11); c.save('lit23.jpg')
def scene_certg23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); certif(c,"GONTRAN","NÉ LE 31 DÉCEMBRE","23 H 59",GOLD); c.save('certg23.jpg')
def scene_certy23():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); certif(c,"LE GRAND YÉTI","NÉ LE 1ER JANVIER","MINUIT PILE",BLUE); c.save('certy23.jpg')
def scene_minute23():
    c=Canvas(); noir(c) if False else c.grad(0,0,1080,1920,(20,20,40),(60,60,100))
    c.circ(540,1520,330,W,w=10*SS)
    for k in range(12):
        a=math.radians(k*30); c.line([(540+math.sin(a)*290,1520-math.cos(a)*290),(540+math.sin(a)*320,1520-math.cos(a)*320)],K,int(8*SS))
    c.line([(540,1520),(540,1260)],K,int(14*SS)); c.line([(540,1520),(510,1300)],RED,int(8*SS))
    c.text(540,1060,"1 SEULE MINUTE !",110,fill=YEL,stroke=11); c.save('minute23.jpg')
def scene_rire23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); gontran(c,540,1720,0.85)
    bulle(c,"« LA MONTAGNE","EST À MOI ! »"); c.save('rire23.jpg')
def scene_stylo23():
    c=Canvas(); jour(c); maire(c,330,1880,0.8,mechant=True,plans=False); bitume(c,800,1800,0.7); stylo(c,500,1450,1.0)
    c.text(540,1060,"LE STYLO DORÉ",120,fill=GOLD,stroke=11); bas(c,"VENDUE À BITUME ?",W,1250,62); c.save('stylo23.jpg')
def scene_renifle23():
    c=Canvas(); bg(c,True); S.mamie(c,420,1700); papier(c,620,1420,0.5,-10)
    for k in range(3): c.d.arc(P(480-k*30,1380-k*30,560+k*30,1460+k*30),200,260,fill=W,width=int(6*SS))
    c.text(540,1060,"SNIF... SNIF...",120,fill=W,stroke=11); c.save('renifle23.jpg')
def scene_encre23():
    c=Canvas(); c.grad(0,0,1080,1920,(120,20,20),(220,80,60)); papier(c,540,1560,1.1,4)
    for k in range(5): random.seed(700+k); c.circ(random.randint(380,700),random.randint(1500,1750),18,(30,40,140),w=0)
    c.text(540,1060,"ENCRE FRAÎCHE !",116,fill=YEL,stroke=11); bas(c,"ÉCRIT CE MATIN",W,1250,70); c.save('encre23.jpg')
def scene_vole23():
    c=Canvas(); jour(c); gontran(c,300,1760,0.7); aigle(c,780,1330,0.5,cert=False); stylo(c,830,1450,0.6,-10)
    c.text(540,1060,"TOUT ROUGE !",130,fill=RED,stroke=11); c.save('vole23.jpg')
def scene_vote23():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); papier(c,540,1800,0.45,0)
    c.text(540,1060,"COMMENT PROUVER LE FAUX ?",58,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LA LOUPE DE MAMIE",RED),("B · LE PETIT YÉTI LÈCHE",BLUE),("C · LA SAGE-FEMME",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>20 else 54,stroke=7)
    c.save('vote23.jpg')
def scene_like23():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE DEMAIN",60,fill=K,stroke=0)
    c.rect(130,1420,950,1600,RED,r=30,w=7*SS); c.text(540,1510,"TAGUE UN POTE",80,stroke=8); bas(c,"QUI TRICHE TOUJOURS",VIO,1700,54); c.save('like23.jpg')
SC23={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H23WANT: SC23[w]()
print('ok h23')
