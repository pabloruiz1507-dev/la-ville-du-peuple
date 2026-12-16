# Jour 27 (16/12) : le maire a passé la nuit enfermé dans sa mairie. Le matin, la garderie ouvre la porte : Lulu (réponse C) en bonnet de
# Père Noël = le petit Père Noël. « C'est un jeu : le chef a dit, le premier qui a la mairie gagne. » Le chef : masqué, éternue tout le temps.
# La 12e clé : mise dans une lettre au Père Noël, à la poste. Construit : SERRURES neuves 500, TOBOGGAN de secours 800, MANÈGE de Noël 2 000.
# Caisse 3 540 + 3 520 = 7 060 → RESTE 3 760 €. Arsène retrouve son chariot vide (soupçonne police → gendarmes). À la poste : 351 lettres,
# il en manque une ; registre « Lettre n°12, distribuée à… » nom effacé au stylo bleu. Vote : qui est le chef ? A banquier / B Madame A / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour27.py SCENES_DIR/ [noms...]
# Réutilisables : bonnet_pn(), toboggan(), manege(), serrure_neuve(), lettre_fermee(), registre_poste().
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
import draw_hist16; draw_hist16.OUTD=OUTD
from draw_hist16 import bureau_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import lulu, neige, garderie
import draw_hist24; draw_hist24.OUTD=OUTD
from draw_hist24 import chariot, ROSE_BAP
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import masque_pn, poste
import draw_hist25; draw_hist25.OUTD=OUTD
from draw_hist25 import tetine
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=3540
DEP=[("Serrures neuves",500),("Toboggan de secours",800),("Manège de Noël",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55)

# ---------- éléments ----------
def bonnet_pn(c,x,y,s=1.0):
    "Bonnet de Père Noël posé sur une tête centrée en (x,y)."
    c.poly([(x-90*s,y-40*s),(x+20*s,y-230*s),(x+150*s,y-170*s),(x+90*s,y-40*s)],ROUGE,w=LW)
    c.circ(x+150*s,y-170*s,30*s,BLANC,w=3*SS)
    c.rect(x-105*s,y-70*s,x+105*s,y-25*s,BLANC,r=18,w=4*SS)
def serrure_neuve(c,x,y,s=1.0):
    c.rect(x-110*s,y-170*s,x+110*s,y+170*s,(200,205,215),r=int(30*s),w=LW)
    c.circ(x,y-30*s,40*s,K,w=0); c.poly([(x-20*s,y-10*s),(x+20*s,y-10*s),(x+28*s,y+90*s),(x-28*s,y+90*s)],K,w=0)
    for k in range(4): c.line([(x-70*s+k*10*s,y-150*s),(x-40*s+k*10*s,y-120*s)],BLANC,int(4*SS))
def toboggan(c,x0,y0,x1,y1,s=1.0):
    "Toboggan jaune qui part d'une fenêtre (x0,y0) vers le sol (x1,y1)."
    pts=[(x0+(x1-x0)*t,y0+(y1-y0)*(t**1.6)) for t in [i/20 for i in range(21)]]
    c.line(pts,K,int(90*s*SS)); c.line(pts,JAUNE,int(70*s*SS)); c.line(pts,(255,240,150),int(20*s*SS))
def manege(c,cx,base,s=1.0,t=0.0):
    "Manège de Noël : toit rayé, 4 chevaux de bois."
    w=700*s
    c.shadow((cx-w/2+16,base-30,cx+w/2+16,base+20),100,12,shape='ellipse')
    c.d.ellipse(P(cx-w/2,base-90*s,cx+w/2,base+10*s),fill=(200,60,60),outline=K,width=LW)
    c.rect(cx-14*s,base-560*s,cx+14*s,base-50*s,OR,r=6,w=3*SS)
    for k in range(4):
        px=cx-w*0.38+k*w*0.253
        c.rect(px-6*s,base-480*s,px+6*s,base-60*s,OR,r=3,w=2*SS)
        hy=base-230*s+(30*s if k%2 else 0)
        col=[(255,255,255),(255,200,120),(180,220,255),(255,170,200)][k]
        c.d.ellipse(P(px-70*s,hy-45*s,px+70*s,hy+45*s),fill=col,outline=K,width=int(4*SS))
        c.circ(px+70*s,hy-50*s,30*s,col,w=4*SS)
    roof=[(cx-w/2-30*s,base-480*s),(cx,base-700*s),(cx+w/2+30*s,base-480*s)]
    c.poly(roof,ROUGE,w=LW)
    for k in range(6):
        a=cx-w/2-30*s+k*(w+60*s)/6
        c.poly([(cx,base-700*s),(a,base-480*s),(a+(w+60*s)/12,base-480*s)],BLANC,w=2*SS)
    c.circ(cx,base-720*s,26*s,OR,w=3*SS)
def lettre_fermee(c,x,y,s=1.0,num=None,ang=0):
    c.rect(x-110*s,y-70*s,x+110*s,y+70*s,BLANC,r=6,w=4*SS)
    c.line([(x-110*s,y-70*s),(x,y+5*s),(x+110*s,y-70*s)],K,int(4*SS))
    if num: c.text(x+60*s,y+40*s,num,int(36*s),fill=ROUGE,stroke=0)
def registre_poste(c,x0,y0,x1,y1,efface=False):
    c.rect(x0,y0,x1,y1,CREME,r=8,w=LW); cx=(x0+x1)/2
    c.text(cx,y0+60,"REGISTRE",54,fill=BLEU,stroke=0)
    for i,(n,d) in enumerate([("n°10","Pôle Nord"),("n°11","Pôle Nord"),("n°12","distribuée à :")]):
        y=y0+170+i*110; c.text(x0+120,y,n,44,fill=(40,40,60),stroke=0); c.text(cx+80,y,d,42,fill=STYLO if i==2 else (90,90,110),stroke=0)
    yb=y0+170+3*110
    if efface:
        for k in range(7): c.line([(cx-230+k*10,yb-40+k*12),(cx+230-k*6,yb-30+k*10)],STYLO,int(16*SS))
    else: c.text(cx,yb,"? ? ?",60,fill=(150,150,160),stroke=0)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def matin_neige(c):
    c.grad(0,0,1080,1920,(190,220,255),(235,240,255)); c.rect(0,1720,1080,1920,(240,245,255),w=5*SS)

# ---------- scènes ----------
def scene_enferme_mairie():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(200,1000,880,1920,(110,65,35),r=10,w=LW)
    c.rect(600,1350,740,1560,OR,r=18,w=LW); c.circ(670,1420,22,K,w=0)
    tampon(c,540,1150,"TOUTE LA NUIT !",ROUGE,-8,84)
    c.text(540,1840,"ENFERMÉ DANS MA MAIRIE",54,fill=BLANC,stroke=6)
    save(c,'enferme_mairie.jpg')
def scene_jour27():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 27",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LE PETIT PÈRE NOËL",50,fill=BLEU,stroke=0)
    save(c,'jour27.jpg')
