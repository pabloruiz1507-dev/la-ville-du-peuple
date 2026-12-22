# Histoire 32 (22/12 soir) : la VALISE M (violette, devant la mairie au Jour 33). Le médecin entend un cœur : c'est un RÉVEIL
# réglé sur le 24/12 minuit. Dedans : écharpe brodée laine rouge « Madame la Maire », photo du maire tête découpée, billet de
# train au nom de MIREILLE (aller il y a un mois, retour jamais). Banquier en pyjama : « elle a peur des trains ». Lulu : dessin
# « Maman avec une couronne + un grand monsieur en bottes = le chef, ils jouent à qui sera le maire », le chef a toujours un masque.
# Minuit : grelots, fauteuil qui tourne, 2 silhouettes (grande + petite en talons), cadenas de l'étoile ouvert, la petite pose
# l'étoile sur sa tête « Plus qu'un jour, mon chéri ». Atchoum, lumière : bottes 46 + talons rouges abandonnés, partis pieds nus.
# Vote qui est M ? A Madame A / B Mireille / C quelqu'un d'autre.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist32.py SCENES_DIR/ [noms...]
# Réutilisables : reveil(), echarpe_madame(), photo_decoupee(), stetho(), dessin_enfant(), trace_pied_nu().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist30 import soir, soir_place, cartouche
from draw_hist15 import papier_note
from draw_hist09 import valise, horloge
from draw_hist13 import banquier_pyjama
from draw_hist14 import tete_maire
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist18 import zzz
from draw_jour23 import detecteur_atchoum
from draw_jour28 import botte46, medecin
from draw_jour25 import lulu
from draw_jour21 import cadenas
from draw_hist29 import fauteuil
from draw_hist31 import etoile, trace_talon
from draw_jour33 import talons_rouges, tapis_grelots, silhouette_m, neige_sol
from draw_jour32 import mot_decoupe
import draw_jour33 as J33; J33.OUTD=OUTD
import draw_jour32 as J32; J32.OUTD=OUTD
VIOLET=(150,40,110)

# ---------- éléments ----------
def reveil(c,x,y,r=150,h=12,m=0):
    for dx in (-1,1):
        c.circ(x+dx*r*0.7,y-r*0.95,r*0.32,OR,w=LW)
    c.line([(x-r*0.6,y+r*0.8),(x-r*0.85,y+r*1.15)],K,10*SS); c.line([(x+r*0.6,y+r*0.8),(x+r*0.85,y+r*1.15)],K,10*SS)
    c.circ(x,y,r*1.12,ROUGE,w=LW); horloge(c,x,y,r,h,m)
def echarpe_madame(c,x0,y,x1):
    c.rect(x0,y-70,x1,y+70,BLEU,r=10,w=LW); c.rect(x0+(x1-x0)/3,y-70,x0+2*(x1-x0)/3,y+70,BLANC,w=0)
    c.rect(x0+2*(x1-x0)/3,y-70,x1,y+70,ROUGE,w=0); c.rect(x0,y-70,x1,y+70,None,r=10,w=LW)
    c.text((x0+x1)/2,y,"MADAME LA MAIRE",54,fill=(20,20,60),stroke=0)
def photo_decoupee(c,x,y,s=1.0):
    c.rect(x-260*s,y-320*s,x+260*s,y+320*s,BLANC,r=10,w=LW)
    c.rect(x-220*s,y-280*s,x+220*s,y+230*s,(150,200,240),w=4*SS)
    c.rect(x-130*s,y-20*s,x+130*s,y+230*s,(40,60,120),r=30,w=4*SS)
    c.poly([(x-40*s,y-20*s),(x+40*s,y-20*s),(x,y+60*s)],BLANC,w=3*SS)
    c.circ(x,y-130*s,105*s,(30,30,40),w=LW)  # trou
    c.line([(x-160*s,y-240*s),(x-90*s,y-180*s)],K,6*SS); c.line([(x+90*s,y-180*s),(x+160*s,y-240*s)],K,6*SS)
    c.text(x,y+280*s,"LE MAIRE",40*s,fill=K,stroke=0)
