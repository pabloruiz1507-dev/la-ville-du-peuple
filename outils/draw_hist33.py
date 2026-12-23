# Histoire 33 (23/12 soir, veille du couronnement) : le GÂTEAU DU COURONNEMENT. Le pâtissier a reçu une commande payée en
# bonbons roses : gâteau géant avec couronne, « Vive le nouveau maire », prénom VIDE (« on l'écrira demain »), à livrer le 24/12
# à minuit à la mairie. Le maire se cache sous le comptoir avec le veilleur de nuit (qui ronfle). 23h : petite silhouette en
# CHAUSSETTES ROUGES en laine, doigt dans la crème, tousse ; talkie « Chef, le gâteau est prêt. Et la couronne ? » — grosse
# voix « La couronne, c'est moi qui l'apporte. Demain. » Farine → atchoum du maire, fuite. Flacon de SIROP de la pharmacie,
# étiquette stylo bleu « Pour Mireille… et pour A. ». Prison : Alphonse « dort », pieds bleus, tousse ; le banquier tousse aussi.
# Minuit : plus que 24 h. Vote : qui est le Chef ? A banquier / B Alphonse / C quelqu'un d'autre.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist33.py SCENES_DIR/ [noms...]
# Réutilisables : gateau_couronne(), comptoir(), etiquette_sirop(), chaussettes_rouges().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist15 import papier_note
from draw_hist13 import banquier_pyjama
from draw_jour10 import batiment_patisserie, gateau_etages
from draw_jour18 import alphonse, cellule_barreaux
from draw_jour20 import talkie, lit_cellule
from draw_jour17 import tour_horloge
from draw_jour23 import detecteur_atchoum
import draw_jour34 as J34; J34.OUTD=OUTD
from draw_jour34 import chaussette, couronne, sirop, veilleur
from draw_hist32 import trace_pied_nu, noir, sombre
import draw_jour33 as J33; J33.OUTD=OUTD
from draw_jour33 import neige_sol, silhouette_m
import draw_jour32 as J32; J32.OUTD=OUTD
from draw_hist05 import bonbon
from draw_jour04 import bulle
HAB=int(os.environ.get('HABITANTS','352'))
NUIT=((15,15,40),(50,40,80))
LAINE=(200,30,40)

# ---------- éléments ----------
def gateau_couronne(c,x,base,s=1.0,nom=""):
    "Gâteau à 3 étages, couronne dorée au sommet, plaque en sucre « VIVE LE NOUVEAU MAIRE » + prénom (vide)."
    top=gateau_etages(c,x,base,3,s*1.3)
    couronne(c,x,top+10*s,0.9*s)
    c.rect(x-220*s,base-140*s,x+220*s,base-20*s,(255,250,235),r=14,w=4*SS)
    c.text(x,base-110*s,"VIVE LE NOUVEAU MAIRE",int(28*s),fill=ROSE,stroke=0)
    c.text(x,base-55*s,nom or "………",int(40*s),fill=STYLO,stroke=0)
def comptoir(c,y=1500):
    "Comptoir de pâtisserie (vitrine) vu de face."
    c.rect(40,y,1040,1920,(200,90,140),r=10,w=LW)
    c.rect(80,y+40,1000,y+300,(220,240,255),r=10,w=5*SS)
    for k in range(5): c.circ(170+k*180,y+220,50,(255,200,220),w=4*SS); c.circ(170+k*180,y+175,18,ROUGE,w=3*SS)
    c.rect(20,y-30,1060,y+10,(250,250,250),r=8,w=5*SS)
def chaussettes_rouges(c,x,y,s=1.0):
    chaussette(c,x-80*s,y,s,LAINE); chaussette(c,x+120*s,y,s,LAINE)
def etiquette_sirop(c,x,y,s=1.0):
    sirop(c,x-260*s,y+40*s,1.6*s)
    c.rect(x-90*s,y-160*s,x+430*s,y+120*s,CREME,r=16,w=LW)
    c.line([(x-90*s,y-20*s),(x-170*s,y-20*s)],K,4*SS)
    c.text(x+170*s,y-80*s,"POUR MIREILLE…",int(44*s),fill=STYLO,stroke=0)
    c.text(x+170*s,y+30*s,"ET POUR A.",int(56*s),fill=STYLO,stroke=0)
