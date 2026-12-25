# Jour 36 (25/12, NOËL) : pas de commentaires → vote B appliqué : MIREILLE maire pour Noël (une journée). Décrets : impôts en
# bonbons roses (Arsène pleure de joie), police + gendarmes partagent UN bonnet de Père Noël, l'ancien maire = adjoint aux sapins.
# Caisse 5 420 + 3 520 = 8 940. Mireille dépense : TRÔNE EN CHOCOLAT 600, STATUE DE MIREILLE 1 000, CINÉMA 2 500 → RESTE 4 840 €.
# Alphonse tricote une écharpe « MIREILLE » en cellule ; banquier cuisine la dinde en pyjama avec ses 6 enfants. Repas de Noël à la
# salle des fêtes : Lulu essaie la couronne (tombe jusqu'au cou), gravure dedans « Pour Mireille. De la part de ton vrai chéri. »
# Atchoum au fond de la salle. Vote : qui est le vrai chéri ? A banquier / B Alphonse / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour36.py SCENES_DIR/ [noms...]
# Réutilisables : bonnet_noel(), decret(), trone_chocolat(), statue_mireille(), cinema(), table_noel(), gravure_couronne().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist34 as H34
from draw_hist34 import *
OUTD=sys.argv[1]
for m in (H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
from draw_hist30 import dinde
from draw_hist23 import tricot, aiguilles, enfant_pyjama
from draw_jour30 import interieur_cellule
from draw_histoires import loupe
from draw_ep02 import ledger, coins
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5420
DEP=[("Trône en chocolat",600),("Statue de Mireille",1000),("Cinéma",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
CHOCO=(110,60,30); PIERRE=(175,175,185)

# ---------- éléments ----------
def bonnet_noel(c,x,y,s=1.0,pente=1):
    "Bonnet de Père Noël rouge, pompon blanc (pente=1 pointe à droite, -1 à gauche)."
    c.poly([(x-90*s,y),(x+90*s,y),(x+pente*170*s,y-150*s)],ROUGE,w=LW)
    c.rect(x-100*s,y-10*s,x+100*s,y+35*s,BLANC,r=16,w=4*SS); c.circ(x+pente*170*s,y-150*s,26*s,BLANC,w=4*SS)
def decret(c,x,y,n,lignes,s=1.0):
    "Parchemin de décret avec numéro, texte et tampon."
    c.rect(x-420*s,y-260*s,x+420*s,y+260*s,(250,235,195),r=20,w=LW)
    for yy in (y-260*s,y+260*s): c.d.ellipse(P(x-440*s,yy-30*s,x+440*s,yy+30*s),fill=(230,205,150),outline=K,width=int(4*SS))
    c.text(x,y-170*s,f"DÉCRET N°{n}",int(70*s),fill=ROUGE,stroke=0)
    for i,l in enumerate(lignes): c.text(x,y-60*s+i*85*s,l,int(54*s),fill=STYLO,stroke=0)
    c.circ(x+300*s,y+180*s,60*s,(200,40,60),w=4*SS); c.text(x+300*s,y+180*s,"M",int(60*s),fill=BLANC,stroke=0)
def trone_chocolat(c,cx,base,s=1.0,fond=True):
    c.rect(cx-200*s,base-820*s,cx+200*s,base-300*s,CHOCO,r=40,w=LW)
    c.rect(cx-260*s,base-320*s,cx+260*s,base-200*s,CHOCO,r=20,w=LW)
    c.rect(cx-240*s,base-200*s,cx-170*s,base,CHOCO,r=10,w=LW); c.rect(cx+170*s,base-200*s,cx+240*s,base,CHOCO,r=10,w=LW)
    couronne(c,cx,base-830*s,0.8*s)
    if fond:
        for dx in (-150,-40,90,200): c.rect(cx+dx*s-14*s,base-320*s,cx+dx*s+14*s,base-180*s+abs(dx)*0.5*s,(90,45,20),r=12,w=3*SS)
        c.d.ellipse(P(cx-330*s,base-30*s,cx+330*s,base+40*s),fill=(90,45,20),outline=K,width=int(4*SS))
def statue_mireille(c,cx,base,s=1.0):
    c.rect(cx-200*s,base-300*s,cx+200*s,base,PIERRE,r=10,w=LW)
    c.text(cx,base-150*s,"MIREILLE",int(56*s),fill=(90,90,100),stroke=0)
    c.d.rounded_rectangle(P(cx-110*s,base-760*s,cx+110*s,base-300*s),radius=int(60*s*SS),fill=PIERRE,outline=K,width=LW)
    c.circ(cx,base-860*s,110*s,PIERRE,w=LW)
    for ex in (-35,35): c.circ(cx+ex*s,base-860*s,12*s,(110,110,120),w=0)
    c.d.arc(P(cx-40*s,base-840*s,cx+40*s,base-800*s),0,180,fill=K,width=int(4*SS))
    couronne(c,cx,base-960*s,0.8*s)
def cinema(c,cx,base,s=1.0,affiche=True):
    w,h=720*s,560*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(120,90,160),r=16,w=LW)
    c.rect(cx-w/2+30,base-h-140*s,cx+w/2-30,base-h-10*s,ROUGE,r=14,w=LW)
    c.text(cx,base-h-75*s,"CINÉMA",int(76*s),fill=JAUNE,stroke=5)
    for k in range(10): c.circ(cx-w/2+50*s+k*69*s,base-h-150*s,12*s,JAUNE,w=2*SS)
    if affiche:
        c.rect(cx-150*s,base-h+40*s,cx+150*s,base-160*s,(255,230,240),r=8,w=4*SS)
        mireille(c,cx,base-h+180*s,2.0*s,couronne_='tete')
    c.rect(cx+200*s,base-300*s,cx+320*s,base,(60,30,60),r=10,w=LW); c.rect(cx-320*s,base-300*s,cx-200*s,base,(60,30,60),r=10,w=LW)
def table_noel(c,y,s=1.0):
    c.rect(40,y,1040,y+60,(220,40,50),r=12,w=LW); c.rect(80,y+60,120,y+260,BRUN,w=4*SS); c.rect(960,y+60,1000,y+260,BRUN,w=4*SS)
    for k in range(6): c.d.ellipse(P(100+k*150,y-30,200+k*150,y+10),fill=BLANC,outline=K,width=int(3*SS))
def gravure_couronne(c,x,y,s=1.0):
    "Intérieur de couronne avec une gravure minuscule (lignes)."
    c.d.ellipse(P(x-380*s,y-160*s,x+380*s,y+160*s),fill=OR2,outline=K,width=LW)
    c.d.ellipse(P(x-300*s,y-100*s,x+300*s,y+100*s),fill=(160,120,40),outline=K,width=int(4*SS))
    for k in range(3): c.line([(x-160*s,y-30*s+k*30*s),(x+160*s,y-30*s+k*30*s)],(90,60,20),int(4*SS))
def coeur(c,x,y,s=1.0,col=ROUGE):
    c.circ(x-28*s,y-15*s,32*s,col,w=0); c.circ(x+28*s,y-15*s,32*s,col,w=0)
    c.poly([(x-58*s,y-5*s),(x+58*s,y-5*s),(x,y+60*s)],col,w=0)
def salle_fetes(c):
    c.grad(0,0,1080,1920,(120,50,90),(200,90,110))
    for k in range(9): c.circ(60+k*120,980+(k%2)*40,22,[JAUNE,VERT,ROUGE,BLEU][k%4],w=3*SS)
    c.rect(0,1760,1080,1920,(130,85,55),w=4*SS)

# ---------- scènes ----------
def scene_hook36():
    c=Canvas(); c.grad(0,0,1080,1920,(200,40,60),(120,20,50)); neige(c,30,3)
    J.maire(c,300,1560,300,'worried')
    mireille(c,780,1450,2.4,couronne_='tete')
    c.text(540,1020,"JOYEUX NOËL…",90,fill=BLANC,stroke=8); c.text(540,1130,"JE NE SUIS PLUS MAIRE",64,fill=JAUNE,stroke=8)
    save(c,'hook36.jpg')
def scene_jour36():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 36",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"25 DÉCEMBRE · NOËL",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour36.jpg')
def scene_vote_b():
    c=Canvas(); soir(c); neige(c,25,5); neige_sol(c)
    c.rect(90,980,990,1100,CREME,r=24,w=LW); c.text(540,1040,f"{HAB} HABITANTS",72,fill=BLEU,stroke=0)
    c.rect(140,1180,940,1420,BLANC,r=24,w=LW); c.text(250,1300,"B",130,fill=ROUGE,stroke=0)
    c.text(620,1260,"MIREILLE",70,fill=ROUGE,stroke=0); c.text(620,1350,"MAIRE POUR NOËL",44,fill=STYLO,stroke=0)
    sapin_noel(c,540,1900,0.55)
    save(c,'vote_b.jpg')
def scene_couronne_nez36():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,200),(235,170,150)); neige(c,15,6)
    mireille(c,540,1500,3.4,couronne_='nez')
    c.rect(200,1820,880,1900,BLANC,r=14,w=4*SS); c.text(540,1860,"PROMIS : 1 JOURNÉE",44,fill=ROUGE,stroke=0)
    texte_bloc(c,"MADAME LA MAIRE","(LA COURONNE SUR LE NEZ)",ROUGE,BLANC,86,52)
    save(c,'couronne_nez36.jpg')
