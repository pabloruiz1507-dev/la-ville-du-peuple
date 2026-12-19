# Jour 30 (19/12) : pas de commentaires → le BANQUIER a dormi en cellule (pyjama) ; police + gendarmes l'interrogent en même temps.
# « Ce talkie, on l'a glissé dans ma poche ! » Le médecin trouve un brin de LAINE ROUGE dans l'antenne → Madame A tricote (« tout le monde a de la laine »).
# Caisse 4 000 + 3 520 = 7 520. Construit : BROUILLEUR DE TALKIES 500, SONNETTE cellule mamie 200, MERCERIE 2 000 → RESTE 4 820 €.
# Arsène achète de la laine rose (chaussettes) ; police et gendarmes veulent la même pelote. Cahier : « laine rouge 300 m payée en bonbons roses », nom = tache bleue.
# Midi : brouilleur allumé, silence… sauf UN talkie DANS LA MAIRIE « Chef, brouilleur allumé, plan C » → « Atchoum ». Banquier en cellule → qui a répondu ?
# Vote : qui est le chef ? A banquier / B Madame A / C Arsène. Plus que 5 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour30.py SCENES_DIR/ [noms...]
# Réutilisables : brouilleur(), sonnette(), mercerie(), merciere(), cahier_mercerie(), brin_laine().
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
DEP=[("Brouilleur de talkies",500),("Sonnette cellule mamie",200),("Mercerie",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55); VERT=(40,150,70); BRUN=(120,75,45); GRIS=(90,95,110)

# ---------- éléments ----------
def brin_laine(c,x,y,s=1.0,col=ROUGE):
    "Petit brin de laine qui frisotte."
    pts=[(x+k*14*s,y+math.sin(k*0.9)*18*s) for k in range(12)]
    c.line(pts,K,int(14*SS*s)); c.line(pts,col,int(9*SS*s))
def brouilleur(c,x,base,s=1.0,on=True):
    "Boîte grise à antennes + gros bouton ; on=True : ondes barrées."
    c.shadow((x-200*s+14,base-10,x+200*s+14,base+24),100,12,shape='rect')
    c.rect(x-200*s,base-260*s,x+200*s,base,GRIS,r=int(24*s),w=LW)
    for sx in (-1,1): c.line([(x+sx*120*s,base-260*s),(x+sx*170*s,base-470*s)],(40,40,45),int(10*SS)); c.circ(x+sx*170*s,base-470*s,16*s,ROUGE,w=3*SS)
    c.rect(x-150*s,base-220*s,x+40*s,base-120*s,(120,210,140) if on else (60,80,70),r=8,w=3*SS)
    c.text(x-55*s,base-170*s,"BZZZ" if on else "OFF",int(44*s),fill=(30,60,40),stroke=0)
    c.circ(x+110*s,base-130*s,50*s,ROUGE if on else (140,60,60),w=4*SS)
    c.text(x,base-50*s,"BROUILLEUR",int(40*s),fill=BLANC,stroke=4)
def sonnette(c,x,y,s=1.0,ding=True):
    "Sonnette de comptoir dorée."
    c.d.chord(P(x-110*s,y-110*s,x+110*s,y+110*s),180,360,fill=OR,outline=K,width=LW)
    c.rect(x-140*s,y-6*s,x+140*s,y+34*s,(90,60,40),r=8,w=4*SS)
    c.rect(x-12*s,y-160*s,x+12*s,y-104*s,(200,170,60),r=6,w=3*SS); c.circ(x,y-168*s,22*s,OR,w=3*SS)
    if ding: c.text(x+200*s,y-200*s,"DING !",int(70*s),fill=JAUNE,stroke=7)
def mercerie(c,cx,base,s=1.0):
    "Mercerie : façade rose, auvent rayé, pelotes en vitrine."
    w=700*s; h=520*s
    c.shadow((cx-w/2+16,base-h+16,cx+w/2+16,base+16),100,12)
    c.rect(cx-w/2,base-h,cx+w/2,base,(255,200,215),r=8,w=LW)
    for k in range(7):
        x0=cx-w/2-20*s+k*(w+40*s)/7
        c.poly([(x0,base-h),(x0+(w+40*s)/7,base-h),(x0+(w+40*s)/7,base-h+90*s),(x0,base-h+90*s)],ROUGE if k%2 else BLANC,w=3*SS)
    c.rect(cx-w/2+40*s,base-h-110*s,cx+w/2-40*s,base-h-10*s,CREME,r=14,w=4*SS)
    c.text(cx,base-h-60*s,"MERCERIE",int(58*s),fill=ROSE,stroke=4)
    c.rect(cx-300*s,base-380*s,cx+60*s,base-110*s,(200,230,255),r=10,w=4*SS)
    for k,col in enumerate([ROUGE,ROSE,BLEU,VERT,JAUNE]): pelote(c,cx-250*s+k*70*s,base-160*s-(k%2)*60*s,0.38*s,col)
    c.rect(cx+120*s,base-260*s,cx+280*s,base,(150,80,100),r=10,w=4*SS)
def merciere(c,x,y,s=1.0):
    "Mercière : mètre ruban autour du cou, épingles sur le gilet."
    person(c,x,y,s,seed=91)
    c.line([(x-55*s,y+50*s),(x-40*s,y+200*s)],JAUNE,int(12*SS*s)); c.line([(x+55*s,y+50*s),(x+40*s,y+200*s)],JAUNE,int(12*SS*s))
    for k in range(3): c.line([(x+70*s,y+110*s+k*25*s),(x+110*s,y+100*s+k*25*s)],(180,180,190),int(4*SS)); c.circ(x+110*s,y+100*s+k*25*s,7*s,ROUGE,w=2*SS)
def cahier_mercerie(c,x0,y0,x1,y1):
    "Cahier de ventes : laine rouge 300 m, payé en bonbons roses, nom = tache bleue."
    c.rect(x0,y0,x1,y1,CREME,r=10,w=LW); cx=(x0+x1)/2
    for yy in range(int(y0)+130,int(y1)-20,70): c.line([(x0+30,yy),(x1-30,yy)],(170,200,230),int(3*SS))
    c.text(cx,y0+70,"CAHIER DES VENTES",50,fill=BRUN,stroke=0)
    c.text(cx,y0+170,"LAINE ROUGE · 300 MÈTRES",44,fill=ROUGE,stroke=0)
    c.text(cx-120,y0+260,"PAYÉ EN :",40,fill=(40,40,60),stroke=0); bonbon(c,cx+110,y0+260,ROSE,0.9); bonbon(c,cx+200,y0+260,ROSE,0.9)
    c.text(x0+180,y0+380,"CLIENT :",40,fill=(40,40,60),stroke=0)
    rnd=random.Random(30)
    for k in range(40): c.circ(cx+120+rnd.gauss(0,70),y0+380+rnd.gauss(0,30),rnd.uniform(14,34),STYLO,w=0)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def matin_neige(c):
    c.grad(0,0,1080,1920,(190,220,255),(235,240,255)); c.rect(0,1720,1080,1920,(240,245,255),w=5*SS)
def interieur_cellule(c):
    c.grad(0,0,1080,1920,(170,175,190),(120,125,140))
    for y in range(960,1920,90): c.line([(0,y),(1080,y)],(140,145,160),int(3*SS))
def interieur_mercerie(c):
    c.grad(0,0,1080,1920,(255,225,235),(240,180,200))
    c.rect(0,1000,1080,1030,BRUN,w=0); rnd=random.Random(4)
    for k in range(9): pelote(c,80+k*115,1110,0.45,rnd.choice([ROUGE,ROSE,BLEU,VERT,JAUNE,(150,90,200)]))
    c.rect(0,1700,1080,1920,(150,95,55),w=5*SS)

# ---------- scènes ----------
def scene_banquier_cellule():
    c=Canvas(); interieur_cellule(c)
    banquier_pyjama(c,540,1450,2.4)
    cellule_barreaux(c,60,990,1020,1860)
    c.text(540,1050,"ZZZ…",80,fill=BLANC,stroke=7)
    tampon(c,540,1780,"EN CELLULE",ROUGE,-6,80)
    save(c,'banquier_cellule.jpg')
def scene_jour30():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 30",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"PLAN C",56,fill=BLEU,stroke=0)
    save(c,'jour30.jpg')
def scene_ronfle():
    c=Canvas(); matin_neige(c); neige(c,30,3)
    c.text(540,1050,f"{HAB} HABITANTS",80,fill=BLEU,stroke=8)
    banquier_pyjama(c,540,1500,1.7); cellule_barreaux(c,300,1200,780,1820)
    c.text(860,1250,"RRRR…",64,fill=GRIS,stroke=6)
    save(c,'ronfle.jpg')
def scene_interrogatoire():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,55),(80,80,100))
    c.glow(540,1300,300,(255,250,200),150)
    banquier_pyjama(c,540,1500,1.6)
    agent(c,170,1350,1.5,sleep=False); agent(c,910,1350,1.5,gendarme=True,sleep=False)
    bulle(c,40,980,460,1180,"OÙ ÉTIEZ-\nVOUS ?",44,tail=(170,1260))
    bulle(c,620,980,1040,1180,"QUI EST\nLE CHEF ?",44,col=BLEU,tail=(910,1260))
    c.text(540,1850,"EN MÊME TEMPS",62,fill=JAUNE,stroke=7)
    save(c,'interrogatoire.jpg')
