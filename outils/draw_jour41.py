# Jour 41 (30/12) : VEILLE DU MARIAGE. Répétition dans la salle des mariages : 26 cravates bleues (12 Aimé, 1 Alphonse, 13 gendarmes).
# Caisse 5 420 + 3 520 = 8 940. Construit : HORLOGE GÉANTE sur la mairie 1 500 (« ne soyez pas en retard »), BANQUET 1 200, ARCHE DE FLEURS 800 → RESTE 5 440 €.
# Indice : maître aux cheveux gris. Aimé = cheveux bruns, mais boîte de teinture « Châtain naturel » dans sa poubelle ; Alphonse : bonnet en laine… dessous un 2e bonnet.
# Mireille répète à côté d'une CHAISE VIDE, donne une enveloppe scellée (nom du marié) à ouvrir le 31 à midi pile, au dos « Pour mon élève. Signé : A. »
# Minuit : la nouvelle horloge s'arrête sur 11h59. Vote : qui est le marié ? A Aimé / B Alphonse / C un inconnu.
# usage: HABITANTS=N JOUR=41 PYTHONPATH=outils python3 draw_jour41.py SCENES_DIR/ [noms...]
# Réutilisables : bonnet_laine(), teinture(), poubelle(), arche_fleurs(), banquet(), enveloppe_scellee(), mairie_horloge().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist39 as H39
from draw_hist39 import *
OUTD=sys.argv[1]
for m in (H39,J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_hist09 import horloge
from draw_jour10 import chaise
from draw_jour36 import table_noel, coeur
from draw_jour39 import bouquet
from draw_hist08 import salle_mariages
import draw2
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5420
DEP=[("Horloge géante",1500),("Banquet",1200),("Arche de fleurs",800)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
GRIS=(160,158,165); BRUNC=(110,70,40)

# ---------- éléments ----------
def bonnet_laine(c,x,y,s=1.0,col=LAINE):
    "Bonnet en laine avec pompon, posé en haut d'une tête (y = haut du crâne)."
    c.d.chord(P(x-62*s,y-60*s,x+62*s,y+50*s),180,360,fill=col,outline=K,width=int(4*SS))
    c.rect(x-66*s,y-10*s,x+66*s,y+14*s,col,r=6,w=4*SS)
    for k in range(-2,3): c.line([(x+k*24*s,y-50*s),(x+k*24*s,y-12*s)],K,int(2*SS))
    c.circ(x,y-66*s,20*s,col,w=4*SS)
def teinture(c,x,y,s=1.0):
    "Boîte de teinture « CHÂTAIN NATUREL »."
    c.rect(x-140*s,y-200*s,x+140*s,y+200*s,(250,240,225),r=14,w=LW)
    c.circ(x,y-70*s,80*s,BRUNC,w=4*SS)
    c.text(x,y+60*s,"CHÂTAIN",int(48*s),fill=BRUNC,stroke=0); c.text(x,y+120*s,"NATUREL",int(44*s),fill=BRUNC,stroke=0)
def poubelle(c,x,base,s=1.0):
    c.poly([(x-150*s,base-330*s),(x+150*s,base-330*s),(x+120*s,base),(x-120*s,base)],(120,130,140),w=LW)
    c.rect(x-170*s,base-370*s,x+170*s,base-330*s,(100,110,120),r=10,w=LW)
    for dx in (-60,0,60): c.line([(x+dx*s,base-300*s),(x+dx*0.8*s,base-30*s)],K,int(3*SS))
def arche_fleurs(c,x=540,base=1750,s=1.0):
    r=random.Random(41)
    c.d.arc(P(x-330*s,base-900*s,x+330*s,base-240*s),180,360,fill=(80,150,70),width=int(30*SS))
    for dx in (-330,330): c.line([(x+dx*s,base-570*s),(x+dx*s,base)],(80,150,70),int(30*SS))
    for k in range(26):
        a=math.radians(180+k*180/25); fx,fy=x+math.cos(a)*330*s,base-570*s+math.sin(a)*330*s
        c.circ(fx,fy,r.uniform(22,32)*s,r.choice([ROSE,BLANC,ROUGE,JAUNE]),w=3*SS)
    for dx in (-330,330):
        for k in range(6): c.circ(x+dx*s+r.uniform(-12,12),base-520*s+k*90*s,24*s,r.choice([ROSE,BLANC,ROUGE]),w=3*SS)
def banquet(c,y=1560):
    table_noel(c,y)
    r=random.Random(5)
    for k in range(5): c.circ(170+k*185,y-50,30,r.choice([(240,170,60),(200,90,60),(250,220,120)]),w=3*SS)
def enveloppe_scellee(c,x,y,s=1.0,ang=0):
    enveloppe(c,x,y,s,ang); c.circ(x,y+10*s,46*s,(190,20,40),w=4*SS); c.text(x,y+10*s,"A",int(50*s),fill=JAUNE,stroke=0)
def mairie_horloge(c,x=540,base=1780,s=1.0,h=12,m=0):
    draw2.mairie(c,x,base,s)
    horloge(c,x,base-760*s,int(120*s),h,m)

# ---------- scènes ----------
def scene_hook41():
    c=Canvas(); salle_mariages(c)
    cravates_tas(c,540,1420,26,0.42,seed=41)
    texte_bloc(c,"DEMAIN, LE MARIAGE…","26 CRAVATES BLEUES",JAUNE,BLANC,70,74)
    save(c,'hook41.jpg')
def scene_jour41():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 41",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"30 DÉCEMBRE",50,fill=STYLO,stroke=0)
    sapin_noel(c,150,1900,0.5); sapin_noel(c,930,1900,0.5)
    save(c,'jour41.jpg')
def scene_repetition41():
    c=Canvas(); salle_mariages(c)
    mireille(c,330,1700,1.8,couronne_='tete'); max_toque(c,760,1700,1.6)
    c.text(540,1860,"RÉPÉTITION GÉNÉRALE",66,fill=JAUNE,stroke=7)
    save(c,'repetition41.jpg')
def scene_cravates26():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    cravates_tas(c,540,1450,26,0.5,seed=26)
    texte_bloc(c,"26 HOMMES EN","CRAVATE BLEUE",JAUNE,CRAV,100,96)
    save(c,'cravates26.jpg')
def scene_cravates_liste():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    for i,(nom,n) in enumerate([("AIMÉ",12),("ALPHONSE",1),("GENDARMES",13)]):
        y=1120+i*230; c.rect(90,y-90,990,y+90,BLANC,r=24,w=5*SS)
        c.text(380,y,nom,64,fill=(40,40,60),stroke=0); cravate(c,770,y-20,0.22,col=CRAV); c.text(880,y,str(n),70,fill=ROUGE,stroke=0)
    c.text(540,1850,"12 + 1 + 13 = 26",70,fill=JAUNE,stroke=7)
    save(c,'cravates_liste.jpg')
def scene_marie_inconnu():
    c=Canvas(); salle_mariages(c)
    for k,x in enumerate((220,430,650,860)):
        person(c,x,1640,1.3,seed=60+k); cravate(c,x,1720,0.3,col=CRAV)
    c.text(540,1350,"???",160,fill=JAUNE,stroke=10)
    c.text(540,1870,"QUI EST LE MARIÉ ?!",72,fill=BLANC,stroke=7)
    save(c,'marie_inconnu.jpg')
def scene_caisse41():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 40",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse41.jpg')
def scene_total41(): J39._gros(Canvas(),"TOTAL",TOT,'total41.jpg')
def scene_reste41(): J39._gros(Canvas(),"IL RESTE",RESTE,'reste41.jpg')
def _prix(c,txt,y=1830):
    c.rect(300,y-50,780,y+50,CREME,r=14,w=4*SS); c.text(540,y,txt,52,fill=ROUGE,stroke=0)
def scene_horloge41():
    c=Canvas(); c.grad(0,0,1080,1920,(190,225,255),(240,240,255))
    horloge(c,540,1330,260,12,0)
    c.text(540,1680,"HORLOGE GÉANTE",76,fill=ROUGE,stroke=7); _prix(c,"1 500 EUROS",1830)
    save(c,'horloge41.jpg')
def scene_banquet41():
    c=Canvas(); salle_fetes(c)
    banquet(c,1480); _prix(c,"1 200 EUROS",1840)
    c.text(540,1180,"BANQUET",110,fill=JAUNE,stroke=8)
    save(c,'banquet41.jpg')
def scene_arche41():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,240),(250,200,215))
    arche_fleurs(c,540,1760,1.0); _prix(c,"800 EUROS",1840)
    c.text(540,1450,"ARCHE DE FLEURS",72,fill=ROUGE,stroke=7)
    save(c,'arche41.jpg')
