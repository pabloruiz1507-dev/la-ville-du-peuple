# Histoire 41 (31/12 soir) : LE RÉVEILLON + ARRIVÉE DE Z. Bal d'Aimé et Mireille, bûche géante de Max (bonbons roses d'Arsène), compte à rebours police/gendarmes
# dans le désordre ; Anton allume la mèche : rien, les 2 000 € de fusées ont disparu (reste mèche + PLUME VERTE). Une seule fusée part et dessine un « Z » vert.
# « Tchou tchou » : pas de gare, mais un petit train arrive sur les rails du manège ; dedans une VALISE VERTE « Z. Retour à la maison. » (sent la poudre de fusée).
# Alphonse a déjà livré cette écriture verte il y a très longtemps ; Aimé : avant la ville il y avait un village, son maire signait Z.
# Valise : très vieille écharpe de maire + les fusées mouillées + lettre verte « Bonne année, petit maire. Demain, je reprends ma place. » Lumière allumée dans le bureau du maire.
# Vote : qui est Z ? A touriste perdu / B voleur de feu d'artifice / C ancien maire.
# usage: HABITANTS=N JOUR=42 PYTHONPATH=outils python3 draw_hist41.py SCENES_DIR/ [noms...]
# Réutilisables : buche(), fusee(), meche(), z_vert(), petit_train(), valise_verte(), vieille_echarpe(), fenetre_allumee().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour42 as J42
from draw_jour42 import *
OUTD=sys.argv[1]
for m in (J42,H40,J41,H39,J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_hist30 import plume
from draw_hist39 import max_toque, pompier
from draw_jour27 import manege
from draw_jour13 import locomotive
from draw_jour10 import rails
from draw_hist09 import valise
from draw_jour22 import echarpe
VZ=(40,200,90); BRUN=(120,75,40)

# ---------- éléments ----------
def buche(c,x,y,s=1.0):
    "Bûche de Noël géante au chocolat, décorée de bonbons roses."
    c.shadow((x-380*s,y+90*s,x+400*s,y+130*s),100,14,shape='ellipse')
    c.rect(x-360*s,y-110*s,x+300*s,y+100*s,BRUN,r=int(100*s),w=LW)
    c.circ(x+300*s,y,105*s,(150,95,55),w=LW); c.circ(x+300*s,y,60*s,(170,115,70),w=3*SS); c.circ(x+300*s,y,22*s,(150,95,55),w=3*SS)
    for k in range(5): c.line([(x-320*s+k*120*s,y-60*s),(x-260*s+k*120*s,y+50*s)],(90,55,30),int(5*SS))
    for k in range(6): bonbon(c,x-300*s+k*105*s,y-120*s,26*s)
def fusee(c,x,y,s=1.0,col=ROUGE,ang=0):
    c.rect(x-30*s,y-140*s,x+30*s,y+80*s,col,r=10,w=4*SS)
    c.poly([(x-30*s,y-140*s),(x,y-210*s),(x+30*s,y-140*s)],JAUNE,w=4*SS)
    c.line([(x,y+80*s),(x,y+260*s)],BOIS,int(8*SS))
def meche(c,x,y,s=1.0,feu=True):
    c.d.line(P(x-300*s,y+60*s,x-100*s,y,x+100*s,y+40*s,x+300*s,y-20*s),fill=K,width=int(8*SS),joint='curve')
    if feu:
        for k in range(8):
            a=math.radians(k*45); c.line([(x+300*s,y-20*s),(x+300*s+math.cos(a)*50*s,y-20*s+math.sin(a)*50*s)],JAUNE,int(6*SS))
def z_vert(c,x,y,s=1.0):
    "Grand Z vert dessiné par une fusée (traînée d'étincelles)."
    pts=[(x-260*s,y-220*s),(x+260*s,y-220*s),(x-260*s,y+220*s),(x+260*s,y+220*s)]
    for a,b in zip(pts,pts[1:]): c.line([a,b],(200,255,210),int(46*s*SS)); c.line([a,b],VZ,int(30*s*SS))
    rr=random.Random(41)
    for k in range(40):
        i=rr.randrange(3); u=rr.random(); (x0,y0),(x1,y1)=pts[i],pts[i+1]
        c.circ(x0+(x1-x0)*u+rr.uniform(-50,50)*s,y0+(y1-y0)*u+rr.uniform(-50,50)*s,8*s,BLANC,w=0)
def petit_train(c,x,y,s=1.0):
    locomotive(c,x,y,s,col=(40,140,80))
    for k in range(10): c.circ(x-300*s+k*70*s,y-270*s-(k%2)*12*s,18*s,BLANC,w=0)
def valise_verte(c,x,y,s=1.0,etiquette_=True):
    valise(c,x,y,s,txt="Z",col=(40,150,70))
    if etiquette_:
        c.line([(x+250*s,y-170*s),(x+330*s,y-300*s)],K,int(4*SS))
        c.rect(x+220*s,y-420*s,x+470*s,y-300*s,(250,255,245),r=10,w=4*SS)
        c.text(x+345*s,y-360*s,"Z.",int(60*s),fill=VZ,stroke=0)
def vieille_echarpe(c,x,y,s=1.0):
    echarpe(c,x,y,s,ang=0)
    rr=random.Random(7)
    for k in range(30): c.circ(x+rr.uniform(-250,250)*s,y+rr.uniform(-240,200)*s,rr.uniform(4,12)*s,(150,140,120),w=0)
def fenetre_allumee(c):
    c.rect(330,1000,750,1520,(255,225,120),r=8,w=LW)
    c.line([(540,1000),(540,1520)],BOIS,int(14*SS)); c.line([(330,1260),(750,1260)],BOIS,int(14*SS))
    c.d.ellipse(P(560,1300,700,1520),fill=(60,50,40))

# ---------- scènes ----------
def scene_hook_h41():
    c=Canvas(); nuit_bleue(c); neige(c,30,141)
    horloge(c,540,1300,190,12,0)
    meche(c,540,1650,1.0,feu=False)
    texte_bloc(c,"MINUIT PILE…","PLUS DE FEU D'ARTIFICE !",JAUNE,ROUGE,92,62)
    save(c,'hook_h41.jpg')
def scene_titre_h41():
    c=Canvas(); nuit_bleue(c); neige(c,40,142)
    c.text(540,1060,"HISTOIRE 41",80,fill=BLANC,stroke=8)
    buche(c,540,1430,0.9)
    c.text(540,1780,"LE RÉVEILLON",80,fill=JAUNE,stroke=8)
    save(c,'titre_h41.jpg')
def scene_bal_maries():
    c=Canvas(); nuit_bleue(c); neige(c,25,143)
    for k in range(8): person(c,80+k*130,1820+(k%2)*30,0.9,seed=90+k)
    banquier(c,420,1600,1.7); cheveux_gris_tete(c,420,1600,1.7,coule=False)
    mireille(c,660,1600,1.8)
    for k in range(5): coeur(c,260+k*140,1250+(k%2)*60,0.5)
    texte_bloc(c,"LES JEUNES MARIÉS","OUVRENT LE BAL",JAUNE,BLANC,74,70)
    save(c,'bal_maries.jpg')
def scene_buche_geante():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,240),(240,190,210))
    max_toque(c,200,1500,1.6); arsene(c,880,1560,1.5)
    buche(c,540,1720,0.85)
    c.text(540,1100,"BÛCHE GÉANTE",96,fill=BRUN,stroke=8)
    c.text(540,1230,"+ BONBONS ROSES",60,fill=ROSE,stroke=6)
    save(c,'buche_geante.jpg')
