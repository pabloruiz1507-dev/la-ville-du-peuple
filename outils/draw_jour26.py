# Jour 26 (15/12) : le faux Père Noël = ALPHONSE (réponse B) : traces du traîneau dans la neige banque → commissariat → cellule
# d'Alphonse, qui ronfle avec de la barbe à papa rose au menton et des bottes 46 pleines de neige. « On m'a ouvert la cellule avec
# une clé, payé en bonbons roses, par quelqu'un en masque… de Père Noël ». Construit : CADENAS GÉANT cellule Alphonse 400,
# PATINOIRE 2 500, POSTE (lettres au Père Noël) 1 500. Caisse 4 420 + 3 520 = 7 940 → RESTE 3 540 €. Arsène porte plainte
# (chariot volé), police et gendarmes se battent pour la plainte. Le sac = 11 clés, le cordonnier en a fait 12 : la 12e est dehors,
# lumière à la mairie ce soir. Vote : qui a la 12e clé ? A banquier / B Madame A / C Lulu.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour26.py SCENES_DIR/ [noms...]
# Réutilisables : traces_neige(), cadenas_geant(), patinoire(), poste(), masque_pn(), alphonse_dort().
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
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_jour18; draw_jour18.OUTD=OUTD
from draw_jour18 import cellule_barreaux, alphonse
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import chaussure46
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import lit_cellule
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import lulu, chalet_noel, marche_noel, neige, maman
import draw_hist24; draw_hist24.OUTD=OUTD
from draw_hist24 import pere_noel, barbe_rose, traineau, chariot, sac_cles, ROSE_BAP
from draw_hist08 import banquier
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4420
DEP=[("Cadenas géant",400),("Patinoire",2500),("Poste",1500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); GLACE=(200,235,255)

# ---------- éléments ----------
def traces_neige(c,pts,s=1.0):
    "Deux rails de patins de traîneau dans la neige le long d'un chemin de points."
    for off in (-22,22):
        c.line([(x,y+off*s) for x,y in pts],(170,185,215),int(10*s*SS))
def alphonse_dort(c,x,y,s=1.0):
    "Alphonse endormi, barbe à papa rose collée au menton, ZZZ."
    alphonse(c,x,y,s,joues=False)
    for k in range(6): c.circ(x-40*s+k*16*s,y+70*s+(k%2)*10*s,14*s,ROSE_BAP,w=2*SS)
    for i,t in enumerate(("Z","Z","Z")): c.text(x+120*s+i*50*s,y-80*s-i*60*s,t,int((40+i*15)*s),fill=BLANC,stroke=5)
def cadenas_geant(c,x,y,s=1.0):
    c.d.arc(P(x-110*s,y-230*s,x+110*s,y+10*s),180,360,fill=K,width=int(52*s*SS))
    c.d.arc(P(x-110*s,y-230*s,x+110*s,y+10*s),180,360,fill=(170,175,190),width=int(36*s*SS))
    c.rect(x-160*s,y-110*s,x+160*s,y+170*s,OR,r=int(30*s),w=LW)
    c.circ(x,y+10*s,26*s,K,w=0); c.poly([(x-14*s,y+20*s),(x+14*s,y+20*s),(x+20*s,y+90*s),(x-20*s,y+90*s)],K,w=0)
def patinoire(c,cx,base,s=1.0):
    w,h=980*s,330*s
    c.shadow((cx-w/2+16,base-h+16,cx+w/2+16,base+16),100,12,shape='ellipse')
    c.d.ellipse(P(cx-w/2,base-h,cx+w/2,base),fill=GLACE,outline=K,width=LW)
    c.d.ellipse(P(cx-w/2+40,base-h+30,cx+w/2-40,base-30),outline=BLANC,width=int(6*SS))
    for k in range(5): c.line([(cx-300*s+k*140*s,base-h*0.7),(cx-220*s+k*140*s,base-h*0.55)],BLANC,int(6*SS))
def patineur(c,x,y,s=1.0,seed=3):
    person(c,x,y,s,seed=seed)
    for dx in (-30,30): c.line([(x+dx*s-25*s,y+300*s),(x+dx*s+25*s,y+300*s)],(170,175,190),int(8*SS))
def poste(c,cx,base,s=1.0):
    w,h=560*s,400*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,JAUNE,r=16,w=LW)
    c.poly([(cx-w/2-30,base-h+10),(cx,base-h-170*s),(cx+w/2+30,base-h+10)],(40,80,170),w=LW)
    c.rect(cx-60*s,base-200*s,cx+60*s,base,(40,80,170),r=10,w=LW)
    c.rect(cx-200*s,base-h+30*s,cx+200*s,base-h+100*s,CREME,r=10,w=4*SS); c.text(cx,base-h+65*s,"LA POSTE",52*s,fill=BLEU,stroke=0)
    # boîte aux lettres Père Noël
    bx=cx+200*s
    c.rect(bx-50*s,base-190*s,bx+50*s,base-40*s,ROUGE,r=12,w=4*SS); c.rect(bx-34*s,base-170*s,bx+34*s,base-155*s,K,r=4,w=0)
    c.text(bx,base-100*s,"PN",30*s,fill=BLANC,stroke=0)
