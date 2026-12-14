# Histoire 24 (14/12 soir) : marché de Noël. Lettre « je veux la mairie. Signé B. » : Lulu dit l'avoir écrite (B comme Bisous)
# mais un monsieur qui sent le bonbon rose lui a tenu la main. Grelots : FAUX PÈRE NOËL sur un traîneau tiré par le chariot à
# bonbons d'Arsène (sans Arsène), paquet « LA MAIRIE », « signez ici au stylo bleu » ; chaussures 46, barbe en barbe à papa rose,
# 2e barbe dessous, ATCHOUM → détecteur sonne ; fuit vers la BANQUE ; perd son sac : les 11 clés copiées + mot
# « Le 24 décembre à minuit, la mairie sera mon cadeau ». Vote : qui est sous la barbe ? A banquier / B Alphonse / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist24.py SCENES_DIR/ [noms...]
# Réutilisables : pere_noel(), traineau(), paquet(), barbe_rose().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import stylo_bleu
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import chaussure46
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import sac_bonbons
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel
import draw_hist23; draw_hist23.OUTD=OUTD
from draw_hist23 import enfant_pyjama, PYJ
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import lulu, chalet_noel, marche_noel, lettre_pere_noel, neige, garderie
HAB=int(os.environ.get('HABITANTS','352'))
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); ROSE_BAP=(255,170,205)

# ---------- éléments ----------
def barbe_rose(c,x,y,s=1.0,col=ROSE_BAP):
    "Barbe en barbe à papa (nuage de boules)."
    r=random.Random(7)
    for _ in range(14):
        c.circ(x+r.uniform(-60,60)*s,y+r.uniform(0,90)*s,r.uniform(24,34)*s,col,w=3*SS)
def pere_noel(c,x,y,s=1.0,barbe=ROSE_BAP,chaussures=True):
    "Faux Père Noël : manteau rouge, bonnet, barbe rose, grosses chaussures 46."
    c.shadow((x-120*s,y+330*s,x+120*s,y+370*s),90,12)
    c.rect(x-110*s,y+60*s,x+110*s,y+320*s,ROUGE,r=int(60*s),w=LW)
    c.rect(x-110*s,y+200*s,x+110*s,y+235*s,K,r=6,w=0); c.rect(x-25*s,y+195*s,x+25*s,y+240*s,OR,r=6,w=3*SS)
    c.rect(x-14*s,y+60*s,x+14*s,y+320*s,BLANC,r=6,w=3*SS)
    for dx in (-1,1):
        c.line([(x+dx*105*s,y+90*s),(x+dx*165*s,y+220*s)],K,int(52*s*SS)); c.line([(x+dx*105*s,y+90*s),(x+dx*165*s,y+220*s)],ROUGE,int(40*s*SS))
        c.circ(x+dx*168*s,y+228*s,24*s,BLANC,w=3*SS)
    if chaussures:
        for dx in (-55,55):
            c.d.rounded_rectangle(P(x+dx*s-55*s,y+305*s,x+dx*s+75*s,y+350*s),radius=int(18*s*SS),fill=(110,70,40),outline=K,width=int(4*SS))
    c.circ(x,y,62*s,(250,205,170),w=4*SS)
    for ex in (-20,20): c.circ(x+ex*s,y-6*s,6*s,K,w=0)
    c.circ(x,y+12*s,13*s,(240,150,140),w=3*SS)
    barbe_rose(c,x,y+40*s,s,barbe)
    c.poly([(x-70*s,y-30*s),(x+10*s,y-150*s),(x+110*s,y-100*s),(x+70*s,y-30*s)],ROUGE,w=LW)
    c.rect(x-80*s,y-50*s,x+80*s,y-20*s,BLANC,r=14,w=4*SS); c.circ(x+115*s,y-100*s,22*s,BLANC,w=4*SS)