def scene_compte_rebours():
    c=Canvas(); nuit_bleue(c)
    policier(c,230,1640,1.9); gendarme(c,850,1640,1.9)
    bulle(c,20,960,520,1150,"« 10, 9, 8… »",54,tail=(230,1300))
    bulle(c,560,960,1060,1150,"« 8, 10, 3 ! »",54,tail=(850,1300))
    c.text(540,1870,"CHACUN SON ORDRE",62,fill=JAUNE,stroke=7)
    save(c,'compte_rebours.jpg')
def scene_anton_meche():
    c=Canvas(); nuit_bleue(c); neige(c,20,144)
    pompier(c,260,1600,1.9)
    meche(c,640,1520,0.9,feu=True)
    c.text(540,1120,"ANTON ALLUME",90,fill=JAUNE,stroke=8)
    c.text(540,1850,"…LA MÈCHE",70,fill=BLANC,stroke=7)
    save(c,'anton_meche.jpg')
def scene_rien():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,30),(40,40,70))
    c.text(540,1250,"3, 2, 1…",110,fill=BLANC,stroke=9)
    c.text(540,1500,"RIEN.",170,fill=ROUGE,stroke=10)
    c.text(540,1720,"PAS UNE ÉTINCELLE",64,fill=JAUNE,stroke=7)
    save(c,'rien.jpg')
