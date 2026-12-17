# Jour 28 (17/12) : pas de commentaires → test du POIVRE sur les 3 suspects (banquier, Madame A, Arsène) : tout le monde éternue.
# Bottes 46 du chalet : bourrées de papier journal = LE JOURNAL du banquier, découpé (lettres manquantes). Arsène chausse du 39.
# Caisse 3 760 + 3 520 = 7 280. Construit : DISTRIBUTEUR DE MOUCHOIRS à compteur 400, CAMÉRA sur le manège 600, CABINET DU MÉDECIN 2 500
# → RESTE 3 780 €. 1er patient : Arsène, allergie aux bonbons roses (police et gendarmes se disputent l'ordonnance).
# À midi le compteur affiche 112 ; les mouchoirs sales forment une ligne jusqu'au manège ; sur le 4e cheval (vide) une lettre en
# lettres de journal : « Plus que 7 jours. Le chef ne s'enrhume jamais pour rien. » Vote : qui est le chef ? A banquier / B Madame A / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour28.py SCENES_DIR/ [noms...]
# Réutilisables : poivrier(), distributeur_mouchoirs(), cabinet_medecin(), medecin(), botte46(), lettre_journal(), ordonnance().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon, agent
from draw_jour04 import bulle
from draw_hist05 import bonbon
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire, fond_mairie_nuit
import draw_hist17; draw_hist17.OUTD=OUTD
import draw_jour17; draw_jour17.OUTD=OUTD
from draw_jour17 import camera_surveillance
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import mouchoir, journal
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import maman
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import manege
import draw_hist26; draw_hist26.OUTD=OUTD
from draw_hist26 import boite_mouchoirs, masque_tete
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=3760
DEP=[("Distributeur de mouchoirs",400),("Caméra du manège",600),("Cabinet du médecin",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55); VERT=(40,150,70)

# ---------- éléments ----------
def banquier(c,x,y,s=1.0): person(c,x,y,s,seed=40)
def poivrier(c,x,y,s=1.0):
    "Poivrier en bois avec nuage de poivre."
    c.rect(x-50*s,y-120*s,x+50*s,y+130*s,BOIS,r=int(30*s),w=LW)
    c.d.ellipse(P(x-60*s,y-180*s,x+60*s,y-90*s),fill=(120,75,40),outline=K,width=LW)
    c.circ(x,y-195*s,22*s,(120,75,40),w=3*SS)
    rnd=random.Random(int(x+y))
    for k in range(30): c.circ(x+rnd.uniform(-130,130)*s,y-260*s-rnd.uniform(0,160)*s,rnd.uniform(3,8)*s,(60,50,40),w=0)
def botte46(c,x,y,s=1.0,papier=True):
    "Botte noire de Père Noël taille 46, avec papier journal qui dépasse."
    if papier:
        for k in range(3): c.poly([(x-60*s+k*40*s,y-300*s),(x-20*s+k*40*s,y-380*s),(x+10*s+k*40*s,y-290*s)],(245,245,235),w=3*SS)
    c.rect(x-70*s,y-310*s,x+70*s,y,K,r=int(14*s),w=0)
    c.d.rounded_rectangle(P(x-80*s,y-40*s,x+190*s,y+50*s),radius=int(40*s*SS),fill=K)
    c.rect(x-80*s,y-330*s,x+80*s,y-280*s,BLANC,r=14,w=3*SS)
    c.rect(x+20*s,y-200*s,x+130*s,y-120*s,CREME,r=10,w=3*SS); c.text(x+75*s,y-160*s,"46",int(50*s),fill=ROUGE,stroke=0)
def journal_trous(c,x,y,s=1.0):
    "Journal du banquier avec des lettres découpées (trous)."
    c.rect(x-300*s,y-220*s,x+300*s,y+220*s,(245,245,235),r=6,w=LW); c.line([(x,y-220*s),(x,y+220*s)],(180,180,170),4*SS)
    c.text(x,y-170*s,"LE JOURNAL DU BANQUIER",int(38*s),fill=(40,40,60),stroke=0)
    for k in range(6):
        for sx in (-1,1): c.line([(x+sx*270*s,y-100*s+k*50*s),(x+sx*30*s,y-100*s+k*50*s)],(150,150,150),5*SS)
    for (dx,dy,l) in [(-200,-80,"P"),(-90,20,"S"),(120,-60,"J"),(200,70,"C"),(-160,130,"7"),(60,140,"E")]:
        c.rect(x+dx*s-35*s,y+dy*s-40*s,x+dx*s+35*s,y+dy*s+40*s,(60,45,40),r=4,w=3*SS)
def distributeur_mouchoirs(c,x,base,s=1.0,compte=0):
    "Distributeur de mouchoirs sur pied, avec compteur rouge."
    c.rect(x-18*s,base-420*s,x+18*s,base,(90,95,110),r=6,w=4*SS)
    c.rect(x-170*s,base-820*s,x+170*s,base-400*s,(130,200,255),r=int(30*s),w=LW)
    c.rect(x-130*s,base-790*s,x+130*s,base-680*s,K,r=12,w=3*SS)
    c.text(x,base-735*s,f"{compte:03d}",int(80*s),fill=(255,70,60),stroke=0)
    c.text(x,base-620*s,"MOUCHOIRS",int(40*s),fill=BLANC,stroke=4)
    c.d.ellipse(P(x-70*s,base-500*s,x+70*s,base-450*s),fill=(60,100,160),outline=K,width=int(4*SS))
    c.poly([(x-30*s,base-480*s),(x+30*s,base-480*s),(x+20*s,base-560*s),(x-35*s,base-545*s)],BLANC,w=3*SS)
def cabinet_medecin(c,x,base,s=1.0):
    "Cabinet du médecin : maison blanche, croix verte."
    w=520*s; h=480*s
    c.shadow((x-w/2+16,base-h+16,x+w/2+16,base+16),100,12)
    c.rect(x-w/2,base-h,x+w/2,base,(245,250,255),r=10,w=LW)
    c.poly([(x-w/2-40*s,base-h),(x,base-h-200*s),(x+w/2+40*s,base-h)],(120,200,150),w=LW)
    c.rect(x-40*s,base-h-150*s,x+40*s,base-h-10*s,VERT,r=4,w=0); c.rect(x-80*s,base-h-115*s,x+80*s,base-h-45*s,VERT,r=4,w=0)
    c.rect(x-60*s,base-200*s,x+60*s,base,(110,180,220),r=8,w=4*SS)
    for dx in (-170,170): c.rect(x+dx*s-60*s,base-380*s,x+dx*s+60*s,base-270*s,(190,230,255),r=8,w=4*SS)
    c.rect(x-180*s,base-260*s,x+180*s,base-210*s,BLANC,r=8,w=3*SS); c.text(x,base-235*s,"MÉDECIN",int(38*s),fill=VERT,stroke=0)
def medecin(c,x,y,s=1.0):
    "Médecin : blouse blanche + stéthoscope."
    person(c,x,y,s,seed=91)
    c.poly([(x-55*s,y+45*s),(x+55*s,y+45*s),(x+65*s,y+190*s),(x-65*s,y+190*s)],BLANC,w=4*SS)
    c.d.arc(P(x-35*s,y+40*s,x+35*s,y+120*s),0,180,fill=K,width=int(5*SS)); c.circ(x+28*s,y+125*s,12*s,(180,180,190),w=3*SS)
def ordonnance(c,x,y,s=1.0,ang=0):
    c.rect(x-150*s,y-200*s,x+150*s,y+200*s,BLANC,r=6,w=4*SS)
    c.text(x,y-150*s,"ORDONNANCE",int(34*s),fill=VERT,stroke=0)
    for k in range(4): c.line([(x-110*s,y-80*s+k*55*s),(x+110*s,y-80*s+k*55*s)],(150,150,200),4*SS)
def lettre_journal(c,x0,y0,x1,y1,lignes,size=56):
    "Lettre anonyme en lettres découpées dans le journal."
    c.rect(x0,y0,x1,y1,CREME,r=8,w=LW); rnd=random.Random(28)
    cols=[(255,255,255),(255,240,150),(220,235,255),(255,215,225),(230,230,230)]
    lh=(y1-y0)/(len(lignes)+1)
    for i,l in enumerate(lignes):
        y=y0+lh*(i+1); n=len(l); cw=min(size*0.78,(x1-x0-60)/max(n,1)); x=(x0+x1)/2-cw*(n-1)/2
        for ch in l:
            if ch!=' ':
                c.rect(x-cw*0.46,y-size*0.55,x+cw*0.46,y+size*0.55,rnd.choice(cols),r=2,w=2*SS)
                c.text(x,y+rnd.uniform(-4,4),ch,int(size*rnd.uniform(0.75,0.95)),fill=K if rnd.random()<0.6 else ROUGE,stroke=0)
            x+=cw
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def matin_neige(c):
    c.grad(0,0,1080,1920,(190,220,255),(235,240,255)); c.rect(0,1720,1080,1920,(240,245,255),w=5*SS)
SUSPECTS=[(banquier,"BANQUIER"),(maman,"MADAME A"),(arsene,"ARSÈNE")]

# ---------- scènes ----------
def scene_poivre_hook():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,200),(240,190,140))
    for k,(f,nom) in enumerate(SUSPECTS):
        x=190+k*350; f(c,x,1480,1.6)
        c.rect(x-150,1760,x+150,1840,BLANC,r=16,w=4*SS); c.text(x,1800,nom,40,fill=(40,40,60),stroke=0)
    poivrier(c,540,1240,0.9)
    tampon(c,540,1030,"TEST DU POIVRE",ROUGE,-6,80)
    save(c,'poivre_hook.jpg')
