# Jour 25 (14/12) : l'écharpe « MAIRE : A. » n'a été apportée par personne : c'est la MÊME écharpe (300 m) qui va de la cellule mamie
# (Madame A tricote encore l'autre bout) jusqu'au bureau du maire. Celle qui a porté le bout = LULU, 5 ans, la plus petite des 6 enfants
# du banquier, qui passe entre les barreaux (« Mamie m'a dit : va porter l'écharpe au monsieur, c'est un cadeau »). Réponse C.
# Construit : BARREAUX SERRÉS cellule mamie 300, GARDERIE 2 500, MARCHÉ DE NOËL 3 000. Caisse 6 700 + 3 520 = 10 220 → RESTE 4 420 €.
# Arsène ouvre un chalet de bonbons face au commissariat. Soir : lettre au Père Noël au stylo bleu « je veux la mairie. Signé : B. »
# Vote : qui l'a écrite ? A banquier / B Lulu / C Madame A.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour25.py SCENES_DIR/ [noms...]
# Réutilisables : lulu(), barreaux_serres(), garderie(), chalet_noel(), marche_noel(), lettre_pere_noel(), regle_1m().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon, horloge
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_jour18
from draw_jour18 import cellule_barreaux
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import fond_bureau, stylo_bleu
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, sac_bonbons
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel, fauteuil_bascule, maman, estrade
import draw_hist23; draw_hist23.OUTD=OUTD
from draw_hist23 import tricot, aiguilles, enfant_pyjama, PYJ, cartouche
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=6700
DEP=[("Barreaux serrés",300),("Garderie",2500),("Marché de Noël",3000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255); BOIS=(150,95,55)
CREME=(255,248,230)

# ---------- éléments ----------
def lulu(c,x,y,s=1.0,bout=True):
    "Lulu, 5 ans, la plus petite des enfants du banquier : pyjama rose, couettes, tient le bout de l'écharpe."
    enfant_pyjama(c,x,y,s,1,bonbon_=False)
    for dx in (-48,48):
        c.circ(x+dx*s,y-8*s,16*s,(120,70,40),w=3*SS); c.circ(x+dx*1.25*s,y+4*s,8*s,ROSE,w=2*SS)
    if bout: tricot(c,[(x+30*s,y+70*s),(x+120*s,y+60*s),(x+220*s,y+90*s)],larg=int(30*s))
def regle_1m(c,x,y0,y1):
    c.rect(x-30,y0,x+30,y1,JAUNE,r=6,w=4*SS)
    for k in range(11):
        yy=y0+k*(y1-y0)/10; c.line([(x-30,yy),(x+(10 if k%5 else 25),yy)],K,4*SS)
    c.text(x+110,y0+30,"1 M",60,fill=ROUGE,stroke=6)
def barreaux_serres(c,x0,y0,x1,y1):
    c.rect(x0,y0-20,x1,y0+10,(90,95,110),r=6,w=4*SS); c.rect(x0,y1-10,x1,y1+20,(90,95,110),r=6,w=4*SS)
    n=int((x1-x0)/38)
    for k in range(n+1):
        xx=x0+k*(x1-x0)/n; c.line([(xx,y0),(xx,y1)],K,14*SS); c.line([(xx,y0),(xx,y1)],(150,155,170),7*SS)
def garderie(c,cx,base,s=1.0):
    w,h=620*s,380*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(255,236,180),r=16,w=LW)
    c.poly([(cx-w/2-40,base-h+10),(cx,base-h-200*s),(cx+w/2+40,base-h+10)],(120,200,250),w=LW)
    c.rect(cx-60*s,base-190*s,cx+60*s,base,(230,120,90),r=10,w=LW)
    for dx in (-210,150): c.rect(cx+dx*s,base-280*s,cx+(dx+80)*s,base-180*s,(150,210,255),r=8,w=4*SS)
    for i,col in enumerate(((255,90,90),(255,210,60),(100,200,120),(90,140,255))):
        c.rect(cx-w/2+30+i*60*s,base-h-60*s+(i%2)*8,cx-w/2+80+i*60*s,base-h-10*s+(i%2)*8,col,r=6,w=3*SS)
    c.rect(cx-200*s,base-h+20*s,cx+200*s,base-h+80*s,CREME,r=10,w=4*SS); c.text(cx,base-h+50*s,"GARDERIE",44*s,fill=ROUGE,stroke=0)
