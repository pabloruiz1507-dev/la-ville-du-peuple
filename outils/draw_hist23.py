# Histoire 23 (13/12 soir) : Madame A tricote dans sa cellule mamie une écharpe très longue « pour ta retraite » ; talkie n°3 confisqué.
# Minuit : le SAPIN GÉANT avance tout seul vers la mairie ; dessous, 6 paires de bottes = 6 ENFANTS en pyjama (petits-enfants
# d'Adélaïde, enfants du BANQUIER) : plan B = bloquer la porte de la mairie avec le sapin. « Papa, c'est toi qui as dit plan B ! »
# Banquier : « plan B… comme bûche de Noël ! ». Arsène sort aussi du sapin (livreur). Retour au bureau : écharpe finie brodée
# « MAIRE : A. » alors que la cellule est fermée à clé. Vote : qui l'a apportée ? A banquier / B Alphonse / C un des enfants.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist23.py SCENES_DIR/ [noms...]
# Réutilisables : tricot(), enfant_pyjama(), bottes(), sapin_pieds().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon, horloge
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import papier_note
import draw_jour18
from draw_jour18 import cellule_barreaux, alphonse
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import fond_bureau
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, sac_bonbons
import draw_jour22; draw_jour22.OUTD=OUTD
from draw_jour22 import lampe_secours
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel, fauteuil_bascule, maman, madame_a
HAB=int(os.environ.get('HABITANTS','352'))
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
PYJ=[(170,200,255),(255,200,220),(190,240,190),(255,230,150),(220,190,255),(255,180,150)]

# ---------- éléments ----------
def tricot(c,pts,col=ROSE,larg=46):
    "Écharpe tricotée qui serpente le long des points donnés (rayures)."
    for i in range(len(pts)-1):
        c.line([pts[i],pts[i+1]],K,(larg+10)*SS); c.line([pts[i],pts[i+1]],col if i%2 else BLANC,larg*SS)
    for p in pts[1:-1]: c.circ(p[0],p[1],larg/2,ROSE,w=0)
def aiguilles(c,x,y,s=1.0):
    c.line([(x-90*s,y-60*s),(x+50*s,y+40*s)],(150,150,160),9*SS); c.line([(x+90*s,y-60*s),(x-50*s,y+40*s)],(150,150,160),9*SS)
    c.circ(x-90*s,y-60*s,10*s,JAUNE,w=2*SS); c.circ(x+90*s,y-60*s,10*s,JAUNE,w=2*SS)
def enfant_pyjama(c,x,y,s=1.0,i=0,bonbon_=True):
    "Enfant du banquier en pyjama rayé + bonnet."
    person(c,x,y,s,seed=90+i)
    col=PYJ[i%6]
    c.rect(x-34*s,y+20*s,x+34*s,y+110*s,col,r=int(26*s),w=4*SS)
    for k in range(3): c.line([(x-30*s,y+40*s+k*24*s),(x+30*s,y+40*s+k*24*s)],BLANC,4*SS)
    c.d.chord(P(x-34*s,y-40*s,x+34*s,y+10*s),180,360,fill=col,outline=K,width=int(4*SS))
    c.circ(x+30*s,y-30*s,10*s,BLANC,w=2*SS)
    if bonbon_: c.circ(x+12*s,y+14*s,7*s,ROSE,w=2*SS)
def bottes(c,x,y,s=1.0,col=ROUGE):
    for dx in (-30,30):
        c.rect(x+dx*s-18*s,y-70*s,x+dx*s+18*s,y,col,r=8,w=4*SS)
        c.d.rounded_rectangle(P(x+dx*s-18*s,y-22*s,x+dx*s+38*s,y+8*s),radius=int(10*s*SS),fill=col,outline=K,width=int(4*SS))
def sapin_pieds(c,x,base,s=1.0):
    "Sapin géant avec 6 paires de bottes dessous."
    sapin_noel(c,x,base-60*s,s)
    for i in range(6): bottes(c,x-250*s+i*100*s,base,0.7*s,PYJ[i])
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def cartouche(c,txt,y=1040,col=(255,248,230),fc=ROUGE,size=60):
    c.rect(90,y-55,990,y+55,col,r=22,w=LW); c.text(540,y,txt,size,fill=fc,stroke=0)

# ---------- scènes ----------
def scene_sapin_marche():
    c=Canvas(); nuit(c); lune(c)
    c.rect(0,1800,1080,1920,(230,235,245),w=0)
    sapin_pieds(c,560,1880,0.95)
    for k in range(4): c.line([(150-k*30,1500+k*80),(260-k*30,1500+k*80)],BLANC,8*SS)
    c.rect(60,980,700,1080,ROUGE,r=20,w=6*SS); c.text(380,1030,"IL MARCHE TOUT SEUL !",50,stroke=5)
    save(c,'sapin_marche.jpg')
