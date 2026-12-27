# Histoire 37 (27/12 soir) : L'ENQUÊTE DE LA FARINE. Affiche « Mariage le 31 décembre. Mireille et… » : police (souffler) vs
# gendarmes (brosser) se disputent le pinceau ; le maire souffle, farine dans le nez, ATCHOUM, le détecteur blindé sonne mais
# n'explose pas. Sous la farine : une seule lettre, un grand A. Farine SUCRÉE = farine spéciale gâteau de mariage de Max le
# boulanger (1 seul sac vendu, payé en bonbons roses) → Arsène (mains blanches) avoue avoir mis la farine, payé avec un billet
# neuf signé au stylo bleu → banque : le banquier écrit au stylo bleu malgré le décret ; badge : prénom AIMÉ (A comme Aimé).
# Mireille dans la salle des mariages : « Vous avez tous faux. Ce A, ce n'est pas un prénom. » et éteint la lumière.
# Vote : c'est qui le A de Mireille ? A Aimé le banquier / B Alphonse / C Arsène.
# usage: HABITANTS=N JOUR=38 PYTHONPATH=outils python3 draw_hist37.py SCENES_DIR/ [noms...]
# Réutilisables : affiche_lettre_a(), pinceau(), badge_nom(), billet_neuf(), nuage_farine(), bureau_banque().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour38 as J38
from draw_jour38 import *
OUTD=sys.argv[1]
for m in (J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_hist09 import max_boulanger
from draw_hist17 import sac_farine
from draw_hist19 import stylo_bleu
from draw_hist05 import bonbon
from draw_jour04 import bulle
from draw_jour08 import gendarme
from draw_hist07 import policier
from draw_jour28 import banquier
from draw_jour21 import arsene
from draw_jour18 import alphonse
from draw_hist14 import pyjama_perso
from draw_hist08 import salle_mariages
import draw2 as D2
HAB=int(os.environ.get('HABITANTS','352'))
FAR=(250,250,246)

# ---------- éléments ----------
def nuage_farine(c,x,y,s=1.0,seed=37,n=40):
    r=random.Random(seed)
    for _ in range(n):
        c.circ(x+r.uniform(-200,200)*s,y+r.uniform(-120,120)*s,r.uniform(20,55)*s,FAR,w=0)
def affiche_lettre_a(c,x,y,s=1.0):
    "Affiche du mariage, farine soufflée : il ne reste qu'un grand A."
    affiche_mariage(c,x,y,s,farine=False)
    c.rect(x-300*s,y+150*s,x+300*s,y+360*s,(255,250,240),w=0)
    c.text(x,y+250*s,"A",int(190*s),fill=STYLO,stroke=0)
    r=random.Random(5)
    for _ in range(14): c.circ(x+r.choice([-1,1])*r.uniform(150,300)*s,y+r.uniform(170,350)*s,r.uniform(10,26)*s,FAR,w=0)
def pinceau(c,x,y,s=1.0,ang=-30):
    a=math.radians(ang); dx,dy=230*s*math.cos(a),230*s*math.sin(a)
    c.line([(x-dx,y-dy),(x+dx*0.4,y+dy*0.4)],K,int(30*SS)); c.line([(x-dx,y-dy),(x+dx*0.4,y+dy*0.4)],(190,120,60),int(20*SS))
    bx,by=x+dx*0.4,y+dy*0.4
    c.poly([(bx-35*s,by-20*s),(bx+35*s,by-20*s),(bx+45*s+dx*0.35,by+dy*0.35+30*s),(bx-45*s+dx*0.35,by+dy*0.35+30*s)],(240,220,160),w=4*SS)
def badge_nom(c,x,y,nom,s=1.0):
    c.rect(x-330*s,y-170*s,x+330*s,y+170*s,(240,245,255),r=24,w=LW)
    c.rect(x-330*s,y-170*s,x+330*s,y-70*s,BLEU,r=24,w=LW)
    c.text(x,y-120*s,"BANQUE DE LA VILLE",int(40*s),fill=BLANC,stroke=0)
    c.text(x,y+50*s,nom,int(110*s),fill=ROUGE,stroke=0)
def billet_neuf(c,x,y,s=1.0,ang=0):
    c.rect(x-300*s,y-150*s,x+300*s,y+150*s,(170,225,170),r=14,w=LW)
    c.circ(x,y,90*s,(130,200,130),w=4*SS); c.text(x,y,"100",int(70*s),fill=(30,90,40),stroke=0)
    c.text(x-200*s,y-95*s,"100",int(40*s),fill=(30,90,40),stroke=0)
    c.text(x+170*s,y+95*s,"merci. A.",int(40*s),fill=STYLO,stroke=0)
def bureau_banque(c):
    c.grad(0,0,1080,1920,(25,30,60),(60,55,95))
    c.glow(540,1350,420,(255,235,170),140)
    c.rect(0,1640,1080,1920,(110,70,45),w=LW); c.rect(60,1600,1020,1660,(140,95,60),r=10,w=LW)
    c.rect(780,1380,860,1600,(60,60,70),w=4*SS); c.poly([(700,1380),(940,1380),(870,1300),(770,1300)],(255,220,120),w=4*SS)
def mains_blanches(c,x,y,s=1.0):
    for dx in (-90,90): c.circ(x+dx*s,y,48*s,FAR,w=4*SS)

# ---------- scènes ----------
def scene_hook_h37():
    c=Canvas(); noir(c)
    affiche_mariage(c,540,1480,0.8)
    nuage_farine(c,540,1720,0.9,n=25)
    texte_bloc(c,"SOUS CETTE FARINE…","LE NOM DU FUTUR MARI",JAUNE,BLANC,86,58)
    save(c,'hook_h37.jpg')
def scene_titre_h37():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,50),(90,60,100))
    c.text(540,1020,"HISTOIRE 37",80,fill=BLANC,stroke=8)
    sac_farine(c,540,1680,1.5)
    c.text(540,1830,"L'ENQUÊTE DE LA FARINE",66,fill=JAUNE,stroke=8)
    save(c,'titre_h37.jpg')
