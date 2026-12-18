# Jour 29 (18/12) : pas de commentaires → le CORDONNIER avoue la 13e clé (« pour moi, au cas où ») : tiroir vide, à la place un bonbon rose + un mouchoir.
# Le médecin décode le détecteur d'atchoum : court-court-long ×3 = « U U U » (personne ne sait ; « un hibou ? »).
# Caisse 3 780 + 3 520 = 7 300. Construit : SERRURES mairie (encore) 500 (carte de fidélité du serrurier), PROJECTEUR sur le sapin 300,
# BIBLIOTHÈQUE 2 500 → RESTE 4 000 €. Arsène emprunte « Les bonbons roses, une passion » ; police et gendarmes veulent le même.
# Le livre de morse a déjà été rendu ; fiche « Emprunté par : M… » effacée au stylo bleu ; page cornée « Comment dire en morse : J'ARRIVE ».
# M comme Madame A ? Monsieur le banquier ? Maire ?! Vote : qui est le chef ? A banquier / B Madame A / C Arsène. Plus que 6 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour29.py SCENES_DIR/ [noms...]
# Réutilisables : tiroir(), hibou(), carte_fidelite(), projecteur(), bibliotheque(), bibliothecaire(), livre(), fiche_emprunt().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon, agent
from draw_jour04 import bulle
from draw_hist05 import bonbon
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_jour14; draw_jour14.OUTD=OUTD
from draw_jour14 import cordonnier_perso
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import mouchoir
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel, maman
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_hist26; draw_hist26.OUTD=OUTD
from draw_hist26 import masque_tete
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import serrure_neuve
import draw_hist27; draw_hist27.OUTD=OUTD
from draw_hist27 import morse, doigts
import draw_jour28; draw_jour28.OUTD=OUTD
from draw_jour28 import medecin, ordonnance, banquier
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=3780
DEP=[("Serrures de la mairie",500),("Projecteur du sapin",300),("Bibliothèque",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55); VERT=(40,150,70); BRUN=(120,75,45)

# ---------- éléments ----------
def tiroir(c,x,y,s=1.0,vide=True):
    "Tiroir en bois ouvert vu de face/dessus (bonbon rose + mouchoir dedans si vide=True)."
    c.rect(x-330*s,y-60*s,x+330*s,y+200*s,BOIS,r=10,w=LW)
    c.poly([(x-300*s,y-60*s),(x+300*s,y-60*s),(x+250*s,y-260*s),(x-250*s,y-260*s)],(110,70,40),w=LW)
    c.poly([(x-260*s,y-80*s),(x+260*s,y-80*s),(x+220*s,y-240*s),(x-220*s,y-240*s)],(80,50,30),w=3*SS)
    c.rect(x-60*s,y+50*s,x+60*s,y+90*s,OR,r=int(18*s),w=4*SS)
    if vide:
        bonbon(c,x-100*s,y-150*s,ROSE,1.2*s); mouchoir(c,x+110*s,y-160*s,0.6*s)
def hibou(c,x,y,s=1.0):
    "Hibou rond sur une branche."
    c.line([(x-200*s,y+170*s),(x+200*s,y+170*s)],BRUN,int(22*SS))
    c.d.ellipse(P(x-120*s,y-130*s,x+120*s,y+170*s),fill=(150,110,70),outline=K,width=LW)
    c.d.ellipse(P(x-80*s,y-20*s,x+80*s,y+150*s),fill=(230,210,170),outline=K,width=int(4*SS))
    for sx in (-1,1):
        c.poly([(x+sx*70*s,y-110*s),(x+sx*110*s,y-190*s),(x+sx*30*s,y-120*s)],(150,110,70),w=4*SS)
        c.circ(x+sx*50*s,y-60*s,40*s,BLANC,w=4*SS); c.circ(x+sx*50*s,y-60*s,17*s,K,w=0)
    c.poly([(x-15*s,y-25*s),(x+15*s,y-25*s),(x,y+10*s)],(250,170,40),w=3*SS)
def carte_fidelite(c,x,y,s=1.0,tampons=9):
    "Carte de fidélité du serrurier, 10 cases, clés tamponnées."
    c.rect(x-380*s,y-220*s,x+380*s,y+220*s,(255,236,170),r=int(30*s),w=LW)
    c.text(x,y-150*s,"SERRURIER · FIDÉLITÉ",int(46*s),fill=BRUN,stroke=0)
    for k in range(10):
        cx=x-280*s+(k%5)*140*s; cy=y-30*s+(k//5)*140*s
        c.circ(cx,cy,52*s,BLANC,w=4*SS)
        if k<tampons: c.circ(cx,cy,40*s,ROUGE,w=0); c.text(cx,cy,"✓" if False else "X",int(44*s),fill=BLANC,stroke=0)
def projecteur(c,x,y,s=1.0,ang=-35,faisceau=True):
    "Projecteur sur pied, faisceau jaune vers le haut-droite."
    if faisceau:
        a=math.radians(ang); L=900*s
        p=(x+math.cos(a)*L,y+math.sin(a)*L); n=(-math.sin(a),math.cos(a))
        lay=Image.new('RGBA',c.img.size,(0,0,0,0)); ld=ImageDraw.Draw(lay)
        ld.polygon(P(x,y,p[0]+n[0]*260*s,p[1]+n[1]*260*s,p[0]-n[0]*260*s,p[1]-n[1]*260*s),fill=(255,240,150,110))
        c.img.alpha_composite(lay); c.d=ImageDraw.Draw(c.img)
    c.rect(x-15*s,y,x+15*s,y+300*s,(90,95,110),r=6,w=4*SS)
    c.line([(x,y+300*s),(x-90*s,y+380*s)],(90,95,110),int(10*SS)); c.line([(x,y+300*s),(x+90*s,y+380*s)],(90,95,110),int(10*SS))
    c.circ(x,y,90*s,(60,65,80),w=LW); c.circ(x,y,60*s,(255,250,200),w=4*SS)
def livre(c,x,y,s=1.0,titre="",col=ROUGE,coin=False):
    "Livre vu de face avec titre (\\n possible) ; coin=True : coin corné."
    c.rect(x-200*s,y-280*s,x+200*s,y+280*s,col,r=int(14*s),w=LW)
    c.rect(x-200*s,y-280*s,x-160*s,y+280*s,tuple(max(0,v-50) for v in col),r=0,w=0)
    ls=titre.split('\n')
    for i,l in enumerate(ls): c.text(x+20*s,y-60*s*(len(ls)-1)/2+i*60*s,l,int(44*s),fill=BLANC,stroke=4)
    if coin: c.poly([(x+120*s,y-280*s),(x+200*s,y-280*s),(x+200*s,y-200*s)],CREME,w=4*SS)
def bibliotheque(c,cx,base,s=1.0):
    "Bibliothèque : façade à colonnes, fronton, livres en vitrine."
    w=700*s; h=520*s
    c.shadow((cx-w/2+16,base-h+16,cx+w/2+16,base+16),100,12)
    c.rect(cx-w/2,base-h,cx+w/2,base,(235,215,180),r=8,w=LW)
    c.poly([(cx-w/2-40*s,base-h),(cx,base-h-200*s),(cx+w/2+40*s,base-h)],(190,150,110),w=LW)
    c.text(cx,base-h-70*s,"BIBLIOTHÈQUE",int(48*s),fill=BLANC,stroke=4)
    for k in range(4): c.rect(cx-300*s+k*190*s,base-h+30*s,cx-260*s+k*190*s,base-20*s,(250,245,235),r=6,w=4*SS)
    c.rect(cx-70*s,base-230*s,cx+70*s,base,(110,70,40),r=10,w=4*SS)
    cols=[ROUGE,BLEU,VERT,JAUNE,ROSE]
    for side in (-1,1):
        x0=cx+side*170*s-60*s
        for k in range(5): c.rect(x0+k*24*s,base-330*s,x0+k*24*s+20*s,base-200*s,cols[k],r=3,w=2*SS)
def bibliothecaire(c,x,y,s=1.0,pale=False):
    "Bibliothécaire : chignon, lunettes rondes, gilet vert."
    c.circ(x,y-60*s,38*s,(110,80,60),w=4*SS)
    person(c,x,y,s,seed=77)
    if pale: c.circ(x,y,30*s,(235,245,235),w=4*SS); [c.circ(x+ex*s,y+4*s,5*s,K,w=0) for ex in (-11,11)]; c.d.ellipse(P(x-7*s,y+12*s,x+7*s,y+24*s),fill=K)
    for ex in (-12,12): c.d.ellipse(P(x+ex*s-11*s,y-7*s,x+ex*s+11*s,y+15*s),outline=K,width=int(3*SS))
    c.poly([(x-55*s,y+45*s),(x+55*s,y+45*s),(x+62*s,y+180*s),(x-62*s,y+180*s)],(80,160,100),w=4*SS)
def fiche_emprunt(c,x0,y0,x1,y1):
    "Fiche d'emprunt : titre, « Emprunté par : M… » puis rature au stylo bleu."
    c.rect(x0,y0,x1,y1,CREME,r=10,w=LW); cx=(x0+x1)/2
    c.text(cx,y0+70,"FICHE D'EMPRUNT",50,fill=BRUN,stroke=0)
    c.text(cx,y0+170,"« LE MORSE POUR LES NULS »",38,fill=(40,40,60),stroke=0)
    c.text(x0+230,y0+300,"EMPRUNTÉ PAR :",40,fill=(40,40,60),stroke=0)
    c.text(x0+470,y0+300,"M",70,fill=STYLO,stroke=0)
    rnd=random.Random(5)
    for k in range(9):
        yy=y0+275+k*8; c.line([(x0+510,yy+rnd.uniform(-6,6)),(x1-50,yy+rnd.uniform(-6,6))],STYLO,int(9*SS))
    c.text(x0+230,y0+420,"RENDU :",40,fill=(40,40,60),stroke=0); c.text(x0+470,y0+420,"✓" if False else "OUI",44,fill=VERT,stroke=0)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def matin_neige(c):
    c.grad(0,0,1080,1920,(190,220,255),(235,240,255)); c.rect(0,1720,1080,1920,(240,245,255),w=5*SS)
def interieur_biblio(c):
    c.grad(0,0,1080,1920,(250,230,190),(220,180,130))
    cols=[ROUGE,BLEU,VERT,JAUNE,ROSE,(150,90,200)]; rnd=random.Random(8)
    for row in range(3):
        y=1000+row*170; c.rect(0,y+120,1080,y+140,BRUN,w=0)
        x=10
        while x<1060:
            w=rnd.randint(24,40); c.rect(x,y+rnd.randint(0,30),x+w,y+120,rnd.choice(cols),r=3,w=2*SS); x+=w+4

# ---------- scènes ----------
def scene_cordo_hook():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    cordonnier_perso(c,300,1350,3.2)
    cle(c,780,1400,2.2,-20,OR)
    c.rect(640,1540,920,1680,CREME,r=14,w=4*SS); c.text(780,1610,"13",100,fill=ROUGE,stroke=0)
    tampon(c,540,1060,"L'AVEU",ROUGE,-6,96)
    save(c,'cordo_hook.jpg')
def scene_jour29():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 29",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LA 13E CLÉ",56,fill=BLEU,stroke=0)
    save(c,'jour29.jpg')
def scene_cordonnier_compte():
    c=Canvas(); matin_neige(c); neige(c,30,3)
    c.text(540,1050,f"{HAB} HABITANTS",80,fill=BLEU,stroke=8)
    cordonnier_perso(c,320,1420,2.6); doigts(c,780,1560,3,1.5)
    c.text(780,1240,"11, 12… 13 ?",60,fill=ROUGE,stroke=7)
    save(c,'cordonnier_compte.jpg')
def scene_cordonnier_aveu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    cordonnier_perso(c,300,1450,2.8)
    bulle(c,420,990,1050,1300,"LA 13E, JE L'AI\nFAITE POUR MOI.\nAU CAS OÙ.",44,tail=(420,1360))
    cle(c,780,1620,1.6,15,OR)
    save(c,'cordonnier_aveu.jpg')
def scene_tiroir_vide():
    c=Canvas(); c.grad(0,0,1080,1920,(200,160,120),(150,110,80))
    tiroir(c,540,1550,1.3)
    c.rect(60,980,1020,1100,CREME,r=22,w=LW); c.text(540,1040,"LE TIROIR EST VIDE…",58,fill=ROUGE,stroke=0)
    c.text(540,1840,"UN BONBON ROSE + UN MOUCHOIR",46,fill=JAUNE,stroke=6)
    save(c,'tiroir_vide.jpg')
def scene_evidemment():
    c=Canvas(); c.grad(0,0,1080,1920,(255,190,215),(240,130,170))
    rnd=random.Random(2)
    for k in range(14): bonbon(c,rnd.uniform(80,1000),rnd.uniform(1150,1850),ROSE,rnd.uniform(0.8,1.4))
    tampon(c,540,1450,"ÉVIDEMMENT.",ROUGE,-8,104)
    save(c,'evidemment.jpg')
def scene_medecin_detecteur():
    c=Canvas(); nuit(c,(15,20,55),(50,40,100)); lune(c); c.rect(0,1760,1080,1920,(235,240,250),w=0); neige(c,30,4)
    detecteur_atchoum(c,330,1880,1.0,alarme=True); medecin(c,820,1470,1.7)
    ordonnance(c,820,1230,0.55)
    c.text(540,1030,"LE MÉDECIN DÉCODE",62,fill=BLANC,stroke=7)
    save(c,'medecin_detecteur.jpg')
def scene_morse_uuu():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,110))
    for i in range(3):
        y=1200+i*190; morse(c,400,y,"..-",1.3,JAUNE); c.text(880,y,"= U",80,fill=BLANC,stroke=7)
    c.text(540,1040,"COURT, COURT, LONG",62,fill=JAUNE,stroke=7)
    c.text(540,1810,"U U U ?",110,fill=ROUGE,stroke=9)
    save(c,'morse_uuu.jpg')
