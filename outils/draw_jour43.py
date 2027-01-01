# Jour 43 (01/01/2027) : Z = ZÉPHIRIN, ancien maire du village d'avant (1950-1976), assis dans le fauteuil du maire à minuit une.
# Il a mouillé les fusées (vote B pas tout faux), tamponne tout d'un Z vert, se menotte à mon fauteuil pendant que police/gendarmes se disputent les menottes.
# Aimé : une ville, un seul maire → ÉLECTION dans 3 jours. Caisse 5 460 + 3 520 = 8 980. Construit : BUREAU DE VOTE (urnes transparentes) 800,
# AFFICHES 400, NOUVEAU FEU D'ARTIFICE 1 500, SERRURE NEUVE 300 → RESTE 5 980 €. Affiche verte « Votez Z. Un habitant, un bonbon. » (Arsène directeur de campagne).
# Alphonse : en 76 il a livré une lettre signée Z, le lendemain tout le village était parti. Liste de 46 électeurs = les 46 traces de bottes (Histoire 40).
# Vote : A le petit maire / B Zéphirin / C les deux, un jour chacun.
# usage: HABITANTS=N JOUR=43 PYTHONPATH=outils python3 draw_jour43.py SCENES_DIR/ [noms...]
# Réutilisables : zephirin(), haut_de_forme_vert(), bureau_nuit(), tampon_z(), marque_z(), urne_transparente(), affiche_z(), liste_electeurs().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist41 as H41
from draw_hist41 import *
OUTD=sys.argv[1]
for m in (H41,J42,H40,J41,H39,J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_hist29 import fauteuil
from draw_hist25 import escalier_mairie
from draw_jour31 import menottes
from draw_hist31 import trace_46
from draw_jour27 import serrure_neuve
from draw_hist34 import bottes
from draw_jour21 import bulletin
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5460
DEP=[("Bureau de vote",800),("Affiches",400),("Feu d'artifice",1500),("Serrure",300)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
VZ=(40,200,90); VFONCE=(25,110,55); BARBE=(250,250,245)

# ---------- éléments ----------
def haut_de_forme_vert(c,x,y,s=1.0):
    "Haut-de-forme vert posé sur une tête person() (y = centre de tête)."
    c.rect(x-50*s,y-40*s,x+50*s,y-28*s,VFONCE,r=4,w=3*SS)
    c.rect(x-32*s,y-100*s,x+32*s,y-38*s,VFONCE,r=4,w=3*SS)
    c.rect(x-32*s,y-55*s,x+32*s,y-44*s,VZ,w=2*SS)
def zephirin(c,x,y,s=1.0,chapeau=True):
    "Zéphirin, l'ancien maire Z : barbe blanche, écharpe verte, haut-de-forme vert."
    person(c,x,y,s,seed=143)
    c.d.chord(P(x-33*s,y-34*s,x+33*s,y+8*s),180,360,fill=BARBE,outline=K,width=int(4*SS))
    r=random.Random(43)
    for _ in range(12): c.circ(x+r.uniform(-24,24)*s,y+r.uniform(18,48)*s,r.uniform(11,16)*s,BARBE,w=2*SS)
    for ex in (-11,11): c.circ(x+ex*s,y+4*s,4*s,K,w=0)
    c.rect(x-36*s,y+40*s,x+36*s,y+56*s,VZ,r=6,w=3*SS)        # écharpe
    c.rect(x+6*s,y+50*s,x+22*s,y+110*s,VZ,r=5,w=3*SS)
    if chapeau: haut_de_forme_vert(c,x,y,s)
def bureau_nuit(c):
    "Bureau du maire la nuit : mur bleu nuit, fenêtre neigeuse, lampe allumée."
    c.grad(0,0,1080,1920,(30,35,70),(70,60,110))
    c.rect(720,1000,1000,1330,(40,50,100),r=6,w=LW); c.line([(860,1000),(860,1330)],BOIS,int(10*SS))
    neige(c,14,431)
    c.glow(300,1250,300,(255,225,140),120)
def bureau_devant(c,y=1700):
    c.rect(0,y,1080,1920,(120,75,45),w=LW); c.rect(-20,y-40,1100,y+20,(150,100,60),r=10,w=LW)
def tampon_z(c,x,y,s=1.0):
    c.circ(x,y-230*s,55*s,BOIS,w=LW); c.rect(x-22*s,y-190*s,x+22*s,y-80*s,BOIS,w=4*SS)
    c.rect(x-120*s,y-90*s,x+120*s,y,(60,60,70),r=int(14*s),w=LW); c.rect(x-110*s,y,x+110*s,y+30*s,VZ,r=6,w=4*SS)
    c.text(x,y-45*s,"Z",int(60*s),fill=VZ,stroke=0)
def marque_z(c,x,y,s=1.0,ang=0):
    c.rect(x-70*s,y-70*s,x+70*s,y+70*s,None,r=10,w=int(6*SS)) if False else None
    c.text(x,y,"Z",int(140*s),fill=VZ,stroke=int(5*s))
def urne_transparente(c,x,base,s=1.0,plein=True):
    c.shadow((x-200*s,base-10,x+200*s,base+20),90,12,shape='rect')
    c.rect(x-180*s,base-380*s,x+180*s,base,(210,235,255),r=10,w=LW)
    c.rect(x-180*s,base-420*s,x+180*s,base-380*s,(90,110,160),r=6,w=4*SS)
    c.rect(x-70*s,base-410*s,x+70*s,base-392*s,K,w=0)
    c.line([(x-140*s,base-340*s),(x-140*s,base-60*s)],BLANC,int(8*SS))
    if plein:
        for k in range(6): bulletin(c,x-90*s+(k%3)*90*s,base-70*s-(k//3)*70*s,0.35*s,ang=-10+k*7)
def affiche_z(c,x,y,s=1.0):
    c.rect(x-260*s,y-340*s,x+260*s,y+340*s,(235,255,235),r=10,w=LW)
    c.rect(x-260*s,y-340*s,x+260*s,y-200*s,VFONCE,r=8,w=4*SS)
    c.text(x,y-270*s,"VOTEZ Z",int(80*s),fill=BLANC,stroke=5)
    zephirin(c,x,y-40*s,2.0*s)
    c.text(x,y+200*s,"1 HABITANT",int(54*s),fill=VFONCE,stroke=0)
    c.text(x,y+280*s,"= 1 BONBON",int(54*s),fill=ROSE,stroke=0)
def affiche_maire(c,x,y,s=1.0):
    c.rect(x-220*s,y-300*s,x+220*s,y+300*s,(255,250,235),r=10,w=LW)
    c.rect(x-220*s,y-300*s,x+220*s,y-180*s,BLEU,r=8,w=4*SS)
    c.text(x,y-240*s,"VOTEZ",int(60*s),stroke=4)
    c.text(x,y-20*s,"LE PETIT",int(64*s),fill=BLEU,stroke=0); c.text(x,y+80*s,"MAIRE",int(80*s),fill=ROUGE,stroke=0)
    c.text(x,y+210*s,"352 HABITANTS",int(38*s),fill=(40,40,60),stroke=0)
def liste_electeurs(c,x0,y0,x1,y1):
    c.shadow((x0+12,y0+16,x1+12,y1+16),110,14,shape='rect',r=10)
    c.rect(x0,y0,x1,y1,(245,235,205),r=10,w=LW)
    c.text((x0+x1)/2,y0+60,"ÉLECTEURS DE Z",48,fill=VFONCE,stroke=0)
    r=random.Random(46)
    for i in range(12):
        y=y0+140+i*((y1-y0-200)/12)
        c.text(x0+60,y,f"{i+1}.",30,fill=VFONCE,stroke=0,anchor='lm')
        c.line([(x0+120,y),(x0+120+r.uniform(200,(x1-x0)-200),y)],VZ,int(6*SS))
def _prix(c,txt,y=1830):
    c.rect(300,y-50,780,y+50,CREME,r=14,w=4*SS); c.text(540,y,txt,52,fill=ROUGE,stroke=0)

# ---------- scènes ----------
def scene_hook43():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,540,1860,1.1,recousu=True)
    zephirin(c,540,1400,2.8)
    texte_bloc(c,"BONNE ANNÉE…","QUI EST DANS MON FAUTEUIL ?",JAUNE,BLANC,96,58)
    save(c,'hook43.jpg')
def scene_jour43():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,430)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 43",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"1ER JANVIER",54,fill=STYLO,stroke=0)
    feu_artifice(c,200,1450,120,JAUNE,21); feu_artifice(c,880,1400,130,ROSE,22)
    save(c,'jour43.jpg')
def scene_escalier43():
    c=Canvas(); escalier_mairie(c)
    c.glow(900,1060,220,(255,225,120),200)
    c.rect(800,960,1000,1100,(255,225,120),r=6,w=LW)
    c.text(430,1010,"MINUIT UNE",86,fill=JAUNE,stroke=8)
    c.text(430,1120,"LA LUMIÈRE EST ALLUMÉE",46,fill=BLANC,stroke=6)
    save(c,'escalier43.jpg')
def scene_zephirin_bureau():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,540,1800,1.0)
    zephirin(c,540,1380,2.6)
    bureau_devant(c,1680)
    bottes(c,430,1650,1.2); bottes(c,650,1650,1.2)
    c.text(540,1830,"LES PIEDS SUR MON BUREAU",54,fill=JAUNE,stroke=7)
    save(c,'zephirin_bureau.jpg')
def scene_zephirin_nom():
    c=Canvas(); c.grad(0,0,1080,1920,(20,60,40),(60,120,80))
    zephirin(c,540,1560,2.8)
    bulle(c,40,960,1040,1240,"« JE M'APPELLE ZÉPHIRIN.\nMAIRE DE CE VILLAGE,\nDE 1950 À 1976. »",44,col=VFONCE,tail=(540,1370))
    save(c,'zephirin_nom.jpg')
def scene_vote_c43():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1180,300,(255,255,220),170)
    c.rect(390,980,690,1280,BLANC,r=30,w=LW); c.text(540,1130,"C",220,fill=ROUGE,stroke=0)
    c.text(540,1370,"UN ANCIEN MAIRE",70,fill=BLANC,stroke=8)
    c.text(540,1480,"GAGNÉ !",110,fill=VERT,stroke=9)
    save(c,'vote_c43.jpg')
