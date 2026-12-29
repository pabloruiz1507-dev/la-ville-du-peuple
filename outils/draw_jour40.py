# Jour 40 (29/12) : Alphonse avoue : la manche en laine c'était lui, mais il n'écrit rien : facteur depuis 50 ans, il porte les mots d'un ami (nom secret).
# Caisse 5 400 + 3 520 = 8 920. Construit : ÉCOLE (ancienne école du maire + archives) 2 000, PISTE DE DANSE 1 200, INVITATIONS 300 → RESTE 5 420 €.
# Registre 1976, classe de CP du maire : photo de classe, le visage du maître découpé aux ciseaux ; « Monsieur A… », suite cachée par un bonbon rose
# collé par Arsène (payé avec un billet signé A) ; impossible à décoller (police, gendarmes avec les dents).
# Mireille : « Vous le verrez le 31, à la mairie. Il portera une cravate bleue. » Le maître de la photo porte une cravate bleue… comme Aimé.
# Vote : qui est le maître A ? A Aimé / B un inconnu / C Alphonse a menti. Histoire 39 = on décolle le bonbon.
# usage: HABITANTS=N JOUR=40 PYTHONPATH=outils python3 draw_jour40.py SCENES_DIR/ [noms...]
# Réutilisables : ecole_facade(), photo_classe(), registre_ecole(), piste_danse(), sac_facteur(), invitation().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist38 as H38
from draw_hist38 import *
OUTD=sys.argv[1]
for m in (H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour09 import cravate
from draw_hist29 import ciseaux
from draw_hist06 import enveloppe
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5400
DEP=[("École + archives",2000),("Piste de danse",1200),("Invitations",300)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
CRAV=(40,90,210)

# ---------- éléments ----------
def ecole_facade(c,x=540,base=1700,s=1.0):
    "Vieille école de village : toit, cloche, horloge, panneau ÉCOLE."
    c.rect(x-380*s,base-520*s,x+380*s,base,(245,215,170),w=LW)
    c.poly([(x-430*s,base-520*s),(x+430*s,base-520*s),(x,base-760*s)],(190,70,60),w=LW)
    c.rect(x-50*s,base-860*s,x+50*s,base-740*s,(245,215,170),w=5*SS); c.circ(x,base-790*s,26*s,JAUNE,w=4*SS)
    for dx in (-260,260):
        c.rect(x+dx*s-80*s,base-430*s,x+dx*s+80*s,base-250*s,(170,215,255),w=5*SS)
        c.line([(x+dx*s,base-430*s),(x+dx*s,base-250*s)],K,4*SS)
    c.rect(x-90*s,base-260*s,x+90*s,base,(140,90,60),r=10,w=LW)
    c.rect(x-200*s,base-500*s,x+200*s,base-420*s,CREME,r=10,w=4*SS)
    c.text(x,base-460*s,"ÉCOLE",int(60*s),fill=ROUGE,stroke=0)
def photo_classe(c,x,y,s=1.0,trou=True,cravate_bleue=True):
    "Photo de classe 1976 sépia : enfants, petit maire avec écharpe, maître au visage découpé."
    c.rect(x-420*s,y-300*s,x+420*s,y+300*s,(240,225,195),r=8,w=LW)
    c.rect(x-380*s,y-260*s,x+380*s,y+220*s,(205,180,140),w=4*SS)
    r=random.Random(76)
    for k in range(6):
        px=x-320*s+k*95*s; py=y+40*s
        c.circ(px,py,34*s,(250,220,185),w=3*SS); c.rect(px-38*s,py+34*s,px+38*s,py+170*s,r.choice([(170,120,90),(150,110,130),(120,140,110)]),r=12,w=3*SS)
    # petit maire avec écharpe tricolore
    mx=x-320*s+2*95*s
    c.line([(mx-38*s,y+80*s),(mx+38*s,y+180*s)],BLEU,int(10*SS*s)); c.line([(mx-38*s,y+95*s),(mx+38*s,y+195*s)],ROUGE,int(8*SS*s))
    # maître debout à droite
    tx=x+300*s
    c.rect(tx-60*s,y-90*s,tx+60*s,y+200*s,(90,80,90),r=20,w=4*SS)
    if cravate_bleue: c.poly([(tx-14*s,y-80*s),(tx+14*s,y-80*s),(tx+22*s,y+60*s),(tx,y+90*s),(tx-22*s,y+60*s)],CRAV,w=3*SS)
    if trou: c.circ(tx,y-160*s,62*s,(25,25,35),w=4*SS)
    else: c.circ(tx,y-160*s,62*s,(250,220,185),w=4*SS)
    c.text(x,y+262*s,"CP 1976",int(36*s),fill=(90,70,50),stroke=0)
def registre_ecole(c,x,y,s=1.0,bonbon_=True):
    c.rect(x-420*s,y-260*s,x+420*s,y+260*s,(250,245,225),r=10,w=LW)
    c.line([(x,y-260*s),(x,y+260*s)],K,4*SS)
    c.text(x-210*s,y-190*s,"REGISTRE",int(44*s),fill=ROUGE,stroke=0); c.text(x-210*s,y-120*s,"1976",int(60*s),fill=STYLO,stroke=0)
    for k in range(5): c.line([(x+40*s,y-170*s+k*70*s),(x+380*s,y-170*s+k*70*s)],(185,210,235),int(2*SS))
    c.text(x+210*s,y+40*s,"Le maître :",int(36*s),fill=(70,70,90),stroke=0)
    c.text(x+150*s,y+130*s,"M. A",int(50*s),fill=STYLO,stroke=0)
    if bonbon_:
        c.circ(x+300*s,y+130*s,52*s,ROSE,w=4*SS); c.circ(x+285*s,y+115*s,14*s,(255,200,230),w=0)
def piste_danse(c,y=1500):
    for i in range(6):
        for j in range(4):
            col=[(255,90,160),(90,200,255),(255,220,80),(140,230,120)][(i+j)%4]
            c.poly([(140+i*135+j*-25,y-200+j*100),(275+i*135+j*-25,y-200+j*100),(250+i*135+(j+1)*-25,y-100+j*100),(115+i*135+(j+1)*-25,y-100+j*100)],col,w=3*SS)
    c.circ(540,1030,90,(200,200,215),w=LW)
    for a in range(0,360,30):
        t=math.radians(a); c.line([(540+math.cos(t)*100,1030+math.sin(t)*100),(540+math.cos(t)*240,1030+math.sin(t)*240)],(255,250,200),5*SS)
def sac_facteur(c,x,y,s=1.0):
    c.rect(x-130*s,y-100*s,x+130*s,y+120*s,(170,110,60),r=24,w=LW)
    c.rect(x-130*s,y-100*s,x+130*s,y-20*s,(140,90,50),r=20,w=5*SS)
    c.text(x,y+40*s,"POSTE",int(46*s),fill=JAUNE,stroke=4)
def invitation(c,x,y,s=1.0,ang=0):
    enveloppe(c,x,y,s,ang)

# ---------- scènes ----------
def scene_hook40():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,210),(235,140,150))
    alphonse(c,330,1650,2.3,joues=False); main_laine(c,800,1450,1.2)
    texte_bloc(c,"LA MANCHE EN LAINE","A AVOUÉ…",JAUNE,BLANC,74,96)
    save(c,'hook40.jpg')
