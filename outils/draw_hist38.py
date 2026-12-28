# Histoire 38 (28/12 soir) : LE MAIRE SOMNAMBULE ? Le maire se filme en dormant (caméra de la banque, pas vers le ciel),
# farine de Max autour du lit, tous les stylos bleus au coffre-fort, gendarmes gardent la porte, police garde les gendarmes.
# 7h : aucune trace de pas, mais nouveau mot au stylo bleu, écriture du maire : « Vous n'êtes pas somnambule, vous êtes mon élève. A. »
# Vidéo 3h17 : une main passe par la fenêtre avec un stylo bleu, manche en LAINE (Alphonse tricote… « sorti faire pipi »).
# Grenier : vieux cahier d'école du maire (6 ans) : modèle écrit au stylo bleu par son MAÎTRE = même écriture, « Très bien. A. » en rouge.
# Vote : qui était mon maître d'école ? A Aimé / B Alphonse / C un inconnu.
# usage: HABITANTS=N JOUR=39 PYTHONPATH=outils python3 draw_hist38.py SCENES_DIR/ [noms...]
# Réutilisables : chambre_maire(), lit_maire(), mot_bleu(), main_laine(), cahier_ecole(), grenier_fond().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour39 as J39
from draw_jour39 import *
OUTD=sys.argv[1]
for m in (J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour17 import camera_surveillance
from draw_jour18 import cellule_barreaux
from draw_jour09 import fenetre_ouverte
from draw_hist15 import papier_note
from draw_hist12 import lune
LAINE=(230,80,90)
PYJ=(150,200,255)

# ---------- éléments ----------
def chambre_maire(c,nuit=True):
    if nuit: c.grad(0,0,1080,1920,(20,24,60),(55,50,95))
    else: c.grad(0,0,1080,1920,(255,236,200),(245,205,160))
    c.rect(0,1700,1080,1920,(120,80,55) if nuit else (170,120,80),w=LW)
def lit_maire(c,x,base,s=1.0,dort=True,farine=True):
    if farine:
        r=random.Random(38)
        c.d.ellipse(P(x-470*s,base-60*s,x+470*s,base+110*s),fill=(250,250,246))
        for _ in range(30): c.circ(x+r.uniform(-460,460)*s,base+r.uniform(-40,100)*s,r.uniform(8,20)*s,FAR,w=0)
    c.rect(x-380*s,base-150*s,x+380*s,base,(140,90,50),r=10,w=LW)
    c.rect(x-400*s,base-420*s,x-330*s,base,(120,75,40),r=10,w=LW)
    c.rect(x+340*s,base-280*s,x+400*s,base,(120,75,40),r=10,w=LW)
    c.rect(x-320*s,base-270*s,x-120*s,base-160*s,BLANC,r=30,w=4*SS)
    # tête du maire sur l'oreiller
    c.circ(x-200*s,base-270*s,80*s,(255,214,180),w=LW)
    c.rect(x-300*s,base-360*s,x-100*s,base-330*s,K,r=6,w=0) if False else None
    if dort:
        for dx in (-30,30): c.line([(x-200*s+dx*s-18*s,base-280*s),(x-200*s+dx*s+18*s,base-280*s)],K,int(5*SS))
    else:
        for dx in (-30,30): c.circ(x-200*s+dx*s,base-285*s,14*s,BLANC,w=3*SS); c.circ(x-200*s+dx*s,base-285*s,6*s,K,w=0)
    c.line([(x-235*s,base-235*s),(x-165*s,base-235*s)],(90,50,30),int(10*SS))  # moustache
    c.poly([(x-260*s,base-330*s),(x-140*s,base-330*s),(x-110*s,base-420*s)],PYJ,w=3*SS); c.circ(x-110*s,base-420*s,14*s,BLANC,w=2*SS)
    c.rect(x-130*s,base-250*s,x+370*s,base-130*s,PYJ,r=30,w=LW)
    for k in range(5): c.line([(x-90*s+k*100*s,base-245*s),(x-90*s+k*100*s,base-135*s)],BLANC,int(5*SS))
def table_nuit(c,x,base,s=1.0):
    c.rect(x-110*s,base-260*s,x+110*s,base,(150,100,60),r=8,w=LW)
    c.circ(x,base-180*s,14*s,OR,w=3*SS)
def mot_bleu(c,x0,y0,x1,y1,lignes,size=50):
    c.shadow((x0+10,y0+16,x1+10,y1+16),110,14,shape='rect',r=10)
    c.rect(x0,y0,x1,y1,(255,255,248),r=10,w=LW)
    n=len(lignes)
    for i,l in enumerate(lignes):
        c.text((x0+x1)/2,y0+(i+0.8)*(y1-y0)/(n+0.6),l,size,fill=STYLO,stroke=0)
def main_laine(c,x,y,s=1.0):
    "Main qui entre par la gauche, manche en laine rouge tricotée, stylo bleu."
    c.rect(-40,y-70*s,x-50*s,y+70*s,LAINE,r=24,w=5*SS)
    for xx in range(0,int(x-60*s),36):
        for k in (-1,1): c.line([(xx,y-40*s*k),(xx+18,y),(xx+36,y-40*s*k)],(255,140,150),int(4*SS))
    c.d.ellipse(P(x-70*s,y-75*s,x+90*s,y+75*s),fill=(255,214,180),outline=K,width=int(5*SS))
    stylo_bleu(c,x+90*s,y+40*s,35,0.9*s)
def cahier_ecole(c,x0,y0,x1,y1,modele=True,note=False):
    c.shadow((x0+10,y0+20,x1+10,y1+20),110,14,shape='rect',r=14)
    c.rect(x0,y0,x1,y1,(252,248,232),r=14,w=LW)
    c.line([(x0+90,y0),(x0+90,y1)],(240,120,120),4*SS)
    for yy in range(int(y0)+80,int(y1)-20,55): c.line([(x0+30,yy),(x1-30,yy)],(170,195,235),2*SS)
    cx=(x0+x1)/2+40
    if modele: c.text(cx,y0+130,"Le maire",72,fill=STYLO,stroke=0)
    for k in range(3): c.text(cx,y0+260+k*110,"Le maire",64,fill=(110,110,150),stroke=0)
    if note:
        c.text(cx,y1-110,"Très bien. A.",70,fill=ROUGE,stroke=0)
def grenier_fond(c):
    c.grad(0,0,1080,1920,(90,65,45),(150,110,70))
    c.poly([(0,960),(540,700),(1080,960)],(110,75,50),w=LW)
    for x in (180,900): c.rect(x-30,960,x+30,1920,(120,80,50),w=4*SS)
    c.glow(540,1100,260,(255,230,160),110)
    r=random.Random(3)
    for _ in range(25): c.circ(r.randint(0,1080),r.randint(960,1700),r.uniform(2,5),(255,240,200),w=0)

# ---------- scènes ----------
def scene_hook_h38():
    c=Canvas(); chambre_maire(c)
    lit_maire(c,540,1640,1.0)
    camera_surveillance(c,930,1260,1.0)
    texte_bloc(c,"CETTE NUIT…","JE ME SUIS FILMÉ",JAUNE,BLANC,92,64)
    save(c,'hook_h38.jpg')
def scene_titre_h38():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,55),(70,50,100)); lune(c,860,1150,70)
    c.text(540,1060,"HISTOIRE 38",80,fill=BLANC,stroke=8)
    lit_maire(c,540,1700,0.8,farine=False)
    c.text(540,1840,"LE MAIRE SOMNAMBULE ?",62,fill=JAUNE,stroke=8)
    save(c,'titre_h38.jpg')
