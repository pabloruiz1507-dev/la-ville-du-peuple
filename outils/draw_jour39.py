# Jour 39 (28/12) : Mireille explique : « Ce A n'est pas un prénom, c'est une SIGNATURE » : tous les mots au stylo bleu sont signés A
# (montre, billet d'Arsène, « Pour le futur maire »). Elle épousera celui qui lui écrit depuis 50 ans… personne ne sait qui.
# Caisse 4 380 + 3 520 = 7 900. Construit : BUREAU D'EXPERT EN ÉCRITURE 1 200, GÂTEAU DE MARIAGE chez Max 800, FLEURS 500 → RESTE 5 400 €.
# Test d'écriture « Je t'aime » au stylo bleu sur la place : Aimé écrit tout petit « à 5 % », Alphonse tricote en laine,
# Arsène écrit au bonbon rose (ça colle), police/gendarmes se disputent le stylo. Aucune écriture ne correspond…
# sauf celle du MAIRE : exactement la même. Vote : qui imite mon écriture ? A Aimé / B Alphonse / C moi, somnambule ?!
# usage: HABITANTS=N JOUR=39 PYTHONPATH=outils python3 draw_jour39.py SCENES_DIR/ [noms...]
# Réutilisables : feuille_ecrite(), expert(), bouquet(), loupe_compare(), bureau_expert().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist37 as H37
from draw_hist37 import *
OUTD=sys.argv[1]
for m in (H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_ep02 import person
from draw_hist33 import gateau_couronne
from draw_histoires import loupe
from draw_jour16 import montre_or
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4380
DEP=[("Bureau d'expert en écriture",1200),("Gâteau de mariage",800),("Fleurs",500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
LAINE=(230,80,90)

# ---------- éléments ----------
def expert(c,x,y,s=1.0):
    "Expert en écriture (personnage seed 77)."
    person(c,x,y,s,seed=77)
def feuille_ecrite(c,x,y,txt,s=1.0,col=STYLO,ang=0,titre=None,size=52):
    c.rect(x-260*s,y-170*s,x+260*s,y+170*s,(255,255,248),r=8,w=LW)
    for k in range(4): c.line([(x-230*s,y-90*s+k*70*s),(x+230*s,y-90*s+k*70*s)],(185,210,235),int(2*SS))
    if titre: c.text(x,y-130*s,titre,int(30*s),fill=(120,120,140),stroke=0)
    c.text(x,y+10*s,txt,int(size*s),fill=col,stroke=0)
def bouquet(c,x,y,s=1.0):
    for dx in (-30,0,30): c.line([(x,y+160*s),(x+dx*2*s,y)],(60,140,60),int(8*SS))
    r=random.Random(9)
    for k in range(9):
        px,py=x+r.uniform(-110,110)*s,y+r.uniform(-90,30)*s
        col=r.choice([ROUGE,ROSEP,JAUNE,BLANC,(255,140,200)])
        for a in range(0,360,72):
            ra=math.radians(a); c.circ(px+math.cos(ra)*22*s,py+math.sin(ra)*22*s,18*s,col,w=int(3*SS))
        c.circ(px,py,12*s,JAUNE,w=int(2*SS))
    c.poly([(x-70*s,y+80*s),(x+70*s,y+80*s),(x+30*s,y+200*s),(x-30*s,y+200*s)],(255,230,240),w=int(4*SS))
def bureau_expert(c):
    c.grad(0,0,1080,1920,(235,225,200),(200,180,150))
    for x in range(60,1080,200): c.rect(x,940,x+120,1160,(150,100,70),r=6,w=4*SS)
    c.rect(0,1660,1080,1920,(120,80,50),w=LW); c.rect(40,1620,1040,1680,(150,105,70),r=10,w=LW)
def loupe_compare(c,y=1380):
    feuille_ecrite(c,280,y,"Pour le futur maire.",0.95,size=36,titre="LE MOT")
    feuille_ecrite(c,800,y,"Pour le futur maire.",0.95,size=36,titre="LE MAIRE")
    c.text(540,y,"=",120,fill=ROUGE,stroke=8)

# ---------- scènes ----------
def scene_hook39():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,230),(240,160,190))
    mireille(c,320,1560,2.2,couronne_='tete')
    stylo_bleu(c,800,1500,-30,1.6)
    for dx,dy in ((-240,-330),(260,-360),(330,120)): c.text(540+dx,1400+dy,"♥",80,fill=ROUGE,stroke=5)
    texte_bloc(c,"MIREILLE VA ÉPOUSER…","L'HOMME AU STYLO BLEU",JAUNE,BLANC,74,58)
    save(c,'hook39.jpg')
def scene_jour39():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 39",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"28 DÉCEMBRE",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour39.jpg')
def scene_mireille_noir():
    c=Canvas(); c.grad(0,0,1080,1920,(8,8,18),(28,24,45))
    for dx in (-60,60): c.circ(540+dx,1500,26,BLANC,w=0); c.circ(540+dx,1505,12,K,w=0)
    c.circ(300,1560,22,BLANC,w=0); c.circ(380,1560,22,BLANC,w=0)
    texte_bloc(c,"HIER SOIR,","DANS LE NOIR…",JAUNE,BLANC,96,80)
    save(c,'mireille_noir.jpg')
def scene_signature_a():
    c=Canvas(); salle_mariages(c)
    mireille(c,300,1600,2.0,couronne_='tete')
    c.rect(560,1250,1020,1700,(255,255,248),r=10,w=LW)
    c.text(790,1475,"A.",200,fill=STYLO,stroke=0)
    bulle(c,40,960,1040,1200,"« CE N'EST PAS UN PRÉNOM.\nC'EST UNE SIGNATURE. »",44,col=ROSE,tail=(300,1330))
    save(c,'signature_a.jpg')
def scene_mots_bleus():
    c=Canvas(); c.grad(0,0,1080,1920,(215,225,250),(160,180,230))
    montre_or(c,250,1250,0.8,glow=False)
    billet_neuf(c,760,1260,0.8,-8)
    mot_poche(c,540,1640,1.4)
    c.text(540,1830,"TOUT EST SIGNÉ « A. »",64,fill=JAUNE,stroke=7)
    save(c,'mots_bleus.jpg')
def scene_mireille_epouse():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(255,180,200))
    c.glow(540,1450,380,(255,250,220),160)
    mireille(c,540,1560,2.5,couronne_='tete')
    bulle(c,40,960,1040,1220,"« CELUI QUI M'ÉCRIT DEPUIS\n50 ANS, JE L'ÉPOUSE. »",46,col=ROSE,tail=(540,1340))
    save(c,'mireille_epouse.jpg')
