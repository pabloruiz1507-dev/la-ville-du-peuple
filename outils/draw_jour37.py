# Jour 37 (26/12) : le maire récupère son écharpe (gelée, sur la statue de Mireille). Décret : interdit d'écrire au stylo bleu.
# Caisse 4 840 + 3 520 = 8 360. Construit : PARLOIR 800 (prison), DÉTECTEUR D'ATCHOUM 600 (sonne sur le maire = farine),
# MUSÉE DES INDICES 2 500 → RESTE 4 460 €. Au parloir, Alphonse ouvre l'enveloppe fermée : 13e clé + photo du mariage EN COULEUR :
# marié = bottes 46 + cravate brodée d'un grand A. Banquier : « Ma cravate ! A comme Amour ! » Alphonse : « Ou A comme Alphonse. »
# Couronne disparue du musée, mot stylo bleu « Ce soir, minuit, au cinéma. Venez tous les deux. M. »
# Vote : qui a dit oui à Mireille ? A banquier / B Alphonse / C les deux jumeaux chacun son tour.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour37.py SCENES_DIR/ [noms...]
# Réutilisables : echelle(), parloir(), detecteur_atchoum(), musee(), photo_mariage(), cravate_a(), carnet().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist35 as H35
from draw_hist35 import *
OUTD=sys.argv[1]
for m in (H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4840
DEP=[("Parloir",800),("Détecteur d'atchoum",600),("Musée des indices",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
GLACE=(190,230,255)

# ---------- éléments ----------
def echelle(c,x,base,h,s=1.0):
    for dx in (-60,60): c.rect(x+dx*s-10*s,base-h,x+dx*s+10*s,base,BRUN,r=6,w=3*SS)
    for y in range(int(base-h+40*s),int(base),int(90*s)): c.rect(x-60*s,y,x+60*s,y+16*s,BRUN,r=4,w=3*SS)
def parloir(c,cx,base,s=1.0):
    "Vitre de parloir avec 2 téléphones, guichet gris."
    c.rect(cx-480*s,base-760*s,cx+480*s,base,(150,155,170),r=14,w=LW)
    c.rect(cx-420*s,base-700*s,cx+420*s,base-260*s,(200,235,250),r=10,w=LW)
    for k in range(5): c.line([(cx-380*s+k*150*s,base-680*s),(cx-300*s+k*150*s,base-560*s)],BLANC,int(5*SS))
    c.text(cx,base-630*s,"PARLOIR",int(80*s),fill=JAUNE,stroke=7)
    for dx in (-300,300):
        c.rect(cx+dx*s-30*s,base-230*s,cx+dx*s+30*s,base-90*s,K,r=20,w=0)
        c.line([(cx+dx*s,base-90*s),(cx+dx*s+40*s,base-30*s)],K,int(5*SS))
def detecteur_atchoum(c,cx,base,s=1.0,sonne=False):
    "Portique avec un gros nez rouge et une sirène."
    c.rect(cx-260*s,base-620*s,cx-200*s,base,(170,170,190),r=10,w=LW); c.rect(cx+200*s,base-620*s,cx+260*s,base,(170,170,190),r=10,w=LW)
    c.rect(cx-280*s,base-720*s,cx+280*s,base-600*s,(90,90,120),r=20,w=LW)
    c.circ(cx,base-660*s,46*s,ROUGE,w=4*SS)
    for dx in (-14,14): c.circ(cx+dx*s,base-650*s,8*s,(120,20,20),w=0)
    col=ROUGE if sonne else (150,60,60)
    c.d.chord(P(cx-60*s,base-830*s,cx+60*s,base-720*s),180,360,fill=col,outline=K,width=int(4*SS))
    if sonne:
        c.glow(cx,base-780*s,200*s,(255,80,80),160)
        for a in (-40,-20,20,40): c.line([(cx+a*2*s,base-830*s),(cx+a*4*s,base-930*s)],JAUNE,int(8*SS))
    c.rect(cx-200*s,base-120*s,cx+200*s,base-40*s,CREME,r=10,w=3*SS); c.text(cx,base-80*s,"ATCHOUM-O-MÈTRE",int(30*s),fill=ROUGE,stroke=0)
def musee(c,cx,base,s=1.0):
    w,h=760*s,520*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=10)
    c.rect(cx-w/2,base-h,cx+w/2,base,(235,230,215),r=8,w=LW)
    c.poly([(cx-w/2-40*s,base-h),(cx+w/2+40*s,base-h),(cx,base-h-200*s)],(225,215,195),w=LW)
    c.text(cx,base-h-70*s,"MUSÉE",int(60*s),fill=STYLO,stroke=0)
    for k in range(5): c.rect(cx-w/2+50*s+k*150*s,base-h+40*s,cx-w/2+90*s+k*150*s,base-30*s,(250,248,240),r=6,w=3*SS)
    c.rect(cx-130*s,base-130*s,cx+130*s,base-50*s,CREME,r=8,w=3*SS); c.text(cx,base-90*s,"DES INDICES",int(34*s),fill=ROUGE,stroke=0)
def cravate_a(c,x,y,s=1.0):
    c.poly([(x-30*s,y),(x+30*s,y),(x+18*s,y+40*s),(x-18*s,y+40*s)],(200,30,60),w=int(4*SS))
    c.poly([(x-18*s,y+40*s),(x+18*s,y+40*s),(x+55*s,y+300*s),(x,y+360*s),(x-55*s,y+300*s)],(200,30,60),w=int(4*SS))
    c.text(x,y+200*s,"A",int(90*s),fill=OR2,stroke=int(3*s) or 1)
def photo_mariage(c,x,y,s=1.0):
    "Photo couleur : Mireille jeune + marié (sans tête, coupée) en costume, cravate A, bottes 46."
    c.rect(x-360*s,y-430*s,x+360*s,y+430*s,BLANC,r=10,w=LW)
    c.rect(x-320*s,y-390*s,x+320*s,y+330*s,(255,220,230),w=4*SS)
    mireille(c,x-150*s,y-40*s,2.6*s,couronne_='tete')
    c.rect(x+40*s,y-390*s,x+280*s,y+200*s,(40,40,60),r=20,w=LW)
    cravate_a(c,x+160*s,y-385*s,0.6*s)
    bottes(c,x+160*s,y+320*s,1.8*s)
    c.line([(x-320*s,y-385*s),(x+320*s,y-385*s)],K,int(5*SS))
    c.text(x,y+385*s,"LE MARIAGE",int(44*s),fill=STYLO,stroke=0)
def carnet(c,x,y,s=1.0):
    c.rect(x-110*s,y-150*s,x+110*s,y+150*s,(240,230,150),r=10,w=LW)
    for k in range(5): c.line([(x-80*s,y-90*s+k*45*s),(x+80*s,y-90*s+k*45*s)],(150,150,200),int(3*SS))

# ---------- scènes ----------
def scene_hook37():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,20,3)
    ov=Image.new('RGBA',c.img.size,(0,0,0,70)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    statue_mireille(c,620,1900,0.72); echarpe_madame(c,530,1900-0.72*720,710)
    J.maire(c,200,1640,240,'worried')
    texte_bloc(c,"MON ÉCHARPE…","SUR UNE STATUE !",JAUNE,BLANC,96,72)
    save(c,'hook37.jpg')
def scene_jour37():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 37",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"26 DÉCEMBRE",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour37.jpg')
def scene_echelle_statue():
    c=Canvas(); soir(c); neige(c,30,5); neige_sol(c,1840)
    statue_mireille(c,640,1900,0.78); echarpe_madame(c,550,1900-0.78*720,730)
    for k in range(8): c.line([(560+k*22,1900-0.78*720+20),(560+k*22,1900-0.78*720+60)],(220,240,255),int(4*SS))
    echelle(c,330,1900,720); J.maire(c,330,1420,220,'worried')
    c.text(860,1150,"GELÉE !",64,fill=GLACE,stroke=7)
    texte_bloc(c,"JE GRIMPE…",None,JAUNE,BLANC,100)
    save(c,'echelle_statue.jpg')
def scene_decret_stylo():
    c=Canvas(); c.grad(0,0,1080,1920,(250,240,210),(230,210,170))
    decret(c,540,1420,1,["INTERDIT D'ÉCRIRE","AU STYLO BLEU"],0.95)
    stylo_bleu(c,840,1720,-30,1.1)
    c.line([(700,1620),(980,1820)],ROUGE,int(14*SS)); c.line([(980,1620),(700,1820)],ROUGE,int(14*SS))
    texte_bloc(c,"DE NOUVEAU MAIRE !",None,ROUGE,BLANC,84)
    save(c,'decret_stylo.jpg')
def scene_caisse37():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 36",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse37.jpg')
def scene_total37():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"TOTAL",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(TOT),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    c.rect(240,1620,840,1720,CREME,r=16,w=4*SS); c.text(540,1670,f"{HAB} HABITANTS",54,fill=BLEU,stroke=0)
    coins(c,200,1840,5); coins(c,880,1840,5)
    save(c,'total37.jpg')
def scene_parloir():
    c=Canvas(); interieur_cellule(c)
    parloir(c,540,1880,0.95)
    alphonse(c,700,1450,1.7,joues=False)
    c.rect(330,990,750,1080,CREME,r=14,w=4*SS); c.text(540,1035,"800 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'parloir.jpg')
def scene_detecteur():
    c=Canvas(); salle_mairie(c)
    detecteur_atchoum(c,540,1880,1.0)
    c.rect(330,990,750,1080,CREME,r=14,w=4*SS); c.text(540,1035,"600 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'detecteur.jpg')
def scene_musee():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,8); neige_sol(c,1790)
    musee(c,540,1840,1.0)
    c.rect(330,990,750,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'musee.jpg')
def scene_reste37():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,200,1840,5); coins(c,880,1840,5)
    save(c,'reste37.jpg')
def scene_detecteur_sonne():
    c=Canvas(); salle_mairie(c)
    detecteur_atchoum(c,540,1880,1.0,sonne=True)
    J.maire(c,540,1700,280,'worried')
    r=random.Random(4)
    for _ in range(40):
        x,y=r.uniform(380,700),r.uniform(1380,1700); c.circ(x,y,r.uniform(5,12),BLANC,w=0)
    texte_bloc(c,"BIIIP ! C'ÉTAIT MOI.","(LA FARINE)",ROUGE,BLANC,80,66)
    save(c,'detecteur_sonne.jpg')
def scene_parloir_env():
    c=Canvas(); interieur_cellule(c)
    parloir(c,540,1880,0.95)
    alphonse(c,700,1450,1.7,joues=False)
    enveloppe3(c,540,1700,"",0.7)
    texte_bloc(c,"ALPHONSE OUVRE","L'ENVELOPPE…",JAUNE,BLANC,86,66)
    save(c,'parloir_env.jpg')
def scene_cle_photo():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(110,80,40))
    c.glow(330,1450,250,(255,230,140),170); cle(c,330,1450,1.6)
    c.rect(200,1640,460,1740,BLANC,r=16,w=4*SS); c.text(330,1690,"N°13",60,fill=ROUGE,stroke=0)
    c.rect(600,1250,960,1700,BLANC,r=8,w=LW); c.rect(630,1280,930,1620,(120,110,100),w=4*SS); c.text(780,1450,"?",120,fill=JAUNE,stroke=6)
    texte_bloc(c,"LA 13E CLÉ…","ET UNE VIEILLE PHOTO",JAUNE,BLANC,90,62)
    save(c,'cle_photo.jpg')
def scene_photo_couleur():
    c=Canvas(); c.grad(0,0,1080,1920,(255,210,225),(240,150,180))
    photo_mariage(c,540,1450,1.0)
    c.text(540,970,"EN COULEUR !",86,fill=JAUNE,stroke=8)
    save(c,'photo_couleur.jpg')
def scene_cravate_a():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,60),(90,80,110))
    c.rect(240,1150,840,1920,(40,40,60),r=30,w=LW)
    c.poly([(420,1150),(540,1300),(660,1150)],BLANC,w=4*SS)
    cravate_a(c,540,1240,1.6)
    bottes(c,860,1900,1.6)
    c.rect(700,1600,1020,1700,BLANC,r=14,w=4*SS); c.text(860,1650,"46",56,fill=ROUGE,stroke=0)
    texte_bloc(c,"UNE CRAVATE…","AVEC UN GRAND A !",JAUNE,BLANC,90,66)
    save(c,'cravate_a.jpg')