def chalet_noel(c,x,base,s=1.0,col=(170,110,60),enseigne="",fc=ROUGE):
    w,h=300*s,220*s
    c.shadow((x-w/2+12,base-h+12,x+w/2+12,base+12),100,10,shape='rect',r=8)
    c.rect(x-w/2,base-h,x+w/2,base,col,r=6,w=LW)
    for k in range(1,5): c.line([(x-w/2+6,base-h+k*h/5),(x+w/2-6,base-h+k*h/5)],dark(col,0.8),4*SS)
    c.rect(x-w/2+25,base-h+40*s,x+w/2-25,base-h+130*s,(255,230,170),r=6,w=4*SS)
    c.poly([(x-w/2-30,base-h+10),(x,base-h-120*s),(x+w/2+30,base-h+10)],(200,60,55),w=LW)
    c.poly([(x-w/2-30,base-h+10),(x,base-h-120*s),(x,base-h-95*s),(x-w/2,base-h+10)],(250,250,255),w=0)
    for k in range(7): c.circ(x-w/2+10+k*(w-20)/6,base-h+18,8*s,(JAUNE,ROUGE,BLEU)[k%3],w=2*SS)
    if enseigne:
        c.rect(x-w/2+10,base-60*s,x+w/2-10,base-10*s,CREME,r=8,w=3*SS); c.text(x,base-35*s,enseigne,min(40,260/max(4,len(enseigne))*1.6)*s,fill=fc,stroke=0)
def marche_noel(c,base=1880):
    for i,(x,col,t) in enumerate([(190,(170,110,60),"VIN CHAUD"),(540,(150,95,55),"CRÊPES"),(890,(180,120,70),"JOUETS")]):
        chalet_noel(c,x,base,1.0,col,t)
def lettre_pere_noel(c,x0,y0,x1,y1,lignes,size=50):
    c.shadow((x0+14,y0+16,x1+14,y1+16),110,14,shape='rect',r=10)
    c.rect(x0,y0,x1,y1,(255,252,240),r=10,w=LW)
    for k in range(int((y1-y0-40)/70)): c.line([(x0+30,y0+90+k*70),(x1-30,y0+90+k*70)],(190,210,240),3*SS)
    c.circ(x1-70,y0+70,40,ROUGE,w=4*SS); c.text(x1-70,y0+70,"PN",30,fill=BLANC,stroke=0)
    for k,l in enumerate(lignes): c.text((x0+x1)/2,y0+70+k*(size+28),l,size,fill=STYLO,stroke=0)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def neige(c,n=60,seed=4):
    r=random.Random(seed)
    for _ in range(n): c.circ(r.uniform(0,1080),r.uniform(960,1900),r.uniform(5,11),BLANC,w=0)

# ---------- scènes ----------
def scene_un_metre():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    tricot(c,[(1080,1400),(850,1460),(650,1420),(480,1500)])
    from draw_hist17 import silhouette
    silhouette(c,330,1400,0.85)
    regle_1m(c,620,1400,1880)
    c.rect(60,980,1020,1100,ROUGE,r=24,w=6*SS); c.text(540,1040,"LE COUPABLE : 1 MÈTRE",56,stroke=6)
    save(c,'un_metre.jpg')
def scene_jour25():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 25",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"L'ÉCHARPE SANS FIN",50,fill=BLEU,stroke=0)
    save(c,'jour25.jpg')
