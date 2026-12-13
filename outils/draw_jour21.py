# Jour 21 (10/12) : « Je suis enfermé dans un coffre-fort… le jour de l'élection ». Nuit dans le coffre sous la banque avec le banquier
# (il a mangé l'unique sandwich, en pyjama). Toc toc de l'autre côté : ARSÈNE ouvre, sac de bonbons roses, il livre là chaque nuit,
# le client signe au stylo bleu « le futur maire ». Caisse 5 720 + 3 520 = 9 240. Construit : poignée intérieure du coffre 700 €,
# cadenas sur l'urne 300 €, détecteur de stylo bleu 900 €. RESTE 7 340 €. Midi : 3e panneau électoral « Monsieur A » (affiche
# VOTEZ POUR MOI avec un masque à la place de la tête) ; dans l'urne cadenassée, déjà un bulletin au stylo bleu.
# Vote : qui doit être maire ? A le maire / B le banquier / C Monsieur A.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour21.py SCENES_DIR/ [noms...]
# Réutilisables : arsene_sac(), poignee(), cadenas(), detecteur(), bulletin(), panneau_monsieur_a().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, RED, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import masque_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import sandwich, silhouette
import draw_hist18; draw_hist18.OUTD=OUTD
from draw_hist18 import pyjama_banquier, zzz
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import urne, isoloir
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import fond_tunnel, panneau_electoral
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import porte_coffre, stylo_bleu, papier_bonbon, affiche_vote, bougie
HAB=int(os.environ.get('HABITANTS','0'))
CAISSE=5720
DEP=[("Poignée du coffre",700),("Cadenas de l'urne",300),("Détecteur stylo bleu",900)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); ACIER=(150,160,175); STYLO=(30,70,200)
SEED_ARSENE=5

# ---------- éléments ----------
def arsene(c,x,y,s=1.0): person(c,x,y,s,seed=SEED_ARSENE)
def sac_bonbons(c,x,y,s=1.0):
    c.poly([(x-110*s,y-60*s),(x+110*s,y-60*s),(x+140*s,y+170*s),(x-140*s,y+170*s)],(255,200,225),w=LW)
    c.text(x,y+60*s,"BONBONS",int(40*s),fill=ROSE,stroke=0)
    for k in range(3): bonbon(c,x-70*s+k*70*s,y-80*s,ROSE,0.7*s)
def arsene_sac(c,x,y,s=1.0):
    arsene(c,x,y,s); sac_bonbons(c,x+150*s,y+170*s,0.6*s)
def poignee(c,x,y,s=1.0):
    c.rect(x-30*s,y-120*s,x+30*s,y+120*s,(240,200,60),r=26,w=LW)
    c.rect(x-80*s,y-150*s,x+80*s,y-110*s,(110,115,125),r=10,w=4*SS); c.rect(x-80*s,y+110*s,x+80*s,y+150*s,(110,115,125),r=10,w=4*SS)
def cadenas(c,x,y,s=1.0):
    c.d.arc(P(x-60*s,y-130*s,x+60*s,y+10*s),start=180,end=360,fill=K,width=int(30*SS)); c.d.arc(P(x-60*s,y-130*s,x+60*s,y+10*s),start=180,end=360,fill=(170,175,185),width=int(18*SS))
    c.rect(x-90*s,y-60*s,x+90*s,y+90*s,OR,r=16,w=LW); c.circ(x,y+5*s,16*s,K,w=0); c.rect(x-6*s,y+5*s,x+6*s,y+50*s,K,r=3,w=0)
def detecteur(c,x,base,s=1.0,alarme=False):
    for dx in (-200,200):
        c.rect(x+dx*s-35*s,base-700*s,x+dx*s+35*s,base,(200,205,215),r=14,w=LW)
        c.circ(x+dx*s,base-650*s,22*s,ROUGE if alarme else (80,220,90),w=3*SS)
    c.rect(x-235*s,base-760*s,x+235*s,base-690*s,(80,110,200),r=12,w=LW)
    c.text(x,base-725*s,"STYLO BLEU ?",int(36*s),stroke=3)