def masque_pn(c,x,y,s=1.0):
    "Masque de Père Noël en plastique (avec élastique)."
    c.line([(x-130*s,y),(x+130*s,y)],K,int(4*SS))
    c.circ(x,y,100*s,(250,205,170),w=4*SS)
    for ex in (-35,35): c.d.ellipse(P(x+ex*s-18*s,y-30*s,x+ex*s+18*s,y-5*s),fill=K)
    for k in range(10): c.circ(x-80*s+k*18*s,y+70*s+(k%3)*12*s,26*s,BLANC,w=2*SS)
    c.poly([(x-110*s,y-50*s),(x+10*s,y-190*s),(x+150*s,y-130*s),(x+100*s,y-50*s)],ROUGE,w=LW)
    c.rect(x-120*s,y-70*s,x+120*s,y-35*s,BLANC,r=14,w=4*SS)
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)
def soir_neige(c):
    nuit(c,(20,25,60),(60,50,110)); c.rect(0,1700,1080,1920,(235,240,250),w=0)

# ---------- scènes ----------
def scene_faux_pere_prison():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    lit_cellule(c,1560); pere_noel(c,540,1300,0.95)
    for i,t in enumerate(("Z","Z","Z")): c.text(720+i*60,1180-i*60,t,50+i*15,fill=BLANC,stroke=5)
    cellule_barreaux(c,100,1080,980,1700)
    c.rect(60,960,1020,1070,ROUGE,r=22,w=6*SS); c.text(540,1015,"DANS MA PRISON ?!",70,stroke=6)
    save(c,'faux_pere_prison.jpg')
def scene_jour26():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 26",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"SOUS LA BARBE",54,fill=BLEU,stroke=0)
    save(c,'jour26.jpg')
def scene_traces():
    c=Canvas(); soir_neige(c); lune(c); neige(c,40,3)
    c.rect(0,1500,1080,1920,(235,240,250),w=0)
    traces_neige(c,[(1080,1880),(800,1780),(560,1700),(330,1640),(0,1580)])
    c.text(540,1050,f"{HAB} HABITANTS",76,fill=BLANC,stroke=8)
    c.rect(160,1200,920,1330,CREME,r=24,w=LW); c.text(540,1265,"JE SUIS LES TRACES…",58,fill=BLEU,stroke=0)
    save(c,'traces.jpg')