def scene_pyjama_lit():
    c=Canvas(); chambre_maire(c)
    c.line([(270,1060),(270,1150)],(200,200,210),int(6*SS)); c.line([(130,1200),(270,1150),(410,1200)],(200,200,210),int(6*SS))
    c.rect(110,1190,430,1600,PYJ,r=40,w=LW)
    for k in range(5): c.line([(150+k*60,1200),(150+k*60,1590)],BLANC,5*SS)
    c.poly([(200,1640),(340,1640),(380,1500)],PYJ,w=3*SS)
    c.text(540,1000,"22 HEURES.",90,fill=JAUNE,stroke=8)
    c.rect(200,1810,880,1890,CREME,r=18,w=4*SS); c.text(540,1850,"PYJAMA OFFICIEL",50,fill=BLEU,stroke=0)
    save(c,'pyjama_lit.jpg')
def scene_camera_lit():
    c=Canvas(); chambre_maire(c)
    lit_maire(c,440,1700,0.8,farine=False)
    camera_surveillance(c,880,1380,1.3,ang=30)
    c.text(540,1060,"PAS LE CIEL,",80,fill=JAUNE,stroke=8); c.text(540,1160,"CETTE FOIS !",80,fill=BLANC,stroke=8)
    save(c,'camera_lit.jpg')