def scene_decret1():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,235),(245,170,200))
    decret(c,540,1250,1,["LES IMPÔTS SE PAIENT","EN BONBONS ROSES"],1.0)
    arsene(c,540,1640,2.8)
    for dx in (-30,30): c.circ(540+dx*2.8,1650,12,(120,190,255),w=2*SS)
    for k in range(5): bonbon(c,150+k*190,1880,ROSE,1.1)
    save(c,'decret1.jpg')
def scene_decret2():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230)); neige(c,20,7)
    policier(c,380,1500,2.4); gendarme(c,700,1500,2.4)
    bonnet_noel(c,540,1290,1.3)
    c.text(540,1010,"DÉCRET N°2",80,fill=ROUGE,stroke=8); c.text(540,1110,"UN SEUL BONNET POUR DEUX",54,fill=BLANC,stroke=7)
    save(c,'decret2.jpg')
def scene_decret3():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,25,8); neige_sol(c,1790)
    for k,x in enumerate((130,330,750,950)): sapin_noel(c,x,1850,0.5)
    J.maire(c,540,1560,320,'worried')
    c.rect(90,980,990,1200,CREME,r=24,w=LW)
    c.text(540,1040,"DÉCRET N°3",64,fill=ROUGE,stroke=0); c.text(540,1135,"ADJOINT AUX SAPINS",64,fill=VERT,stroke=0)
    save(c,'decret3.jpg')