def traineau(c,x,base,s=1.0):
    "Traîneau en bois rouge et or."
    c.shadow((x-260*s,base-10,x+260*s,base+30),90,12)
    c.line([(x-260*s,base),(x+220*s,base)],K,int(20*s*SS)); c.line([(x-260*s,base),(x+220*s,base)],OR,int(12*s*SS))
    c.d.arc(P(x+180*s,base-90*s,x+280*s,base+4*s),270,90,fill=K,width=int(16*s*SS))
    for dx in (-160,120): c.line([(x+dx*s,base),(x+dx*s,base-60*s)],K,int(10*s*SS))
    c.poly([(x-240*s,base-60*s),(x+200*s,base-60*s),(x+240*s,base-240*s),(x-200*s,base-200*s)],(200,40,45),w=LW)
    c.line([(x-230*s,base-90*s),(x+210*s,base-90*s)],OR,int(8*s*SS))
def chariot(c,x,base,s=1.0):
    "Chariot à bonbons d'Arsène (vide)."
    c.rect(x-130*s,base-170*s,x+130*s,base-40*s,(255,190,215),r=14,w=LW)
    c.rect(x-110*s,base-150*s,x+110*s,base-100*s,CREME,r=8,w=3*SS); c.text(x,base-125*s,"BONBONS",int(34*s),fill=ROUGE,stroke=0)
    for dx in (-80,80): c.circ(x+dx*s,base-30*s,32*s,(80,80,90),w=4*SS); c.circ(x+dx*s,base-30*s,10*s,OR,w=2*SS)
def paquet(c,x,base,s=1.0,txt="LA MAIRIE"):
    w,h=380*s,300*s
    c.shadow((x-w/2+14,base-h+14,x+w/2+14,base+14),100,12,shape='rect',r=10)
    c.rect(x-w/2,base-h,x+w/2,base,(60,170,90),r=10,w=LW)
    c.rect(x-22*s,base-h,x+22*s,base,ROUGE,r=0,w=3*SS); c.rect(x-w/2,base-h/2-22*s,x+w/2,base-h/2+22*s,ROUGE,r=0,w=3*SS)
    for dx in (-1,1): c.d.ellipse(P(x+dx*70*s-60*s,base-h-70*s,x+dx*70*s+60*s,base-h+5*s),fill=ROUGE,outline=K,width=int(4*SS))
    c.rect(x-w/2+20,base-h+30*s,x+w/2-20,base-h+100*s,CREME,r=8,w=3*SS); c.text(x,base-h+65*s,txt,int(46*s),fill=STYLO,stroke=0)
def grelot(c,x,y,s=1.0):
    c.circ(x,y,30*s,OR,w=4*SS); c.line([(x-18*s,y+6*s),(x+18*s,y+6*s)],K,int(5*SS)); c.circ(x,y+14*s,6*s,K,w=0)
def sac_cles(c,x,y,s=1.0):
    c.d.ellipse(P(x-150*s,y-110*s,x+150*s,y+120*s),fill=(150,40,40),outline=K,width=LW)
    c.poly([(x-50*s,y-110*s),(x+50*s,y-110*s),(x+20*s,y-160*s),(x-20*s,y-160*s)],(150,40,40),w=4*SS)
    c.line([(x-55*s,y-120*s),(x+55*s,y-120*s)],OR,int(10*SS))
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def soir_marche(c):
    nuit(c,(20,25,60),(60,50,110))
    c.rect(0,1780,1080,1920,(235,240,250),w=0)
    marche_noel(c,1800); neige(c,50)

# ---------- scènes ----------
def scene_pere_noel_cles():
    c=Canvas(); soir_marche(c)
    pere_noel(c,540,1340,1.15)
    c.rect(60,960,1020,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"IL VEUT LA MAIRIE !",64,stroke=6)
    cle(c,830,1560,0.7,-20)
    save(c,'pere_noel_cles.jpg')
def scene_marche_lettre():
    c=Canvas(); soir_marche(c)
    for i in range(6): enfant_pyjama(c,150+i*160,1560,1.15,i)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"HISTOIRE 24",100,fill=ROUGE,stroke=0)
    c.text(540,1140,"LE FAUX PÈRE NOËL",50,fill=BLEU,stroke=0)
    save(c,'marche_lettre.jpg')
def scene_lettre_b():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    lettre_pere_noel(c,130,1080,950,1700,["Cher Père Noël,","je veux","la mairie.","Signé : B."],62)
    c.text(540,1830,"QUI A ÉCRIT ÇA ?",76,fill=BLANC,stroke=8)
    save(c,'lettre_b.jpg')
