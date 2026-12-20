# Jour 31 (20/12) : pas de commentaires → le BANQUIER évadé est coincé dans la CHEMINÉE de la mairie (pantoufles qui dépassent).
# Police + gendarmes tirent chacun une jambe ; « je voulais prouver que le plan C passe par ici ». Cellule ouverte par une main en MOUFLE ROUGE.
# Madame A tricote des moufles, n'en a qu'une (« le froid, sûrement »). Caisse 4 820 + 3 520 = 8 340.
# Construit : GRILLE CHEMINÉE 400, CAMÉRA PRISON 500, FORGE 2 500 → RESTE 4 940 €. Arsène veut une clé-bonbon ; une seule paire de menottes.
# Forgeron fond les vieilles clés : 12, il manque la 13e. Midi sur le toit : traces 46 + moufle rouge, dedans la 13e clé + étiquette « Plan D ».
# « Atchoum » derrière la cheminée alors que le banquier est en bas → qui est sur le toit ? Vote chef A banquier / B Madame A / C Arsène. Plus que 4 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour31.py SCENES_DIR/ [noms...]
# Réutilisables : pantoufles(), moufle(), grille_cheminee(), forge(), forgeron(), enclume(), menottes(), cle_bonbon(), toit_mairie().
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
from draw_hist14 import tete_maire
from draw_hist13 import banquier_pyjama
import draw_jour18; draw_jour18.OUTD=OUTD
from draw_jour18 import cellule_barreaux
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_hist23; draw_hist23.OUTD=OUTD
from draw_hist23 import tricot, aiguilles
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import maman
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_hist25; draw_hist25.OUTD=OUTD
from draw_hist25 import pelote
import draw_hist26; draw_hist26.OUTD=OUTD
from draw_hist26 import masque_tete
import draw_jour28; draw_jour28.OUTD=OUTD
from draw_jour28 import medecin
import draw_jour29; draw_jour29.OUTD=OUTD
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import mouchoir
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4000
import draw_jour17; draw_jour17.OUTD=OUTD
from draw_jour17 import camera_surveillance
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_hist27; draw_hist27.OUTD=OUTD
from draw_hist27 import cle_etiquette
import draw_hist29; draw_hist29.OUTD=OUTD
from draw_hist29 import cheminee
import draw_jour30; draw_jour30.OUTD=OUTD
from draw_jour30 import interieur_cellule, matin_neige
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4820
DEP=[("Grille de cheminée",400),("Caméra prison",500),("Forge",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55); VERT=(40,150,70); BRUN=(120,75,45); GRIS=(90,95,110)
LAINE=(205,35,45); BRIQUE=(180,80,60); SUIE=(45,42,48); FER=(70,72,80)

# ---------- éléments ----------
def pantoufles(c,x,y,s=1.0):
    "Deux jambes de pyjama rayé qui pendent, pantoufles bleues."
    for dx in (-45,45):
        c.rect(x+dx*s-28*s,y-260*s,x+dx*s+28*s,y,(150,200,255),r=12,w=4*SS)
        for k in range(3): c.line([(x+dx*s-28*s,y-220*s+k*70*s),(x+dx*s+28*s,y-220*s+k*70*s)],BLANC,int(6*SS))
        c.d.ellipse(P(x+dx*s-55*s,y-10*s,x+dx*s+55*s,y+50*s),fill=(80,120,220),outline=K,width=4*SS)
        c.circ(x+dx*s+30*s,y+10*s,14*s,BLANC,w=2*SS)
def moufle(c,x,y,s=1.0,ang=0,col=LAINE):
    "Moufle en laine (pouce à gauche), mailles dessinées."
    c.d.rounded_rectangle(P(x-70*s,y-110*s,x+70*s,y+80*s),radius=int(65*s*SS),fill=col,outline=K,width=LW)
    c.d.ellipse(P(x-120*s,y-40*s,x-40*s,y+30*s),fill=col,outline=K,width=4*SS)
    c.rect(x-80*s,y+70*s,x+80*s,y+130*s,BLANC,r=14,w=4*SS)
    for k in range(4): c.line([(x-40*s,y-70*s+k*40*s),(x+40*s,y-70*s+k*40*s)],(150,20,30),int(4*SS))
def grille_cheminee(c,x0,y0,x1,y1):
    c.rect(x0,y0,x1,y1,(0,0,0,0) if False else None,r=10,w=LW) if False else None
    for k in range(7):
        xx=x0+(x1-x0)*k/6; c.line([(xx,y0),(xx,y1)],FER,int(14*SS))
    for yy in (y0,(y0+y1)/2,y1): c.line([(x0,yy),(x1,yy)],FER,int(16*SS))
def enclume(c,x,base,s=1.0):
    c.rect(x-60*s,base-120*s,x+60*s,base,FER,r=6,w=4*SS)
    c.poly([(x-170*s,base-200*s),(x+120*s,base-200*s),(x+120*s,base-120*s),(x-90*s,base-120*s)],FER,w=LW)
    c.poly([(x+120*s,base-200*s),(x+220*s,base-170*s),(x+120*s,base-140*s)],FER,w=4*SS)
def forge(c,cx,base,s=1.0):
    "Forge : murs de pierre grise, grande cheminée qui fume, feu orange, enclume devant."
    w=720*s; h=500*s
    c.shadow((cx-w/2+16,base-h+16,cx+w/2+16,base+16),100,12)
    c.rect(cx-w/2,base-h,cx+w/2,base,(150,150,160),r=8,w=LW)
    rnd=random.Random(31)
    for k in range(26): xx=cx-w/2+rnd.uniform(30,w-90); yy=base-h+rnd.uniform(30,h-60); c.rect(xx,yy,xx+70*s,yy+40*s,(125,125,135),r=8,w=2*SS)
    c.rect(cx+170*s,base-h-260*s,cx+290*s,base-h+10,(120,120,130),w=LW)
    for k in range(3): c.circ(cx+230*s+k*40*s,base-h-320*s-k*70*s,(50+k*15)*s,(220,220,225),w=3*SS)
    c.rect(cx-w/2+50*s,base-h-110*s,cx+130*s,base-h-10*s,CREME,r=14,w=4*SS)
    c.text(cx-110*s,base-h-60*s,"FORGE",int(64*s),fill=(90,90,100),stroke=4)
    c.d.rounded_rectangle(P(cx-260*s,base-330*s,cx+20*s,base),radius=int(120*s*SS),fill=(40,30,30),outline=K,width=LW)
    c.glow(cx-120*s,base-120*s,130*s,(255,140,40),220); c.circ(cx-120*s,base-100*s,60*s,(255,190,60),w=0)
    enclume(c,cx+170*s,base,0.9*s)
def forgeron(c,x,y,s=1.0):
    "Forgeron : tablier de cuir, gros marteau levé."
    person(c,x,y,s,seed=77)
    c.rect(x-80*s,y+90*s,x+80*s,y+300*s,(110,70,40),r=16,w=4*SS)
    c.line([(x+90*s,y+120*s),(x+190*s,y-60*s)],BOIS,int(16*SS)); c.rect(x+140*s,y-120*s,x+260*s,y-40*s,FER,r=8,w=4*SS)
def menottes(c,x,y,s=1.0):
    for dx in (-70,70): c.circ(x+dx*s,y,60*s,(200,205,215),w=5*SS); c.circ(x+dx*s,y,38*s,None if False else (235,240,250),w=4*SS)
    c.line([(x-12*s,y),(x+12*s,y)],(120,125,135),int(12*SS))
def cle_bonbon(c,x,y,s=1.0):
    c.rect(x-10*s,y-20*s,x+200*s,y+20*s,ROSE,r=10,w=4*SS)
    for k in range(2): c.rect(x+130*s+k*45*s,y+15*s,x+155*s+k*45*s,y+60*s,ROSE,r=4,w=3*SS)
    bonbon(c,x-60*s,y,ROSE,1.6*s)
def toit_mairie(c,neigeux=True):
    "Toit en pente de la mairie, vu de près, avec la cheminée et sa grille neuve."
    c.grad(0,0,1080,1920,(150,180,230),(220,230,250))
    c.poly([(-50,1920),(1130,1920),(1130,1250),(-50,1500)],(170,70,60),w=LW)
    if neigeux: c.poly([(-50,1560),(1130,1310),(1130,1250),(-50,1500)],(245,248,255),w=4*SS)
    c.rect(700,1000,880,1360,BRIQUE,w=LW)
    for yy in range(1040,1360,50): c.line([(700,yy),(880,yy)],(140,60,45),int(3*SS))
    c.rect(680,980,900,1030,(120,80,60),r=8,w=4*SS)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def salle_mairie(c):
    c.grad(0,0,1080,1920,(245,225,190),(215,180,140)); c.rect(0,1760,1080,1920,(150,95,55),w=5*SS)

# ---------- scènes ----------
def scene_banquier_cheminee():
    c=Canvas(); salle_mairie(c)
    cheminee(c,540,1760,1.0)
    pantoufles(c,540,1600,1.1)
    for k in range(14): c.circ(380+random.Random(k).uniform(0,320),1640+random.Random(k+50).uniform(0,120),random.Random(k+9).uniform(10,26),SUIE,w=0)
    c.text(540,1880,"COINCÉ DANS LA CHEMINÉE !",50,fill=JAUNE,stroke=6)
    save(c,'banquier_cheminee.jpg')
def scene_jour31():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 31",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"PLAN D",56,fill=BLEU,stroke=0)
    save(c,'jour31.jpg')
def scene_pantoufles():
    c=Canvas(); salle_mairie(c)
    cheminee(c,540,1800,0.8); pantoufles(c,540,1690,0.9)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,f"{HAB} HABITANTS",76,fill=BLEU,stroke=0)
    c.text(860,1250,"GIGOTE",56,fill=ROUGE,stroke=6)
    save(c,'pantoufles.jpg')