def scene_jour28():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 28",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LE TEST DU POIVRE",50,fill=BLEU,stroke=0)
    save(c,'jour28.jpg')
def scene_objectif():
    c=Canvas(); matin_neige(c); neige(c,30,3)
    c.text(540,1060,f"{HAB} HABITANTS",80,fill=BLEU,stroke=8)
    c.rect(110,1180,970,1330,ROUGE,r=24,w=LW); c.text(540,1255,"MISSION : TROUVER LE CHEF",48,stroke=5)
    masque_tete(c,540,1620,440,'banquier'); c.text(540,1620,"?",260,fill=JAUNE,stroke=12)
    save(c,'objectif.jpg')
def scene_test_poivre():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    poivrier(c,540,1560,1.8)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"LE CHEF ÉTERNUE TOUT LE TEMPS",44,fill=ROUGE,stroke=0)
    c.text(540,1850,"ALORS… POIVRE !",72,fill=ROUGE,stroke=7)
    save(c,'test_poivre.jpg')
def scene_trois_atchoum():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,180),(240,160,120))
    rnd=random.Random(9)
    for k,(f,nom) in enumerate(SUSPECTS):
        x=190+k*350; f(c,x,1500,1.6)
        c.text(x,1200+k*40,"ATCHOUM !",58,fill=JAUNE,stroke=7)
        for j in range(8): c.circ(x+rnd.uniform(-90,90),1330+rnd.uniform(-40,40),rnd.uniform(5,12),(200,230,255),w=0)
        c.rect(x-150,1760,x+150,1840,BLANC,r=16,w=4*SS); c.text(x,1800,nom,40,fill=(40,40,60),stroke=0)
    c.text(540,1030,"TOUT LE MONDE !",70,fill=ROUGE,stroke=8)
    save(c,'trois_atchoum.jpg')
