# Histoire 21 (11/12 soir) : fête de la victoire à la salle des fêtes. 21h : « Monsieur A. + 1 » arrivent, deux masques du maire ;
# le grand porte l'écharpe volée, le petit flotte dans des chaussures pointure 46. Banquier « aux toilettes », Arsène « chercher des bonbons »,
# Alphonse « en cellule… normalement ». Le grand parle au micro avec la voix du maire (« demain je vous présente le vrai maire »), ATCHOUM.
# Le maire attrape le petit, CLAC noir, lampe de secours : le petit = le CORDONNIER (payé en bonbons roses). Le grand s'enfuit avec l'écharpe,
# laisse un gâteau à une bougie + mot bleu « Joyeux anniversaire… demain c'est ta fête… et ton dernier jour ». Anniversaire = code de la mairie.
# Vote : qui est Monsieur A ? A banquier / B Arsène / C Alphonse.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist21.py SCENES_DIR/ [noms...]
# Réutilisables : fond_salle_fetes(), masque_sur(), micro(), gateau_bougie(), calendrier().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, RED, GREEN, GOLD
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
from draw_hist07 import policier
from draw_jour08 import gendarme
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import masque_maire, papier_note
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import silhouette
import draw_jour14
from draw_jour14 import cordonnier_perso
import draw_jour18
from draw_jour18 import alphonse, cellule_barreaux
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import serrure_code
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import stylo_bleu, bougie
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, sac_bonbons
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import chaussure46, mouchoir
import draw_jour22; draw_jour22.OUTD=OUTD
from draw_jour22 import echarpe, guirlande, salle_des_fetes, liste_invites, lampe_secours
HAB=int(os.environ.get('HABITANTS','352'))
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BOIS=(150,95,55)

# ---------- éléments ----------
def fond_salle_fetes(c,nuit=False):
    "Intérieur de la salle des fêtes : mur violet, parquet, guirlandes, boule à facettes."
    c.grad(0,0,1080,1920,(60,40,110) if not nuit else (15,10,30),(130,70,150) if not nuit else (40,20,50))
    c.rect(0,1720,1080,1920,(170,110,60) if not nuit else (60,40,25),w=5*SS)
    for x in range(0,1080,120): c.line([(x,1720),(x-60,1920)],(130,80,40),4*SS)
    if not nuit:
        guirlande(c,960,seed=6)
        c.circ(900,1120,60,(210,215,230),w=4*SS)
        for k in range(10): c.circ(900+50*math.cos(k),1120+50*math.sin(k*1.3),8,(255,255,255),w=0)
def masque_sur(c,x,y,s=1.0,echarpe_=False,grand=True):
    "Silhouette d'invité masqué (masque du maire)."
    silhouette(c,x,y,s,a=235)
    if echarpe_:
        for i,col in enumerate([(0,85,164),(255,255,255),(239,65,53)]):
            dx=(i-1)*22*s
            c.poly([(x-100*s+dx,y+70*s),(x-70*s+dx,y+70*s),(x+100*s+dx,y+330*s),(x+70*s+dx,y+330*s)],col,w=2*SS)
    masque_maire(c,x,y,170*s)
def micro(c,x,y,s=1.0):
    c.line([(x,y),(x,y+380*s)],(60,60,70),10*SS)
    c.d.ellipse(P(x-40*s,y-70*s,x+40*s,y+20*s),fill=(90,90,100),outline=K,width=LW)
def gateau_bougie(c,x,base,s=1.0):
    "Gâteau rose à une bougie."
    c.shadow((x-230*s,base-20,x+230*s,base+30),110,12)
    c.rect(x-220*s,base-170*s,x+220*s,base,(255,200,220),r=20,w=LW)
    c.rect(x-220*s,base-170*s,x+220*s,base-120*s,(255,255,255),r=20,w=4*SS)
    for k in range(7): c.circ(x-180*s+k*60*s,base-115*s,14*s,ROSE,w=0)
    bougie(c,x,base-230*s,s*0.9)
def calendrier(c,x,y,s=1.0,txt="DEMAIN"):
    c.rect(x-200*s,y-220*s,x+200*s,y+220*s,(255,255,255),r=18,w=LW)
    c.rect(x-200*s,y-220*s,x+200*s,y-110*s,ROUGE,r=18,w=4*SS)
    c.text(x,y-165*s,txt,int(56*s),stroke=0)
    c.text(x,y+40*s,"🎂" if False else "?",int(170*s),fill=(40,40,60),stroke=0)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_masques_entree():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,370,1250,1.35,echarpe_=True); masque_sur(c,730,1330,1.05)
    chaussure46(c,770,1840,0.7)
    save(c,'masques_entree.jpg')