def nuit_patiss(c):
    c.grad(0,0,1080,1920,(40,30,60),(90,60,100))
    c.rect(0,0,1080,1500,(70,50,80),w=0)
    for k in range(4): c.rect(80+k*250,200,260+k*250,360,(110,80,110),r=10,w=4*SS)
def mur_jour(c): c.grad(0,0,1080,1920,(255,235,240),(250,205,220))

# ---------- scènes ----------
def scene_gateau_hook():
    c=Canvas(); c.grad(0,0,1080,1920,*NUIT); neige(c,20,3)
    c.glow(540,1550,320,(255,220,120),150)
    gateau_couronne(c,540,1860,1.25)
    c.text(540,1000,"UN GÂTEAU…",90,fill=JAUNE,stroke=8); c.text(540,1110,"POUR LE NOUVEAU MAIRE ?!",58,fill=BLANC,stroke=7)
    save(c,'gateau_hook.jpg')
def scene_titre_h33():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,70),(200,90,140))
    c.text(540,1020,"HISTOIRE 33",80,fill=BLANC,stroke=8)
    couronne(c,540,1460,2.0)
    c.text(540,1640,"LE GÂTEAU DU",80,fill=BLANC,stroke=8); c.text(540,1750,"COURONNEMENT",86,fill=JAUNE,stroke=8)
    save(c,'titre_h33.jpg')
def scene_cahier_commandes():
    c=Canvas(); sky(c,h=1920); neige(c,25,4); cobbles(c,1620,base=(205,200,195))
    batiment_patisserie(c,150,930,1080,1620,None)
    c.rect(120,960,960,1060,CREME,r=20,w=LW); c.text(540,1010,"LE CAHIER DE COMMANDES",50,fill=ROSE,stroke=0)
    save(c,'cahier_commandes.jpg')
def scene_commande_couronne():
    c=Canvas(); mur_jour(c)
    c.rect(120,1000,960,1840,(255,255,245),r=16,w=LW)
    for k in range(9): c.line([(160,1100+k*80),(920,1100+k*80)],(170,200,230),3*SS)
    c.text(540,1060,"COMMANDE N°24",52,fill=ROUGE,stroke=0)
    c.text(540,1180,"1 GÂTEAU GÉANT",56,fill=STYLO,stroke=0); c.text(540,1270,"+ UNE COURONNE",56,fill=STYLO,stroke=0)
    c.text(540,1400,"PAYÉ EN :",50,fill=STYLO,stroke=0)
    for k in range(5): bonbon(c,260+k*140,1560,ROSE,1.1)
    tampon(c,540,1720,"BONBONS ROSES",ROUGE,-5,56)
    save(c,'commande_couronne.jpg')
def scene_livrer_minuit():
    c=from_bg(OUTD+'mairie.jpg'); sombre(c,150)
    tour_horloge(c,880,1880,0.55,12,0)
    c.rect(60,980,1020,1180,CREME,r=24,w=LW)
    c.text(540,1040,"LIVRAISON :",56,fill=ROSE,stroke=0); c.text(540,1120,"24/12 À MINUIT, MAIRIE",54,fill=STYLO,stroke=0)
    save(c,'livrer_minuit.jpg')
def scene_gateau_prenom():
    c=Canvas(); mur_jour(c); c.rect(0,1800,1080,1920,(200,140,160),w=4*SS)
    gateau_couronne(c,540,1810,1.6)
    c.text(540,1020,"LE PRÉNOM ?",90,fill=ROUGE,stroke=8); c.text(540,1120,"VIDE !",80,fill=BLANC,stroke=8)
    save(c,'gateau_prenom.jpg')
def scene_prenom_demain():
    c=Canvas(); mur_jour(c)
    person(c,280,1450,2.0,seed=31)
    bulle(c,420,960,1050,1340,"LE PRÉNOM,\nON L'ÉCRIRA\nDEMAIN.",48,col=ROSE,tail=(420,1400))
    save(c,'prenom_demain.jpg')
