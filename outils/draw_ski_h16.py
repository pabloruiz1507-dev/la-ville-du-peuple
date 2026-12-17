# Scènes ski HISTOIRE 16 (chocolat géant, le grand yéti se réveille, signe un G, se rendort ; phares de la voiture du maire)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H16WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j17 import *
from draw_ski_j17 import maire, voiture, grotte, nuit, sol_n, petit, wyeti, demi, bas, bg, gsapin, neige_n, RED, BLUE, VIO, ORG, GRN, CHOC, OR, NOIR
from draw_ski_j15 import grande_tasse
from draw_ski_hist05 import bulldozer
from draw_ski_hist10 import phare
import draw_ski as S
def zz(c,x,y,n=3):
    for k in range(n): c.text(x+k*90,y-k*100,"Z",70+k*25,fill=W,stroke=7)
def acte(c,x,y,w,h,sig=None):
    c.rect(x,y,x+w,y+h,(250,248,235),r=10,w=6*SS)
    c.text(x+w/2,y+70,"ACTE DE PROPRIÉTÉ",44,fill=RED,stroke=0); c.text(x+w/2,y+140,"LA MONTAGNE = YÉTIS",38,fill=K,stroke=0)
    c.line([(x+60,y+h-90),(x+w-60,y+h-90)],K,4*SS); c.text(x+w/2,y+h-50,"SIGNATURE",30,fill=(120,120,120),stroke=0)
    if sig: c.text(x+170,y+h-150,sig,150,fill=(40,60,170),stroke=0)
def scene_hookh16():
    c=Canvas(); nuit(c); sol_n(c,1500); grotte(c,540,1750,1.9)
    for sx in (-1,1): c.circ(540+sx*80,1560,40,YEL,w=4*SS); c.circ(540+sx*80,1565,16,K,w=0)
    c.text(540,1080,"IL SE RÉVEILLE...",100,fill=YEL,stroke=10); bas(c,"ENFIN, PRESQUE !",W,1870,66); c.save('hookh16.jpg')
def scene_choixA16():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1300,RED,r=30,w=7*SS); c.text(540,1225,"A · CHOCOLAT CHAUD GÉANT",50,stroke=7)
    c.text(540,1080,"AUCUN VOTE...",90,fill=W,stroke=9); bas(c,"YVON CHOISIT A",YEL,1850,72); c.save('choixA16.jpg')
def scene_tasse16():
    c=Canvas(); nuit(c); sol_n(c,1600); grande_tasse(c,540,1680,0.9)
    c.text(540,1080,"50 LITRES",130,fill=YEL,stroke=11); bas(c,"BIEN CHAUDS",ORG,1880,66); c.save('tasse16.jpg')
def scene_pousse16():
    c=Canvas(); nuit(c); sol_n(c,1550); grotte(c,880,1700,1.0)
    bulldozer(c,200,1760,1.0); grande_tasse(c,560,1760,0.5)
    c.text(540,1080,"VROUM !",130,fill=YEL,stroke=11); bas(c,"MAMIE POUSSE LA TASSE",W,1880,52); c.save('pousse16.jpg')
def scene_odeur16():
    c=Canvas(); nuit(c); sol_n(c,1500); grotte(c,600,1750,1.7); grande_tasse(c,180,1800,0.45)
    for k in range(5): c.text(250+k*80,1420-k*20,"~",80,fill=(210,160,110),stroke=5)
    c.text(540,1080,"SNIF SNIF...",110,fill=YEL,stroke=10); c.save('odeur16.jpg')
def scene_silence16():
    c=Canvas(); nuit(c); sol_n(c,1550)
    for x in (180,420,660,900): S.sapin(c,x,1750,1.3,True)
    c.text(540,1080,"CHUUUT...",130,fill=W,stroke=10); bas(c,"SILENCE TOTAL",YEL,1880,66); c.save('silence16.jpg')
def scene_bras16():
    c=Canvas(); nuit(c); sol_n(c,1500); grotte(c,330,1750,1.6)
    c.line([(380,1600),(720,1500)],FUR,90*SS); c.circ(740,1495,70,FUR,w=5*SS); grande_tasse(c,800,1760,0.5)
    c.text(540,1080,"UN BRAS GÉANT !",100,fill=YEL,stroke=10); c.save('bras16.jpg')