def scene_zero_vote():
    c=from_bg(OUTD+'mairie.jpg')
    c.text(540,1050,f"{HAB} HABITANTS",84,fill=BLANC,stroke=8)
    c.rect(250,1250,830,1500,CREME,r=24,w=LW); c.text(540,1330,"VOTES D'HIER :",50,fill=(40,40,60),stroke=0)
    c.text(540,1430,"ZÉRO",100,fill=ROUGE,stroke=0)
    c.text(540,1850,"ENQUÊTE EN SOLO",64,fill=BLANC,stroke=7)
    save(c,'zero_vote.jpg')
def scene_tire_echarpe():
    c=Canvas(); fond_bureau(c)
    c.rect(80,1380,1000,1500,(120,80,50),r=12,w=LW)
    tricot(c,[(940,1350),(700,1320),(480,1360),(300,1500),(200,1700),(120,1920)])
    tampon(c,620,1680,"SANS FIN !",ROUGE,-6,90)
    c.text(540,1100,"JE TIRE…",100,fill=BLANC,stroke=8)
    save(c,'tire_echarpe.jpg')
def scene_suivre_laine():
    c=Canvas(); sky(c,h=1920); grass(c,1700)
    c.rect(0,1600,1080,1760,(206,200,192),w=0)
    pts=[(1080,1500),(860,1560),(700,1650),(520,1620),(360,1700),(160,1660),(0,1720)]
    tricot(c,pts,larg=34)
    for i,(x,t) in enumerate([(200,"COULOIR"),(540,"ESCALIER"),(880,"RUE")]):
        c.rect(x-150,1020+i*110,x+150,1100+i*110,CREME,r=14,w=4*SS); c.text(x,1060+i*110,t,46,fill=BLEU,stroke=0)
        if i<2: c.poly([(x+170,1060+i*110),(x+220,1090+i*110),(x+170,1120+i*110)],JAUNE,w=3*SS)
    save(c,'suivre_laine.jpg')
def scene_cellule_bout():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1700,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,540,1690,1.3); maman(c,520,1330,1.6); aiguilles(c,520,1500,1.0)
    tricot(c,[(470,1540),(380,1620),(260,1690),(60,1760),(0,1800)])
    cellule_barreaux(c,150,1120,930,1700)
    c.rect(560,980,1040,1090,ROUGE,r=20,w=6*SS); c.text(800,1035,"300 MÈTRES !",56,stroke=5)
    c.text(300,1035,"MÊME ÉCHARPE",50,fill=BLANC,stroke=6)
    save(c,'cellule_bout.jpg')
def scene_qui_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    tricot(c,[(0,1500),(300,1450),(600,1520),(900,1460),(1080,1500)])
    c.text(540,1150,"QUI L'A PORTÉE",90,fill=BLANC,stroke=8); c.text(540,1270,"JUSQU'ICI ?",90,fill=JAUNE,stroke=8)
    c.text(540,1750,"?",300,fill=BLANC,stroke=12)
    save(c,'qui_porte.jpg')
def scene_petite_voix():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    for k in range(6): tricot(c,[(120+k*20,1880-k*60),(540,1820-k*70),(960-k*20,1880-k*60)])
    c.circ(500,1560,10,K,w=0); c.circ(560,1560,10,K,w=0)
    bulle(c,300,1000,900,1300,"C'EST MOI !",80,tail=(520,1500))
    save(c,'petite_voix.jpg')
def scene_lulu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1760,1080,1920,(200,150,170),w=5*SS)
    cellule_barreaux(c,80,1130,1000,1760)
    lulu(c,520,1450,1.9)
    c.rect(60,980,1020,1090,CREME,r=22,w=LW); c.text(540,1035,"LULU, 5 ANS",70,fill=ROUGE,stroke=0)
    c.text(540,1860,"ELLE PASSE ENTRE LES BARREAUX !",42,fill=BLANC,stroke=6)
    save(c,'lulu.jpg')