def scene_cachette_comptoir():
    c=Canvas(); nuit_patiss(c)
    tete_maire_ = J.maire if hasattr(J,'maire') else None
    J.maire(c,330,1330,330,'worried'); veilleur(c,740,1380,1.3)
    comptoir(c,1500)
    c.text(540,1010,"CACHÉS !",96,fill=JAUNE,stroke=8)
    save(c,'cachette_comptoir.jpg')
def scene_veilleur_ronfle():
    c=Canvas(); nuit_patiss(c); comptoir(c,1550)
    veilleur(c,540,1300,1.6)
    for i in range(3): c.text(720+i*70,1120-i*80,"Z",60+i*20,fill=BLANC,stroke=6)
    c.text(540,1010,"RONFLE…",80,fill=JAUNE,stroke=8)
    tampon(c,540,1820,"SUPER.",ROUGE,-5,72)
    save(c,'veilleur_ronfle.jpg')
def scene_porte_23h():
    c=Canvas(); noir(c)
    c.rect(300,1100,780,1880,(60,40,60),r=10,w=LW); c.poly([(780,1100),(900,1060),(900,1920),(780,1880)],(90,70,90),w=LW)
    c.poly([(300,1880),(780,1880),(1080,1920),(0,1920)],(255,240,180),w=0)
    tour_horloge(c,170,1500,0.35,11,0)
    c.text(540,1000,"23 HEURES…",86,fill=JAUNE,stroke=8); c.text(540,1980-1100+100,"",10)
    c.text(540,1300,"GRRR…",60,fill=BLANC,stroke=6)
    save(c,'porte_23h.jpg')
def scene_chaussettes_rouges():
    c=Canvas(); nuit_patiss(c); c.rect(0,1500,1080,1920,(120,90,110),w=4*SS)
    silhouette_m(c,540,1500,0.6)
    chaussettes_rouges(c,520,1800,1.2)
    c.text(540,1000,"EN CHAUSSETTES",76,fill=BLANC,stroke=8); c.text(540,1100,"ROUGES, EN LAINE !",66,fill=ROUGE,stroke=8)
    save(c,'chaussettes_rouges.jpg')
def scene_doigt_creme():
    c=Canvas(); nuit_patiss(c)
    gateau_couronne(c,540,1850,1.4)
    c.poly([(880,1150),(960,1120),(700,1500),(660,1470)],(25,25,40),w=LW)
    c.circ(665,1490,34,(255,255,255),w=4*SS)
    c.text(540,1010,"KEUF ! KEUF !",90,fill=JAUNE,stroke=8)
    save(c,'doigt_creme.jpg')
def scene_talkie_chef():
    c=Canvas(); nuit_patiss(c)
    talkie(c,540,1500,1.6)
    c.rect(60,960,1020,1200,CREME,r=24,w=LW)
    c.text(540,1030,"« CHEF, LE GÂTEAU EST PRÊT.",44,fill=STYLO,stroke=0); c.text(540,1120,"ET LA COURONNE ? »",54,fill=ROSE,stroke=0)
    save(c,'talkie_chef.jpg')
def scene_grosse_voix():
    c=Canvas(); c.grad(0,0,1080,1920,(20,10,30),(90,20,40))
    talkie(c,300,1550,1.2)
    couronne(c,760,1600,1.4)
    c.rect(60,960,1020,1260,(30,30,40),r=24,w=LW)
    c.text(540,1030,"« LA COURONNE,",58,fill=JAUNE,stroke=0); c.text(540,1110,"C'EST MOI QUI L'APPORTE.",48,fill=BLANC,stroke=0)
    c.text(540,1200,"DEMAIN. »",58,fill=ROUGE,stroke=0)
    save(c,'grosse_voix.jpg')
def scene_farine_atchoum():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,150),(255,200,80))
    r=random.Random(3)
    for _ in range(60): c.circ(r.uniform(0,1080),r.uniform(1250,1920),r.uniform(10,40),(255,255,255),w=0)
    J.maire(c,540,1500,380,'worried')
    c.text(540,1080,"ATCHOUM !",130,fill=ROUGE,stroke=10)
    save(c,'farine_atchoum.jpg')