def scene_banquier_pleure():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(150,170,210))
    banquier_pyjama(c,330,1500,2.0); talkie(c,820,1560,1.0,ondes=False)
    for k in range(4): c.circ(300+(k%2)*60,1440+k*40,12,(120,190,255),w=2*SS)
    bulle(c,60,980,1020,1200,"ON L'A GLISSÉ\nDANS MA POCHE !",52,tail=(330,1330))
    save(c,'banquier_pleure.jpg')
def scene_medecin_talkie():
    c=Canvas(); c.grad(0,0,1080,1920,(230,245,250),(180,215,230))
    medecin(c,260,1500,1.8); talkie(c,760,1560,1.4,ondes=False)
    brin_laine(c,745,1120,1.6)
    c.circ(780,1140,140,(255,255,255),w=LW); brin_laine(c,700,1140,1.2)
    c.line([(880,1240),(980,1360)],K,int(22*SS))
    c.text(540,1850,"UN BRIN DE LAINE ROUGE",54,fill=ROUGE,stroke=6)
    save(c,'medecin_talkie.jpg')
def scene_madame_tricote():
    c=Canvas(); interieur_cellule(c)
    maman(c,540,1430,2.3); aiguilles(c,540,1700,1.4)
    tricot(c,[(470,1720),(300,1780),(160,1700),(80,1820),(30,1760)],ROUGE)
    pelote(c,860,1760,0.9,ROUGE)
    cellule_barreaux(c,60,990,1020,1860)
    c.rect(200,990,880,1090,CREME,r=20,w=LW); c.text(540,1040,"CELLULE MAMIE",56,fill=ROSE,stroke=0)
    save(c,'madame_tricote.jpg')