def scene_cellule_tricot():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1700,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,540,1690,1.3); maman(c,520,1330,1.6); aiguilles(c,520,1500,1.0)
    tricot(c,[(470,1540),(380,1620),(260,1690),(180,1760)])
    cellule_barreaux(c,150,1120,930,1700)
    cartouche(c,"22 H 00",1030,fc=BLEU,size=70)
    save(c,'cellule_tricot.jpg')
def scene_echarpe_longue():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    pts=[(540,1000+k*0) for k in range(1)]
    pts=[]; 
    for k in range(9): pts.append((180 if k%2 else 900, 1000+k*110))
    tricot(c,pts)
    aiguilles(c,900,1880,1.2)
    c.text(540,1300,"TRÈS,",110,fill=BLANC,stroke=9); c.text(540,1460,"TRÈS LONGUE",110,fill=BLANC,stroke=9)
    save(c,'echarpe_longue.jpg')
def scene_retraite():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    maman(c,300,1520,2.0); aiguilles(c,300,1720,1.1)
    bulle(c,420,990,1050,1360,"POUR TA\nRETRAITE,\nMONSIEUR\nLE MAIRE !",48,tail=(380,1420))
    tricot(c,[(380,1760),(600,1800),(820,1760),(1000,1820)])
    save(c,'retraite.jpg')
def scene_talkie_confisque():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    talkie(c,700,1400,1.3)
    tampon(c,560,1720,"CONFISQUÉ",ROUGE,-8,100)
    c.text(540,1040,"TALKIE N° 3",90,fill=BLANC,stroke=8)
    save(c,'talkie_confisque.jpg')
def scene_ronde_minuit():
    c=Canvas(); nuit(c)
    horloge(c,800,1180,150,h=0,m=0)
    lampe_secours(c,330,1350,0.9)
    c.text(330,1100,"DONG !",110,fill=JAUNE,stroke=9)
    c.text(540,1850,"LA RONDE DU MAIRE",64,fill=BLANC,stroke=7)
    save(c,'ronde_minuit.jpg')
def scene_sapin_deplace():
    c=from_bg(OUTD+'mairie.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(5,5,35,170))); c.d=ImageDraw.Draw(c.img)
    for x in range(140,440,60): c.circ(x,1850,14,(220,220,230),w=0)   # trace dans la neige
    sapin_noel(c,700,1860,0.7)
    c.line([(160,1700),(470,1700)],JAUNE,12*SS); c.poly([(470,1670),(530,1700),(470,1730)],JAUNE,w=3*SS)
    c.text(300,1620,"+10 M",80,fill=JAUNE,stroke=7)
    cartouche(c,"VERS LA MAIRIE…",1040,size=64)
    save(c,'sapin_deplace.jpg')
def scene_sapin_avance():
    c=Canvas(); nuit(c); lune(c)
    c.rect(0,1800,1080,1920,(230,235,245),w=0)
    sapin_pieds(c,640,1880,0.9)
    tampon(c,230,1300,"SCRRRTCH",JAUNE,-10,62); tampon(c,240,1560,"SCRRRTCH",JAUNE,8,62)
    save(c,'sapin_avance.jpg')
def scene_bottes():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(40,90,60))
    for k in range(10): c.poly([(k*120-40,1000+(k%2)*60),(k*120+80,1000+(k%2)*60),(k*120+20,1300)],(40,150,70),w=LW)
    for i in range(6): bottes(c,150+(i%3)*390,1550+(i//3)*230,1.5,PYJ[i])
    c.text(540,1880,"SIX PAIRES DE BOTTES",60,fill=BLANC,stroke=7)
    save(c,'bottes.jpg')
def scene_six_enfants():
    c=Canvas(); nuit(c,(20,40,30),(40,90,60),False)
    c.poly([(60,1050),(1020,1050),(540,960)],(40,150,70),w=LW)
    for i in range(6): enfant_pyjama(c,130+i*164,1500+(i%2)*70,1.25,i)
    for (x,y) in [(200,1800),(480,1830),(760,1790),(950,1840)]: bonbon(c,x,y,ROSE,1.0)
    c.text(540,1200,"SIX ENFANTS !",100,fill=JAUNE,stroke=8)
    save(c,'six_enfants.jpg')
def scene_plan_b_enfants():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    for i in range(3): enfant_pyjama(c,180+i*170,1620,1.4,i)
    bulle(c,330,980,1050,1380,"PLAN B :\nON BLOQUE LA\nPORTE AVEC\nLE SAPIN !",50,tail=(450,1450))
    c.rect(640,1500,1010,1880,(180,130,90),r=14,w=LW); c.text(825,1690,"MAIRIE",54,fill=BLANC,stroke=5)
    save(c,'plan_b_enfants.jpg')
def scene_banquier_court():
    c=Canvas(); nuit(c)
    banquier(c,360,1450,1.9,sueur=True)
    for k in range(3): c.line([(700+k*40,1300+k*90),(900+k*40,1300+k*90)],BLANC,8*SS)
    bulle(c,520,980,1060,1250,"LES ENFANTS !\nAU LIT !",52,tail=(480,1300))
    save(c,'banquier_court.jpg')
def scene_six_choc():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,150),(250,170,90))
    banquier(c,540,1300,1.3)
    for i in range(6): enfant_pyjama(c,110+i*172,1700,1.0,i,False)
    c.text(540,1050,"TU AS SIX ENFANTS ?!",72,fill=ROUGE,stroke=8)
    save(c,'six_choc.jpg')