def scene_personne_sait():
    c=Canvas(); nuit_bleue(c)
    c.d.ellipse(P(340,1200,740,1700),fill=(20,20,35)); c.circ(540,1150,150,(20,20,35),w=0)
    c.text(540,1180,"?",220,fill=JAUNE,stroke=10)
    texte_bloc(c,"PROBLÈME :","PERSONNE NE SAIT QUI !",ROUGE,BLANC,96,62)
    save(c,'personne_sait.jpg')
def scene_caisse39():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 38",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse39.jpg')
def _gros(c,titre,val,name):
    c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,titre,90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(val),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    c.rect(240,1620,840,1720,CREME,r=16,w=4*SS); c.text(540,1670,f"{HAB} HABITANTS",54,fill=BLEU,stroke=0)
    coins(c,200,1840,5); coins(c,880,1840,5)
    save(c,name)
def scene_total39(): _gros(Canvas(),"TOTAL",TOT,'total39.jpg')
def scene_reste39(): _gros(Canvas(),"IL RESTE",RESTE,'reste39.jpg')
def scene_expert_bureau():
    c=Canvas(); bureau_expert(c)
    expert(c,330,1600,2.4)
    loupe(c,780,1450,150)
    c.rect(120,1210,960,1300,ROUGE,r=14,w=4*SS); c.text(540,1255,"EXPERT EN ÉCRITURE",54,fill=BLANC,stroke=0)
    c.rect(330,1080,750,1170,CREME,r=14,w=4*SS); c.text(540,1125,"1 200 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'expert_bureau.jpg')
def scene_gateau39():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,220),(245,215,170))
    c.rect(140,1100,940,1190,ROUGE,r=12,w=LW); c.text(540,1145,"BOULANGERIE DE MAX",54,fill=BLANC,stroke=0)
    gateau_couronne(c,540,1820,1.2,nom="MIREILLE + ?")
    c.rect(330,980,750,1070,CREME,r=14,w=4*SS); c.text(540,1025,"800 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'gateau39.jpg')
def scene_fleurs39():
    c=Canvas(); salle_mariages(c)
    bouquet(c,260,1450,1.3); bouquet(c,820,1450,1.3); bouquet(c,540,1600,1.6)
    c.rect(330,1780,750,1870,CREME,r=14,w=4*SS); c.text(540,1825,"500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'fleurs39.jpg')
def scene_test_place():
    c=from_bg(OUTD+'village.jpg'); neige(c,20,3)
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"GRAND TEST D'ÉCRITURE",58,stroke=6)
    banquier(c,200,1650,1.5); alphonse(c,420,1650,1.5,joues=False); arsene(c,640,1650,1.5); expert(c,870,1650,1.5)
    feuille_ecrite(c,540,1270,"Je t'aime",0.8)
    save(c,'test_place.jpg')
def scene_aime_ecrit():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    banquier(c,250,1650,2.3)
    feuille_ecrite(c,720,1420,"je t'aime, à 5 %",1.0,size=34,titre="AIMÉ")
    stylo_bleu(c,880,1600,-30,0.9)
    texte_bloc(c,"AIMÉ ÉCRIT","TOUT PETIT…",JAUNE,BLANC,96,80)
    save(c,'aime_ecrit.jpg')
def scene_alphonse_laine():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,280,1650,2.3,joues=False)
    c.rect(520,1260,1000,1580,(255,250,240),r=14,w=LW)
    c.text(760,1420,"JE T'AIME",90,fill=LAINE,stroke=6)
    tricot(c,[(560,1660),(660,1720),(760,1660),(860,1720),(960,1660)],col=LAINE)
    pelote(c,780,1830,1.0,col=LAINE)
    texte_bloc(c,"ALPHONSE","TRICOTE « JE T'AIME »",JAUNE,BLANC,96,62)
    save(c,'alphonse_laine.jpg')
