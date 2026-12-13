# Jour 24 (13/12) : RÉVÉLATION. Midi sur la place, estrade 600 €. Monsieur A enlève le masque du maire → masque du banquier →
# MADAME ADÉLAÏDE, la maman du banquier (« M. B. », « A »), assise sur les épaules d'ALPHONSE (d'où 2 m et le 46).
# Atchoums = son rhume ; bonbons roses = 12/jour. « 40 ans que je rêve d'être maire. » Banquier : « Maman ?! le pyjama ! »
# Alphonse voulait une chambre avec fenêtre. Construit : ESTRADE 600, CELLULE MAMIE (fauteuil à bascule) 1 500, SAPIN géant 2 000.
# Caisse 7 280 + 3 520 = 10 800 → RESTE 6 700 €. Fin : « Tu crois que j'ai fait ça toute seule ? » talkie n°3 : « Maman… plan B. »
# Vote : que faire de Madame A ? A cellule / B adjointe au maire / C tricoter des écharpes pour la ville.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour24.py SCENES_DIR/ [noms...]
# Réutilisables : estrade(), sapin_noel(), fauteuil_bascule(), madame_a(), regle_2m().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, RED, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon, horloge
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import masque_maire, papier_note
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import silhouette
import draw_jour18
from draw_jour18 import alphonse, cellule_barreaux
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import chaussure46
import draw_jour22; draw_jour22.OUTD=OUTD
from draw_jour22 import echarpe, guirlande
import draw_hist21; draw_hist21.OUTD=OUTD
from draw_hist21 import masque_sur
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import nez
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import maman_banquier, mouchoir_brode
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=7280
DEP=[("Estrade",600),("Cellule mamie",1500),("Sapin géant",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255); BOIS=(150,95,55)

# ---------- éléments ----------
def estrade(c,cx,base,w=760,h=170):
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),120,14,shape='rect',r=10)
    c.rect(cx-w/2,base-h,cx+w/2,base,BOIS,r=10,w=LW)
    for k in range(1,4): c.line([(cx-w/2+10,base-h+k*h/4),(cx+w/2-10,base-h+k*h/4)],(120,75,40),4*SS)
    c.rect(cx-w/2-20,base-h-30,cx+w/2+20,base-h,ROUGE,r=8,w=LW)
    for k in range(6): c.circ(cx-w/2+40+k*(w-80)/5,base-h-15,10,JAUNE,w=2*SS)
def sapin_noel(c,x,base,s=1.0):
    c.rect(x-40*s,base-120*s,x+40*s,base,(120,75,40),r=6,w=LW)
    for k,(w,y) in enumerate(((330,-120),(270,-330),(200,-520),(130,-690))):
        c.poly([(x-w*s,base+y*s),(x+w*s,base+y*s),(x,base+(y-260)*s)],(40,150,70),w=LW)
    rnd=random.Random(3)
    for _ in range(18):
        yy=rnd.uniform(base-860*s,base-140*s); half=(base-yy)/860*0
        xx=x+rnd.uniform(-1,1)*((yy-(base-900*s))/ (760*s))*260*s
        c.circ(xx,yy,16*s,rnd.choice((ROUGE,JAUNE,BLEU,ROSE,BLANC)),w=3*SS)
    pts=[(x+math.cos(a*math.pi/5-math.pi/2)*(70*s if a%2==0 else 30*s), base-960*s+math.sin(a*math.pi/5-math.pi/2)*(70*s if a%2==0 else 30*s)) for a in range(10)]
    c.poly(pts,JAUNE,w=LW)
def fauteuil_bascule(c,x,base,s=1.0):
    c.d.arc(P(x-200*s,base-80*s,x+200*s,base+40*s),20,160,fill=K,width=int(16*SS))
    c.d.arc(P(x-200*s,base-80*s,x+200*s,base+40*s),20,160,fill=BOIS,width=int(9*SS))
    c.rect(x-130*s,base-160*s,x+130*s,base-110*s,BOIS,r=10,w=LW)
    c.rect(x+70*s,base-460*s,x+130*s,base-140*s,BOIS,r=12,w=LW)
    c.rect(x-110*s,base-200*s,x+80*s,base-150*s,(200,60,80),r=12,w=4*SS)
    for dx in (-110,90): c.line([(x+dx*s,base-110*s),(x+dx*s,base-40*s)],K,10*SS)