def scene_papa_talkie():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(60,20,40))
    enfant_pyjama(c,260,1600,1.8,3); talkie(c,820,1700,0.8)
    c.rect(330,990,1040,1400,(255,248,230),r=24,w=LW)
    c.text(685,1080,"« PAPA, C'EST TOI",46,fill=STYLO,stroke=0); c.text(685,1170,"QUI AS DIT :",46,fill=STYLO,stroke=0)
    c.text(685,1260,"MAMAN, ON PASSE",46,fill=STYLO,stroke=0); c.text(685,1340,"AU PLAN B ! »",54,fill=ROUGE,stroke=0)
    save(c,'papa_talkie.jpg')
def scene_ville_regarde():
    c=Canvas(); nuit(c)
    banquier(c,540,1250,1.2)
    for i,x in enumerate((90,250,410,670,830,990)):
        person(c,x,1700,0.9,seed=70+i)
        c.circ(x-10,1690,6,K,w=0); c.circ(x+12,1690,6,K,w=0)
    c.text(540,1880,"SILENCE…",90,fill=BLANC,stroke=8)
    save(c,'ville_regarde.jpg')
def scene_buche():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    banquier(c,260,1450,1.6,sueur=True)
    c.rect(520,1500,1020,1700,(120,70,40),r=90,w=LW); c.circ(1000,1600,95,(160,100,60),w=LW)
    for k in range(4): c.line([(560+k*100,1520),(600+k*100,1680)],(80,45,25),6*SS)
    c.circ(700,1490,22,ROUGE,w=3*SS); c.circ(800,1485,22,BLANC,w=3*SS)
    bulle(c,400,980,1050,1340,"PLAN B…\nCOMME BÛCHE\nDE NOËL !",52,tail=(330,1380))
    save(c,'buche.jpg')
def scene_arsene_sapin():
    c=Canvas(); nuit(c,(20,40,30),(40,90,60),False)
    sapin_noel(c,700,1880,0.75)
    arsene(c,330,1450,1.8); sac_bonbons(c,560,1750,0.7)
    bulle(c,420,990,1050,1270,"MOI, JE LIVRE\nJUSTE LES\nBONBONS !",46,tail=(360,1320))
    save(c,'arsene_sapin.jpg')
def scene_retour_ordre():
    c=from_bg(OUTD+'mairie.jpg')
    sapin_noel(c,540,1880,0.9)
    c.rect(60,980,1020,1180,(255,248,230),r=24,w=LW)
    c.text(540,1040,"SAPIN : EN PLACE",50,fill=(40,140,60),stroke=0)
    c.text(540,1100,"ENFANTS : AU LIT",50,fill=BLEU,stroke=0)
    c.text(540,1160,"BANQUIER : SURVEILLÉ",50,fill=ROUGE,stroke=0)
    save(c,'retour_ordre.jpg')
def scene_bureau_echarpe():
    c=Canvas(); fond_bureau(c)
    c.rect(80,1380,1000,1500,(120,80,50),r=12,w=LW)
    tricot(c,[(160,1360),(360,1320),(560,1360),(760,1320),(940,1360)])
    c.text(540,1100,"SUR MON BUREAU…",80,fill=BLANC,stroke=8)
    save(c,'bureau_echarpe.jpg')
def scene_maire_a():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(60,1250,1020,1600,ROSE,r=30,w=LW)
    for k in range(9): c.line([(100+k*105,1260),(100+k*105,1590)],BLANC,6*SS)
    c.rect(150,1330,930,1520,(255,248,230),r=20,w=5*SS); c.text(540,1425,"MAIRE : A.",120,fill=(170,30,90),stroke=0)
    c.text(540,1080,"BRODÉ EN ROSE",80,fill=BLANC,stroke=8)
    save(c,'maire_a.jpg')
def scene_cellule_fermee():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1700,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,540,1690,1.3); maman(c,520,1330,1.6)
    for i,(x,y) in enumerate([(640,1220),(700,1160),(770,1090)]): c.text(x,y,"Z",50+i*18,fill=BLANC,stroke=5)
    cellule_barreaux(c,150,1120,930,1700)
    c.rect(470,1560,610,1660,JAUNE,r=12,w=LW); c.d.arc(P(490,1490,590,1590),180,360,fill=K,width=int(12*SS))
    c.text(540,1850,"FERMÉE À CLÉ !",80,fill=ROUGE,stroke=8)
    save(c,'cellule_fermee.jpg')
def scene_question23():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A APPORTÉ L'ÉCHARPE ?",44,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","UN DES ENFANTS"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question23.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