def scene_caisse36():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 35",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse36.jpg')
def scene_depense():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,190,90))
    r=random.Random(3)
    for _ in range(14):
        x,y=r.uniform(80,1000),r.uniform(1250,1900); c.rect(x-60,y-32,x+60,y+32,(150,220,150),r=6,w=3*SS); c.circ(x,y,18,GREEN,w=2*SS)
    mireille(c,540,1520,3.0,couronne_='tete')
    texte_bloc(c,"ELLE DÉPENSE TOUT","TOUT DE SUITE !",ROUGE,BLANC,80,66)
    save(c,'depense.jpg')
def scene_trone():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,200),(230,180,140))
    trone_chocolat(c,540,1880,0.75)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(290,1025,"TRÔNE",64,fill=CHOCO,stroke=7); c.text(540,1150,"IL FOND DÉJÀ…",60,fill=BLANC,stroke=7)
    save(c,'trone.jpg')
def scene_statue():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,15,9)
    ov=Image.new('RGBA',c.img.size,(0,0,0,60)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    statue_mireille(c,540,1900,0.72)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"1 000 EUROS",50,fill=ROUGE,stroke=0)
    c.text(290,1025,"STATUE",64,fill=BLANC,stroke=7)
    save(c,'statue.jpg')
def scene_cinema():
    c=Canvas(); soir(c); neige(c,20,10); neige_sol(c,1830)
    cinema(c,540,1840,1.0)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'cinema.jpg')
def scene_reste36():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    c.text(540,1680,"OUF !",100,fill=ROUGE,stroke=8)
    coins(c,200,1840,5); coins(c,880,1840,5)
    save(c,'reste36.jpg')
def scene_alphonse_tricote():
    c=Canvas(); interieur_cellule(c)
    alphonse(c,540,1420,2.6,joues=False)
    for dx in (-35,35): c.circ(540+dx*2.6,1470,13,(120,190,255),w=3*SS)
    tricot(c,[(200,1700),(400,1680),(600,1720),(880,1690)],ROUGE,60); aiguilles(c,540,1640,1.2)
    c.rect(330,1780,750,1870,BLANC,r=14,w=4*SS); c.text(540,1825,"MIREILLE",50,fill=ROUGE,stroke=0)
    for x in range(60,1080,140): c.rect(x,940,x+26,1920,(90,95,110),r=6,w=3*SS)
    c.rect(60,960,1020,1080,CREME,r=20,w=LW); c.text(540,1020,"ALPHONSE PLEURE…",60,fill=BLEU,stroke=0)
    save(c,'alphonse_tricote.jpg')
