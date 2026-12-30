# Histoire 40 (30/12 soir) : LA NUIT AVANT LE MARIAGE. Horloge géante bloquée sur 11h59 ; dans les engrenages une cravate bleue (étiquette brodée « A » en fil rouge) ;
# police et gendarmes se la disputent → déchirée en deux ; l'horloge repart. Le maire dort avec l'enveloppe sous l'oreiller, Arsène garde la porte (bonbons roses).
# 3h17 toc toc à la fenêtre : personne, traces de bottes 46 dans la neige (comme l'homme de l'église en 76). Sous l'oreiller : DEUX enveloppes identiques.
# Alphonse rentre en cellule pieds mouillés (« sorti faire pipi »). Mot : « Ouvrez la bonne, à midi pile. Signé : A. » Vote : A Aimé / B Alphonse / C l'homme aux bottes.
# usage: HABITANTS=N JOUR=41 PYTHONPATH=outils python3 draw_hist40.py SCENES_DIR/ [noms...]
# Réutilisables : engrenages(), cravate_etiquette(), cravate_moitie(), fenetre_nuit(), sac_roses().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour41 as J41
from draw_jour41 import *
OUTD=sys.argv[1]
for m in (J41,H39,J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour09 import cravate
from draw_hist09 import horloge
from draw_hist38 import lit_maire, mot_bleu
from draw_hist31 import trace_46
from draw_hist36 import eglise_porte
from draw_jour28 import botte46
from draw_jour25 import neige
from draw_hist07 import policier
from draw_jour08 import gendarme
from draw_jour04 import bulle
from draw_hist34 import texte_bloc
from draw_jour35 import nuit_bleue
CRAVB=(50,90,200); FIL=(220,30,40); BOIS=(120,80,45); MET=(170,170,185)

# ---------- éléments ----------
def roue_dentee(c,x,y,r,n=12,col=MET,rot=0):
    pts=[]
    for k in range(n*2):
        a=math.radians(rot+k*180/n); rr=r if k%2==0 else r*0.82
        pts.append((x+math.cos(a)*rr,y+math.sin(a)*rr))
    c.poly(pts,col,w=4*SS); c.circ(x,y,r*0.25,dark(col,0.7),w=3*SS)
def engrenages(c):
    roue_dentee(c,380,1350,230,14); roue_dentee(c,720,1550,170,11,col=(200,170,90),rot=8); roue_dentee(c,760,1180,110,9,rot=5)
def cravate_etiquette(c,x,y,s=1.0,ang=0):
    "Cravate bleue avec étiquette blanche brodée « A » en fil rouge."
    cravate(c,x,y,s,col=CRAVB,ang=ang)
def etiquette(c,x,y,s=1.0):
    c.rect(x-150*s,y-100*s,x+150*s,y+100*s,BLANC,r=12,w=LW)
    c.text(x,y,"A",int(150*s),fill=FIL,stroke=0)
    for k in range(8): c.line([(x-130*s+k*37*s,y+85*s),(x-115*s+k*37*s,y+85*s)],FIL,int(3*SS))
def fenetre_nuit(c,x0=240,y0=980,x1=840,y1=1560,lune=True):
    c.rect(x0,y0,x1,y1,(25,30,70),r=8,w=LW)
    if lune: c.circ(x1-120,y0+120,60,CREME,w=3*SS)
    for k in range(25):
        r=random.Random(k); c.circ(r.uniform(x0+20,x1-20),r.uniform(y0+20,y1-20),5,BLANC,w=0)
    c.line([((x0+x1)/2,y0),((x0+x1)/2,y1)],BOIS,int(14*SS)); c.line([(x0,(y0+y1)/2),(x1,(y0+y1)/2)],BOIS,int(14*SS))
def sac_roses(c,x,y,s=1.0):
    c.poly([(x-110*s,y-60*s),(x+110*s,y-60*s),(x+140*s,y+170*s),(x-140*s,y+170*s)],(255,200,225),w=LW)
    c.text(x,y+60*s,"BONBONS",int(40*s),fill=ROSE,stroke=0)
    for k in range(3): bonbon(c,x-70*s+k*70*s,y-80*s,28*s)

# ---------- scènes ----------
def scene_hook_h40():
    c=Canvas(); nuit_bleue(c)
    enveloppe_scellee(c,330,1500,1.2,-10); enveloppe_scellee(c,750,1500,1.2,10)
    texte_bloc(c,"UNE ENVELOPPE…","EN EST DEVENUE DEUX",JAUNE,BLANC,92,64)
    save(c,'hook_h40.jpg')
def scene_titre_h40():
    c=Canvas(); nuit_bleue(c); neige(c,40,40)
    c.text(540,1060,"HISTOIRE 40",80,fill=BLANC,stroke=8)
    horloge(c,540,1430,190,11,59)
    c.text(540,1780,"LA NUIT AVANT LE MARIAGE",56,fill=JAUNE,stroke=8)
    save(c,'titre_h40.jpg')
def scene_horloge_bloquee():
    c=Canvas(); nuit_bleue(c); neige(c,30,41)
    mairie_horloge(c,540,1860,0.95,11,59)
    c.text(540,1050,"BLOQUÉE : 11 H 59",70,fill=ROUGE,stroke=8)
    save(c,'horloge_bloquee.jpg')
def scene_mariage_jamais():
    c=Canvas(); salle_mariages(c)
    arche_fleurs(c,540,1780,0.85)
    texte_bloc(c,"MIDI","N'ARRIVERA JAMAIS ?!",ROUGE,BLANC,100,72)
    save(c,'mariage_jamais.jpg')
def scene_tour_anton():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,50),(70,60,80))
    c.d.pieslice(P(250,950,1250,1950),190,250,fill=(255,245,170))
    for k in range(6): c.rect(80,1820-k*140,500,1860-k*140,BOIS,r=4,w=3*SS)
    pompier(c,700,1580,2.0)
    c.rect(560,1560,640,1620,JAUNE,r=10,w=3*SS)
    texte_bloc(c,"DANS LA TOUR","AVEC ANTON",JAUNE,BLANC,96,78)
    save(c,'tour_anton.jpg')
