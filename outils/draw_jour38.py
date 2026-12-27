# Jour 38 (27/12) : le maire jure qu'il n'a pas volé la bague. Police + gendarmes se disputent les menottes, mais la cellule
# est occupée : Alphonse y est revenu dormir (« c'est ma chambre »). Caisse 4 460 + 3 520 = 7 980. Construit : DÉTECTEUR
# D'ATCHOUM BLINDÉ 900, COFFRE-FORT À BAGUE au musée 700, SALLE DES MARIAGES 2 000 → RESTE 4 380 €.
# Bijoutier + loupe : gravure « M + A 1976 » ; carnet : bague payée en 2 fois, moitié banquier, moitié Alphonse.
# Mireille sourit. Affiche sur la salle des mariages : « Mariage le 31 décembre. Mireille et… » nom caché sous la farine.
# Vote : qui va épouser Mireille ? A banquier / B Alphonse / C le maire.
# usage: HABITANTS=N JOUR=38 PYTHONPATH=outils python3 draw_jour38.py SCENES_DIR/ [noms...]
# Réutilisables : detecteur_blinde(), coffre_bague(), affiche_mariage(), gravure_bague(), carnet_moitie().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist36 as H36
from draw_hist36 import *
OUTD=sys.argv[1]
for m in (H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour16 import bijoutier
from draw_jour31 import menottes
from draw_hist08 import salle_mariages
from draw_histoires import loupe
from draw_hist17 import farine_sol
from draw_jour26 import alphonse_dort
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4460
DEP=[("Détecteur blindé",900),("Coffre-fort à bague",700),("Salle des mariages",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
ROSEP=(255,200,215)

# ---------- éléments ----------
def detecteur_blinde(c,cx,base,s=1.0):
    detecteur_atchoum(c,cx,base,s)
    for y in (base-560*s,base-380*s,base-200*s):
        for dx in (-230,230): c.rect(cx+dx*s-45*s,y,cx+dx*s+45*s,y+60*s,(120,125,140),r=6,w=3*SS)
    for dx in (-230,230):
        for y in (base-530*s,base-350*s,base-170*s): c.circ(cx+dx*s,y,7*s,K,w=0)
    c.rect(cx-150*s,base-990*s,cx+150*s,base-900*s,JAUNE,r=12,w=4*SS); c.text(cx,base-945*s,"BLINDÉ",int(50*s),fill=K,stroke=0)
def coffre_bague(c,cx,cy,s=1.0):
    c.rect(cx-280*s,cy-300*s,cx+280*s,cy+300*s,(90,95,110),r=24,w=LW)
    c.circ(cx,cy,190*s,(140,145,160),w=LW); c.circ(cx,cy,60*s,(60,60,70),w=4*SS)
    for a in range(0,360,45):
        r=math.radians(a); c.line([(cx+math.cos(r)*70*s,cy+math.sin(r)*70*s),(cx+math.cos(r)*150*s,cy+math.sin(r)*150*s)],(60,60,70),int(10*SS))
def gravure_bague(c,x,y,s=1.0):
    c.d.ellipse(P(x-330*s,y-200*s,x+330*s,y+200*s),outline=K,width=int(60*s*SS))
    c.d.ellipse(P(x-322*s,y-192*s,x+322*s,y+192*s),outline=OR2,width=int(44*s*SS))
    c.text(x,y,"M + A 1976",int(78*s),fill=STYLO,stroke=0)
def carnet_moitie(c,x,y,s=1.0):
    c.rect(x-400*s,y-330*s,x+400*s,y+330*s,(245,235,200),r=12,w=LW)
    c.line([(x,y-320*s),(x,y+320*s)],(150,120,80),int(6*SS))
    c.text(x,y-260*s,"1976 - BAGUE",int(50*s),fill=ROUGE,stroke=0)
    c.text(x-200*s,y-120*s,"50 %",int(80*s),fill=VERT,stroke=0); c.text(x+200*s,y-120*s,"50 %",int(80*s),fill=VERT,stroke=0)
    c.text(x-200*s,y+40*s,"PAYÉ PAR :",int(36*s),fill=(60,60,80),stroke=0); c.text(x+200*s,y+40*s,"PAYÉ PAR :",int(36*s),fill=(60,60,80),stroke=0)
    c.text(x-200*s,y+150*s,"A. (banque)",int(40*s),fill=STYLO,stroke=0); c.text(x+200*s,y+150*s,"A. (tricot)",int(40*s),fill=STYLO,stroke=0)
def affiche_mariage(c,x,y,s=1.0,farine=True):
    c.rect(x-360*s,y-420*s,x+360*s,y+420*s,(255,250,240),r=10,w=LW)
    for dx in (-300,300): c.circ(x+dx*s,y-370*s,18*s,ROUGE,w=3*SS)
    c.text(x,y-300*s,"MARIAGE",int(96*s),fill=(200,40,90),stroke=0)
    c.text(x,y-170*s,"LE 31 DÉCEMBRE",int(58*s),fill=(40,40,60),stroke=0)
    c.text(x,y-20*s,"MIREILLE",int(80*s),fill=STYLO,stroke=0)
    c.text(x,y+90*s,"ET…",int(70*s),fill=STYLO,stroke=0)
    if farine:
        r=random.Random(38)
        for _ in range(90):
            px,py=x+r.uniform(-280,280)*s,y+r.uniform(150,330)*s; c.circ(px,py,r.uniform(22,48)*s,(250,250,248),w=0)
        c.text(x,y+250*s,"???",int(70*s),fill=(200,200,200),stroke=0)
    c.text(x+240*s,y+370*s,"♥",int(60*s),fill=ROUGE,stroke=0)

# ---------- scènes ----------
def scene_hook38():
    c=Canvas(); noir(c)
    bague(c,540,1420,1.4)
    J.maire(c,220,1720,230,'worried')
    policier(c,880,1560,1.4)
    texte_bloc(c,"TOUT LE MONDE CROIT","QUE J'AI VOLÉ LA BAGUE",JAUNE,BLANC,74,58)
    save(c,'hook38.jpg')
def scene_jour38():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 38",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"27 DÉCEMBRE",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour38.jpg')
def scene_je_jure():
    c=Canvas(); salle_mairie(c)
    bague(c,820,1350,0.7)
    c.text(820,1580,"?!",90,fill=ROUGE,stroke=7)
    texte_bloc(c,"JE LE JURE !","JE NE SAIS PAS COMMENT…",JAUNE,BLANC,96,58)
    save(c,'je_jure.jpg')
def scene_menottes():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,280,1500,2.3); gendarme(c,800,1500,2.3)
    menottes(c,540,1380,1.4)
    c.text(540,1230,"À MOI !",64,fill=ROUGE,stroke=7)
    texte_bloc(c,"ILS SE DISPUTENT","LES MENOTTES",JAUNE,BLANC,90,74)
    save(c,'menottes.jpg')
def scene_cellule_alphonse():
    c=Canvas(); interieur_cellule(c)
    alphonse_dort(c,540,1560,1.9)
    for x in range(60,1080,140): c.rect(x,1180,x+26,1920,(90,95,110),r=6,w=3*SS)
    c.rect(300,1180,780,1270,CREME,r=14,w=4*SS); c.text(540,1225,"OCCUPÉ",56,fill=ROUGE,stroke=0)
    bulle(c,40,960,1040,1140,"« C'EST MA CHAMBRE, MAINTENANT. »",44,tail=(540,1300))
    save(c,'cellule_alphonse.jpg')
def scene_reste_maire():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,20,3)
    J.maire(c,540,1700,300,'happy')
    texte_bloc(c,"JE RESTE MAIRE.","POUR L'INSTANT…",JAUNE,BLANC,96,70)
    save(c,'reste_maire.jpg')
def scene_caisse38():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 37",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse38.jpg')
def _gros(c,titre,val,name):
    c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,titre,90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(val),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    c.rect(240,1620,840,1720,CREME,r=16,w=4*SS); c.text(540,1670,f"{HAB} HABITANTS",54,fill=BLEU,stroke=0)
    coins(c,200,1840,5); coins(c,880,1840,5)
    save(c,name)
def scene_total38(): _gros(Canvas(),"TOTAL",TOT,'total38.jpg')
def scene_reste38(): _gros(Canvas(),"IL RESTE",RESTE,'reste38.jpg')
def scene_detecteur2():
    c=Canvas(); salle_mairie(c)
    detecteur_blinde(c,540,1880,0.95)
    c.rect(330,960,750,1050,CREME,r=14,w=4*SS); c.text(540,1005,"900 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'detecteur2.jpg')
def scene_coffre_bague():
    c=Canvas(); c.grad(0,0,1080,1920,(235,230,215),(200,190,170))
    coffre_bague(c,540,1500,1.1)
    bague(c,860,1800,0.5)
    c.rect(330,990,750,1080,CREME,r=14,w=4*SS); c.text(540,1035,"700 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'coffre_bague.jpg')
def scene_salle_mariages():
    c=Canvas(); salle_mariages(c)
    for dx in (-260,260): c.text(540+dx,1450,"♥",120,fill=ROSEP,stroke=6)
    c.rect(360,1500,720,1700,(255,248,230),r=12,w=LW)
    c.rect(330,1250,750,1340,CREME,r=14,w=4*SS); c.text(540,1295,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1820,"AU CAS OÙ…",70,fill=JAUNE,stroke=7)
    save(c,'salle_mariages.jpg')
def scene_bijoutier_loupe():
    c=Canvas(); c.grad(0,0,1080,1920,(80,50,90),(150,110,140))
    bijoutier(c,300,1500,2.2)
    bague(c,760,1520,0.8); loupe(c,720,1400,150)
    texte_bloc(c,"LE BIJOUTIER","EXAMINE LA BAGUE…",JAUNE,BLANC,90,66)
    save(c,'bijoutier_loupe.jpg')
def scene_gravure():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(110,80,40))
    c.glow(540,1450,380,(255,230,140),150)
    gravure_bague(c,540,1450,1.2)
    texte_bloc(c,"UNE GRAVURE :",None,JAUNE,BLANC,96)
    save(c,'gravure.jpg')
def scene_carnet_bijoutier():
    c=Canvas(); c.grad(0,0,1080,1920,(80,50,90),(150,110,140))
    carnet_moitie(c,540,1480,1.0)
    texte_bloc(c,"PAYÉE EN","DEUX FOIS !",JAUNE,BLANC,96,80)
    save(c,'carnet_bijoutier.jpg')
def scene_moitie_moitie():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    banquier_pyjama(c,250,1480,1.8); alphonse(c,830,1480,1.8,joues=False)
    bague(c,540,1650,0.6)
    c.text(250,1830,"MOITIÉ",56,fill=ROUGE,stroke=6); c.text(830,1830,"MOITIÉ",56,fill=ROUGE,stroke=6)
    texte_bloc(c,"LE BANQUIER…","ET ALPHONSE !",JAUNE,BLANC,90,80)
    save(c,'moitie_moitie.jpg')
def scene_jumeaux_bague():
    c=Canvas(); c.grad(0,0,1080,1920,(255,210,225),(240,150,180))
    banquier_pyjama(c,230,1500,1.6); alphonse(c,850,1500,1.6,joues=False)
    mireille(c,540,1420,1.7,couronne_='tete')
    bague(c,540,1780,0.4)
    texte_bloc(c,"MÊME BAGUE,","MÊME FILLE !",JAUNE,BLANC,96,80)
    save(c,'jumeaux_bague.jpg')
def scene_rougit_tricote():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    banquier_pyjama(c,260,1480,1.8)
    c.glow(260,1250,170,(255,60,60),170)
    alphonse(c,820,1480,1.8,joues=False)
    tricot(c,[(700,1700),(780,1760),(860,1700),(940,1760),(1020,1700)])
    c.text(260,1050,"ROUGE !",64,fill=ROUGE,stroke=7); c.text(820,1050,"CLIC CLIC",58,fill=JAUNE,stroke=7)
    save(c,'rougit_tricote.jpg')
def scene_mireille_sourit():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(255,180,200))
    c.glow(540,1400,380,(255,250,220),170)
    mireille(c,540,1430,2.6,couronne_='tete')
    for dx,dy in ((-330,-200),(330,-150),(-300,250),(320,280)): c.text(540+dx,1400+dy,"♥",80,fill=ROUGE,stroke=5)
    texte_bloc(c,"ELLE SOURIT.","1RE FOIS EN 50 ANS",JAUNE,BLANC,96,66)
    save(c,'mireille_sourit.jpg')
def scene_affiche_porte():
    c=Canvas(); salle_mariages(c)
    c.rect(290,1220,790,1920,(150,90,60),r=10,w=LW)
    affiche_mariage(c,540,1560,0.55,farine=False)
    texte_bloc(c,"CE MATIN,","UNE AFFICHE…",JAUNE,BLANC,96,80)
    save(c,'affiche_porte.jpg')
def scene_affiche_farine():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,70),(110,70,100))
    affiche_mariage(c,540,1420,0.9)
    c.text(540,1860,"DE LA FARINE !",60,fill=JAUNE,stroke=7)
    save(c,'affiche_farine.jpg')
def scene_question38():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI VA ÉPOUSER MIREILLE ?",50,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","… LE MAIRE ?!"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE LE 31 DÉCEMBRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question38.jpg')
def scene_cta38():
    c=Canvas(); salle_mairie(c); farine_sol(c,1700)
    J.maire(c,540,1680,260,'worried')
    texte_bloc(c,"CE SOIR :","ON ENQUÊTE SUR LA FARINE",JAUNE,BLANC,96,54)
    save(c,'cta38.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