def scene_tire_jambes():
    c=Canvas(); salle_mairie(c)
    cheminee(c,540,1800,0.8); pantoufles(c,540,1690,0.9)
    agent(c,180,1380,1.4,sleep=False); agent(c,900,1380,1.4,gendarme=True,sleep=False)
    c.line([(260,1560),(490,1680)],K,int(10*SS)); c.line([(820,1560),(590,1680)],K,int(10*SS))
    c.text(540,1050,"CHACUN SON CÔTÉ",64,fill=JAUNE,stroke=7)
    save(c,'tire_jambes.jpg')
def scene_suie():
    c=Canvas(); salle_mairie(c)
    rnd=random.Random(5)
    for k in range(60): c.circ(rnd.uniform(150,930),rnd.uniform(1300,1880),rnd.uniform(15,50),SUIE,w=0)
    banquier_pyjama(c,540,1450,1.8)
    for k in range(10): c.circ(rnd.uniform(420,660),rnd.uniform(1380,1700),rnd.uniform(12,28),SUIE,w=0)
    bulle(c,50,970,1030,1230,"LE PLAN C PASSE\nPAR ICI !",58,tail=(540,1300))
    c.text(540,1880,"POUF !",64,fill=GRIS,stroke=6)
    save(c,'suie.jpg')