def scene_banquier_dinde():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    banquier_pyjama(c,300,1400,1.8)
    dinde(c,760,1830,0.6)
    for i in range(6): enfant_pyjama(c,110+i*172,1760,1.15,i,False)
    c.rect(60,960,1020,1080,CREME,r=20,w=LW); c.text(540,1020,"LA DINDE EN PYJAMA",58,fill=ROUGE,stroke=0)
    save(c,'banquier_dinde.jpg')
def scene_repas_noel():
    c=Canvas(); salle_fetes(c)
    for i,(f,x) in enumerate(((arsene,180),(maman,400),(lulu,620),(banquier_pyjama,860))):
        if f is lulu: f(c,x,1440,1.8,bout=False)
        elif f is banquier_pyjama: f(c,x,1380,1.4)
        else: f(c,x,1400,1.8)
    mireille(c,540,1240,1.6,couronne_='tete')
    table_noel(c,1560)
    dinde(c,540,1600,0.18)
    c.text(540,1100,"REPAS DE NOËL !",80,fill=JAUNE,stroke=8)
    save(c,'repas_noel.jpg')
def scene_lulu_couronne():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,235),(250,160,200)); neige(c,25,12)
    lulu(c,540,1500,3.2,bout=False)
    couronne(c,540,1720,1.0)
    texte_bloc(c,"LULU L'ESSAIE…","ELLE TOMBE JUSQU'AU COU !",ROUGE,BLANC,86,54)
    save(c,'lulu_couronne.jpg')
def scene_gravure():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,80),(120,80,120))
    gravure_couronne(c,540,1500,1.1); loupe(c,640,1480,150)
    texte_bloc(c,"À L'INTÉRIEUR…","UNE GRAVURE MINUSCULE",JAUNE,BLANC,86,58)
    save(c,'gravure.jpg')
def scene_gravure_texte():
    c=Canvas(); c.grad(0,0,1080,1920,(120,85,20),(200,150,50))
    c.rect(60,980,1020,1860,OR2,r=30,w=LW); c.rect(100,1020,980,1820,(250,225,140),r=24,w=4*SS)
    for i,l in enumerate(["« POUR MIREILLE.","DE LA PART","DE TON","VRAI CHÉRI. »"]): c.text(540,1180+i*150,l,76,fill=(110,70,20),stroke=0)
    coeur(c,540,1760,1.0)
    save(c,'gravure_texte.jpg')
def scene_mireille_rouge():
    c=Canvas(); salle_fetes(c)
    mireille(c,330,1400,2.6,couronne_='tete')
    for dx in (-30,30): c.circ(330+dx*2.6,1450,26,(255,90,90),w=0)
    banquier_pyjama(c,780,1420,1.8); dinde(c,800,1900,0.3)
    c.text(800,1680,"PLOF !",64,fill=JAUNE,stroke=7)
    texte_bloc(c,"TOUTE ROUGE…","LE BANQUIER LÂCHE LA DINDE",ROUGE,BLANC,86,52)
    save(c,'mireille_rouge.jpg')
def scene_atchoum_fond():
    c=Canvas(); salle_fetes(c)
    ov=Image.new('RGBA',c.img.size,(0,0,20,150)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    c.rect(330,1200,750,1900,(40,30,50),r=20,w=LW)
    c.poly([(420,1880),(660,1880),(610,1500),(470,1500)],(15,10,25),w=LW); c.circ(540,1420,85,(15,10,25),w=LW)
    c.text(540,1420,"?",110,fill=JAUNE,stroke=6)
    c.text(540,1050,"AU FOND DE LA SALLE…",58,fill=BLANC,stroke=7)
    c.text(540,1200,"ATCHOUM !",120,fill=ROUGE,stroke=10)
    save(c,'atchoum_fond.jpg')
def scene_question36():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE VRAI CHÉRI ?",54,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"CE SOIR : JE RÉCUPÈRE MA MAIRIE ?",38,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question36.jpg')
def scene_abonne():
    J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