def scene_titre21():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,90),(120,60,140))
    salle_des_fetes(c,540,1700,0.95,nuit=True); guirlande(c,1000,seed=4)
    c.rect(170,1000,910,1180,(255,248,230),r=30,w=LW); c.text(540,1065,"HISTOIRE 21",96,fill=ROUGE,stroke=0)
    c.text(540,1145,"LA FÊTE DE LA VICTOIRE",44,fill=BLEU,stroke=0)
    save(c,'titre21.jpg')
def scene_fete_danse():
    c=Canvas(); fond_salle_fetes(c)
    banquier(c,250,1350,1.6); person(c,470,1420,1.5,seed=63)
    arsene(c,820,1380,2.2); sac_bonbons(c,940,1700,0.8)
    for (x,y) in [(620,1250),(700,1150),(980,1300)]: bonbon(c,x,y,ROSE,1.2)
    c.text(540,1850,"LA FÊTE !",90,fill=JAUNE,stroke=8)
    save(c,'fete_danse.jpg')
def scene_videurs():
    c=Canvas(); fond_salle_fetes(c)
    policier(c,260,1380,2.0); gendarme(c,820,1380,2.0)
    liste_invites(c,400,1000,680,1500,extra=False) if False else None
    c.rect(420,1300,660,1640,(252,250,235),r=8,w=LW); c.text(540,1360,"LISTE",44,fill=(40,40,60),stroke=0)
    for k in range(5): c.line([(450,1430+k*40),(630,1430+k*40)],(150,150,160),5*SS)
    c.text(540,1060,"VOUS ÊTES SUR LA LISTE ?",56,fill=(255,255,255),stroke=6)
    save(c,'videurs.jpg')
def scene_toc_toc():
    c=Canvas(); fond_salle_fetes(c)
    c.rect(330,1080,750,1760,BOIS,r=14,w=LW); c.circ(700,1420,22,OR,w=4*SS)
    c.rect(60,980,460,1080,(255,248,230),r=14,w=LW); c.text(260,1030,"21 H 00",60,fill=BLEU,stroke=0)
    for i,(x,y) in enumerate([(260,1300),(820,1450),(300,1650)]): c.text(x,y,"TOC",90,fill=JAUNE,stroke=8)
    save(c,'toc_toc.jpg')
def scene_deux_masques():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(240,190,90))
    c.rect(200,1000,880,1780,(20,15,30),r=10,w=LW)
    masque_sur(c,400,1220,1.3,echarpe_=True); masque_sur(c,690,1300,1.0)
    c.text(540,1800,"DEUX MASQUES…",72,fill=(40,40,60),stroke=0)
    save(c,'deux_masques.jpg')
def scene_echarpe_46():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,300,1180,1.4,echarpe_=True)
    masque_sur(c,780,1330,0.9)
    chaussure46(c,700,1830,0.75); chaussure46(c,900,1830,0.75)
    c.text(300,1800,"MON ÉCHARPE",50,fill=(255,255,255),stroke=6)
    c.text(780,1680,"46 !",80,fill=ROUGE,stroke=7)
    save(c,'echarpe_46.jpg')
def scene_sur_liste():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    liste_invites(c,150,980,930,1860,extra=True)
    c.d.ellipse(P(190,1585,890,1695),outline=(40,160,70),width=10*SS)
    c.text(900,1630,"✓" if False else "OK",70,fill=(40,160,70),stroke=6)
    save(c,'sur_liste.jpg')
def scene_danse_masques():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,420,1200,1.3,echarpe_=True); masque_sur(c,660,1260,1.0)
    for i,x in enumerate((110,960)): person(c,x,1600,0.9,seed=20+i)
    for (x,y) in [(150,1150),(930,1180),(540,1030)]: c.text(x,y,"CLAP",60,fill=JAUNE,stroke=6)
    c.text(540,1800,"MIEUX QUE MOI…",70,fill=(255,255,255),stroke=7)
    save(c,'danse_masques.jpg')
def scene_chaises_vides():
    c=Canvas(); fond_salle_fetes(c)
    for x,lab in ((300,"TOILETTES ?"),(780,"BONBONS ?")):
        c.rect(x-110,1420,x+110,1460,BOIS,r=6,w=4*SS); c.rect(x-110,1240,x-80,1720,BOIS,r=6,w=4*SS)
        c.rect(x+80,1460,x+110,1720,BOIS,r=6,w=4*SS); c.rect(x-110,1460,x-80,1720,BOIS,r=6,w=4*SS)
        c.rect(x-170,1100,x+170,1190,(255,248,230),r=14,w=4*SS); c.text(x,1145,lab,44,fill=ROUGE,stroke=0)
    c.text(300,1820,"BANQUIER",56,fill=(255,255,255),stroke=6); c.text(780,1820,"ARSÈNE",56,fill=(255,255,255),stroke=6)
    save(c,'chaises_vides.jpg')
def scene_alphonse_cellule():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    alphonse(c,540,1350,1.3,joues=False)
    cellule_barreaux(c,150,1080,930,1700)
    tampon(c,540,1840,"NORMALEMENT…",ROUGE,-4,64)
    save(c,'alphonse_cellule.jpg')