def scene_jour40():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 40",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"29 DÉCEMBRE",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour40.jpg')
def scene_alphonse_porte():
    c=Canvas(); salle_mairie(c)
    c.rect(560,980,1000,1720,(150,100,70),r=10,w=LW); c.circ(620,1380,18,JAUNE,w=3*SS)
    alphonse(c,780,1700,2.2,joues=False)
    c.text(300,1200,"TOC TOC",90,fill=JAUNE,stroke=8)
    save(c,'alphonse_porte.jpg')
def scene_alphonse_aveu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,540,1700,2.6,joues=False)
    bulle(c,40,960,1040,1200,"« C'ÉTAIT MOI, À LA FENÊTRE.\nMAIS JE N'ÉCRIS RIEN. »",44,tail=(540,1330))
    save(c,'alphonse_aveu.jpg')
def scene_alphonse_facteur():
    c=Canvas(); c.grad(0,0,1080,1920,(215,230,255),(170,195,240))
    alphonse(c,320,1680,2.3,joues=False); sac_facteur(c,770,1560,1.3)
    for k,(ex,ey,a) in enumerate([(700,1250,-15),(860,1330,12),(760,1400,-5)]): enveloppe(c,ex,ey,0.6,a)
    texte_bloc(c,"FACTEUR","DEPUIS 50 ANS",JAUNE,BLANC,100,80)
    save(c,'alphonse_facteur.jpg')
def scene_alphonse_tricote():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,540,1650,2.4,joues=False)
    tricot(c,[(300,1780),(420,1840),(540,1780),(660,1840),(780,1780)],col=LAINE)
    pelote(c,880,1830,1.0,col=LAINE)
    texte_bloc(c,"QUEL AMI ?","IL REFUSE DE DIRE",ROUGE,BLANC,100,70)
    save(c,'alphonse_tricote.jpg')
def scene_caisse40():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 39",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse40.jpg')
def scene_total40(): J39._gros(Canvas(),"TOTAL",TOT,'total40.jpg')
def scene_reste40(): J39._gros(Canvas(),"IL RESTE",RESTE,'reste40.jpg')
def _prix(c,txt,y=1830):
    c.rect(300,y-50,780,y+50,CREME,r=14,w=4*SS); c.text(540,y,txt,52,fill=ROUGE,stroke=0)
def scene_ecole40():
    c=Canvas(); c.grad(0,0,1080,1920,(190,225,255),(240,240,255)); neige(c,15,2)
    ecole_facade(c,540,1720,1.0); _prix(c,"2 000 EUROS",1820)
    save(c,'ecole40.jpg')
def scene_piste40():
    c=Canvas(); salle_mariages(c)
    piste_danse(c,1560); _prix(c,"1 200 EUROS",1850)
    save(c,'piste40.jpg')