def scene_mauvaise_idee():
    c=Canvas(); c.grad(0,0,1080,1920,(200,200,210),(150,150,170))
    rnd=random.Random(4)
    for k in range(120): c.circ(rnd.uniform(0,1080),rnd.uniform(960,1920),rnd.uniform(3,9),(70,60,50),w=0)
    poivrier(c,540,1550,1.3)
    tampon(c,540,1150,"MAUVAISE IDÉE",ROUGE,-8,84)
    save(c,'mauvaise_idee.jpg')
def scene_bottes46():
    c=Canvas(); c.grad(0,0,1080,1920,(120,75,45),(85,50,30))
    botte46(c,330,1780,1.4); botte46(c,760,1780,1.4)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"LES BOTTES DU CHALET",54,fill=ROUGE,stroke=0)
    c.text(540,1180,"TAILLE 46",80,fill=JAUNE,stroke=8)
    save(c,'bottes46.jpg')
def scene_papier_journal():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    arsene(c,250,1450,2.0); c.text(250,1800,"39",90,fill=BLEU,stroke=8)
    botte46(c,700,1800,1.3,papier=True)
    bulle(c,420,980,1050,1260,"DU PAPIER\nJOURNAL DEDANS !",48,tail=(700,1300))
    save(c,'papier_journal.jpg')