def scene_affiche_nuit():
    c=Canvas(); salle_mariages(c,lumiere=False)
    c.rect(290,1330,790,1920,(150,90,60),r=10,w=LW)
    affiche_mariage(c,540,1640,0.5)
    c.text(540,1255,"22 HEURES.",84,fill=JAUNE,stroke=8)
    save(c,'affiche_nuit.jpg')
def scene_pinceau_dispute():
    c=Canvas(); nuit_bleue(c)
    policier(c,230,1560,2.4); gendarme(c,850,1560,2.4)
    pinceau(c,540,1300,1.0,ang=0)
    c.text(230,1110,"ON SOUFFLE !",52,fill=JAUNE,stroke=6); c.text(850,1110,"ON BROSSE !",52,fill=JAUNE,stroke=6)
    c.rect(170,1800,910,1890,CREME,r=20,w=4*SS); c.text(540,1845,"UN SEUL PINCEAU…",52,fill=ROUGE,stroke=0)
    save(c,'pinceau_dispute.jpg')
def scene_souffle_nez():
    c=Canvas(); nuit_bleue(c)
    J.maire(c,330,1760,330,'worried')
    nuage_farine(c,600,1480,0.9,n=45)
    c.text(700,1080,"PFFFF…",100,fill=BLANC,stroke=8)
    save(c,'souffle_nez.jpg')
def scene_detecteur_tient():
    c=Canvas(); salle_mairie(c)
    detecteur_blinde(c,720,1880,0.68)
    J.maire(c,220,1760,250,'worried')
    c.text(540,1030,"ATCHOUM !",110,fill=ROUGE,stroke=9)
    c.rect(150,1800,930,1890,CREME,r=18,w=4*SS); c.text(540,1845,"IL SONNE… ET TIENT BON !",46,fill=VERT,stroke=0)
    save(c,'detecteur_tient.jpg')