def scene_arsene_bonbon():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,260,1650,2.3)
    feuille_ecrite(c,740,1400,"je t'aime",0.95,col=ROSE,titre="ARSÈNE")
    for k in range(4): bonbon(c,620+k*90,1640,ROSE,1.0)
    c.text(760,1800,"ÇA COLLE !",80,fill=JAUNE,stroke=8)
    texte_bloc(c,"ARSÈNE ÉCRIT","AU BONBON ROSE",JAUNE,BLANC,96,72)
    save(c,'arsene_bonbon.jpg')
def scene_stylo_dispute():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,260,1600,2.2); gendarme(c,820,1600,2.2)
    stylo_bleu(c,540,1380,0,1.4)
    c.text(540,1250,"À MOI !",70,fill=ROUGE,stroke=7)
    texte_bloc(c,"ILS SE DISPUTENT","LE STYLO",JAUNE,BLANC,90,80)
    save(c,'stylo_dispute.jpg')
def scene_compare_mot():
    c=Canvas(); bureau_expert(c)
    mot_poche(c,540,1200,1.2)
    feuille_ecrite(c,260,1500,"je t'aime, à 5 %",0.6,size=34)
    feuille_ecrite(c,540,1500,"JE T'AIME",0.6,col=LAINE,size=44)
    feuille_ecrite(c,820,1500,"je t'aime",0.6,col=ROSE)
    for x in (260,540,820): c.text(x,1500,"X",200,fill=ROUGE,stroke=8)
    texte_bloc(c,"AUCUNE ÉCRITURE","NE CORRESPOND",JAUNE,BLANC,90,74)
    save(c,'compare_mot.jpg')
def scene_stylo_maire():
    c=Canvas(); bureau_expert(c)
    expert(c,280,1650,2.3)
    J.maire(c,800,1700,250,'worried')
    stylo_bleu(c,540,1450,-20,1.1)
    bulle(c,40,960,1040,1180,"« À VOUS,\nMONSIEUR LE MAIRE. »",52,tail=(280,1300))
    save(c,'stylo_maire.jpg')
def scene_expert_blanc():
    c=Canvas(); c.grad(0,0,1080,1920,(235,235,240),(200,200,215))
    expert(c,540,1720,3.0)
    c.text(540,1180,"…",160,fill=K,stroke=0)
    texte_bloc(c,"IL COMPARE…","IL DEVIENT TOUT BLANC",JAUNE,BLANC,96,62)
    save(c,'expert_blanc.jpg')
def scene_meme_ecriture():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    loupe_compare(c,1420)
    c.text(540,1700,"EXACTEMENT",100,fill=JAUNE,stroke=9); c.text(540,1830,"LA MÊME !",100,fill=JAUNE,stroke=9)
    texte_bloc(c,"MÊME ÉCRITURE",None,ROUGE,BLANC,100)
    save(c,'meme_ecriture.jpg')
def scene_maire_moi():
    c=Canvas(); salle_mairie(c)
    J.maire(c,540,1720,320,'worried')
    stylo_bleu(c,860,1500,-40,1.0)
    texte_bloc(c,"JE N'AI JAMAIS","ÉCRIT ÇA !… SI ?",JAUNE,BLANC,96,80)
    save(c,'maire_moi.jpg')
def scene_question39():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI IMITE MON ÉCRITURE ?",50,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","MOI, SOMNAMBULE ?!"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE LE 31 DÉCEMBRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question39.jpg')
def scene_cta39():
    c=Canvas(); nuit_mairie(c) if 'nuit_mairie' in globals() else nuit_bleue(c)
    J.maire(c,540,1700,260,'worried')
    c.text(540,1230,"Z z z…",90,fill=BLANC,stroke=7)
    texte_bloc(c,"CE SOIR :","SUIS-JE SOMNAMBULE ?",JAUNE,BLANC,96,62)
    save(c,'cta39.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