def scene_slurp16():
    c=Canvas(); nuit(c); sol_n(c,1650); wyeti(c,540,1450,1.15,yeux='closed'); c.line([(600,1220),(820,1650)],(255,120,160),14*SS); grande_tasse(c,850,1800,0.45)
    c.text(540,1080,"SLUUURP !",130,fill=YEL,stroke=11); c.save('slurp16.jpg')
def scene_yeux16():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(30,30,55))
    for sx in (-1,1):
        c.circ(540+sx*200,1450,150,W,w=7*SS); c.circ(540+sx*200,1470,65,K,w=0); c.circ(565+sx*200,1430,22,W,w=0)
    c.text(540,1080,"UN ŒIL... PUIS DEUX",80,fill=YEL,stroke=9); c.save('yeux16.jpg')
def scene_stylo16():
    c=Canvas(); bg(c,True); S.mamie(c,170,1650); acte(c,360,1150,620,560)
    c.line([(700,1800),(900,1600)],(40,60,170),20*SS); c.text(540,1060,"VITE, UN STYLO !",90,fill=YEL,stroke=9); c.save('stylo16.jpg')
def scene_signe16():
    c=Canvas(); nuit(c); sol_n(c,1700); wyeti(c,300,1350,1.0); acte(c,520,1150,500,520)
    c.line([(480,1300),(700,1560)],(40,60,170),16*SS); c.text(540,1060,"IL SIGNE !",120,fill=GRN,stroke=10); c.save('signe16.jpg')
def scene_lettreG():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60)); acte(c,120,1150,840,680,"G")
    c.text(540,1060,"UNE LETTRE...",100,fill=YEL,stroke=10); c.save('lettreG.jpg')
def scene_baille16():
    c=Canvas(); nuit(c); sol_n(c,1700)
    c.circ(540,1450,330,FUR,w=6*SS); c.d.ellipse(P(380,1360,700,1720),fill=(120,30,40),outline=K,width=6*SS)
    for sx in (-1,1): c.d.arc(P(540+sx*120-35,1250,540+sx*120+35,1290),20,160,fill=K,width=6*SS)
    c.text(540,1060,"AAAAAHHH...",120,fill=YEL,stroke=10); c.save('baille16.jpg')
def scene_rendort16():
    c=Canvas(); nuit(c); sol_n(c,1500); neige_n(c,1600)
    c.d.ellipse(P(160,1500,920,1800),fill=FUR,outline=K,width=6*SS); c.circ(830,1560,120,FUR,w=6*SS)
    zz(c,720,1350); c.text(540,1080,"RRRRONFL !",140,fill=YEL,stroke=11); bas(c,"ENCORE PLUS FORT",W,1880,66); c.save('rendort16.jpg')
def scene_rien16():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,70),(120,90,110)); acte(c,120,1150,840,600,"G")
    c.text(540,1830,"ÇA NE VAUT RIEN",86,fill=RED,stroke=9); c.text(540,1060,"JUSTE UN G...",100,fill=YEL,stroke=10); c.save('rien16.jpg')
def scene_phares16():
    c=Canvas(); nuit(c); sol_n(c,1500)
    for x in (120,960): S.sapin(c,x,1700,1.2,True)
    phare(c,420,1560,40); phare(c,660,1560,40); c.rect(330,1590,750,1680,NOIR,r=30,w=4*SS)
    c.text(540,1080,"DANS LA NUIT...",100,fill=YEL,stroke=10); bas(c,"LA VOITURE DU MAIRE ?",W,1870,56); c.save('phares16.jpg')
def scene_j4h16():
    c=Canvas(); bg(c,True); grotte(c,540,1820,1.2); zz(c,640,1580)
    c.rect(240,1000,840,1330,W,r=30,w=7*SS); c.rect(240,1000,840,1110,(200,60,55),r=30,w=7*SS)
    c.text(540,1055,"DIMANCHE 20",56,stroke=5); c.text(540,1235,"J - 4",130,fill=(40,40,50),stroke=0); c.save('j4h16.jpg')
def scene_vote16():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"LE GARDER RÉVEILLÉ ?",64,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LE CAFÉ DE MAMIE",RED),("B · TROMPETTE DU PETIT YÉTI",BLUE),("C · PLONGEON PATINOIRE",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 52,stroke=7)
    c.save('vote16.jpg')
def scene_tague16():
    c=Canvas(); bg(c,True); grotte(c,540,1850,1.3); zz(c,640,1600)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI S'ENDORT EN PARLANT",W,1330,48); c.save('tague16.jpg')
SC16={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H16WANT: SC16[w]()
print('ok h16')