def scene_journal_trous():
    c=Canvas(); c.grad(0,0,1080,1920,(235,225,210),(200,180,150))
    journal_trous(c,540,1450,1.5)
    tampon(c,540,1830,"DES LETTRES DÉCOUPÉES",ROUGE,-5,58)
    c.text(540,1030,"LE JOURNAL DU BANQUIER",54,fill=BLEU,stroke=6)
    save(c,'journal_trous.jpg')
def scene_caisse28():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 27",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse28.jpg')
def scene_distributeur():
    c=Canvas(); matin_neige(c); neige(c,25,8)
    distributeur_mouchoirs(c,540,1860,0.85,compte=0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"MOUCHOIRS",58,fill=BLEU,stroke=7)
    save(c,'distributeur.jpg')
def scene_camera_manege():
    c=Canvas(); matin_neige(c); neige(c,30,7)
    manege(c,600,1860,0.95); camera_surveillance(c,150,1250,1.2,0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"CAMÉRA",68,fill=ROUGE,stroke=7)
    save(c,'camera_manege.jpg')
def scene_medecin():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    cabinet_medecin(c,600,1800,1.2); medecin(c,170,1500,1.5)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"MÉDECIN",68,fill=VERT,stroke=7)
    save(c,'medecin.jpg')
def scene_reste28():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste28.jpg')
def scene_arsene_allergie():
    c=Canvas(); c.grad(0,0,1080,1920,(230,250,240),(190,230,210))
    medecin(c,800,1450,1.8); arsene(c,280,1450,1.8)
    for k in range(5): bonbon(c,180+k*60,1780,ROSE,0.8)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"DIAGNOSTIC :",56,fill=VERT,stroke=0)
    tampon(c,540,1190,"ALLERGIE AUX BONBONS ROSES",ROUGE,-4,46)
    save(c,'arsene_allergie.jpg')
def scene_ordonnance():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(150,170,210))
    agent(c,220,1500,1.7,sleep=False); agent(c,860,1500,1.7,gendarme=True,sleep=False)
    ordonnance(c,540,1350,0.9)
    c.text(220,1850,"POLICE",56,fill=BLEU,stroke=6); c.text(860,1850,"GENDARMES",56,fill=BLEU,stroke=6)
    c.text(540,1030,"C'EST À NOUS !",70,fill=ROUGE,stroke=8)
    save(c,'ordonnance.jpg')
def scene_compteur112():
    c=Canvas(); matin_neige(c); neige(c,25,11)
    distributeur_mouchoirs(c,540,1860,0.85,compte=112)
    tampon(c,540,1040,"À MIDI : 112 !",ROUGE,-6,84)
    save(c,'compteur112.jpg')
def scene_ligne_mouchoirs():
    c=Canvas(); matin_neige(c)
    manege(c,820,1760,0.6)
    for k in range(14):
        t=k/13; mouchoir(c,80+t*620,1860-t*120+math.sin(k)*15,0.45)
    c.text(540,1040,"UNE LIGNE DE MOUCHOIRS…",56,fill=BLEU,stroke=6)
    c.text(540,1140,"JUSQU'AU MANÈGE",56,fill=ROUGE,stroke=6)
    save(c,'ligne_mouchoirs.jpg')
def scene_cheval4():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,70),(100,60,130))
    manege(c,540,1880,1.0); c.glow(840,1600,140,(255,240,150),170)
    c.rect(780,1560,900,1640,CREME,r=6,w=4*SS); c.line([(780,1560),(840,1605),(900,1560)],K,4*SS)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"SUR LE 4E CHEVAL…",58,fill=ROUGE,stroke=0)
    save(c,'cheval4.jpg')
def scene_lettre_decoupee():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    lettre_journal(c,70,1000,1010,1780,["PLUS QUE","7 JOURS","LE CHEF NE","S'ENRHUME","JAMAIS","POUR RIEN"],60)
    c.text(540,1860,"SIGNÉ : LE CHEF",50,fill=JAUNE,stroke=6)
    save(c,'lettre_decoupee.jpg')
def scene_question28():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 7 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question28.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