def bulletin(c,x,y,s=1.0,ang=-8):
    c.rect(x-150*s,y-100*s,x+150*s,y+100*s,(255,255,255),r=6,w=LW)
    c.d.line(P(x-110*s,y-20*s,x+100*s,y-30*s),fill=STYLO,width=int(10*SS))
    c.d.line(P(x-110*s,y+30*s,x+60*s,y+25*s),fill=STYLO,width=int(10*SS))
def panneau_monsieur_a(c,x,base,s=1.0):
    def perso(cc,xx,yy):
        cc.circ(xx,yy,120*s,(240,200,160),w=5*SS); masque_maire(cc,xx,yy,200*s)
        cc.text(xx+140*s,yy-110*s,"?",int(80*s),fill=ROUGE,stroke=6)
    panneau_electoral(c,x,base,"MONSIEUR A",(120,40,120),perso,s)
def fond_coffre(c,lum=True):
    c.grad(0,0,1080,1920,(55,58,68),(25,27,34))
    for y in range(980,1920,120): c.line([(0,y),(1080,y)],(70,74,86),4*SS)
    if lum: c.glow(540,1300,260,(255,220,140),60)

def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_enfermes21():
    c=Canvas(); fond_coffre(c,False)
    porte_coffre(c,540,1450,360,0)
    for x in (300,780):
        for dx in (-26,26): c.circ(x+dx,1820,20,(255,255,255),w=0); c.circ(x+dx,1822,8,K,w=0)
    tampon(c,540,1020,"ENFERMÉ !",ROUGE,-6,100)
    save(c,'enfermes21.jpg')
def scene_jour21():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,(255,248,230),r=30,w=LW); c.text(540,1050,"JOUR 21",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"JOUR DE L'ÉLECTION",44,fill=BLEU,stroke=0)
    save(c,'jour21.jpg')
def scene_mairie_vide():
    c=from_bg(OUTD+'mairie.jpg')
    tampon(c,540,1250,"MAIRE ABSENT",ROUGE,-8,80)
    c.text(540,1820,f"{HAB} HABITANTS",80,fill=(255,255,255),stroke=8)
    save(c,'mairie_vide.jpg')
def scene_coffre_nuit():
    c=Canvas(); fond_coffre(c)
    bougie(c,540,1650,1.2)
    maire(c,300,1380,300,'worried'); pyjama_banquier(c,790,1300,1.3)
    sandwich(c,540,1800,1.0)
    c.text(540,1040,"TOUTE LA NUIT…",90,fill=(255,255,255),stroke=8)
    save(c,'coffre_nuit.jpg')
def scene_banquier_miettes():
    c=Canvas(); fond_coffre(c)
    pyjama_banquier(c,540,1250,2.6)
    r=random.Random(3)
    for _ in range(22): c.circ(540+r.uniform(-260,260),1820+r.uniform(-60,60),r.uniform(6,14),(225,170,90),w=2*SS)
    bulle(c,60,960,1020,1120,"MIAM. PARDON.",64,col=ROUGE)
    tampon(c,540,1880,"SANS PARTAGER",ROUGE,-4,60)
    save(c,'banquier_miettes.jpg')
def scene_toc_porte():
    c=Canvas(); fond_coffre(c,False)
    porte_coffre(c,540,1450,380,0)
    c.rect(60,980,460,1080,(255,248,230),r=14,w=LW); c.text(260,1030,"7 H 00",60,fill=BLEU,stroke=0)
    for k,(x,y) in enumerate([(220,1200),(860,1300),(240,1750)]): c.text(x,y,"TOC",80,fill=JAUNE,stroke=7)
    save(c,'toc_porte.jpg')