def scene_hibou():
    c=Canvas(); nuit(c,(15,20,55),(50,40,100)); lune(c)
    hibou(c,700,1450,1.6); medecin(c,230,1520,1.6)
    bulle(c,60,980,620,1200,"C'EST UN\nHIBOU !",52,tail=(230,1320))
    c.text(700,1830,"HOU… HOU… HOUUU",54,fill=JAUNE,stroke=6)
    save(c,'hibou.jpg')
def scene_caisse29():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 28",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse29.jpg')
def scene_serrures():
    c=Canvas(); c.grad(0,0,1080,1920,(220,225,235),(170,180,200))
    for k,x in enumerate((220,540,860)): serrure_neuve(c,x,1450+(k%2)*60,1.1)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"SERRURES",62,fill=BLEU,stroke=7)
    c.text(540,1820,"ENCORE !",90,fill=ROUGE,stroke=8)
    save(c,'serrures.jpg')
def scene_carte_fidelite():
    c=Canvas(); c.grad(0,0,1080,1920,(255,245,215),(245,215,160))
    carte_fidelite(c,540,1420,1.2,9)
    c.text(540,1050,"CARTE DE FIDÉLITÉ",66,fill=BRUN,stroke=0)
    c.text(540,1800,"10E SERRURE OFFERTE",56,fill=ROUGE,stroke=6)
    save(c,'carte_fidelite.jpg')