def scene_cheveux_gris():
    c=Canvas(); c.grad(0,0,1080,1920,(60,45,40),(110,80,60))
    dos_tete(c,540,1400,1.6)
    texte_bloc(c,"INDICE :","CHEVEUX GRIS",JAUNE,BLANC,100,100)
    save(c,'cheveux_gris.jpg')
def scene_aime_brun():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    banquier(c,540,1640,2.6)
    texte_bloc(c,"AIMÉ :","CHEVEUX BRUNS",JAUNE,BLANC,100,96)
    save(c,'aime_brun.jpg')
def scene_teinture():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,200),(150,170,150))
    poubelle(c,300,1850,1.0); teinture(c,760,1450,1.1)
    texte_bloc(c,"DANS SA POUBELLE…",None,JAUNE,BLANC,80)
    save(c,'teinture.jpg')
def scene_aime_rougit():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,210),(235,150,160))
    banquier(c,540,1560,2.4)
    for dx in (-60,60): c.circ(540+dx*2.4/2.4,1560+40,26,(255,120,140),w=0)
    bulle(c,40,960,1040,1200,"« TOUT LE MONDE SE TEINT,\nMONSIEUR LE MAIRE. »",42,col=ROSE,tail=(540,1330))
    save(c,'aime_rougit.jpg')