def maman(c,x,y,s=1.0):
    "Maman du banquier (chapeau rose posé SUR la tête, collier de perles)."
    person(c,x,y,s,seed=63)
    for k in range(7): c.circ(x-60*s+k*20*s,y+75*s+abs(k-3)*-6*s+18*s,9*s,BLANC,w=2*SS)
    c.d.chord(P(x-40*s,y-62*s,x+40*s,y-2*s),180,360,fill=ROSE,outline=K,width=int(4*SS))
    c.d.ellipse(P(x-75*s,y-42*s,x+75*s,y-18*s),fill=ROSE,outline=K,width=int(4*SS))
    c.circ(x+30*s,y-40*s,9*s,BLANC,w=2*SS)
def madame_a(c,x,y,s=1.0):
    "Maman du banquier avec l'écharpe du maire volée."
    maman(c,x,y,s)
    c.line([(x-35*s,y+25*s),(x+35*s,y+110*s)],(40,90,215),16*s*SS); c.line([(x-35*s,y+25*s),(x+35*s,y+110*s)],ROUGE,6*s*SS)
def regle_2m(c,x,y0,y1):
    c.rect(x-30,y0,x+30,y1,JAUNE,r=6,w=4*SS)
    for k in range(11):
        yy=y0+k*(y1-y0)/10; c.line([(x-30,yy),(x+(10 if k%5 else 25),yy)],K,4*SS)
    c.text(x+110,y0+30,"2 M",60,fill=ROUGE,stroke=6)
def ciel_midi(c): sky(c,h=1920); grass(c,1780)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_midi_masque():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,120),(250,150,80))
    horloge(c,250,1130,140,h=12,m=0)
    masque_maire(c,640,1450,380)
    c.rect(90,1790,990,1890,ROUGE,r=24,w=6*SS); c.text(540,1840,"MIDI : IL SE DÉMASQUE !",56,stroke=6)
    save(c,'midi_masque.jpg')
def scene_jour24():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,(255,248,230),r=30,w=LW); c.text(540,1050,"JOUR 24",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LA RÉVÉLATION",50,fill=BLEU,stroke=0)
    save(c,'jour24.jpg')
def scene_place_foule():
    c=from_bg(OUTD+'mairie.jpg')
    for i,x in enumerate((90,250,410,670,830,990)): person(c,x,1770,0.75,seed=80+i)
    papier_note(c,330,1350,750,1620,["Discours de","NON-adieu"],50)
    c.text(540,1050,f"{HAB} HABITANTS",84,fill=BLANC,stroke=8)
    save(c,'place_foule.jpg')
def scene_estrade():
    c=Canvas(); ciel_midi(c)
    estrade(c,540,1800)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1350,"ESTRADE",110,fill=BLANC,stroke=9)
    save(c,'estrade.jpg')
def scene_grand_a():
    c=Canvas(); ciel_midi(c)
    estrade(c,540,1900,900,150)
    masque_sur(c,540,1250,1.4,echarpe_=True)
    tampon(c,190,1060,"DONG",JAUNE,-10,64); tampon(c,880,1080,"DONG",JAUNE,8,64)
    save(c,'grand_a.jpg')
def scene_masque_banquier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,120),(250,150,80))
    masque_maire(c,250,1700,200)
    banquier(c,620,1350,2.0)
    tampon(c,540,1030,"ENCORE UN MASQUE !",ROUGE,-5,72)
    save(c,'masque_banquier.jpg')
def scene_tete_mamie():
    c=Canvas(); c.grad(0,0,1080,1920,(255,200,225),(255,150,190))
    c.glow(540,1400,330,(255,255,230),170)
    maman(c,540,1380,2.6)
    c.text(540,1060,"UNE MAMIE ?!",110,fill=BLANC,stroke=9)
    save(c,'tete_mamie.jpg')
def scene_madame_a():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,110),(150,70,150))
    c.text(830,1350,"A",420,fill=JAUNE,stroke=14)
    madame_a(c,340,1380,2.2)
    c.rect(60,1780,1020,1890,(255,248,230),r=24,w=LW); c.text(540,1835,"MADAME ADÉLAÏDE",64,fill=ROUGE,stroke=0)
    c.text(540,1040,"LA MAMAN DU BANQUIER",58,fill=BLANC,stroke=7)
    save(c,'madame_a.jpg')
def scene_deux_metres():
    c=Canvas(); ciel_midi(c)
    masque_sur(c,480,1150,1.3,echarpe_=False)
    regle_2m(c,880,1000,1780)
    c.text(480,1860,"DEUX MÈTRES ?!",72,fill=BLANC,stroke=8)
    save(c,'deux_metres.jpg')
def scene_epaules():
    c=Canvas(); ciel_midi(c)
    alphonse(c,540,1560,1.5,joues=False)
    madame_a(c,540,1320,1.3)
    c.text(540,1050,"SUR ALPHONSE !",100,fill=JAUNE,stroke=9)
    save(c,'epaules.jpg')