def scene_plume_verte():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,45),(70,90,80))
    c.rect(140,1500,940,1580,(90,70,50),r=10,w=4*SS)
    meche(c,540,1460,0.8,feu=False)
    plume(c,540,1300,1.6,ang=-30,col=VZ)
    texte_bloc(c,"2 000 EUROS VOLATILISÉS","RESTE : UNE PLUME VERTE",BLANC,(120,240,140),58,58)
    save(c,'plume_verte.jpg')
def scene_une_fusee():
    c=Canvas(); nuit_bleue(c); neige(c,20,145)
    fusee(c,540,1350,1.2,col=VZ)
    for k in range(6): c.circ(540+random.Random(k).uniform(-40,40),1700+k*30,14,JAUNE,w=0)
    c.text(540,1820,"TOUTE SEULE !",88,fill=JAUNE,stroke=8)
    save(c,'une_fusee.jpg')
def scene_z_ciel():
    c=Canvas(); c.grad(0,0,1080,1920,(10,20,30),(30,60,60))
    z_vert(c,540,1350,1.2)
    c.text(540,1830,"UN Z GÉANT !",96,fill=(120,240,140),stroke=8)
    save(c,'z_ciel.jpg')
def scene_tchou():
    c=Canvas(); nuit_bleue(c); neige(c,30,146)
    c.rect(0,1600,1080,1920,(235,240,250),w=0)
    c.text(540,1200,"TCHOU…",130,fill=BLANC,stroke=10)
    c.text(540,1420,"TCHOU !",130,fill=JAUNE,stroke=10)
    c.text(540,1780,"À L'ENTRÉE DE LA VILLE",54,fill=BLEU,stroke=0)
    save(c,'tchou.jpg')
def scene_pas_gare():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    c.rect(240,1150,840,1600,BLANC,r=20,w=LW); c.text(540,1300,"GARE",110,fill=K,stroke=0)
    c.line([(260,1170),(820,1580)],ROUGE,int(26*SS)); c.line([(820,1170),(260,1580)],ROUGE,int(26*SS))
    c.text(540,1800,"PAS DE GARE !",96,fill=ROUGE,stroke=9)
    save(c,'pas_gare.jpg')
def scene_train_manege():
    c=Canvas(); nuit_bleue(c); neige(c,35,147)
    manege(c,820,1420,0.5)
    rails(c,1720); petit_train(c,430,1720,0.85)
    c.text(540,1080,"SUR LES RAILS",80,fill=JAUNE,stroke=8); c.text(540,1190,"DU MANÈGE",80,fill=BLANC,stroke=8)
    save(c,'train_manege.jpg')
def scene_valise_verte():
    c=Canvas(); c.grad(0,0,1080,1920,(30,60,45),(70,110,80))
    valise_verte(c,460,1550,0.9)
    texte_bloc(c,"PERSONNE.","JUSTE UNE VALISE",BLANC,(120,240,140),90,72)
    save(c,'valise_verte.jpg')
def scene_retour_maison():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    carte_verte(c,100,1080,980,1520,["Z.","Retour","à la maison."],84)
    c.text(540,1760,"IL CONNAÎT LA VILLE ?!",66,fill=JAUNE,stroke=7)
    save(c,'retour_maison.jpg')