def scene_nuit_bureau():
    c=Canvas(); fond_mairie_nuit(c)
    bureau_maire(c,False)
    c.text(540,1050,f"{HAB} HABITANTS",76,fill=BLANC,stroke=8)
    c.rect(130,1200,950,1330,CREME,r=24,w=LW); c.text(540,1265,"ET PERSONNE POUR M'OUVRIR",46,fill=BLEU,stroke=0)
    for i,t in enumerate(("Z","Z","Z")): c.text(760+i*60,1560-i*70,t,60+i*15,fill=BLANC,stroke=6)
    save(c,'nuit_bureau.jpg')
def scene_porte_garderie():
    c=Canvas(); matin_neige(c); neige(c,40,5)
    c.rect(330,1100,750,1720,(110,65,35),r=10,w=LW); c.glow(540,1400,260,(255,250,200),160)
    for i,(x,sd) in enumerate([(160,3),(920,9)]): person(c,x,1380,0.8,seed=sd)
    lulu(c,540,1440,1.2,bout=False); bonnet_pn(c,540,1440-8*1.2,0.6*1.2)
    tampon(c,540,1030,"CLIC !",(40,150,70),-6,110)
    c.text(540,1850,"C'EST LA GARDERIE !",64,fill=ROUGE,stroke=7)
    save(c,'porte_garderie.jpg')
def scene_lulu_bonnet():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210)); c.rect(0,1760,1080,1920,(200,150,170),w=5*SS)
    lulu(c,540,1400,2.0,bout=False); bonnet_pn(c,540,1400-8*2.0,0.6*2.0)
    c.rect(60,980,1020,1090,CREME,r=22,w=LW); c.text(540,1035,"LULU… EN PÈRE NOËL ?",62,fill=ROUGE,stroke=0)
    save(c,'lulu_bonnet.jpg')