def scene_chaussures46():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    chaussure46(c,540,1450,1.5)
    c.rect(170,1720,910,1840,(255,248,230),r=20,w=LW); c.text(540,1780,"= ALPHONSE",70,fill=ROUGE,stroke=0)
    save(c,'chaussures46.jpg')
def scene_indices():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    nez(c,280,1300,2.2); mouchoir_brode(c,280,1620,0.6)
    c.text(280,1060,"ATCHOUM",70,fill=ROUGE,stroke=6)
    for k in range(12): bonbon(c,640+(k%3)*130,1180+(k//3)*150,ROSE,1.0)
    c.text(780,1810,"12 PAR JOUR",64,fill=ROSE,stroke=7)
    save(c,'indices.jpg')
def scene_reve_maire():
    c=Canvas(); ciel_midi(c); estrade(c,540,1920,900,150)
    madame_a(c,330,1450,2.0)
    bulle(c,480,980,1050,1330,"40 ANS QUE JE\nRÊVE D'ÊTRE\nMAIRE !",54,tail=(420,1400))
    save(c,'reve_maire.jpg')
def scene_banquier_maman():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    banquier(c,330,1420,1.7)
    c.rect(220,1540,440,1800,(170,200,255),r=16,w=4*SS)
    for k in range(4): c.line([(225,1580+k*55),(435,1580+k*55)],BLANC,5*SS)
    bulle(c,500,990,1050,1330,"MAMAN ?!\nLE PYJAMA,\nC'ÉTAIT TOI ?!",50,tail=(430,1400))
    save(c,'banquier_maman.jpg')
def scene_alphonse_fenetre():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    c.rect(600,1050,960,1400,(150,210,255),r=10,w=LW); c.line([(780,1050),(780,1400)],K,LW); c.line([(600,1225),(960,1225)],K,LW)
    c.circ(880,1130,40,JAUNE,w=3*SS)
    alphonse(c,330,1420,1.6,joues=False)
    c.rect(140,1760,940,1880,(255,248,230),r=20,w=LW); c.text(540,1820,"JUSTE UNE FENÊTRE…",60,fill=BLEU,stroke=0)
    save(c,'alphonse_fenetre.jpg')
def scene_cellule_mamie():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1700,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,540,1690,1.3)
    cellule_barreaux(c,150,1120,930,1700)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"1 500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1840,"CELLULE SPÉCIALE MAMIE",58,fill=BLANC,stroke=7)
    save(c,'cellule_mamie.jpg')
def scene_sapin():
    c=from_bg(OUTD+'mairie.jpg')
    sapin_noel(c,540,1880,0.95)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    c.rect(40,980,520,1070,(40,150,70),r=14,w=4*SS); c.text(280,1025,f"RESTE {fr(RESTE)} €".replace("€","EUROS"),40,fill=BLANC,stroke=4)
    save(c,'sapin.jpg')
def scene_vers_cellule():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    madame_a(c,540,1420,2.0)
    for x in (230,850): person(c,x,1500,1.2,seed=12+x)
    c.text(540,1060,"ELLE SOURIT…",100,fill=BLANC,stroke=8)
    save(c,'vers_cellule.jpg')
def scene_toute_seule():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    madame_a(c,330,1480,2.1)
    bulle(c,450,990,1050,1360,"TU CROIS QUE\nJ'AI FAIT ÇA\nTOUTE SEULE ?",50,tail=(420,1430))
    save(c,'toute_seule.jpg')
def scene_talkie_sac():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(70,40,80))
    c.d.rounded_rectangle(P(240,1450,840,1880),radius=60*SS,fill=ROSE,outline=K,width=LW)
    c.d.arc(P(380,1300,700,1600),180,360,fill=K,width=int(14*SS))
    talkie(c,540,1350,1.1)
    c.text(540,1030,"KSSHT !",130,fill=JAUNE,stroke=10)
    save(c,'talkie_sac.jpg')
def scene_plan_b():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(60,20,40))
    talkie(c,300,1500,1.0)
    c.rect(470,1150,1040,1700,(255,248,230),r=24,w=LW)
    c.text(755,1280,"« MAMAN…",64,fill=STYLO,stroke=0); c.text(755,1400,"ON PASSE",64,fill=STYLO,stroke=0)
    c.text(755,1540,"AU PLAN B »",72,fill=ROUGE,stroke=0)
    c.text(540,1830,"QUI PARLE ?!",90,fill=BLANC,stroke=8)
    save(c,'plan_b.jpg')
def scene_question24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"ON FAIT QUOI DE MADAME A ?",44,stroke=6)
    for i,nom in enumerate(["LA CELLULE","ADJOINTE AU MAIRE","TRICOTER DES ÉCHARPES"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,44 if len(nom)>16 else 52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question24.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