def stetho(c,x,y,s=1.0):
    c.d.arc(P(x-120*s,y-260*s,x+120*s,y),0,180,fill=K,width=int(10*SS))
    c.line([(x,y),(x,y+160*s)],K,10*SS); c.circ(x,y+190*s,40*s,(200,200,210),w=LW)
def dessin_enfant(c,x0,y0,x1,y1):
    c.rect(x0,y0,x1,y1,(255,255,250),r=10,w=LW)
    cx=x0+(x1-x0)*0.32; by=y1-60
    # maman : triangle robe + couronne
    c.poly([(cx-90,by),(cx+90,by),(cx,by-260)],ROSE,w=4*SS); c.circ(cx,by-310,60,(255,214,172),w=4*SS)
    c.poly([(cx-55,by-360),(cx-55,by-420),(cx-25,by-385),(cx,by-430),(cx+25,by-385),(cx+55,by-420),(cx+55,by-360)],JAUNE,w=4*SS)
    for dx in (-30,30): c.line([(cx+dx,by),(cx+dx,by+40)],K,6*SS); c.circ(cx+dx+10,by+40,12,ROUGE,w=2*SS)
    c.text(cx,by-180,"MAMAN",34,fill=K,stroke=0)
    gx=x0+(x1-x0)*0.7
    c.rect(gx-60,by-420,gx+60,by-80,(40,40,50),r=10,w=4*SS); c.circ(gx,by-480,65,(255,214,172),w=4*SS)
    c.text(gx,by-480,"?",70,fill=K,stroke=0)
    for dx in (-35,35): c.rect(gx+dx-30,by-80,gx+dx+30,by,K,r=6,w=0)
    c.text(gx,by-250,"LE CHEF",34,fill=BLANC,stroke=0)
def trace_pied_nu(c,x,y,s=1.0):
    c.d.ellipse(P(x-20*s,y-40*s,x+20*s,y+40*s),fill=(150,160,200),outline=K,width=3*SS)
    for k in range(5): c.circ(x-20*s+k*10*s,y-52*s,6*s,(150,160,200),w=2*SS)
def noir(c): c.grad(0,0,1080,1920,(10,10,25),(35,30,60))
def sombre(c,a=140):
    ov=Image.new('RGBA',c.img.size,(10,10,40,a)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)

# ---------- scènes ----------
def scene_valise_hook():
    c=Canvas(); salle_mairie(c); sombre(c,90)
    valise(c,540,1550,1.0,txt="M",col=VIOLET)
    c.text(300,1240,"BOUM",70,fill=ROUGE,stroke=7); c.text(800,1300,"BOUM",60,fill=ROUGE,stroke=7)
    c.text(540,1040,"ELLE A UN CŒUR ?!",76,fill=JAUNE,stroke=8)
    save(c,'valise_hook.jpg')
def scene_titre_h32():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,60),(150,60,130))
    c.text(540,1050,"HISTOIRE 32",80,fill=BLANC,stroke=8)
    c.text(540,1420,"M",420,fill=JAUNE,stroke=14)
    c.text(540,1780,"LA VALISE",90,fill=BLANC,stroke=8)
    save(c,'titre_h32.jpg')
def scene_stetho():
    c=Canvas(); salle_mairie(c)
    valise(c,680,1650,0.7,txt="M",col=VIOLET); medecin(c,260,1400,1.6)
    stetho(c,520,1380,0.8)
    c.text(540,1040,"ON ÉCOUTE…",80,fill=JAUNE,stroke=8)
    save(c,'stetho.jpg')
def scene_coeur_boum():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,225),(230,120,150))
    medecin(c,300,1420,1.7)
    bulle(c,480,980,1050,1300,"IL Y A UN\nCŒUR LÀ-\nDEDANS !",50,tail=(420,1330))
    c.text(760,1750,"BOUM…",90,fill=ROUGE,stroke=8)
    save(c,'coeur_boum.jpg')
def scene_reveil():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,60),(150,60,130))
    valise(c,540,1750,0.8,txt="",col=VIOLET); reveil(c,540,1390,190,11,58)
    c.text(540,1040,"TIC… TAC…",86,fill=JAUNE,stroke=8)
    save(c,'reveil.jpg')