def scene_cadeau_lulu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    lulu(c,280,1560,2.0)
    bulle(c,440,990,1050,1380,"MAMIE M'A DIT :\nVA PORTER\nL'ÉCHARPE AU\nMONSIEUR !",46,tail=(380,1450))
    c.text(760,1700,"C'EST UN",70,fill=ROUGE,stroke=7); c.text(760,1800,"CADEAU !",80,fill=ROUGE,stroke=7)
    save(c,'cadeau_lulu.jpg')
def scene_reponse_c():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","UN DES ENFANTS"]):
        y=1150+i*150; ok=(i==2)
        c.rect(130,y-60,950,y+60,(120,220,120) if ok else (180,180,195),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    tampon(c,760,1700,"RÉPONSE C !",(40,150,70),-8,90)
    save(c,'reponse_c.jpg')
def scene_caisse25():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 24",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse25.jpg')
def scene_barreaux_serres():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1760,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,540,1750,1.2)
    barreaux_serres(c,80,1130,1000,1760)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1860,"BARREAUX SERRÉS",70,fill=BLANC,stroke=7)
    save(c,'barreaux_serres.jpg')
def scene_garderie():
    c=Canvas(); sky(c,h=1920); grass(c,1780)
    garderie(c,540,1800,1.2)
    for i in range(6): enfant_pyjama(c,110+i*172,1800,0.6,i)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'garderie.jpg')
def scene_marche_noel():
    c=from_bg(OUTD+'mairie.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(20,20,60,90))); c.d=ImageDraw.Draw(c.img)
    marche_noel(c,1880); neige(c,50)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"3 000 EUROS",50,fill=ROUGE,stroke=0)
    c.text(300,1180,"MARCHÉ",90,fill=BLANC,stroke=8); c.text(300,1290,"DE NOËL",90,fill=JAUNE,stroke=8)
    save(c,'marche_noel.jpg')
def scene_reste25():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=(40,150,70),stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste25.jpg')
def scene_chalet_arsene():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,40,9)
    chalet_noel(c,300,1820,1.3,(255,150,200),"BONBONS",ROUGE)
    c.rect(700,1400,1040,1820,(150,190,255),r=10,w=LW); c.rect(720,1420,1020,1500,CREME,r=8,w=3*SS)
    c.text(870,1460,"POLICE",50,fill=BLEU,stroke=0)
    arsene(c,560,1520,1.1)
    c.text(540,1080,"JUSTE EN FACE…",80,fill=BLANC,stroke=8)
    save(c,'chalet_arsene.jpg')
def scene_lettre_arrive():
    c=Canvas(); nuit(c); lune(c); neige(c,40,2)
    from draw_hist06 import enveloppe
    enveloppe(c,540,1450,2.4,-8)
    c.rect(150,1700,930,1820,CREME,r=20,w=LW); c.text(540,1760,"POUR LE PÈRE NOËL",58,fill=ROUGE,stroke=0)
    c.text(540,1080,"CE SOIR…",100,fill=BLANC,stroke=8)
    save(c,'lettre_arrive.jpg')
def scene_lettre_mairie():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(60,20,40))
    lettre_pere_noel(c,90,1000,990,1760,["Cher Père Noël,","pour Noël,","je veux…","LA MAIRIE."],58)
    stylo_bleu(c,880,1800,30,1.2)
    save(c,'lettre_mairie.jpg')
def scene_signe_b():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.text(540,1130,"SIGNÉ :",90,fill=(40,40,60),stroke=0)
    c.text(540,1420,"B.",360,fill=STYLO,stroke=14)
    c.rect(60,1700,520,1820,CREME,r=20,w=LW); c.text(290,1760,"BANQUIER ?",54,fill=ROUGE,stroke=0)
    c.rect(560,1700,1020,1820,CREME,r=20,w=LW); c.text(790,1760,"BISOUS ?",54,fill=ROSE,stroke=0)
    save(c,'signe_b.jpg')
def scene_question25():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A ÉCRIT LA LETTRE ?",48,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","LULU","MADAME A"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question25.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