def scene_lettre_a():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,70),(110,70,100))
    affiche_lettre_a(c,540,1420,0.9)
    c.text(540,1860,"UNE SEULE LETTRE !",60,fill=JAUNE,stroke=7)
    save(c,'lettre_a.jpg')
def scene_a_comme_qui():
    c=Canvas(); nuit_bleue(c)
    alphonse(c,250,1560,2.4); banquier(c,830,1560,2.4)
    c.text(540,1300,"A ?",160,fill=JAUNE,stroke=10)
    c.rect(560,1000,1060,1110,CREME,r=18,w=4*SS); c.text(810,1055,"SON PRÉNOM : ???",42,fill=ROUGE,stroke=0)
    c.text(250,1060,"ALPHONSE",56,fill=BLANC,stroke=6)
    save(c,'a_comme_qui.jpg')
def scene_gout_farine():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,220),(240,210,180))
    J.maire(c,540,1800,360,'worried')
    nuage_farine(c,540,1180,0.5,n=12)
    texte_bloc(c,"ELLE EST SUCRÉE !","PAS NORMALE…",ROUGE,BLANC,92,70)
    save(c,'gout_farine.jpg')
def scene_max_pyjama():
    c=Canvas(); c.grad(0,0,1080,1920,(20,24,60),(60,50,100))
    c.rect(140,1100,940,1920,(240,200,150),w=LW); c.rect(140,1040,940,1140,ROUGE,r=10,w=LW)
    c.text(540,1090,"BOULANGERIE",58,fill=BLANC,stroke=0)
    c.rect(330,1300,750,1920,(255,240,190),w=LW)
    pyjama_perso(c,540,1620,2.8,seed=12,col=(150,200,255),bonnet=None)
    c.text(540,1250,"MAX, EN PYJAMA",56,fill=BLEU,stroke=0)
    save(c,'max_pyjama.jpg')
def scene_sac_special():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,220),(245,215,170))
    max_boulanger(c,280,1620,2.6,furieux=False)
    sac_farine(c,780,1840,1.6)
    c.rect(620,1460,940,1540,ROSEP,r=12,w=4*SS); c.text(780,1500,"SPÉCIAL MARIAGE",34,fill=ROUGE,stroke=0)
    bulle(c,60,960,1020,1200,"« J'EN AI VENDU\nUN SEUL SAC. »",54,tail=(280,1300))
    save(c,'sac_special.jpg')
def scene_cahier_bonbons():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    c.rect(120,980,960,1840,(255,255,245),r=16,w=LW)
    for k in range(9): c.line([(160,1100+k*80),(920,1100+k*80)],(170,200,230),3*SS)
    c.text(540,1050,"CAHIER DE MAX",54,fill=ROUGE,stroke=0)
    c.text(540,1250,"1 SAC SPÉCIAL MARIAGE",48,fill=(40,40,60),stroke=0)
    c.text(540,1420,"PAYÉ EN :",48,fill=(90,90,110),stroke=0)
    for k in range(5): bonbon(c,260+k*140,1620,ROSE,1.4)
    save(c,'cahier_bonbons.jpg')
def scene_arsene_mains():
    c=Canvas(); nuit_bleue(c)
    c.rect(0,1100,1080,1920,(90,110,170),w=LW); c.rect(200,1040,880,1140,BLEU,r=10,w=LW)
    c.text(540,1090,"COMMISSARIAT",56,fill=BLANC,stroke=0)
    arsene(c,540,1620,3.0); mains_blanches(c,540,1760,0.9)
    c.text(540,1250,"ARSÈNE !",110,fill=JAUNE,stroke=9)
    save(c,'arsene_mains.jpg')