def scene_toc_autre():
    c=Canvas(); fond_coffre(c,False)
    porte_coffre(c,540,1450,380,0)
    c.rect(60,980,460,1080,(255,248,230),r=14,w=LW); c.text(260,1030,"8 H 00",60,fill=BLEU,stroke=0)
    for k,(x,y) in enumerate([(860,1150),(820,1780)]): c.text(x,y,"TOC !",90,fill=ROUGE,stroke=8)
    c.text(540,1880,"DE L'AUTRE CÔTÉ !",64,fill=(255,255,255),stroke=7)
    save(c,'toc_autre.jpg')
def scene_arsene_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,45),(30,25,22))
    porte_coffre(c,540,1450,420,1.0)
    arsene_sac(c,470,1250,2.8)
    tampon(c,540,1030,"ARSÈNE ?!",ROSE,-5,100)
    save(c,'arsene_porte.jpg')
def scene_arsene_livre():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(255,190,215))
    arsene_sac(c,380,1300,3.0)
    bulle(c,40,960,1040,1170,"JE LIVRE ICI\nTOUTES LES NUITS",56,col=ROSE,tail=(380,1240))
    save(c,'arsene_livre.jpg')
def scene_client_q():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    silhouette(c,540,1400,1.1,a=240)
    c.text(540,1250,"?",200,fill=JAUNE,stroke=10)
    c.text(540,1060,"LE CLIENT ?",110,fill=(255,255,255),stroke=9)
    save(c,'client_q.jpg')
def scene_bon_livraison():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    c.rect(140,1000,940,1800,(255,255,250),r=10,w=LW)
    c.text(540,1080,"BON DE LIVRAISON",56,fill=(40,40,60),stroke=0)
    c.text(540,1200,"300 BONBONS ROSES",50,fill=ROSE,stroke=0)
    c.text(540,1320,"SIGNATURE :",44,fill=(90,90,110),stroke=0)
    c.text(540,1470,"le futur maire",80,fill=STYLO,stroke=0)
    stylo_bleu(c,760,1650,25,1.0)
    papier_bonbon(c,250,1680,1.2,1)
    save(c,'bon_livraison.jpg')
def scene_course_tunnel():
    c=Canvas(); fond_tunnel(c)
    maire(c,330,1450,240,'worried'); pyjama_banquier(c,560,1400,1.0); arsene(c,790,1430,1.0)
    for k in range(5): c.line([(120+k*20,1300+k*60),(220+k*20,1300+k*60)],(255,255,255),8*SS)
    c.rect(300,980,780,1080,(255,248,230),r=14,w=LW); c.text(540,1030,"MAIRIE →",60,fill=BLEU,stroke=0)
    c.text(540,1850,"VITE !",110,fill=JAUNE,stroke=9)
    save(c,'course_tunnel.jpg')
def scene_budget21a():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 20",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'budget21a.jpg')
def scene_caisse():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1300,fr(TOT),210,fill=(40,150,70),stroke=12); c.text(540,1490,"EUROS !",110,fill=(255,255,255),stroke=9)
    coins(c,300,1800,7); coins(c,780,1800,7)
    save(c,'caisse.jpg')
def scene_poignee_coffre():
    c=Canvas(); fond_coffre(c)
    c.circ(540,1450,400,(110,115,125),w=LW); c.circ(540,1450,340,ACIER,w=LW)
    poignee(c,540,1450,1.6)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"700 EUROS",50,fill=ROUGE,stroke=0)
    tampon(c,540,1880,"PLUS JAMAIS ÇA",BLEU,-3,60)
    save(c,'poignee_coffre.jpg')
def scene_cadenas_urne():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    c.rect(0,1780,1080,1920,(190,170,140),w=5*SS)
    urne(c,540,1800,1.6)
    cadenas(c,540,1280,1.1)
    c.rect(60,980,500,1070,(255,248,230),r=14,w=4*SS); c.text(280,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'cadenas_urne.jpg')
def scene_detecteur_stylo():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    c.rect(0,1780,1080,1920,(190,170,140),w=5*SS)
    detecteur(c,540,1800,1.2,alarme=True)
    stylo_bleu(c,540,1500,-20,0.9)
    c.text(540,1300,"BIP BIP !",80,fill=ROUGE,stroke=7)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"900 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'detecteur_stylo.jpg')