def scene_invitations40():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,240),(250,200,215))
    r=random.Random(40)
    for k in range(9): enveloppe(c,r.uniform(180,900),r.uniform(1050,1650),0.8,r.uniform(-25,25))
    c.text(540,1700,"MARIAGE 31/12",76,fill=ROUGE,stroke=7); _prix(c,"300 EUROS",1840)
    save(c,'invitations40.jpg')
def scene_registre40():
    c=Canvas(); bureau_expert(c)
    registre_ecole(c,540,1380,1.0,bonbon_=False)
    texte_bloc(c,"CLASSE DE CP","1976",JAUNE,BLANC,96,110)
    save(c,'registre40.jpg')
def scene_photo_classe():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    photo_classe(c,540,1420,1.15,trou=False)
    c.d.ellipse(P(530,1440,1000,1800),fill=None)  # (aucun)
    c.text(300,1830,"MOI, 6 ANS",60,fill=JAUNE,stroke=6)
    texte_bloc(c,"LA PHOTO","DE CLASSE !",JAUNE,BLANC,100,90)
    save(c,'photo_classe.jpg')
def scene_maitre_decoupe():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    photo_classe(c,540,1420,1.15,trou=True); ciseaux(c,880,1110,1.2)
    texte_bloc(c,"LE MAÎTRE…","VISAGE DÉCOUPÉ !",ROUGE,BLANC,100,74)
    save(c,'maitre_decoupe.jpg')
def scene_nom_maitre():
    c=Canvas(); bureau_expert(c)
    registre_ecole(c,540,1400,1.0,bonbon_=False)
    c.text(540,1830,"« MONSIEUR A… »",80,fill=JAUNE,stroke=8)
    save(c,'nom_maitre.jpg')
def scene_bonbon_nom():
    c=Canvas(); bureau_expert(c)
    registre_ecole(c,540,1400,1.0,bonbon_=True)
    loupe(c,840,1530,110)
    texte_bloc(c,"CACHÉ PAR","UN BONBON ROSE",JAUNE,ROSE,96,80)
    save(c,'bonbon_nom.jpg')
def scene_arsene_paye():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,300,1680,2.3); billet_neuf(c,780,1500,1.0,-10)
    bulle(c,40,960,1040,1200,"« ON M'A PAYÉ POUR LE COLLER.\nAVEC UN BILLET SIGNÉ A. »",42,col=ROSE,tail=(300,1330))
    save(c,'arsene_paye.jpg')
def scene_tire_bonbon():
    c=Canvas(); bureau_expert(c)
    registre_ecole(c,540,1500,0.9,bonbon_=True)
    J.maire(c,540,1250,220,'worried')
    c.text(540,1850,"IL NE BOUGE PAS !",76,fill=JAUNE,stroke=8)
    save(c,'tire_bonbon.jpg')
def scene_gendarmes_dents():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    gendarme(c,330,1650,2.2); policier(c,780,1650,2.0)
    c.circ(540,1560,48,ROSE,w=4*SS)
    c.text(560,1430,"CROC !",90,fill=ROUGE,stroke=8)
    texte_bloc(c,"ÇA COLLE","ENCORE PLUS !",JAUNE,BLANC,100,90)
    save(c,'gendarmes_dents.jpg')
def scene_mireille_porte():
    c=Canvas(); bureau_expert(c)
    c.rect(600,980,1000,1660,(150,100,70),r=10,w=LW)
    mireille(c,760,1640,2.0,couronne_='tete')
    bulle(c,40,960,580,1260,"« NE CHERCHEZ\nPLUS, MONSIEUR\nLE MAIRE. »",40,col=ROSE,tail=(640,1300))
    save(c,'mireille_porte.jpg')
def scene_cravate_bleue():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(255,180,200))
    mireille(c,300,1660,2.2,couronne_='tete'); cravate(c,790,1150,1.0,col=CRAV)
    bulle(c,40,960,1040,1120,"« LE 31, IL PORTERA UNE CRAVATE BLEUE. »",38,col=ROSE,tail=(300,1300))
    save(c,'cravate_bleue.jpg')
def scene_cravate_photo():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    photo_classe(c,330,1350,0.6,trou=True)
    banquier(c,800,1650,2.0); cravate(c,800,1370,0.45,col=CRAV)
    c.text(540,1830,"COMME AIMÉ ?!",90,fill=JAUNE,stroke=8)
    texte_bloc(c,"CRAVATE BLEUE",None,CRAV,BLANC,100)
    save(c,'cravate_photo.jpg')
def scene_question40():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE MAÎTRE A ?",56,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","UN INCONNU","ALPHONSE A MENTI ?!"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE DANS 2 JOURS",46,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question40.jpg')
def scene_cta40():
    c=Canvas(); nuit_bleue(c)
    J.maire(c,540,1700,260,'worried')
    c.circ(830,1350,70,ROSE,w=5*SS)
    texte_bloc(c,"CE SOIR :","ON DÉCOLLE LE BONBON",JAUNE,BLANC,96,60)
    save(c,'cta40.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