def scene_fusees_mouillees():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(80,70,130))
    for k,col in enumerate((ROUGE,BLEU,ROSE)): fusee(c,200+k*150,1700,1.0,col)
    r=random.Random(5)
    for _ in range(30):
        x=r.uniform(120,560); y=r.uniform(1300,1850); c.d.ellipse(P(x-10,y-18,x+10,y+18),fill=(120,190,255),outline=K,width=2*SS)
    zephirin(c,800,1560,2.0)
    bulle(c,40,960,1040,1200,"« TES FUSÉES ?\nC'EST MOI QUI LES AI MOUILLÉES. »",44,col=VFONCE,tail=(800,1380))
    c.text(540,1870,"LE B N'AVAIT PAS TOUT FAUX",48,fill=JAUNE,stroke=6)
    save(c,'fusees_mouillees.jpg')
def scene_tampon_z():
    c=Canvas(); c.grad(0,0,1080,1920,(240,235,220),(210,200,180))
    tampon_z(c,760,1480,1.5)
    for (x,y,s) in ((200,1080,0.9),(330,1350,1.1),(180,1620,0.8),(460,1800,0.9),(900,1830,0.7)): marque_z(c,x,y,s)
    c.text(540,1010,"TAMPON ! TAMPON !",70,fill=VFONCE,stroke=7)
    save(c,'tampon_z.jpg')