def scene_budget21b():
    rows=[("Caisse",f"{fr(TOT)} EUROS",(40,40,60))]+[(n,f"- {fr(v)} EUROS",RED) for n,v in DEP]
    c=Canvas(); ledger(c,"DÉPENSES",rows,("RESTE",f"{fr(RESTE)} EUROS"),y0=1000)
    save(c,'budget21b.jpg')
def scene_panneaux21():
    c=Canvas(); sky(c,h=1920); c.rect(0,1780,1080,1920,(126,214,90),w=5*SS)
    panneau_electoral(c,290,1880,"LE MAIRE",BLEU,lambda cc,x,y: tete_maire(cc,x,y,240,'happy'),1.0)
    panneau_electoral(c,790,1880,"LE BANQUIER",(40,150,70),lambda cc,x,y: banquier(cc,x,y-60,0.75),1.0)
    c.rect(240,980,840,1090,(255,248,230),r=20,w=LW); c.text(540,1035,"MIDI : ON VOTE !",60,fill=ROUGE,stroke=0)
    save(c,'panneaux21.jpg')
def scene_troisieme_panneau():
    c=Canvas(); sky(c,h=1920); c.rect(0,1780,1080,1920,(126,214,90),w=5*SS)
    panneau_electoral(c,190,1880,"MAIRE",BLEU,lambda cc,x,y: tete_maire(cc,x,y,170,'worried'),0.7)
    panneau_electoral(c,890,1880,"BANQUIER",(40,150,70),lambda cc,x,y: banquier(cc,x,y-40,0.5),0.7)
    panneau_monsieur_a(c,540,1880,0.95)
    c.text(540,1050,"UN 3E PANNEAU ?!",86,fill=ROUGE,stroke=8)
    save(c,'troisieme_panneau.jpg')
def scene_affiche_masque():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,80),(150,60,110))
    affiche_vote(c,540,1440,1.25,trou=True)
    masque_maire(c,540,1427,250)
    c.text(540,1040,"UN MASQUE…",100,fill=JAUNE,stroke=9)
    save(c,'affiche_masque.jpg')
def scene_monsieur_a():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,50),(90,40,90))
    c.rect(140,1000,940,1180,(255,248,230),r=24,w=LW)
    c.text(540,1050,"NOUVEAU CANDIDAT",50,fill=(40,40,60),stroke=0); c.text(540,1130,"INSCRIT CETTE NUIT",40,fill=ROUGE,stroke=0)
    c.text(540,1450,"MONSIEUR A",140,fill=(255,255,255),stroke=11)
    stylo_bleu(c,540,1700,10,1.1)
    save(c,'monsieur_a.jpg')
def scene_bulletin_bleu():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    urne(c,540,1850,1.8)
    cadenas(c,540,1170,0.8)
    bulletin(c,540,1550,1.0)
    c.glow(540,1550,240,(120,160,255),90)
    c.text(540,1020,"DÉJÀ UN BULLETIN !",76,fill=ROUGE,stroke=8)
    save(c,'bulletin_bleu.jpg')
def scene_question21():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI DOIT ÊTRE MAIRE ?",52,stroke=6)
    for i,nom in enumerate(["LE MAIRE","LE BANQUIER","MONSIEUR A"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"VOTE : UNE LETTRE EN COMMENTAIRE",40,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question21.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or ['enfermes21','jour21','mairie_vide','coffre_nuit','banquier_miettes','toc_porte','toc_autre','arsene_porte','arsene_livre',
                           'client_q','bon_livraison','course_tunnel','budget21a','caisse','poignee_coffre','cadenas_urne','detecteur_stylo','budget21b',
                           'panneaux21','troisieme_panneau','affiche_masque','monsieur_a','bulletin_bleu','question21','abonne']
    for n in names: globals()['scene_'+n](); print(n)