def scene_tout_le_monde():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    maman(c,330,1500,2.0); aiguilles(c,330,1760,1.0)
    bulle(c,440,980,1050,1300,"TOUT LE MONDE\nA DE LA LAINE,\nMON PETIT.",44,col=ROSE,tail=(450,1360))
    pelote(c,850,1650,0.8,ROUGE)
    save(c,'tout_le_monde.jpg')
def scene_caisse30():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 29",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse30.jpg')
def scene_brouilleur():
    c=Canvas(); c.grad(0,0,1080,1920,(220,225,235),(170,180,200))
    brouilleur(c,540,1820,1.3)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"BROUILLEUR",60,fill=BLEU,stroke=7)
    talkie(c,140,1400,0.6,ondes=False); talkie(c,940,1400,0.6,ondes=False)
    for x in (140,940): c.line([(x-80,1240),(x+80,1560)],ROUGE,int(14*SS)); c.line([(x+80,1240),(x-80,1560)],ROUGE,int(14*SS))
    save(c,'brouilleur.jpg')
def scene_sonnette():
    c=Canvas(); interieur_cellule(c)
    cellule_barreaux(c,60,1100,1020,1860)
    c.rect(250,1600,830,1700,(150,95,55),r=10,w=LW)
    sonnette(c,450,1560,1.2)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"200 EUROS",50,fill=ROUGE,stroke=0)
    c.text(270,1025,"SONNETTE",62,fill=JAUNE,stroke=7)
    save(c,'sonnette.jpg')