def scene_projecteur_sapin():
    c=Canvas(); nuit(c,(15,20,55),(50,40,100)); c.rect(0,1760,1080,1920,(235,240,250),w=0); neige(c,25,6)
    projecteur(c,200,1480,1.0,ang=-20); sapin_noel(c,720,1820,0.75)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"PROJECTEUR",58,fill=JAUNE,stroke=7)
    save(c,'projecteur_sapin.jpg')
def scene_bibliotheque():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    bibliotheque(c,540,1800,1.15)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'bibliotheque.jpg')
def scene_reste29():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste29.jpg')
def scene_arsene_livre():
    c=Canvas(); interieur_biblio(c)
    arsene(c,280,1500,1.9); livre(c,760,1480,1.0,"LES BONBONS\nROSES,\nUNE PASSION",ROSE)
    c.rect(60,1700,1020,1820,CREME,r=22,w=LW); c.text(540,1760,"1ER INSCRIT : ARSÈNE",56,fill=ROUGE,stroke=0)
    save(c,'arsene_livre.jpg')
def scene_police_livre():
    c=Canvas(); interieur_biblio(c)
    agent(c,200,1500,1.6,sleep=False); agent(c,880,1500,1.6,gendarme=True,sleep=False)
    livre(c,540,1450,0.7,"BONBONS\nROSES",ROSE)
    c.text(200,1850,"POLICE",56,fill=BLEU,stroke=6); c.text(880,1850,"GENDARMES",56,fill=BLEU,stroke=6)
    c.rect(60,1690,1020,1790,CREME,r=22,w=LW); c.text(540,1740,"UN SEUL EXEMPLAIRE !",56,fill=ROUGE,stroke=0)
    save(c,'police_livre.jpg')