def scene_lulu_bisous():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    lulu(c,330,1500,2.0,bout=False)
    for k in range(5): c.text(150+k*190,1830,"♥" if False else "B",60,fill=ROSE,stroke=4)
    bulle(c,450,1000,1050,1330,"C'EST MOI !\nB COMME…\nBISOUS !",56,tail=(400,1380))
    save(c,'lulu_bisous.jpg')
def scene_lulu_ecrire():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    lulu(c,300,1500,1.8,bout=False)
    c.rect(560,1380,1000,1700,BLANC,r=10,w=LW)
    for k,t in enumerate(["~~~","~ ~~","~~"]): c.text(780,1460+k*80,t,60,fill=STYLO,stroke=0)
    c.rect(80,980,1000,1120,ROUGE,r=24,w=6*SS); c.text(540,1050,"5 ANS : SAIT PAS ÉCRIRE",54,stroke=6)
    save(c,'lulu_ecrire.jpg')
def scene_monsieur_rose():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,80),(140,90,140))
    from draw_hist17 import silhouette
    silhouette(c,720,1380,1.4)
    lulu(c,330,1560,1.4,bout=False)
    for i,(x,y) in enumerate([(560,1250),(620,1180),(500,1150),(660,1290)]): bonbon(c,x,y,ROSE,0.8)
    c.rect(60,970,1020,1090,ROSE,r=24,w=6*SS); c.text(540,1030,"IL SENTAIT LE BONBON ROSE",48,stroke=6)
    save(c,'monsieur_rose.jpg')
def scene_grelots():
    c=Canvas(); soir_marche(c)
    for i,(x,y) in enumerate([(200,1300),(420,1220),(660,1300),(880,1220)]): grelot(c,x,y,1.6)
    c.text(540,1050,"DING ! DING ! DING !",90,fill=JAUNE,stroke=9)
    save(c,'grelots.jpg')
def scene_traineau():
    c=Canvas(); nuit(c,(20,25,60),(60,50,110)); c.rect(0,1700,1080,1920,(235,240,250),w=0); neige(c,40,9)
    chariot(c,820,1760,1.1)
    c.line([(690,1680),(560,1660)],K,int(8*SS))
    traineau(c,330,1780,0.95)
    c.rect(60,960,1020,1150,CREME,r=24,w=LW); c.text(540,1020,"TIRÉ PAR LE CHARIOT",54,fill=ROUGE,stroke=0)
    c.text(540,1100,"D'ARSÈNE… SANS ARSÈNE",50,fill=BLEU,stroke=0)
    save(c,'traineau.jpg')
def scene_pere_noel():
    c=Canvas(); soir_marche(c)
    pere_noel(c,330,1380,1.1)
    bulle(c,520,1000,1050,1300,"HO HO HO !\nJE LIVRE TON\nCADEAU, LULU !",46,tail=(470,1350))
    save(c,'pere_noel.jpg')
def scene_paquet_mairie():
    c=Canvas(); c.grad(0,0,1080,1920,(30,60,50),(60,120,90)); neige(c,40,3)
    paquet(c,540,1800,1.8)
    c.text(540,1050,"MON CADEAU ?!",96,fill=JAUNE,stroke=9)
    save(c,'paquet_mairie.jpg')
def scene_signez_ici():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    c.rect(180,1250,900,1760,BLANC,r=12,w=LW)
    c.text(540,1330,"BON DE LIVRAISON",50,fill=(40,40,60),stroke=0)
    c.text(540,1430,"1 MAIRIE",64,fill=ROUGE,stroke=0)
    c.line([(260,1650),(820,1650)],K,4*SS); c.text(540,1700,"signez ici",36,fill=(120,120,140),stroke=0)
    stylo_bleu(c,760,1600,-25,1.3)
    c.rect(80,980,1000,1110,BLEU,r=24,w=6*SS); c.text(540,1045,"AU STYLO BLEU…",70,stroke=6)
    save(c,'signez_ici.jpg')
def scene_chaussures46_noel():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245)); c.rect(0,1700,1080,1920,(240,245,252),w=0)
    c.rect(330,1050,750,1450,ROUGE,r=40,w=LW)
    chaussure46(c,540,1580,1.5)
    tampon(c,540,1830,"PÈRE NOËL EN 46 ?!",ROUGE,-4,64)
    save(c,'chaussures46_noel.jpg')
