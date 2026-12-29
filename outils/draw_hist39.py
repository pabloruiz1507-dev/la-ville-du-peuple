# Histoire 39 (29/12 soir) : LE BONBON QUI COLLE. Toute la ville à l'école autour du registre 1976 ; couteau à beurre de Max collé ;
# lance à incendie d'Anton → le bonbon fond… dessous un 2e bonbon rose (« Double couche », Arsène) ; Arsène lèche → « Monsieur A… nonyme ».
# Police fouille : Aimé a acheté 12 cravates bleues, Alphonse en tricote une en cellule, les gendarmes en ont acheté 13 pour embrouiller.
# 22h Alphonse (encore « sorti faire pipi ») apporte une lettre : morceau découpé de la photo = ARRIÈRE de la tête du maître (cheveux),
# au dos au stylo bleu : « Le 31, à midi. Ne soyez pas en retard, comme en 76. A. » Vote : qui est Monsieur Anonyme ? A Aimé / B Alphonse / C inconnu.
# usage: HABITANTS=N JOUR=40 PYTHONPATH=outils python3 draw_hist39.py SCENES_DIR/ [noms...]
# Réutilisables : bonbon(), couteau_beurre(), lance_incendie(), pompier(), dos_tete(), cravates_tas().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour40 as J40
from draw_jour40 import *
OUTD=sys.argv[1]
for m in (J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_hist09 import max_boulanger
from draw_hist07 import policier
from draw_jour08 import gendarme
from draw_histoires import loupe
from draw_jour04 import bulle
from draw_hist23 import tricot
from draw_hist25 import pelote
from draw_hist19 import stylo_bleu
from draw_ep02 import person
EAU=(120,200,255)

# ---------- éléments ----------
def bonbon(c,x,y,r=50,fondu=False):
    if fondu:
        c.d.ellipse(P(x-r*1.6,y-r*0.6,x+r*1.6,y+r*0.6),fill=(255,170,215),outline=K,width=int(3*SS))
        for k in (-1,0,1): c.rect(x+k*r*0.8-8,y,x+k*r*0.8+8,y+r*(1.2+0.4*k*k),(255,170,215),r=8,w=2*SS)
    c.circ(x,y,r,ROSE,w=4*SS); c.circ(x-r*0.3,y-r*0.3,r*0.28,(255,205,232),w=0)
def couteau_beurre(c,x,y,s=1.0,ang=-30):
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a)
    def R(px,py): return (x+(px*ca-py*sa)*s,y+(px*sa+py*ca)*s)
    c.poly([R(0,-18),R(220,-22),R(250,0),R(220,22),R(0,18)],(215,220,230),w=4*SS)
    c.poly([R(-170,-24),R(0,-24),R(0,24),R(-170,24)],(150,95,55),w=4*SS)
def pompier(c,x,y,s=1.0):
    "Anton le pompier : casque rouge."
    person(c,x,y,s,seed=77)
    c.d.chord(P(x-44*s,y-50*s,x+44*s,y+10*s),180,360,fill=(225,45,40),outline=K,width=int(4*SS))
    c.rect(x-52*s,y-12*s,x+52*s,y+2*s,(225,45,40),r=4,w=3*SS); c.circ(x,y-30*s,9*s,JAUNE,w=2*SS)
def lance_incendie(c,x0,y0,x1,y1,jet=True):
    c.line([(x0,y0),(x1,y1)],(200,40,40),int(26*SS)); c.line([(x0,y0),(x1,y1)],K,int(3*SS))
    c.circ(x1,y1,26,(200,200,210),w=4*SS)
    if jet:
        r=random.Random(9); dx,dy=x1-x0,y1-y0; n=math.hypot(dx,dy); ux,uy=dx/n,dy/n
        for k in range(14):
            L=r.uniform(150,330); sp=r.uniform(-0.25,0.25)
            ex,ey=x1+(ux-uy*sp)*L,y1+(uy+ux*sp)*L
            c.line([(x1,y1),(ex,ey)],EAU,int(r.uniform(6,12)*SS))
def dos_tete(c,x,y,s=1.0):
    "Morceau de photo découpé en rond : l'arrière d'une tête (cheveux gris)."
    c.circ(x,y,150*s,(240,225,195),w=LW)
    c.circ(x,y+10*s,110*s,(205,180,140),w=0)
    c.circ(x,y,80*s,(150,145,150),w=4*SS)
    for k in range(9):
        a=math.radians(200+k*16); c.line([(x,y-10*s),(x+math.cos(a)*78*s,y+math.sin(a)*78*s)],(110,105,115),int(3*SS))
    c.d.ellipse(P(x-92*s,y-14*s,x-70*s,y+20*s),fill=(250,220,185),outline=K,width=int(3*SS))
    c.d.ellipse(P(x+70*s,y-14*s,x+92*s,y+20*s),fill=(250,220,185),outline=K,width=int(3*SS))
def cravates_tas(c,x,y,n,s=0.55,seed=1):
    r=random.Random(seed)
    for k in range(n): cravate(c,x+r.uniform(-200,200),y+r.uniform(-120,120),s,col=CRAV,ang=r.uniform(-40,40))