def scene_engrenages_cravate():
    c=Canvas(); c.grad(0,0,1080,1920,(40,35,45),(90,75,70))
    engrenages(c)
    cravate_etiquette(c,560,1200,1.0,ang=-25)
    c.text(540,1830,"UNE CRAVATE BLEUE !",70,fill=JAUNE,stroke=8)
    save(c,'engrenages_cravate.jpg')
def scene_vingt_six():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    cravates_tas(c,540,1450,26,0.42,seed=26)
    c.text(540,1780,"IL Y EN A 26…",96,fill=ROUGE,stroke=9)
    save(c,'vingt_six.jpg')
def scene_etiquette_a():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    etiquette(c,540,1360,1.7); loupe(c,860,1620,110)
    c.text(540,1800,"BRODÉ EN FIL ROUGE",66,fill=JAUNE,stroke=8)
    save(c,'etiquette_a.jpg')
def scene_police_gendarmes():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,230,1620,2.0); gendarme(c,850,1620,2.0)
    cravate(c,540,1350,0.7,col=CRAVB,ang=90)
    c.text(540,1180,"À MOI !",90,fill=ROUGE,stroke=8)
    c.text(540,1860,"LA PREUVE EST À NOUS",56,fill=BLANC,stroke=6)
    save(c,'police_gendarmes.jpg')
def scene_cravate_dechiree():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,200,1640,1.8); gendarme(c,880,1640,1.8)
    cravate(c,420,1250,0.65,col=CRAVB,ang=30); cravate(c,660,1300,0.65,col=CRAVB,ang=-150)
    c.text(540,1130,"CRRRAC !",110,fill=JAUNE,stroke=10)
    c.text(540,1860,"CHACUN SA MOITIÉ",66,fill=BLANC,stroke=7)
    save(c,'cravate_dechiree.jpg')
def scene_horloge_repart():
    c=Canvas(); nuit_bleue(c); neige(c,30,42)
    mairie_horloge(c,540,1860,0.95,12,1)
    c.text(260,1060,"TIC",100,fill=JAUNE,stroke=9); c.text(820,1060,"TAC",100,fill=JAUNE,stroke=9)
    save(c,'horloge_repart.jpg')
def scene_oreiller_enveloppe():
    c=Canvas(); nuit_bleue(c)
    lit_maire(c,540,1760,1.0,dort=True,farine=False)
    enveloppe_scellee(c,330,1520,0.6,-5)
    c.text(700,1200,"ZZZ",90,fill=BLANC,stroke=8)
    c.text(540,1870,"SOUS MON OREILLER",62,fill=JAUNE,stroke=7)
    save(c,'oreiller_enveloppe.jpg')