def scene_fuite_veilleur():
    c=Canvas(); nuit_patiss(c); comptoir(c,1600)
    veilleur(c,300,1360,1.4)
    bulle(c,440,960,1050,1250,"QUOI ? QUI ?\nOÙ ?!",56,tail=(400,1320))
    for k in range(4): chaussette(c,700+k*80,1560-k*60,0.35,LAINE)
    save(c,'fuite_veilleur.jpg')
def scene_sirop_sol():
    c=Canvas(); nuit_patiss(c); c.rect(0,1450,1080,1920,(130,100,120),w=4*SS)
    c.glow(540,1650,260,(255,250,180),160)
    sirop(c,540,1700,2.2)
    c.text(540,1010,"UN FLACON DE SIROP",70,fill=BLANC,stroke=8); c.text(540,1110,"DE LA PHARMACIE !",66,fill=VERT,stroke=8)
    save(c,'sirop_sol.jpg')
def scene_etiquette_a():
    c=Canvas(); c.grad(0,0,1080,1920,(225,245,235),(180,225,200))
    etiquette_sirop(c,420,1450,1.0)
    c.text(540,1020,"AU STYLO BLEU…",80,fill=STYLO,stroke=8)
    save(c,'etiquette_a.jpg')
def scene_a_comme():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.text(540,1300,"A",420,fill=JAUNE,stroke=14)
    for i,n in enumerate(["ALPHONSE ?","ARSÈNE ?","ADÉLAÏDE ?"]): c.text(540,1600+i*90,n,64,fill=BLANC,stroke=7)
    c.text(540,1020,"A COMME…",86,fill=ROSE,stroke=8)
    save(c,'a_comme.jpg')
def scene_cellule_alphonse():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,80),(80,85,120))
    c.rect(0,1700,1080,1920,(90,95,110),w=5*SS)
    lit_cellule(c,1500); alphonse(c,450,1360,1.1,joues=False)
    c.rect(230,1430,900,1540,(120,140,200),r=20,w=LW)
    for i in range(3): c.text(720+i*60,1200-i*70,"Z",55+i*15,fill=BLANC,stroke=6)
    cellule_barreaux(c,150,1080,930,1700)
    c.text(540,1000,"IL DORT… ?",86,fill=JAUNE,stroke=8)
    save(c,'cellule_alphonse.jpg')
def scene_pieds_bleus():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,80),(80,85,120))
    c.rect(100,1250,980,1600,(120,140,200),r=30,w=LW)
    for dx in (-110,110): c.d.ellipse(P(540+dx-90,1560,540+dx+90,1830),fill=(110,160,255),outline=K,width=int(5*SS))
    c.text(540,1020,"PIEDS TOUT BLEUS !",72,fill=BLEU,stroke=8); c.text(540,1130,"KEUF ! KEUF !",66,fill=JAUNE,stroke=8)
    save(c,'pieds_bleus.jpg')
def scene_banquier_tousse():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,200),(235,160,140))
    banquier_pyjama(c,330,1450,1.3)
    c.text(760,1400,"KEUF !",80,fill=ROUGE,stroke=8); c.text(800,1560,"KEUF !",70,fill=ROUGE,stroke=8)
    c.rect(60,960,1020,1160,CREME,r=24,w=LW); c.text(540,1020,"TOUT LE MONDE TOUSSE",54,fill=STYLO,stroke=0)
    c.text(540,1100,"DANS CETTE VILLE !",54,fill=ROUGE,stroke=0)
    save(c,'banquier_tousse.jpg')
def scene_minuit_sonne():
    c=Canvas(); c.grad(0,0,1080,1920,*NUIT); neige(c,30,8)
    tour_horloge(c,540,1880,1.15,12,0)
    c.text(540,1000,"MINUIT…",96,fill=JAUNE,stroke=8); c.text(540,1110,"PLUS QUE 24 HEURES !",62,fill=BLANC,stroke=7)
    save(c,'minuit_sonne.jpg')
def scene_question_h33():
    J34.scene_question34()
    c=from_bg(OUTD+'question34.jpg')
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"DEMAIN MINUIT : LE COURONNEMENT",38,fill=BLEU,stroke=0)
    save(c,'question_h33.jpg'); os.remove(OUTD+'question34.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