def max_toque(c,x,y,s=1.0):
    "Max le boulanger : toque blanche."
    person(c,x,y,s,seed=12)
    c.rect(x-34*s,y-52*s,x+34*s,y-24*s,BLANC,r=6,w=3*SS)
    for dx in (-22,0,22): c.circ(x+dx*s,y-62*s,20*s,BLANC,w=3*SS)
def _salle_ecole(c,tableau=True):
    c.grad(0,0,1080,1920,(250,230,190),(225,190,140))
    if tableau: c.rect(130,980,950,1300,(40,80,60),r=10,w=LW)
    if tableau: c.text(540,1140,"1976",90,fill=BLANC,stroke=0)
    c.rect(0,1700,1080,1920,(150,105,70),w=LW)

# ---------- scènes ----------
def scene_hook_h39():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,235),(235,140,190))
    bonbon(c,540,1500,190,fondu=True); bonbon(c,540,1500,110)
    texte_bloc(c,"SOUS LE BONBON…","UN AUTRE BONBON",JAUNE,BLANC,88,70)
    save(c,'hook_h39.jpg')
def scene_titre_h39():
    c=Canvas(); nuit_bleue(c)
    c.text(540,1060,"HISTOIRE 39",80,fill=BLANC,stroke=8)
    bonbon(c,540,1450,150)
    c.text(540,1780,"LE BONBON QUI COLLE",66,fill=JAUNE,stroke=8)
    save(c,'titre_h39.jpg')
def scene_ecole_nuit():
    c=Canvas(); c.grad(0,0,1080,1920,(25,30,75),(70,60,120)); neige(c,20,3)
    ecole_facade(c,540,1640,0.9)
    for i,x in enumerate((120,250,830,960)): person(c,x,1760,1.2,seed=300+i)
    c.text(540,1860,"20H : TOUTE LA VILLE",58,fill=JAUNE,stroke=7)
    save(c,'ecole_nuit.jpg')
def scene_registre_bonbon():
    c=Canvas(); _salle_ecole(c)
    registre_ecole(c,540,1520,0.95,bonbon_=True); loupe(c,840,1640,100)
    c.text(540,1860,"LE NOM EST LÀ-DESSOUS",56,fill=JAUNE,stroke=7)
    save(c,'registre_bonbon.jpg')
def scene_couteau_colle():
    c=Canvas(); _salle_ecole(c)
    max_toque(c,260,1560,2.3)
    bonbon(c,700,1560,90); couteau_beurre(c,700,1470,1.0,-75)
    c.text(700,1360,"COLLÉ !",84,fill=ROUGE,stroke=8)
    save(c,'couteau_colle.jpg')
def scene_lance_incendie():
    c=Canvas(); _salle_ecole(c)
    pompier(c,220,1520,2.0)
    lance_incendie(c,300,1680,560,1560)
    bonbon(c,900,1600,70)
    c.text(700,1400,"PSCHHH !",100,fill=EAU,stroke=9)
    save(c,'lance_incendie.jpg')
def scene_deux_bonbons():
    c=Canvas(); _salle_ecole(c,False)
    registre_ecole(c,540,1520,0.95,bonbon_=False)
    bonbon(c,825,1640,70,fondu=True); bonbon(c,825,1640,48)
    texte_bloc(c,"UN 2E","BONBON ROSE !",JAUNE,ROSE,100,86)
    save(c,'deux_bonbons.jpg')
def scene_arsene_double():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,300,1640,2.3); bonbon(c,780,1520,90); bonbon(c,780,1520,55)
    bulle(c,40,960,1040,1180,"« DOUBLE COUCHE.\nMA SPÉCIALITÉ. »",50,col=ROSE,tail=(300,1300))
    save(c,'arsene_double.jpg')
def scene_arsene_leche():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,540,1560,2.6)
    c.d.ellipse(P(540-22,1560+34*1,540+22,1560+100),fill=(240,90,120),outline=K,width=int(4*SS))
    bonbon(c,540,1700,55)
    c.text(240,1250,"SLURP",90,fill=ROSE,stroke=8); c.text(840,1350,"SLURP",80,fill=ROSE,stroke=8)
    texte_bloc(c,"IL LÈCHE","LE BONBON",JAUNE,BLANC,100,80)
    save(c,'arsene_leche.jpg')
def scene_trois_minutes():
    c=Canvas(); nuit_bleue(c)
    c.circ(540,1400,260,CREME,w=LW)
    for h in range(12):
        a=math.radians(h*30); c.line([(540+math.cos(a)*220,1400+math.sin(a)*220),(540+math.cos(a)*245,1400+math.sin(a)*245)],K,5*SS)
    c.line([(540,1400),(540,1210)],K,8*SS); c.line([(540,1400),(660,1460)],ROUGE,6*SS)
    c.text(540,1780,"3 MINUTES PLUS TARD…",62,fill=JAUNE,stroke=7)
    save(c,'trois_minutes.jpg')