def scene_mercerie():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    mercerie(c,540,1800,1.15)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'mercerie.jpg')
def scene_reste30():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste30.jpg')
def scene_arsene_laine():
    c=Canvas(); interieur_mercerie(c)
    arsene(c,300,1500,1.9); pelote(c,770,1450,1.2,ROSE); bonbon(c,700,1630,ROSE,1.0); bonbon(c,850,1640,ROSE,1.0)
    c.rect(60,1730,1020,1850,CREME,r=22,w=LW); c.text(540,1790,"1ER CLIENT : ARSÈNE",56,fill=ROUGE,stroke=0)
    save(c,'arsene_laine.jpg')
def scene_police_pelote():
    c=Canvas(); interieur_mercerie(c)
    agent(c,200,1450,1.6,sleep=False); agent(c,880,1450,1.6,gendarme=True,sleep=False)
    pelote(c,540,1450,0.9,ROSE)
    c.text(200,1640,"POLICE",56,fill=BLEU,stroke=6); c.text(880,1640,"GENDARMES",56,fill=BLEU,stroke=6)
    c.rect(60,1740,1020,1860,CREME,r=22,w=LW); c.text(540,1800,"UNE SEULE PELOTE !",56,fill=ROUGE,stroke=0)
    save(c,'police_pelote.jpg')
def scene_cahier_mercerie():
    c=Canvas(); c.grad(0,0,1080,1920,(230,215,190),(190,160,120))
    cahier_mercerie(c,60,1080,1020,1560)
    merciere(c,540,1730,1.3)
    save(c,'cahier_mercerie.jpg')
def scene_evidemment():
    c=Canvas(); c.grad(0,0,1080,1920,(170,195,255),(90,120,230))
    rnd=random.Random(7)
    for k in range(18): c.circ(rnd.uniform(60,1020),rnd.uniform(1150,1880),rnd.uniform(20,60),STYLO,w=0)
    tampon(c,540,1450,"ÉVIDEMMENT.",ROUGE,-8,104)
    save(c,'evidemment.jpg')
def scene_brouilleur_midi():
    c=Canvas(); matin_neige(c)
    c.circ(880,1120,90,(255,255,255),w=LW); c.line([(880,1120),(880,1050)],K,int(10*SS)); c.line([(880,1120),(880,1060)],K,int(10*SS))
    c.text(880,1250,"MIDI",50,fill=BLEU,stroke=6)
    brouilleur(c,420,1800,1.2)
    c.text(420,1050,"SILENCE TOTAL",70,fill=GRIS,stroke=7)
    save(c,'brouilleur_midi.jpg')
def scene_talkie_mairie():
    c=from_bg(OUTD+'mairie.jpg')
    ov=Image.new('RGBA',c.img.size,(10,10,40,120)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    talkie(c,270,1600,1.1)
    bulle(c,420,980,1060,1420,"CHEF, LE\nBROUILLEUR EST\nALLUMÉ. ON PASSE\nAU PLAN C.",44,tail=(400,1460))
    c.text(540,1860,"DANS MA MAIRIE !",64,fill=JAUNE,stroke=7)
    save(c,'talkie_mairie.jpg')
def scene_atchoum_voix():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,110))
    talkie(c,540,1650,1.3)
    c.text(540,1150,"« ATCHOUM. »",130,fill=ROUGE,stroke=10)
    mouchoir(c,880,1800,0.5)
    save(c,'atchoum_voix.jpg')
def scene_qui_repondu():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    banquier_pyjama(c,540,1500,1.5); cellule_barreaux(c,330,1200,750,1820)
    c.text(540,1050,"IL EST EN CELLULE…",64,fill=BLANC,stroke=7)
    c.text(540,1880,"ALORS QUI A RÉPONDU ?",56,fill=JAUNE,stroke=6)
    save(c,'qui_repondu.jpg')
def scene_question30():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 5 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question30.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