def scene_traces_cellule():
    c=Canvas(); soir_neige(c); c.rect(0,1500,1080,1920,(235,240,250),w=0)
    traces_neige(c,[(1080,1850),(700,1800),(400,1760),(0,1720)],0.8)
    for i,(x,t,col) in enumerate([(190,"BANQUE",(235,230,215)),(540,"COMMISSARIAT",(150,190,255)),(890,"CELLULE",(150,155,170))]):
        c.rect(x-165,1300,x+165,1620,col,r=10,w=LW); c.rect(x-150,1320,x+150,1390,CREME,r=8,w=3*SS)
        c.text(x,1355,t,int(min(44,300/len(t)*1.7)),fill=(40,40,60),stroke=0)
        if i<2: c.poly([(x+175,1460),(x+200,1490),(x+175,1520)],JAUNE,w=3*SS)
    c.rect(780,1420,1000,1600,(90,95,110),r=4,w=4*SS)
    for k in range(5): c.line([(800+k*45,1420),(800+k*45,1600)],K,8*SS)
    c.text(540,1080,"JUSQU'À LA CELLULE…",76,fill=BLANC,stroke=8)
    save(c,'traces_cellule.jpg')
def scene_alphonse_ronfle():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    lit_cellule(c,1580); alphonse_dort(c,520,1300,1.3)
    c.rect(60,960,1020,1080,ROSE,r=22,w=6*SS); c.text(540,1020,"BARBE À PAPA AU MENTON",50,stroke=5)
    save(c,'alphonse_ronfle.jpg')
def scene_bottes46():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    chaussure46(c,330,1640,1.2); chaussure46(c,760,1700,1.2)
    neige(c,30,8)
    for x in (300,360,720,790): c.circ(x,1600,18,BLANC,w=2*SS)
    tampon(c,540,1150,"PLEINES DE NEIGE !",BLEU,-5,72)
    save(c,'bottes46.jpg')
def scene_reponse_b():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","ARSÈNE"]):
        y=1150+i*150; ok=(i==1)
        c.rect(130,y-60,950,y+60,(120,220,120) if ok else (180,180,195),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    tampon(c,760,1700,"RÉPONSE B !",(40,150,70),-8,90)
    save(c,'reponse_b.jpg')
def scene_alphonse_atchoum():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,210),(245,210,160))
    alphonse(c,280,1420,1.5,joues=False)
    for k in range(5): c.circ(240+k*18,1510+(k%2)*10,20,ROSE_BAP,w=2*SS)
    bulle(c,450,990,1050,1380,"ATCHOUM !\nPARDON…\nJE DEVAIS JUSTE\nVOUS FAIRE SIGNER",42,tail=(400,1420))
    save(c,'alphonse_atchoum.jpg')
def scene_cle_ouverte():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    cellule_barreaux(c,120,1080,960,1700)
    c.glow(540,1350,220,(255,240,150),160); cle(c,540,1350,1.0,-20)
    for k in range(5): bonbon(c,250+k*150,1780,ROSE,0.9)
    c.rect(60,960,1020,1060,CREME,r=20,w=LW); c.text(540,1010,"UNE CLÉ + DES BONBONS ROSES",44,fill=ROUGE,stroke=0)
    save(c,'cle_ouverte.jpg')
def scene_masque_noel():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,40),(110,40,60))
    masque_pn(c,540,1400,1.9)
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"UN MASQUE… DE PÈRE NOËL",50,stroke=5)
    c.text(540,1850,"SUPER INDICE…",70,fill=BLANC,stroke=7)
    save(c,'masque_noel.jpg')
def scene_caisse26():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 25",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse26.jpg')
def scene_cadenas():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1760,1080,1920,(130,135,150),w=5*SS)
    cellule_barreaux(c,80,1130,1000,1760)
    cadenas_geant(c,540,1500,1.3)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.text(270,1025,"CADENAS",60,fill=BLANC,stroke=7)
    c.text(540,1860,"POUR ALPHONSE",64,fill=BLANC,stroke=7)
    save(c,'cadenas.jpg')