def scene_arsene_garde():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,70),(120,90,110))
    c.rect(560,980,1000,1760,(150,100,70),r=10,w=LW); c.circ(620,1380,18,JAUNE,w=3*SS)
    arsene(c,330,1580,2.1); sac_roses(c,330,1760,0.8)
    texte_bloc(c,"ARSÈNE","MONTE LA GARDE",ROSE,BLANC,100,76)
    save(c,'arsene_garde.jpg')
def scene_toc_toc():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,45),(50,45,90))
    fenetre_nuit(c)
    c.text(540,1700,"3 H 17",110,fill=JAUNE,stroke=9)
    c.text(540,1850,"TOC, TOC…",80,fill=BLANC,stroke=8)
    save(c,'toc_toc.jpg')
def scene_traces_bottes():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(80,80,130)); c.rect(0,1150,1080,1920,(235,240,250),w=0)
    for k in range(5): trace_46(c,300+k*130+(k%2)*50,1820-k*150,1.2)
    botte46(c,880,1420,0.8,papier=False)
    c.text(540,1050,"POINTURE 46",96,fill=JAUNE,stroke=9)
    save(c,'traces_bottes.jpg')
def scene_eglise76():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    eglise_porte(c,540,1820,1.0)
    bulle(c,40,960,1040,1120,"« ARRÊTEZ TOUT ! »",70,tail=(540,1250))
    c.text(540,1870,"ÉGLISE, 1976",60,fill=K,stroke=0)
    save(c,'eglise76.jpg')
def scene_souleve_oreiller():
    c=Canvas(); nuit_bleue(c)
    lit_maire(c,540,1760,1.0,dort=False,farine=False)
    c.text(540,1150,"JE SOULÈVE…",90,fill=JAUNE,stroke=9)
    save(c,'souleve_oreiller.jpg')
def scene_deux_enveloppes():
    c=Canvas(); nuit_bleue(c)
    enveloppe_scellee(c,320,1450,1.3,-8); enveloppe_scellee(c,760,1450,1.3,8)
    texte_bloc(c,"PLUS UNE…","DEUX ENVELOPPES !",JAUNE,ROUGE,96,80)
    save(c,'deux_enveloppes.jpg')
def scene_memes_enveloppes():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    for x in (290,790):
        c.rect(x-230,1100,x+230,1500,CREME,r=10,w=LW)
        c.text(x,1250,"Pour mon",44,fill=STYLO,stroke=0); c.text(x,1330,"élève.",44,fill=STYLO,stroke=0)
    c.text(540,1300,"=",120,fill=JAUNE,stroke=9)
    c.text(540,1700,"MÊME PAPIER",66,fill=BLANC,stroke=7); c.text(540,1820,"MÊME STYLO BLEU",66,fill=JAUNE,stroke=7)
    save(c,'memes_enveloppes.jpg')
def scene_vraie_fausse():
    c=Canvas(); nuit_bleue(c)
    enveloppe_scellee(c,300,1400,1.1,-6); enveloppe_scellee(c,780,1400,1.1,6)
    c.text(300,1680,"VRAIE ?",76,fill=VERT if 'VERT' in globals() else JAUNE,stroke=8)
    c.text(780,1680,"FAUSSE ?",76,fill=ROUGE,stroke=8)
    save(c,'vraie_fausse.jpg')
def scene_arsene_bouche():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,540,1600,2.6)
    for dx in (-40,0,40): bonbon(c,540+dx,1680,26)
    bulle(c,40,960,1040,1170,"« MMH MMH…\nPERSONNE ! »",60,col=ROSE,tail=(540,1300))
    save(c,'arsene_bouche.jpg')
def scene_alphonse_pipi():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,190),(240,190,150))
    alphonse(c,540,1540,2.3,joues=False)
    bulle(c,40,960,1040,1150,"« JE SUIS SORTI\nFAIRE PIPI. »",56,tail=(540,1290))
    c.text(540,1880,"PIEDS MOUILLÉS",60,fill=EAU,stroke=7)
    save(c,'alphonse_pipi.jpg')
def scene_petit_mot():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    mot_bleu(c,80,1030,1000,1650,["Ouvrez la bonne,","à midi pile.","Signé : A."],70)
    stylo_bleu(c,900,1750,35,1.0)
    save(c,'petit_mot.jpg')
def scene_question_h40():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST VENU CETTE NUIT ?",48,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","L'HOMME AUX BOTTES"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE DEMAIN MIDI",46,fill=BLEU,stroke=0)
    c.text(540,1850,"UNE LETTRE EN COMMENTAIRE",50,fill=BLANC,stroke=6)
    save(c,'question_h40.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