def scene_reveil_24():
    c=Canvas(); noir(c); reveil(c,540,1360,200,12,0)
    c.rect(170,1700,910,1840,CREME,r=24,w=LW); c.text(540,1770,"24 DÉC. • MINUIT",64,fill=ROUGE,stroke=0)
    c.text(540,1040,"RÉGLÉ SUR…",80,fill=BLANC,stroke=8)
    save(c,'reveil_24.jpg')
def scene_echarpe_maire():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,60),(150,60,130))
    valise(c,540,1700,0.95,txt="",col=VIOLET); echarpe_madame(c,60,1420,1020)
    c.text(540,1100,"BRODÉE EN LAINE ROUGE",62,fill=BLANC,stroke=7)
    save(c,'echarpe_maire.jpg')
def scene_photo_decoupee():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    photo_decoupee(c,540,1450,1.05)
    c.text(540,1040,"MA TÊTE ?!",90,fill=ROUGE,stroke=8)
    save(c,'photo_decoupee.jpg')
def billet(c,x,y,nom):
    c.rect(x-440,y-230,x+440,y+230,(255,240,200),r=20,w=LW)
    c.rect(x-440,y-230,x+440,y-130,BLEU,r=20,w=LW); c.text(x,y-180,"BILLET DE TRAIN",52,stroke=0)
    c.text(x,y-60,"ALLER : IL Y A 1 MOIS",50,fill=(40,40,60),stroke=0)
    c.text(x,y+40,"RETOUR : JAMAIS",56,fill=ROUGE,stroke=0)
    c.text(x,y+150,nom,56,fill=STYLO,stroke=0)
def scene_billet_train32():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    billet(c,540,1450,"NOM : ……")
    c.text(540,1050,"AU FOND…",80,fill=K,stroke=0)
    save(c,'billet_train32.jpg')
def scene_billet_mireille():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,60),(150,60,130))
    billet(c,540,1350,"NOM : MIREILLE")
    c.text(540,1800,"MIREILLE ?!",100,fill=JAUNE,stroke=9)
    save(c,'billet_mireille.jpg')
def scene_banquier_ongles():
    c=Canvas(); soir(c); banquier_pyjama(c,540,1450,1.6)
    c.text(540,1040,"EN PYJAMA…",80,fill=BLANC,stroke=8)
    c.text(820,1300,"CRIC",60,fill=JAUNE,stroke=6)
    save(c,'banquier_ongles.jpg')
def scene_peur_trains():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    banquier_pyjama(c,300,1500,1.4)
    bulle(c,430,980,1050,1340,"ELLE A PEUR\nDES TRAINS !",54,tail=(380,1380))
    save(c,'peur_trains.jpg')
def scene_lulu_dessin():
    c=Canvas(); soir(c)
    c.rect(80,1600,1000,1660,(140,90,50),r=10,w=LW)
    for xx in (140,940): c.rect(xx-20,1660,xx+20,1900,(120,75,40),w=4*SS)
    lulu(c,540,1700,1.3,bout=False)
    c.rect(640,1620,900,1820,(255,255,250),r=8,w=4*SS); c.text(770,1720,"✎",60,fill=ROSE,stroke=0)
    c.text(540,1040,"LULU A UN DESSIN",74,fill=ROSE,stroke=8)
    save(c,'lulu_dessin.jpg')
def scene_dessin_maman():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,200),(240,190,150))
    dessin_enfant(c,70,1020,1010,1880)
    save(c,'dessin_maman.jpg')
def scene_chef_jeu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    lulu(c,280,1500,1.5,bout=False)
    bulle(c,430,980,1050,1380,"MAMAN ET LE\nCHEF JOUENT\nÀ QUI SERA\nLE MAIRE !",46,col=ROSE,tail=(380,1420))
    save(c,'chef_jeu.jpg')
def scene_chef_masque():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(70,60,110))
    c.rect(400,1300,680,1880,(40,40,50),r=20,w=LW); c.circ(540,1200,130,(240,240,235),w=LW)
    for dx in (-45,45): c.d.ellipse(P(540+dx-25,1170,540+dx+25,1210),fill=K)
    c.d.arc(P(490,1220,590,1270),0,180,fill=K,width=int(6*SS))
    c.text(540,1040,"UN MASQUE. TOUJOURS.",66,fill=BLANC,stroke=8)
    save(c,'chef_masque.jpg')