def scene_micro_voix():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,540,1180,1.5,echarpe_=True)
    micro(c,700,1250,1.0)
    c.text(540,1020,"…AVEC MA VOIX !",86,fill=JAUNE,stroke=8)
    save(c,'micro_voix.jpg')
def scene_vrai_maire():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,300,1300,1.2,echarpe_=True)
    bulle(c,430,1000,1050,1300,"DEMAIN, JE VOUS\nPRÉSENTE\nLE VRAI MAIRE",46,col=ROUGE,tail=(360,1260))
    save(c,'vrai_maire.jpg')
def scene_atchoum21():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,540,1300,1.6,echarpe_=True)
    c.text(540,1040,"ATCHOUM !",150,fill=JAUNE,stroke=10)
    talkie(c,900,1700,0.6,ondes=False)
    c.text(540,1790,"COMME DANS LE TALKIE !",56,fill=(255,255,255),stroke=6)
    save(c,'atchoum21.jpg')
def scene_je_fonce():
    c=Canvas(); fond_salle_fetes(c)
    masque_sur(c,800,1300,1.0)
    for k in range(6): c.line([(80,1150+k*90),(400,1150+k*90)],(255,255,255),8*SS)
    c.text(540,1040,"JE FONCE !",110,fill=ROUGE,stroke=9)
    save(c,'je_fonce.jpg')
def scene_clac21():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,10),(0,0,0))
    for (x,y) in [(320,1350),(380,1350),(680,1450),(740,1450)]: c.circ(x,y,20,(255,255,255),w=0); c.circ(x,y+2,8,K,w=0)
    c.text(540,1080,"CLAC !",130,fill=(255,255,255),stroke=8)
    c.text(540,1800,"ENCORE LE NOIR…",70,fill=(150,150,170),stroke=5)
    save(c,'clac21.jpg')
def scene_lampe_on():
    c=Canvas(); fond_salle_fetes(c,nuit=True)
    lampe_secours(c,540,1180,1.3)
    tampon(c,540,1650,"PAS CETTE FOIS !",BLEU,-5,80)
    save(c,'lampe_on.jpg')
def scene_cordonnier_demasque():
    c=Canvas(); c.grad(0,0,1080,1920,(255,250,200),(240,215,140))
    c.glow(540,1300,360,(255,255,220),160)
    cordonnier_perso(c,380,1300,2.6,pale=True)
    masque_maire(c,800,1200,240)
    tampon(c,540,1830,"LE CORDONNIER !",ROUGE,-5,80)
    save(c,'cordonnier_demasque.jpg')
def scene_paye_bonbons():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(255,190,215))
    cordonnier_perso(c,300,1400,2.2,pale=True)
    for (x,y) in [(150,1800),(260,1760),(380,1820),(480,1770)]: bonbon(c,x,y,ROSE,1.3)
    bulle(c,480,1000,1050,1300,"PAYÉ EN\nBONBONS ROSES !",48,col=ROSE,tail=(340,1300))
    save(c,'paye_bonbons.jpg')
def scene_porte_derriere():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,100))
    c.rect(300,1020,780,1780,(10,10,20),r=10,w=LW)
    c.poly([(780,1020),(960,1080),(960,1720),(780,1780)],BOIS,w=LW)
    silhouette(c,560,1350,0.8,a=230)
    echarpe(c,560,1420,0.35)
    c.text(540,1810,"ENVOLÉ…",80,fill=(255,255,255),stroke=7)
    save(c,'porte_derriere.jpg')
def scene_gateau_mystere():
    c=Canvas(); fond_salle_fetes(c)
    c.rect(60,1600,1020,1680,(255,255,255),r=10,w=LW)
    gateau_bougie(c,540,1600,1.3)
    c.text(540,1050,"UN GÂTEAU ?",90,fill=JAUNE,stroke=8)
    save(c,'gateau_mystere.jpg')
def scene_bougie_mot():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,40),(70,40,70))
    gateau_bougie(c,330,1750,1.1)
    papier_note(c,560,1100,1000,1500,["Joyeux","anniv…"],60)
    stylo_bleu(c,780,1650,25,1.0)
    c.text(540,1020,"UNE BOUGIE",80,fill=JAUNE,stroke=7)
    save(c,'bougie_mot.jpg')
def scene_mot_anniv():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    papier_note(c,90,980,990,1860,["Joyeux anniversaire,","monsieur le maire.","Demain, c'est","ta fête…","et ton","dernier jour."],62)
    save(c,'mot_anniv.jpg')
def scene_anniv_code():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    calendrier(c,300,1400,1.0)
    serrure_code(c,780,1400,1.2)
    c.text(540,1050,"ANNIVERSAIRE = CODE",66,fill=ROUGE,stroke=7)
    save(c,'anniv_code.jpg')
def scene_question21():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST MONSIEUR A ?",56,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ARSÈNE","ALPHONSE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question21.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