def scene_arsene_renifle():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,330,1600,2.1); valise_verte(c,780,1700,0.5,etiquette_=False)
    bulle(c,40,960,1040,1160,"« ÇA SENT LA POUDRE\nDE FUSÉE. »",56,col=ROSE,tail=(330,1300))
    save(c,'arsene_renifle.jpg')
def scene_alphonse_blanc():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,245),(200,210,220))
    alphonse(c,540,1500,2.1,joues=False)
    bulle(c,40,960,1040,1230,"« CETTE ÉCRITURE VERTE…\nJE L'AI DÉJÀ LIVRÉE.\nIL Y A TRÈS LONGTEMPS. »",42,tail=(540,1340))
    c.text(540,1870,"TOUT BLANC",60,fill=ROUGE,stroke=6)
    save(c,'alphonse_blanc.jpg')
def scene_aime_village():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    banquier(c,300,1640,2.0); cheveux_gris_tete(c,300,1640,2.0,coule=False)
    c.rect(560,1300,1000,1700,CREME,r=10,w=LW)
    for k in range(3): c.rect(600+k*130,1480,700+k*130,1640,(180,140,100),r=4,w=3*SS)
    c.text(780,1380,"Z",90,fill=VZ,stroke=0)
    bulle(c,40,960,1040,1220,"« AVANT TA VILLE, IL Y AVAIT UN\nVILLAGE ICI. SON MAIRE\nSIGNAIT : Z. »",40,tail=(300,1340))
    save(c,'aime_village.jpg')
def scene_valise_ouverte():
    c=Canvas(); c.grad(0,0,1080,1920,(30,60,45),(70,110,80))
    c.rect(90,1250,990,1760,(40,150,70),r=30,w=LW); c.rect(130,1290,950,1720,(230,220,200),r=20,w=4*SS)
    vieille_echarpe(c,380,1480,0.75)
    for k in range(4): fusee(c,700+k*65,1500,0.55,col=[ROUGE,BLEU,JAUNE,ROSE][k])
    for k in range(5): c.circ(690+k*60,1700,10,EAU,w=0)
    texte_bloc(c,"UNE VIEILLE ÉCHARPE","+ MES FUSÉES… MOUILLÉES",JAUNE,BLANC,70,56)
    save(c,'valise_ouverte.jpg')
def scene_lettre_z():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    carte_verte(c,60,1000,1020,1680,["Bonne année,","petit maire.","Demain, je reprends","ma place.","Z."],62)
    stylo_vert(c,880,1790,35,1.0)
    save(c,'lettre_z.jpg')
def scene_bureau_allume():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,40),(40,40,80)); neige(c,30,148)
    fenetre_allumee(c)
    c.text(540,1700,"MON BUREAU…",90,fill=JAUNE,stroke=9)
    c.text(540,1840,"LA LUMIÈRE S'ALLUME",60,fill=BLANC,stroke=7)
    save(c,'bureau_allume.jpg')
def scene_question_h41():
    c=Canvas(); nuit_bleue(c)
    z_vert(c,900,1850,0.2)
    c.rect(40,960,1040,1080,VERTS,r=24,w=6*SS); c.text(540,1020,"QUI EST Z ?",64,stroke=6)
    for i,nom in enumerate(["UN TOURISTE PERDU","UN VOLEUR DE FEU D'ARTIFICE","UN ANCIEN MAIRE"]):
        y=1220+i*130; c.rect(60,y-55,1020,y+55,BLANC,r=20,w=5*SS)
        c.text(130,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,44 if i==1 else 50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"DEMAIN : JOUR 43",46,fill=BLEU,stroke=0)
    save(c,'question_h41.jpg')
def scene_abonne():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,250,1250,200,JAUNE,11); feu_artifice(c,820,1180,220,ROSE,12); feu_artifice(c,560,1560,150,(120,220,255),13)
    texte_bloc(c,"BONNE ANNÉE !","1 ABONNÉ = 1 HABITANT",JAUNE,BLANC,110,62)
    save(c,'abonne.jpg')

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