def scene_nom_anonyme():
    c=Canvas(); _salle_ecole(c)
    c.rect(90,1350,990,1700,(250,245,225),r=14,w=LW)
    c.text(540,1430,"Le maître :",50,fill=(70,70,90),stroke=0)
    c.text(540,1580,"M. Anonyme",100,fill=STYLO,stroke=0)
    c.text(540,1830,"« MONSIEUR A… NONYME »",58,fill=JAUNE,stroke=7)
    save(c,'nom_anonyme.jpg')
def scene_anonyme_choc():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    photo_classe(c,540,1450,1.0,trou=True)
    c.text(540,1830,"IL SIGNAIT ANONYME ?!",64,fill=JAUNE,stroke=8)
    save(c,'anonyme_choc.jpg')
def scene_police_fouille():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,300,1600,2.1); loupe(c,720,1450,130)
    c.rect(560,1620,1040,1900,(255,240,220),r=14,w=LW); c.text(800,1700,"BOUTIQUES",54,fill=ROUGE,stroke=0)
    texte_bloc(c,"LA POLICE","FOUILLE LA VILLE",JAUNE,BLANC,100,72)
    save(c,'police_fouille.jpg')
def scene_aime_cravates():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    banquier(c,270,1620,2.1); cravates_tas(c,760,1550,12,0.5,seed=12)
    texte_bloc(c,"AIMÉ :","12 CRAVATES BLEUES",CRAV,BLANC,100,70)
    save(c,'aime_cravates.jpg')
def scene_alphonse_cravate():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,540,1560,2.3,joues=False)
    tricot(c,[(330,1820),(450,1860),(570,1820),(690,1860)],col=CRAV)
    cravate(c,850,1720,0.55,col=CRAV); pelote(c,180,1830,1.0,col=CRAV)
    from draw_jour18 import cellule_barreaux
    texte_bloc(c,"EN CELLULE,","IL TRICOTE UNE CRAVATE",JAUNE,BLANC,92,60)
    save(c,'alphonse_cravate.jpg')
def scene_gendarmes_cravates():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    gendarme(c,250,1600,2.0); gendarme(c,830,1600,2.0,seed=58)
    cravates_tas(c,540,1700,13,0.45,seed=13)
    texte_bloc(c,"GENDARMES :","13 CRAVATES !",JAUNE,BLANC,96,96)
    save(c,'gendarmes_cravates.jpg')
def scene_alphonse_lettre():
    c=Canvas(); c.grad(0,0,1080,1920,(25,30,75),(70,60,120))
    c.rect(560,980,1000,1720,(150,100,70),r=10,w=LW); c.circ(620,1380,18,JAUNE,w=3*SS)
    alphonse(c,780,1560,2.1,joues=False); sac_facteur(c,330,1650,1.2)
    c.text(300,1200,"22H",100,fill=JAUNE,stroke=8)
    c.text(540,1870,"ENCORE SORTI FAIRE PIPI",54,fill=BLANC,stroke=6)
    save(c,'alphonse_lettre.jpg')
def scene_lettre_maire():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,300,1620,2.1,joues=False); enveloppe(c,780,1500,1.3,-8)
    bulle(c,40,960,1040,1160,"« UNE LETTRE POUR VOUS,\nMONSIEUR LE MAIRE. »",44,tail=(300,1280))
    save(c,'lettre_maire.jpg')
def scene_morceau_photo():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    enveloppe(c,330,1700,1.0,-12)
    c.circ(700,1400,150,(240,225,195),w=LW); c.circ(700,1400,62,(250,220,185),w=4*SS)
    c.text(700,1400,"?",110,fill=K,stroke=0)
    texte_bloc(c,"LE VISAGE","DU MAÎTRE !",JAUNE,BLANC,100,90)
    save(c,'morceau_photo.jpg')
def scene_arriere_tete():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    dos_tete(c,540,1420,1.6)
    c.text(540,1800,"L'ARRIÈRE DE SA TÊTE…",64,fill=JAUNE,stroke=8)
    save(c,'arriere_tete.jpg')
def scene_dos_photo():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    mot_bleu(c,80,1030,1000,1650,["Le 31, à midi.","Ne soyez pas","en retard,","comme en 76.","Signé : A."],62)
    stylo_bleu(c,900,1750,35,1.0)
    save(c,'dos_photo.jpg')
def scene_toujours_retard():
    c=Canvas(); nuit_bleue(c)
    cahier_ecole(c,120,980,960,1560,modele=True,note=False)
    c.text(540,1680,"TOUJOURS EN RETARD",72,fill=ROUGE,stroke=8)
    c.text(540,1820,"C'ÉTAIT MON MAÎTRE",66,fill=JAUNE,stroke=8)
    save(c,'toujours_retard.jpg')
def scene_question_h39():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST MONSIEUR ANONYME ?",46,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","UN INCONNU"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE DANS 2 JOURS",46,fill=BLEU,stroke=0)
    c.text(540,1850,"UNE LETTRE EN COMMENTAIRE",50,fill=BLANC,stroke=6)
    save(c,'question_h39.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