def scene_farine_lit():
    c=Canvas(); chambre_maire(c)
    lit_maire(c,540,1650,0.95)
    sac_farine(c,930,1890,0.9)
    texte_bloc(c,"FARINE PARTOUT :","SI JE MARCHE, ÇA SE VOIT",JAUNE,BLANC,84,52)
    save(c,'farine_lit.jpg')
def scene_stylos_coffre():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,70),(90,90,120))
    coffre_bague(c,540,1500,1.1)
    for k in range(7): stylo_bleu(c,250+k*95,1840,-60+k*20,0.8)
    c.text(540,1060,"TOUS LES STYLOS BLEUS",62,fill=JAUNE,stroke=7)
    c.text(540,1150,"AU COFFRE !",80,fill=BLANC,stroke=8)
    save(c,'stylos_coffre.jpg')
def scene_garde_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(25,30,70),(70,60,110))
    c.rect(400,1080,680,1780,(150,100,60),r=10,w=LW); c.circ(640,1430,16,OR,w=3*SS)
    c.rect(0,1760,1080,1920,(120,80,55),w=LW)
    gendarme(c,260,1560,2.0); gendarme(c,820,1560,2.0)
    policier(c,120,1620,1.6); policier(c,960,1620,1.6)
    c.rect(100,980,980,1060,CREME,r=18,w=4*SS); c.text(540,1020,"LA POLICE GARDE LES GENDARMES",40,fill=ROUGE,stroke=0)
    save(c,'garde_porte.jpg')
def scene_dodo():
    c=Canvas(); chambre_maire(c); lune(c,860,1100,60)
    lit_maire(c,540,1700,1.0)
    for i,(x,y,sz) in enumerate(((620,1300,70),(720,1200,90),(840,1080,120))): c.text(x,y,"Z",sz,fill=BLANC,stroke=7)
    save(c,'dodo.jpg')
def scene_reveil():
    c=Canvas(); chambre_maire(c,nuit=False)
    J.maire(c,540,1780,330,'worried')
    c.text(540,1060,"7 HEURES.",100,fill=ROUGE,stroke=8)
    save(c,'reveil.jpg')
def scene_pas_de_trace():
    c=Canvas(); chambre_maire(c,nuit=False)
    lit_maire(c,540,1640,0.95,dort=False)
    c.rect(60,980,1020,1180,BLANC,r=24,w=LW)
    c.text(540,1040,"AUCUNE TRACE",86,fill=VERT,stroke=0); c.text(540,1130,"DE PAS !",70,fill=(40,40,60),stroke=0)
    save(c,'pas_de_trace.jpg')
def scene_mot_table():
    c=Canvas(); chambre_maire(c,nuit=False)
    table_nuit(c,540,1800,1.4)
    mot_bleu(c,330,1270,750,1430,["Monsieur le maire,"],44)
    stylo_bleu(c,760,1460,-20,0.9)
    texte_bloc(c,"UN NOUVEAU MOT…","AVEC MON ÉCRITURE !",ROUGE,BLANC,84,62)
    save(c,'mot_table.jpg')
def scene_mot_eleve():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    mot_bleu(c,70,980,1010,1800,["Vous n'êtes pas","somnambule,","monsieur le maire.","Vous êtes","MON ÉLÈVE.","Signé : A."],70)
    save(c,'mot_eleve.jpg')