def scene_alphonse_bonnet():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,540,1650,2.5,joues=False); bonnet_laine(c,540,1650-2.5*55,2.5)
    texte_bloc(c,"ET ALPHONSE ?","JAMAIS SANS BONNET",JAUNE,BLANC,96,70)
    save(c,'alphonse_bonnet.jpg')
def scene_double_bonnet():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,540,1700,2.5,joues=False); bonnet_laine(c,540,1700-2.5*55,2.5,col=CRAV)
    bonnet_laine(c,700,1180,1.8)
    c.text(540,1870,"UN DEUXIÈME BONNET !",68,fill=ROUGE,stroke=7)
    save(c,'double_bonnet.jpg')
def scene_arsene_double():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(240,170,210))
    arsene(c,320,1680,2.3); bonnet_laine(c,790,1500,1.6); bonbon(c,820,1700,50)
    bulle(c,40,960,1040,1180,"« DOUBLE COUCHE !\nIL A APPRIS AVEC MOI. »",44,col=ROSE,tail=(320,1330))
    save(c,'arsene_double.jpg')
def scene_chaise_vide():
    c=Canvas(); salle_mariages(c)
    mireille(c,360,1700,2.0,couronne_='tete'); chaise(c,760,1660,1.1)
    c.text(760,1250,"?",160,fill=JAUNE,stroke=10)
    c.text(540,1870,"UNE CHAISE VIDE…",74,fill=BLANC,stroke=7)
    save(c,'chaise_vide.jpg')
def scene_enveloppe41():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(255,180,200))
    mireille(c,280,1680,2.1,couronne_='tete'); enveloppe_scellee(c,780,1560,1.3,-8)
    bulle(c,40,960,1040,1220,"« LE NOM DU MARIÉ.\nVOUS L'OUVRIREZ DEMAIN,\nÀ MIDI PILE. »",40,col=ROSE,tail=(280,1330))
    save(c,'enveloppe41.jpg')
def scene_enveloppe_dos():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    mot_bleu(c,80,1060,1000,1600,["Pour mon élève.","Signé : A."],76)
    stylo_bleu(c,900,1750,35,1.0)
    save(c,'enveloppe_dos.jpg')
def scene_horloge_stop():
    c=Canvas(); nuit_bleue(c)
    horloge(c,540,1380,280,11,59)
    c.text(540,1760,"11 H 59",110,fill=ROUGE,stroke=9)
    c.text(540,1880,"ELLE S'ARRÊTE !",64,fill=JAUNE,stroke=7)
    save(c,'horloge_stop.jpg')
def scene_quelquun():
    c=Canvas(); nuit_bleue(c)
    c.circ(540,1420,200,(20,20,30),w=LW)
    for dx in (-70,70): c.circ(540+dx,1400,26,JAUNE,w=0)
    texte_bloc(c,"QUELQU'UN","VEUT TOUT ARRÊTER",ROUGE,BLANC,100,70)
    save(c,'quelquun.jpg')
def scene_question41():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE MARIÉ ?",58,stroke=6)
    for i,nom in enumerate(["AIMÉ LE BANQUIER","ALPHONSE","UN INCONNU"]):
        y=1220+i*130; c.rect(100,y-55,980,y+55,BLANC,r=20,w=5*SS)
        c.text(170,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(575,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"MARIAGE DEMAIN MIDI",46,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON TÉMOIN",56,fill=BLANC,stroke=6)
    save(c,'question41.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