def scene_menottes43():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,220,1600,2.0); gendarme(c,860,1600,2.0)
    menottes(c,540,1380,1.3)
    c.text(250,1120,"À MOI !",80,fill=BLEU,stroke=8); c.text(830,1120,"NON, À MOI !",70,fill=ROUGE,stroke=8)
    save(c,'menottes43.jpg')
def scene_menotte_fauteuil():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,540,1900,1.1)
    zephirin(c,540,1440,2.8)
    menottes(c,790,1620,0.8)
    texte_bloc(c,"IL S'EST MENOTTÉ…","À MON FAUTEUIL !",JAUNE,BLANC,84,80)
    save(c,'menotte_fauteuil.jpg')
def scene_aime_election():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    banquier(c,540,1580,2.6); cheveux_gris_tete(c,540,1580,2.6,coule=False)
    bulle(c,40,960,1040,1230,"« UNE VILLE NE PEUT PAS AVOIR\nDEUX MAIRES.\nIL FAUT UNE ÉLECTION ! »",40,tail=(540,1400))
    save(c,'aime_election.jpg')
def scene_caisse43():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 42",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse43.jpg')
def scene_urnes43():
    c=Canvas(); c.grad(0,0,1080,1920,(230,240,255),(190,210,245))
    urne_transparente(c,320,1720,1.0); urne_transparente(c,780,1720,0.9,plein=False)
    c.text(540,1040,"BUREAU DE VOTE",86,fill=BLEU,stroke=8)
    c.text(540,1150,"URNES TRANSPARENTES",54,fill=BLANC,stroke=6)
    _prix(c,"800 EUROS",1850)
    save(c,'urnes43.jpg')