def scene_grelots_minuit():
    c=Canvas(); soir_place(c); neige_sol(c,1800); tapis_grelots(c,120,960,1830,sonne=True)
    c.rect(780,1000,1040,1090,(20,20,40),r=16,w=4*SS); c.text(910,1047,"00:00",54,fill=(255,80,80),stroke=0)
    c.text(400,1500,"DING… DING…",76,fill=JAUNE,stroke=8)
    save(c,'grelots_minuit.jpg')
def scene_fauteuil_tourne():
    c=Canvas(); salle_mairie(c); sombre(c,150)
    fauteuil(c,540,1880,1.3,recousu=True)
    for r in (300,360):
        c.d.arc(P(540-r,1500-r*0.4,540+r,1500+r*0.4),200,340,fill=BLANC,width=int(8*SS))
    c.text(540,1040,"IL TOURNE TOUT SEUL…",64,fill=JAUNE,stroke=8)
    save(c,'fauteuil_tourne.jpg')
def scene_deux_silhouettes():
    c=Canvas(); salle_mairie(c); sombre(c,200)
    c.poly([(190,1880),(410,1880),(370,1180),(230,1180)],(25,25,40),w=LW); c.circ(300,1080,95,(25,25,40),w=LW)
    botte46(c,260,1880,0.45,papier=False); botte46(c,360,1880,0.45,papier=False)
    silhouette_m(c,760,1880,1.0)
    c.text(540,1040,"DEUX SILHOUETTES",72,fill=BLANC,stroke=8)
    save(c,'deux_silhouettes.jpg')
def scene_etoile_cadenas_ouvert():
    c=Canvas(); noir(c); etoile(c,540,1420,180); cadenas(c,820,1760,1.0)
    c.rect(560,1820,1040,1900,CREME,r=20,w=4*SS); c.text(800,1860,"OUVERT. ENCORE.",44,fill=ROUGE,stroke=0)
    c.text(540,1040,"MON ÉTOILE !",84,fill=JAUNE,stroke=8)
    save(c,'etoile_cadenas_ouvert.jpg')
def scene_mon_cheri():
    c=Canvas(); salle_mairie(c); sombre(c,190)
    silhouette_m(c,540,1800,0.85); etoile(c,540,1035,75)
    c.rect(60,1760,1020,1890,CREME,r=24,w=LW)
    c.text(540,1825,"« PLUS QU'UN JOUR, MON CHÉRI. »",44,fill=STYLO,stroke=0)
    save(c,'mon_cheri.jpg')
def scene_atchoum_lumiere():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,150),(255,200,80))
    detecteur_atchoum(c,540,1880,1.3,alarme=True)
    c.text(540,1100,"ATCHOUM !",120,fill=ROUGE,stroke=10)
    save(c,'atchoum_lumiere.jpg')
def scene_deux_paires():
    c=Canvas(); salle_mairie(c)
    botte46(c,250,1800,0.8,papier=False); botte46(c,450,1800,0.8,papier=False)
    talons_rouges(c,790,1790,1.1)
    c.text(350,1420,"46",120,fill=BLEU,stroke=8); c.text(790,1550,"36",120,fill=ROSE,stroke=8)
    c.text(540,1040,"PERSONNE…",84,fill=BLANC,stroke=8)
    save(c,'deux_paires.jpg')
def scene_pieds_nus():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(80,70,130)); neige(c,40,7)
    c.rect(0,1300,1080,1920,(235,240,252),w=4*SS)
    for k in range(6): trace_pied_nu(c,280+(k%2)*110,1860-k*95,1.5)
    for k in range(7): trace_pied_nu(c,700+(k%2)*80,1870-k*80,1.0)
    c.text(540,1040,"PIEDS NUS",96,fill=BLANC,stroke=8); c.text(540,1160,"DANS LA NEIGE !",70,fill=JAUNE,stroke=8)
    save(c,'pieds_nus.jpg')
def scene_question_h32():
    J33.scene_question33()
    c=from_bg(OUTD+'question33.jpg')
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QU'UN JOUR AVANT LE 24",44,fill=BLEU,stroke=0)
    save(c,'question_h32.jpg'); os.remove(OUTD+'question33.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