def scene_reponse_c():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    for i,nom in enumerate(["LE BANQUIER","MADAME A","LULU"]):
        y=1150+i*150; ok=(i==2)
        c.rect(130,y-60,950,y+60,(120,220,120) if ok else (180,180,195),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    tampon(c,760,1700,"RÉPONSE C !",(40,150,70),-8,90)
    save(c,'reponse_c.jpg')
def scene_pluie_bonbons():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    lulu(c,540,1450,1.7,bout=False); bonnet_pn(c,540,1450-8*1.7,0.6*1.7)
    rnd=random.Random(5)
    for k in range(26): bonbon(c,rnd.uniform(80,1000),rnd.uniform(1000,1880),ROSE,rnd.uniform(0.7,1.2))
    c.rect(60,960,1020,1070,ROSE,r=22,w=6*SS); c.text(540,1015,"PLUIE DE BONBONS ROSES",54,stroke=5)
    save(c,'pluie_bonbons.jpg')
def scene_lulu_jeu():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    lulu(c,250,1560,1.8,bout=False); bonnet_pn(c,250,1560-8*1.8,0.6*1.8)
    bulle(c,420,990,1050,1420,"C'EST UN JEU !\nLE PREMIER QUI\nA LA MAIRIE,\nIL GAGNE !",48,tail=(360,1460))
    c.text(760,1760,"LE CHEF L'A DIT",56,fill=ROUGE,stroke=6)
    save(c,'lulu_jeu.jpg')
def scene_chef_masque():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,40),(110,40,60))
    c.d.ellipse(P(240,1500,840,2200),fill=(20,15,25))
    masque_pn(c,540,1330,1.6)
    c.text(860,1150,"ATCHOUM",64,fill=JAUNE,stroke=7)
    c.rect(60,960,1020,1070,ROUGE,r=22,w=6*SS); c.text(540,1015,"LE CHEF : MASQUÉ",60,stroke=5)
    c.text(540,1850,"ET IL ÉTERNUE TOUT LE TEMPS",46,fill=BLANC,stroke=6)
    save(c,'chef_masque.jpg')
def scene_lettre_cle():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    lettre_fermee(c,540,1450,2.4,"12")
    c.glow(540,1420,140,(255,240,150),120); cle(c,540,1420,0.7,-20)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"LA 12E CLÉ : DANS UNE LETTRE",46,fill=ROUGE,stroke=0)
    c.text(540,1830,"AU PÈRE NOËL !",72,fill=ROUGE,stroke=7)
    save(c,'lettre_cle.jpg')
def scene_caisse27():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 26",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse27.jpg')
def scene_serrures():
    c=Canvas(); c.grad(0,0,1080,1920,(110,65,35),(80,45,25))
    for x in (270,540,810): serrure_neuve(c,x,1450,0.9)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"SERRURES",60,fill=BLANC,stroke=7)
    c.text(540,1830,"TOUTES NEUVES",64,fill=JAUNE,stroke=7)
    save(c,'serrures.jpg')
def scene_toboggan():
    c=from_bg(OUTD+'mairie.jpg')
    toboggan(c,720,1250,1050,1880,1.0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"800 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"TOBOGGAN",60,fill=JAUNE,stroke=7)
    c.text(400,1850,"DE SECOURS !",64,fill=BLANC,stroke=7)
    save(c,'toboggan.jpg')
def scene_manege():
    c=Canvas(); matin_neige(c); neige(c,40,7)
    manege(c,540,1850,1.0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"MANÈGE",68,fill=ROUGE,stroke=7)
    save(c,'manege.jpg')
def scene_reste27():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=(40,150,70),stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste27.jpg')
def scene_chariot_vide():
    c=Canvas(); matin_neige(c)
    arsene(c,250,1250,2.4); chariot(c,760,1800,1.5)
    c.text(760,1450,"VIDE !",80,fill=ROUGE,stroke=8)
    c.text(540,1040,"LA POLICE ? LES GENDARMES ?",50,fill=BLEU,stroke=6)
    save(c,'chariot_vide.jpg')
def scene_boite_pn():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,30,12)
    poste(c,540,1800,1.3)
    c.text(540,1040,"JE COURS À LA POSTE",64,fill=BLANC,stroke=7)
    save(c,'boite_pn.jpg')
def scene_lettres351():
    c=Canvas(); c.grad(0,0,1080,1920,(150,40,40),(90,20,30))
    rnd=random.Random(3)
    for k in range(22): lettre_fermee(c,rnd.uniform(120,960),rnd.uniform(1180,1850),0.8,ang=0)
    c.rect(80,960,1000,1080,OR,r=24,w=6*SS); c.text(540,1020,"351 LETTRES… IL EN MANQUE 1",50,fill=(60,20,20),stroke=0)
    save(c,'lettres351.jpg')
def scene_registre():
    c=Canvas(); c.grad(0,0,1080,1920,(235,225,210),(200,180,150))
    registre_poste(c,120,1040,960,1700,False)
    tampon(c,540,1820,"LETTRE N°12",ROUGE,-5,70)
    save(c,'registre.jpg')
def scene_nom_efface():
    c=Canvas(); c.grad(0,0,1080,1920,(235,225,210),(200,180,150))
    registre_poste(c,120,1040,960,1700,True)
    tampon(c,540,1820,"EFFACÉ AU STYLO BLEU",STYLO,-5,62)
    save(c,'nom_efface.jpg')
def scene_question27():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 8 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question27.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