def scene_mon_eleve():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,200),(240,160,140))
    J.maire(c,540,1800,360,'worried')
    c.text(540,1100,"MON ÉLÈVE ?!",110,fill=ROUGE,stroke=9)
    save(c,'mon_eleve.jpg')
def scene_main_fenetre():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,40),(60,80,70))
    fenetre_ouverte(c,330,1040,750,1500,nuit=True)
    main_laine(c,560,1580,1.1)
    c.rect(40,1760,560,1880,(0,0,0),r=10,w=0); c.text(300,1820,"● REC 03:17",62,fill=(255,60,60),stroke=0)
    save(c,'main_fenetre.jpg')
def scene_manche_laine():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,40),(60,80,70))
    main_laine(c,700,1450,1.6)
    c.text(540,1100,"UNE MANCHE…",90,fill=BLANC,stroke=8)
    c.text(540,1780,"EN LAINE !",110,fill=LAINE,stroke=9)
    save(c,'manche_laine.jpg')
def scene_alphonse_cellule38():
    c=Canvas(); c.grad(0,0,1080,1920,(70,75,90),(120,125,140))
    alphonse(c,540,1580,2.6)
    cellule_barreaux(c,160,1000,920,1800)
    c.rect(150,1820,930,1900,CREME,r=18,w=4*SS); c.text(540,1860,"IL DORT EN CELLULE…",50,fill=ROUGE,stroke=0)
    save(c,'alphonse_cellule38.jpg')
def scene_policier_rouge():
    c=Canvas(); c.grad(0,0,1080,1920,(255,200,180),(240,130,110))
    policier(c,540,1620,3.0)
    bulle(c,60,960,1020,1220,"« EUH… IL EST SORTI\nFAIRE PIPI. »",56,tail=(540,1320))
    save(c,'policier_rouge.jpg')
def scene_grenier():
    c=Canvas(); grenier_fond(c)
    J.maire(c,540,1800,300,'happy')
    c.rect(700,1600,980,1800,(170,120,70),r=8,w=LW); c.text(840,1700,"ÉCOLE",44,fill=K,stroke=0)
    c.text(540,1100,"LE GRENIER…",96,fill=JAUNE,stroke=8)
    save(c,'grenier.jpg')
def scene_cahier_ecole():
    c=Canvas(); grenier_fond(c)
    c.rect(200,1120,880,1820,(70,120,200),r=20,w=LW)
    c.rect(300,1260,780,1440,BLANC,r=12,w=4*SS)
    c.text(540,1310,"CAHIER D'ÉCRITURE",40,fill=K,stroke=0); c.text(540,1390,"CLASSE DE CP",40,fill=ROUGE,stroke=0)
    c.text(540,1650,"J'AVAIS 6 ANS",64,fill=BLANC,stroke=7)
    save(c,'cahier_ecole.jpg')
def scene_modele_maitre():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    cahier_ecole(c,90,1000,990,1820)
    c.rect(560,1010,980,1080,JAUNE,r=12,w=3*SS); c.text(770,1045,"MODÈLE DU MAÎTRE",34,fill=K,stroke=0)
    save(c,'modele_maitre.jpg')
def scene_tres_bien_a():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    cahier_ecole(c,90,1000,990,1820,note=True)
    loupe(c,780,1700,0.9) if False else None
    c.rect(560,1010,980,1080,ROUGE,r=12,w=3*SS); c.text(770,1045,"MÊME ÉCRITURE !",36,fill=BLANC,stroke=0)
    save(c,'tres_bien_a.jpg')
def scene_appris_ecrire():
    c=Canvas(); grenier_fond(c)
    J.maire(c,540,1800,330,'worried')
    texte_bloc(c,"MON MAÎTRE D'ÉCOLE…","= L'HOMME DE MIREILLE ?!",JAUNE,BLANC,74,58)
    save(c,'appris_ecrire.jpg')
def scene_question_h38():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI ÉTAIT MON MAÎTRE ?",50,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","UN INCONNU"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE DANS 3 JOURS",46,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question_h38.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