def scene_arsene_aveu():
    c=Canvas(); nuit_bleue(c)
    arsene(c,300,1600,2.8); mains_blanches(c,300,1720,0.8)
    nuage_farine(c,800,1760,0.6,n=15)
    bulle(c,60,960,1020,1260,"« C'EST MOI…\nMAIS ON M'A PAYÉ ! »",56,tail=(300,1370))
    save(c,'arsene_aveu.jpg')
def scene_billet_bleu():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    billet_neuf(c,540,1380,1.3,0)
    stylo_bleu(c,780,1720,-25,1.1)
    texte_bloc(c,"UN BILLET TOUT NEUF","SIGNÉ AU STYLO BLEU",JAUNE,BLANC,74,58)
    save(c,'billet_bleu.jpg')
def scene_banque_lumiere():
    c=Canvas(); D2.sky(c,(15,20,50),(50,45,90),1920)
    c.rect(140,1080,940,1920,(200,200,215),w=LW)
    c.poly([(100,1080),(980,1080),(540,900)],(170,170,190),w=LW)
    c.rect(270,1110,810,1190,OR2,r=8,w=4*SS); c.text(540,1150,"BANQUE",54,fill=K,stroke=0)
    for x in (260,820): c.rect(x-40,1200,x+40,1920,(225,225,235),w=4*SS)
    c.glow(540,1450,200,(255,230,140),200); c.rect(420,1330,660,1560,(255,225,120),r=10,w=LW)
    c.text(540,1760,"UNE LUMIÈRE…",80,fill=JAUNE,stroke=8)
    save(c,'banque_lumiere.jpg')
def scene_banquier_stylo():
    c=Canvas(); bureau_banque(c)
    banquier(c,380,1560,2.6)
    stylo_bleu(c,700,1560,-35,1.0)
    c.rect(560,1520,980,1600,(255,255,245),r=6,w=3*SS)
    texte_bloc(c,"IL ÉCRIT…","AU STYLO BLEU !",ROUGE,BLANC,90,70)
    save(c,'banquier_stylo.jpg')
def scene_badge_aime():
    c=Canvas(); bureau_banque(c)
    badge_nom(c,540,1400,"AIMÉ",1.2)
    texte_bloc(c,"SON PRÉNOM :",None,JAUNE,BLANC,92)
    save(c,'badge_aime.jpg')
def scene_aime_rouge():
    c=Canvas(); c.grad(0,0,1080,1920,(255,200,180),(240,130,110))
    banquier(c,540,1600,3.2)
    c.d.ellipse(P(450,1540,510,1575),fill=(255,110,110)); c.d.ellipse(P(570,1540,630,1575),fill=(255,110,110))
    texte_bloc(c,"A COMME AIMÉ…",None,JAUNE,BLANC,100)
    save(c,'aime_rouge.jpg')
def scene_mireille_salle():
    c=Canvas(); salle_mariages(c)
    mireille(c,540,1560,2.6,couronne_='tete')
    for dx in (-330,330): c.text(540+dx,1300,"♥",110,fill=ROSEP,stroke=6)
    c.rect(150,1790,930,1890,CREME,r=18,w=4*SS); c.text(540,1840,"MIREILLE M'ATTEND…",52,fill=ROUGE,stroke=0)
    save(c,'mireille_salle.jpg')
def scene_lumiere_eteinte():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,12),(20,18,35))
    for dx in (-60,60): c.circ(540+dx,1450,26,BLANC,w=0); c.circ(540+dx,1455,12,K,w=0)
    bulle(c,60,980,1020,1260,"« CE A, CE N'EST\nPAS UN PRÉNOM. »",56,col=ROSE,tail=(540,1380))
    c.text(540,1780,"CLIC.",110,fill=(120,120,150),stroke=6)
    save(c,'lumiere_eteinte.jpg')
def scene_question_h37():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"C'EST QUI, LE A DE MIREILLE ?",44,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","ARSÈNE"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE LE 31 DÉCEMBRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question_h37.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