def scene_affiches43():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    affiche_maire(c,300,1420,0.9); affiche_maire(c,780,1420,0.9)
    c.text(540,1020,"AFFICHES DE CAMPAGNE",66,fill=ROUGE,stroke=7)
    _prix(c,"400 EUROS",1850)
    save(c,'affiches43.jpg')
def scene_feu43():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,300,1200,200,JAUNE,31); feu_artifice(c,800,1130,220,ROSE,32)
    pompier(c,760,1560,2.0)
    for k,col in enumerate((ROUGE,BLEU,JAUNE)): fusee(c,220+k*120,1700,0.9,col)
    c.text(540,1400,"GARDÉ PAR ANTON",62,fill=BLANC,stroke=7)
    _prix(c,"1 500 EUROS",1850)
    save(c,'feu43.jpg')
def scene_serrure43():
    c=Canvas(); c.grad(0,0,1080,1920,(120,80,55),(80,50,35))
    serrure_neuve(c,540,1430,1.5)
    c.text(540,1050,"SERRURE NEUVE",90,fill=JAUNE,stroke=8)
    c.text(540,1730,"UN PEU TARD…",60,fill=BLANC,stroke=7)
    _prix(c,"300 EUROS",1850)
    save(c,'serrure43.jpg')
def scene_reste43(): J39._gros(Canvas(),"IL RESTE",RESTE,'reste43.jpg')
def scene_affiche_z():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,433)
    affiche_z(c,540,1440,1.05)
    c.text(540,1005,"SUR LA PLACE…",76,fill=JAUNE,stroke=8)
    save(c,'affiche_z.jpg')
def scene_arsene_campagne():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(245,180,215))
    arsene(c,400,1560,2.5)
    for k in range(5): bonbon(c,680+k%2*150,1250+k*110,40)
    c.rect(120,1760,960,1880,VFONCE,r=20,w=5*SS); c.text(540,1820,"DIRECTEUR DE CAMPAGNE",52,fill=BLANC,stroke=0)
    c.text(540,1040,"ARSÈNE ?!",110,fill=ROSE,stroke=9)
    save(c,'arsene_campagne.jpg')
def scene_alphonse_76():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    alphonse(c,320,1480,2.2,joues=False)
    carte_verte(c,560,1250,1020,1600,["Signé :","Z."],80)
    c.text(540,1040,"1976",120,fill=ROUGE,stroke=9)
    c.text(540,1830,"LE VILLAGE ÉTAIT PARTI",56,fill=BLANC,stroke=7)
    save(c,'alphonse_76.jpg')
def scene_liste46():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    liste_electeurs(c,120,1000,960,1720)
    c.text(540,1830,"46 NOMS",110,fill=JAUNE,stroke=9)
    save(c,'liste46.jpg')
def scene_bottes46():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,60,110)); neige(c,40,446)
    c.rect(0,1150,1080,1920,NEIGE,w=4*SS)
    r=random.Random(46)
    for k in range(46): trace_46(c,r.uniform(80,1000),r.uniform(1220,1880),0.55,0)
    c.text(540,1030,"46 TRACES DE BOTTES",74,fill=JAUNE,stroke=8)
    save(c,'bottes46.jpg')
def scene_deja_la():
    c=from_bg(OUTD+'village.jpg'); c.img.alpha_composite(Image.new('RGBA',c.img.size,(10,15,40,175))); c.d=ImageDraw.Draw(c.img)
    r=random.Random(7)
    for k in range(23):
        x=r.uniform(80,1000); y=r.uniform(1250,1850)
        for dx in (-14,14): c.circ(x+dx,y,9,VZ,w=0)
    texte_bloc(c,"ILS SONT DÉJÀ LÀ…","QUELQUE PART DANS MA VILLE",VZ,BLANC,88,54)
    save(c,'deja_la.jpg')
def scene_question43():
    c=Canvas(); nuit_bleue(c)
    urne_transparente(c,900,1900,0.35)
    c.rect(40,960,1040,1080,VFONCE,r=24,w=6*SS); c.text(540,1020,"POUR QUI TU VOTES ?",58,stroke=6)
    for i,nom in enumerate(["MOI, LE PETIT MAIRE","ZÉPHIRIN (Z)","LES DEUX, 1 JOUR CHACUN"]):
        y=1220+i*130; c.rect(60,y-55,1020,y+55,BLANC,r=20,w=5*SS)
        c.text(130,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,46 if i==2 else 50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"ÉLECTION DANS 3 JOURS",46,fill=BLEU,stroke=0)
    save(c,'question43.jpg')
def scene_abonne(): H41.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