def scene_patinoire():
    c=Canvas(); soir_neige(c); neige(c,40,6)
    patinoire(c,540,1880,1.0)
    for i,(x,sd) in enumerate([(300,11),(560,23),(800,31)]): patineur(c,x,1620+(i%2)*50,0.85,sd)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1150,"PATINOIRE",80,fill=GLACE,stroke=8)
    save(c,'patinoire.jpg')
def scene_poste():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,30,12)
    poste(c,540,1800,1.3)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"1 500 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"LA POSTE",64,fill=BLANC,stroke=7)
    save(c,'poste.jpg')
def scene_reste26():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=(40,150,70),stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste26.jpg')
def scene_plainte_arsene():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    arsene(c,270,1250,2.6)
    c.rect(520,1380,1000,1800,BLANC,r=10,w=LW); c.text(760,1450,"PLAINTE",56,fill=ROUGE,stroke=0)
    c.text(760,1560,"Chariot à",44,fill=STYLO,stroke=0); c.text(760,1630,"bonbons VOLÉ",44,fill=STYLO,stroke=0)
    c.text(540,1040,"ARSÈNE PORTE PLAINTE",64,fill=BLANC,stroke=7)
    save(c,'plainte_arsene.jpg')
def scene_police_gendarmes():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210)); c.rect(0,1760,1080,1920,(150,150,165),w=5*SS)
    agent(c,250,1400,1.6,sleep=False); agent(c,830,1400,1.6,gendarme=True,sleep=False)
    c.rect(400,1500,680,1800,BLANC,r=8,w=LW); c.text(540,1560,"PLAINTE",40,fill=ROUGE,stroke=0)
    for dx in (-1,1): c.line([(540+dx*120,1620),(540+dx*260,1500)],K,int(14*SS))
    c.text(250,1150,"À MOI !",76,fill=BLANC,stroke=8); c.text(800,1150,"NON, À MOI !",64,fill=JAUNE,stroke=8)
    tampon(c,540,1860,"ÉVIDEMMENT",ROUGE,-4,60)
    save(c,'police_gendarmes.jpg')
def scene_compte_cles():
    c=Canvas(); c.grad(0,0,1080,1920,(150,40,40),(90,20,30))
    for i in range(11):
        x=200+(i%4)*230; y=1220+(i//4)*200
        cle(c,x,y,0.5,random.Random(i).uniform(-30,30)); c.text(x-60,y-60,str(i+1),40,fill=JAUNE,stroke=5)
    c.rect(80,960,1000,1080,OR,r=24,w=6*SS); c.text(540,1020,"JE RECOMPTE : 11",64,fill=(60,20,20),stroke=0)
    save(c,'compte_cles.jpg')
def scene_douze_cles():
    c=Canvas(); c.grad(0,0,1080,1920,(235,225,210),(200,180,150))
    c.rect(160,1150,920,1800,BLANC,r=12,w=LW)
    c.text(540,1230,"CORDONNERIE",54,fill=(110,70,40),stroke=0)
    c.text(540,1380,"Clés mairie :",50,fill=(40,40,60),stroke=0)
    c.text(540,1560,"12",200,fill=ROUGE,stroke=10)
    c.text(540,1040,"LE CORDONNIER EN A FAIT…",54,fill=BLANC,stroke=7)
    save(c,'douze_cles.jpg')
def scene_lumiere_mairie():
    c=from_bg(OUTD+'mairie.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(10,10,40,170))); c.d=ImageDraw.Draw(c.img)
    c.glow(540,1450,200,(255,230,120),200)
    c.rect(460,1380,620,1520,(255,230,120),r=8,w=5*SS)
    cle(c,850,1800,0.6,-15); c.text(850,1690,"N°12 ?",50,fill=JAUNE,stroke=6)
    c.text(540,1050,"CE SOIR, DE LA LUMIÈRE",62,fill=BLANC,stroke=7); c.text(540,1140,"À LA MAIRIE…",70,fill=JAUNE,stroke=7)
    save(c,'lumiere_mairie.jpg')
def scene_question26():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A LA 12E CLÉ ?",56,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","LULU"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question26.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