def scene_bibliothecaire():
    c=Canvas(); interieur_biblio(c)
    bibliothecaire(c,300,1450,2.4,pale=True); livre(c,790,1500,0.9,"LE MORSE\nPOUR\nLES NULS",BLEU)
    tampon(c,790,1850,"DÉJÀ RENDU",ROUGE,-8,64)
    save(c,'bibliothecaire.jpg')
def scene_fiche_m():
    c=Canvas(); c.grad(0,0,1080,1920,(230,215,190),(190,160,120))
    fiche_emprunt(c,60,1080,1020,1620)
    c.text(540,1780,"EFFACÉ AU STYLO BLEU",58,fill=STYLO,stroke=6)
    save(c,'fiche_m.jpg')
def scene_page_cornee():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    c.rect(90,1000,990,1800,CREME,r=10,w=LW)
    c.poly([(860,1000),(990,1000),(990,1130)],(230,210,170),w=4*SS)
    c.text(540,1100,"PAGE 13",44,fill=BRUN,stroke=0)
    c.text(540,1210,"COMMENT DIRE EN MORSE :",46,fill=(40,40,60),stroke=0)
    c.text(540,1350,"« J'ARRIVE »",96,fill=ROUGE,stroke=0)
    morse(c,540,1520,".---.-.-.",0.8,K); morse(c,540,1640,"..-...-.",0.8,K)
    save(c,'page_cornee.jpg')
def scene_m_comme():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.text(540,1050,"M COMME… ?",90,fill=JAUNE,stroke=8)
    masque_tete(c,200,1420,300,'madame_a'); masque_tete(c,540,1420,300,'banquier'); maire(c,880,1420,300,'worried')
    for x,t in ((200,"MADAME A"),(540,"MONSIEUR\nLE BANQUIER"),(880,"MAIRE ?!")):
        for i,l in enumerate(t.split('\n')): c.text(x,1650+i*55,l,44,fill=BLANC,stroke=5)
    tampon(c,880,1830,"PAS MOI !",ROUGE,-8,60)
    save(c,'m_comme.jpg')
def scene_question29():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 6 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question29.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