def scene_moufle_main():
    c=Canvas(); interieur_cellule(c)
    cellule_barreaux(c,60,990,1020,1860)
    moufle(c,560,1400,2.2)
    cle(c,700,1500,1.4)
    c.rect(60,1740,1020,1860,CREME,r=22,w=LW); c.text(540,1800,"UNE MOUFLE EN LAINE ROUGE",48,fill=ROUGE,stroke=0)
    save(c,'moufle_main.jpg')
def scene_madame_moufle():
    c=Canvas(); interieur_cellule(c)
    maman(c,540,1430,2.3); aiguilles(c,540,1700,1.4)
    moufle(c,280,1720,0.8); pelote(c,860,1760,0.9,LAINE)
    cellule_barreaux(c,60,990,1020,1860)
    c.rect(200,990,880,1090,CREME,r=20,w=LW); c.text(540,1040,"CELLULE MAMIE",56,fill=ROSE,stroke=0)
    save(c,'madame_moufle.jpg')
def scene_une_seule():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    maman(c,300,1500,2.0); moufle(c,300,1820,0.6)
    bulle(c,430,980,1050,1320,"IL M'EN MANQUE\nUNE, MON PETIT.\nLE FROID,\nSÛREMENT.",42,col=ROSE,tail=(440,1380))
    c.text(760,1650,"1 SEULE ?",70,fill=ROUGE,stroke=7)
    save(c,'une_seule.jpg')
def scene_caisse31():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 30",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse31.jpg')
def scene_grille():
    c=Canvas(); salle_mairie(c)
    cheminee(c,540,1800,0.9); grille_cheminee(c,370,1520,710,1800)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"GRILLE",70,fill=GRIS,stroke=7)
    save(c,'grille.jpg')
def scene_camera_prison():
    c=Canvas(); interieur_cellule(c)
    cellule_barreaux(c,60,1300,1020,1860)
    camera_surveillance(c,780,1180,1.4,ang=40)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(270,1025,"CAMÉRA",70,fill=BLEU,stroke=7)
    c.text(330,1210,"PAS LE CIEL !",56,fill=JAUNE,stroke=6)
    save(c,'camera_prison.jpg')
def scene_forge():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    forge(c,540,1800,1.15)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1880,"SANS LE CORDONNIER",50,fill=BLANC,stroke=6)
    save(c,'forge.jpg')