def scene_barbe_rose():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    pere_noel(c,540,1250,1.6,chaussures=False)
    c.rect(80,960,1000,1080,ROSE,r=24,w=6*SS); c.text(540,1020,"BARBE… À PAPA !",66,stroke=6)
    save(c,'barbe_rose.jpg')
def scene_pas_le_vrai():
    c=Canvas(); soir_marche(c)
    lulu(c,280,1480,1.9,bout=False)
    bulle(c,430,990,1050,1330,"C'EST PAS\nLE VRAI !\nIL SENT LE BONBON",46,tail=(380,1380))
    save(c,'pas_le_vrai.jpg')
def scene_deux_barbes():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    pere_noel(c,540,1250,1.5,barbe=BLANC,chaussures=False)
    barbe_rose(c,850,1650,1.2)
    c.text(850,1840,"BARBE N°1",44,fill=ROSE,stroke=5)
    c.rect(80,960,1000,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"UNE 2E BARBE !",70,stroke=6)
    save(c,'deux_barbes.jpg')
def scene_atchoum_noel():
    c=Canvas(); nuit(c,(30,20,40),(90,40,60)); c.rect(0,1780,1080,1920,(235,240,250),w=0)
    detecteur_atchoum(c,800,1880,1.05,alarme=True)
    pere_noel(c,320,1360,1.0,barbe=BLANC)
    c.text(540,1030,"ATCHOUM !",120,fill=JAUNE,stroke=10)
    save(c,'atchoum_noel.jpg')
def scene_fuite_banque():
    c=Canvas(); nuit(c,(20,25,60),(60,50,110)); c.rect(0,1700,1080,1920,(235,240,250),w=0); neige(c,40,5)
    c.rect(650,1180,1040,1700,(200,200,215),r=8,w=LW); c.poly([(620,1190),(845,1060),(1070,1190)],(150,150,170),w=LW)
    for k in range(4): c.rect(680+k*95,1260,730+k*95,1700,(235,235,245),r=4,w=3*SS)
    c.rect(700,1120,990,1180,CREME,r=8,w=3*SS); c.text(845,1150,"BANQUE",44,fill=BLEU,stroke=0)
    traineau(c,330,1800,0.8); pere_noel(c,300,1500,0.6,chaussures=False)
    for k in range(4): c.line([(40,1560+k*50),(130,1560+k*50)],BLANC,8*SS)
    c.text(540,1000,"→ VERS LA BANQUE",76,fill=BLANC,stroke=8)
    save(c,'fuite_banque.jpg')
def scene_sac_neige():
    c=Canvas(); nuit(c,(20,25,60),(60,50,110)); c.rect(0,1600,1080,1920,(235,240,250),w=0); neige(c,60,11)
    sac_cles(c,540,1620,1.6)
    c.text(540,1050,"CLING… CLING…",96,fill=JAUNE,stroke=9)
    save(c,'sac_neige.jpg')
def scene_onze_cles():
    c=Canvas(); c.grad(0,0,1080,1920,(150,40,40),(90,20,30))
    for i in range(11):
        x=200+(i%4)*230; y=1260+(i//4)*200
        cle(c,x,y,0.55,random.Random(i).uniform(-30,30))
    c.rect(80,960,1000,1100,OR,r=24,w=6*SS); c.text(540,1030,"11 CLÉS DE LA MAIRIE",60,fill=(60,20,20),stroke=0)
    save(c,'onze_cles.jpg')
def scene_mot_24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.shadow((134,1116,964,1716),110,14,shape='rect',r=10)
    c.rect(120,1100,950,1700,(255,252,240),r=10,w=LW)
    for k,l in enumerate(["Le 24 décembre,","à minuit,","la mairie sera","mon cadeau."]):
        c.text(535,1200+k*110,l,64,fill=STYLO,stroke=0)
    bonbon(c,880,1660,ROSE,1.0)
    c.text(540,1000,"DANS LE SAC…",80,fill=BLANC,stroke=8)
    save(c,'mot_24.jpg')
def scene_question24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST SOUS LA BARBE ?",48,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question24.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