def scene_banquier_cravate():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    banquier_pyjama(c,330,1420,1.9)
    cravate_a(c,780,1350,1.1)
    bulle(c,40,960,1040,1200,"« A COMME… AMOUR ! »",56,tail=(330,1260))
    save(c,'banquier_cravate.jpg')
def scene_alphonse_aveu():
    c=Canvas(); interieur_cellule(c)
    alphonse(c,540,1440,2.6,joues=False)
    for dx in (-35,35): c.circ(540+dx*2.6,1490,13,(120,190,255),w=3*SS)
    for x in range(60,1080,140): c.rect(x,1180,x+26,1920,(90,95,110),r=6,w=3*SS)
    bulle(c,40,960,1040,1160,"« OU A COMME… ALPHONSE. »",52,tail=(540,1220))
    save(c,'alphonse_aveu.jpg')
def scene_police_carnet():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,330,1500,2.4); gendarme(c,750,1500,2.4)
    carnet(c,540,1560,1.0)
    c.text(540,1350,"C'EST À MOI !",58,fill=ROUGE,stroke=7)
    texte_bloc(c,"QUI NOTE ÇA ?",None,JAUNE,BLANC,96)
    save(c,'police_carnet.jpg')
def scene_lulu_musee():
    c=Canvas(); c.grad(0,0,1080,1920,(235,230,215),(200,190,170))
    c.rect(340,1300,740,1500,(200,235,250),r=10,w=LW); c.rect(390,1500,690,1900,(180,140,100),r=10,w=LW)
    c.text(540,1400,"VIDE",70,fill=ROUGE,stroke=6)
    lulu(c,850,1500,2.0,bout=False)
    texte_bloc(c,"LA COURONNE","A DISPARU DU MUSÉE !",ROUGE,BLANC,90,62)
    save(c,'lulu_musee.jpg')
def scene_mot_cinema():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,80),(120,80,120))
    mot_chocolat(c,540,1430,["« CE SOIR, MINUIT,","AU CINÉMA.","VENEZ TOUS","LES DEUX. M. »"],1.0)
    stylo_bleu(c,860,1720,-30,1.1)
    c.text(540,1030,"UN MOT AU STYLO BLEU",64,fill=JAUNE,stroke=7)
    save(c,'mot_cinema.jpg')
def scene_question37():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A DIT OUI À MIREILLE ?",50,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","LES DEUX, CHACUN SON TOUR"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,44 if i==2 else 52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"CE SOIR : MINUIT AU CINÉMA",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question37.jpg')
def scene_cta37():
    c=Canvas(); noir(c)
    cinema(c,540,1840,1.0,affiche=False)
    c.glow(540,1500,300,(255,255,230),150)
    texte_bloc(c,"CE SOIR, MINUIT…","AU CINÉMA.",JAUNE,BLANC,86,80)
    save(c,'cta37.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