def scene_reste31():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste31.jpg')
def interieur_forge(c):
    c.grad(0,0,1080,1920,(90,70,70),(50,40,45)); c.glow(900,1300,260,(255,140,40),160)
    c.rect(0,1720,1080,1920,(70,60,60),w=5*SS)
def scene_arsene_cle():
    c=Canvas(); interieur_forge(c)
    arsene(c,280,1480,1.9); cle_bonbon(c,620,1300,1.3)
    c.rect(60,1740,1020,1860,CREME,r=22,w=LW); c.text(540,1800,"1ER CLIENT : ARSÈNE",56,fill=ROUGE,stroke=0)
    save(c,'arsene_cle.jpg')
def scene_menottes():
    c=Canvas(); interieur_forge(c)
    agent(c,190,1420,1.6,sleep=False); agent(c,890,1420,1.6,gendarme=True,sleep=False)
    menottes(c,540,1420,1.2)
    c.text(190,1640,"POLICE",56,fill=BLEU,stroke=6); c.text(890,1640,"GENDARMES",56,fill=BLEU,stroke=6)
    c.rect(60,1740,1020,1860,CREME,r=22,w=LW); c.text(540,1800,"UNE SEULE PAIRE !",56,fill=ROUGE,stroke=0)
    save(c,'menottes.jpg')
def scene_fond_cles():
    c=Canvas(); interieur_forge(c)
    forgeron(c,250,1430,1.6)
    c.d.chord(P(520,1450,960,1750),0,180,fill=(60,60,65),outline=K,width=LW); c.glow(740,1560,140,(255,150,40),200)
    for k in range(12): cle(c,580+(k%4)*90,1080+(k//4)*95,0.55)
    c.text(740,1400,"12 CLÉS",70,fill=JAUNE,stroke=7)
    save(c,'fond_cles.jpg')
def scene_treizieme():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.text(540,1400,"13",420,fill=ROUGE,stroke=14)
    c.text(540,1100,"IL EN MANQUE UNE",70,fill=BLANC,stroke=7)
    c.text(540,1800,"LA TREIZIÈME",80,fill=JAUNE,stroke=7)
    save(c,'treizieme.jpg')
def scene_toit_midi():
    c=Canvas(); toit_mairie(c); neige(c,25,7)
    forgeron(c,330,1240,1.2); grille_cheminee(c,720,940,860,990)
    c.circ(170,1110,80,BLANC,w=LW); c.line([(170,1110),(170,1050)],K,int(9*SS)); c.line([(170,1110),(170,1055)],K,int(9*SS))
    c.text(170,1230,"MIDI",50,fill=BLEU,stroke=6)
    save(c,'toit_midi.jpg')
def scene_traces_neige():
    c=Canvas(); toit_mairie(c)
    for k in range(6):
        x=120+k*95; y=1480-k*45
        c.d.ellipse(P(x-26,y-50,x+26,y+50),fill=(110,120,160),outline=K,width=4*SS)
    c.text(330,1680,"POINTURE 46",64,fill=BLEU,stroke=6)
    moufle(c,860,1460,0.9)
    save(c,'traces_neige.jpg')
def scene_plan_d():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    moufle(c,330,1420,1.8)
    cle_etiquette(c,800,1250,1.4,"13")
    c.rect(560,1500,1000,1700,CREME,r=16,w=LW); c.text(780,1600,"PLAN D",100,fill=STYLO,stroke=0)
    c.line([(700,1500),(800,1340)],K,int(5*SS))
    save(c,'plan_d.jpg')
def scene_atchoum_toit():
    c=Canvas(); toit_mairie(c)
    ov=Image.new('RGBA',c.img.size,(10,10,40,90)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    c.text(790,1100,"« ATCHOUM. »",110,fill=ROUGE,stroke=10) if False else c.text(540,1120,"« ATCHOUM. »",120,fill=ROUGE,stroke=10)
    mouchoir(c,950,1290,0.6)
    c.text(540,1880,"DERRIÈRE LA CHEMINÉE…",56,fill=JAUNE,stroke=6)
    save(c,'atchoum_toit.jpg')
def scene_qui_toit():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    banquier_pyjama(c,540,1450,1.5)
    rnd=random.Random(2)
    for k in range(20): c.circ(rnd.uniform(430,650),rnd.uniform(1330,1700),rnd.uniform(10,24),SUIE,w=0)
    c.text(540,1050,"IL EST À CÔTÉ DE MOI…",58,fill=BLANC,stroke=7)
    c.text(540,1880,"ALORS QUI EST SUR LE TOIT ?",50,fill=JAUNE,stroke=6)
    save(c,'qui_toit.jpg')
def scene_question31():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 4 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question31.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
