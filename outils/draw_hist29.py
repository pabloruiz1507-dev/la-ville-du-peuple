# Histoire 29 (19/12 soir, Jour 30) : PLAN C. Le maire et le médecin fouillent la mairie : bonbon rose sous le tapis, police + gendarmes
# cachés dans le placard. Le fauteuil du maire fait « crrr » : coussin recousu en laine rouge, le médecin opère → talkie étiqueté « PLAN C »
# + plan de la mairie, flèche rouge vers la CHEMINÉE (C comme Cheminée : le 24/12 quelqu'un descendra comme le Père Noël). Serrurier :
# « je fais faire la grille par le cordonnier » → non merci. 20h : talkie « Chef… le maire a trouvé le talkie » / « Parfait. C'était prévu. »
# / « Atchoum. » Détecteur côté prison : Madame A tricote ; cellule du banquier = oreiller + perruque en laine rouge + mot stylo bleu
# « Je suis innocent. Je vais le prouver. B. » → banquier évadé. Vote chef A banquier / B Madame A / C Arsène, 5 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist29.py SCENES_DIR/ [noms...]
# Réutilisables : fauteuil(c,x,base,s,recousu) ; cheminee(c,x,base,s) ; oreiller_perruque(c,x,y,s) ; ciseaux(c,x,y,s).
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon, agent
from draw_jour04 import bulle
from draw_hist05 import bonbon
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import papier_note
import draw_hist16; draw_hist16.OUTD=OUTD
from draw_hist16 import bureau_maire
import draw_jour14; draw_jour14.OUTD=OUTD
from draw_jour14 import cordonnier_perso
import draw_jour18; draw_jour18.OUTD=OUTD
from draw_jour18 import cellule_barreaux
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import mouchoir
import draw_hist23; draw_hist23.OUTD=OUTD
from draw_hist23 import tricot, aiguilles
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import maman
import draw_hist25; draw_hist25.OUTD=OUTD
from draw_hist25 import pelote
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import bonnet_pn
import draw_jour28; draw_jour28.OUTD=OUTD
from draw_jour28 import medecin, botte46
import draw_hist27; draw_hist27.OUTD=OUTD
from draw_hist27 import silhouette_pn
import draw_jour30; draw_jour30.OUTD=OUTD
from draw_jour30 import brin_laine, interieur_cellule
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); BLANC=(255,255,255); STYLO=(30,70,200)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55); LAINE=(205,35,45); GRIS=(90,95,110); BRIQUE=(180,80,60)

# ---------- éléments ----------
def fauteuil(c,x,base,s=1.0,recousu=True):
    "Fauteuil de maire en cuir bordeaux ; recousu=True : grosse couture en laine rouge sur le coussin."
    c.shadow((x-230*s,base-20,x+230*s,base+20),100,14,shape='rect')
    c.rect(x-200*s,base-640*s,x+200*s,base-260*s,(140,30,50),r=int(60*s),w=LW)   # dossier
    c.rect(x-250*s,base-330*s,x-160*s,base-60*s,(120,25,45),r=int(30*s),w=LW)   # accoudoirs
    c.rect(x+160*s,base-330*s,x+250*s,base-60*s,(120,25,45),r=int(30*s),w=LW)
    c.rect(x-180*s,base-300*s,x+180*s,base-170*s,(165,40,60),r=int(30*s),w=LW)  # coussin
    c.rect(x-170*s,base-170*s,x+170*s,base-60*s,(110,20,40),w=4*SS)
    for dx in (-140,140): c.rect(x+dx*s-15*s,base-60*s,x+dx*s+15*s,base,BOIS,w=4*SS)
    for k in range(5): c.circ(x+(k-2)*70*s,base-560*s,9*s,OR,w=2*SS)
    if recousu:
        y=base-235*s
        c.line([(x-140*s,y),(x+140*s,y)],LAINE,int(6*SS*s))
        for k in range(9):
            xx=x-130*s+k*32*s; c.line([(xx,y-22*s),(xx+14*s,y+22*s)],LAINE,int(8*SS*s))
def cheminee(c,x,base,s=1.0,feu=False):
    "Cheminée en briques avec conduit qui monte."
    c.rect(x-110*s,base-1000*s,x+110*s,base-420*s,BRIQUE,w=LW)
    c.rect(x-300*s,base-440*s,x+300*s,base,BRIQUE,w=LW)
    for yy in range(int(base-1000*s),int(base),int(50*s)):
        c.line([(x-300*s if yy>base-440*s else x-110*s,yy),(x+300*s if yy>base-440*s else x+110*s,yy)],(140,60,45),int(3*SS))
    c.rect(x-340*s,base-470*s,x+340*s,base-420*s,(120,80,60),r=8,w=4*SS)
    c.rect(x-190*s,base-330*s,x+190*s,base,(30,25,30),r=int(40*s),w=LW)
    if feu: c.glow(x,base-80*s,120*s,(255,160,60),200)
def ciseaux(c,x,y,s=1.0):
    c.circ(x-40*s,y+60*s,28*s,ROUGE,w=LW); c.circ(x+40*s,y+60*s,28*s,ROUGE,w=LW)
    c.line([(x-30*s,y+40*s),(x+40*s,y-120*s)],(200,200,210),int(14*SS*s)); c.line([(x+30*s,y+40*s),(x-40*s,y-120*s)],(200,200,210),int(14*SS*s))
def oreiller_perruque(c,x,y,s=1.0):
    "Oreiller blanc coiffé d'une perruque en laine rouge (leurre d'évasion)."
    c.rect(x-220*s,y-90*s,x+220*s,y+90*s,BLANC,r=int(60*s),w=LW)
    rnd=random.Random(7)
    for k in range(26):
        a=math.pi*(0.1+0.8*k/25); px=x+math.cos(a)*190*s; py=y-60*s-math.sin(a)*90*s
        c.line([(x+(px-x)*0.4,y-70*s),(px,py),(px+rnd.uniform(-20,20)*s,py+60*s)],LAINE,int(12*SS*s))
def P2(pts): return [(a*SS,b*SS) for a,b in pts]
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def salle_mairie(c):
    c.grad(0,0,1080,1920,(250,230,190),(225,190,140)); c.rect(0,1720,1080,1920,(170,110,70),w=5*SS)

# ---------- scènes ----------
def scene_fauteuil_hook():
    c=Canvas(); salle_mairie(c); c.glow(540,1450,380,(255,240,170),140)
    fauteuil(c,540,1860,1.3); talkie(c,880,1200,0.9)
    c.rect(60,960,1020,1090,ROUGE,r=22,w=6*SS); c.text(540,1025,"DANS MON FAUTEUIL ?!",64,stroke=6)
    save(c,'fauteuil_hook.jpg')
def scene_fouille():
    c=Canvas(); salle_mairie(c)
    medecin(c,820,1560,2.0); pelote(c,300,1800,0.6,LAINE)
    c.text(540,1040,"ON FOUILLE TOUT",72,fill=ROUGE,stroke=7)
    save(c,'fouille.jpg')
def scene_bonbon_tapis():
    c=Canvas(); salle_mairie(c)
    c.d.polygon(P2([(60,1650),(1020,1650),(1060,1860),(20,1860)]),fill=(170,40,60),outline=K,width=int(6*SS))
    c.d.polygon(P2([(200,1650),(700,1650),(640,1500),(240,1520)]),fill=(200,70,90),outline=K,width=int(6*SS))
    bonbon(c,450,1600,ROSE,1.6)
    c.text(540,1040,"SOUS LE TAPIS…",72,fill=BLANC,stroke=7); tampon(c,540,1250,"ÉVIDEMMENT",ROUGE,-6,90)
    save(c,'bonbon_tapis.jpg')
def scene_placard():
    c=Canvas(); salle_mairie(c)
    c.rect(150,1000,930,1860,BOIS,w=LW); c.rect(190,1040,890,1820,(60,45,40),w=4*SS)
    c.line([(540,1040),(540,1820)],K,int(10*SS))
    agent(c,365,1500,1.6,sleep=False); agent(c,715,1500,1.6,gendarme=True,sleep=False)
    c.text(540,1880,"CHACUN DE SON CÔTÉ",56,fill=JAUNE,stroke=6)
    save(c,'placard.jpg')
def scene_fauteuil_crrr():
    c=Canvas(); salle_mairie(c); fauteuil(c,540,1860,1.3)
    c.text(540,1100,"« CRRR »",140,fill=ROUGE,stroke=10)
    save(c,'fauteuil_crrr.jpg')
def scene_coussin_recousu():
    c=Canvas(); c.grad(0,0,1080,1920,(120,25,45),(165,40,60)); c.glow(540,1400,400,(255,200,200),60)
    c.rect(100,1150,980,1700,(165,40,60),r=60,w=LW)
    y=1420; c.line([(150,y),(930,y)],LAINE,int(10*SS))
    for k in range(13):
        xx=170+k*60; c.line([(xx,y-40),(xx+26,y+40)],LAINE,int(14*SS))
    pelote(c,880,1800,0.6,LAINE)
    c.text(540,1040,"RECOUSU…",90,fill=BLANC,stroke=8); c.text(540,1880,"EN LAINE ROUGE",62,fill=JAUNE,stroke=6)
    save(c,'coussin_recousu.jpg')
def scene_operation():
    c=Canvas(); c.grad(0,0,1080,1920,(230,245,250),(180,215,230))
    medecin(c,250,1520,1.9); ciseaux(c,640,1300,1.2); talkie(c,840,1650,1.0)
    c.glow(840,1600,150,(255,255,200),120)
    c.text(540,1040,"OPÉRATION !",90,fill=ROUGE,stroke=8)
    save(c,'operation.jpg')
def scene_etiquette_planc():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(40,90,60)); talkie(c,540,1650,1.5,ondes=False)
    c.rect(330,1180,750,1340,CREME,r=14,w=LW); c.text(540,1262,"PLAN C",80,fill=ROUGE,stroke=0)
    c.text(540,1040,"UNE ÉTIQUETTE",70,fill=JAUNE,stroke=7)
    save(c,'etiquette_planc.jpg')
def scene_plan_cheminee():
    c=Canvas(); c.grad(0,0,1080,1920,(60,80,130),(30,40,80))
    c.rect(90,1000,990,1800,(240,245,255),r=10,w=LW)
    for k in range(10): c.line([(90+k*90,1000),(90+k*90,1800)],(170,190,230),int(2*SS)); c.line([(90,1000+k*80),(990,1000+k*80)],(170,190,230),int(2*SS))
    c.rect(170,1150,560,1450,None,w=6*SS); c.text(365,1300,"BUREAU",40,fill=BLEU,stroke=0)
    c.rect(600,1150,910,1700,None,w=6*SS); c.text(755,1600,"SALLE",40,fill=BLEU,stroke=0)
    c.rect(700,1110,810,1190,BRIQUE,w=5*SS)
    c.line([(250,1650),(500,1580),(700,1300),(750,1200)],ROUGE,int(16*SS)); c.d.polygon(P2([(720,1180),(790,1170),(760,1240)]),fill=ROUGE)
    c.text(540,1870,"→ MA CHEMINÉE",64,fill=JAUNE,stroke=7)
    save(c,'plan_cheminee.jpg')
def scene_c_cheminee():
    c=Canvas(); salle_mairie(c); cheminee(c,540,1860,1.0)
    c.text(540,1040,"C COMME…",90,fill=BLEU,stroke=8); c.text(540,1180,"CHEMINÉE !",110,fill=ROUGE,stroke=9)
    save(c,'c_cheminee.jpg')
def scene_pere_noel_cheminee():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,40),(40,35,80))
    for k in range(40): c.circ(random.Random(k).uniform(0,1080),random.Random(k+50).uniform(960,1500),4,BLANC,w=0)
    c.rect(0,1500,1080,1920,(220,225,240),w=5*SS); c.rect(340,1150,740,1560,BRIQUE,w=LW); c.rect(310,1120,770,1180,(120,80,60),w=4*SS)
    botte46(c,470,1110,1.0,False); botte46(c,620,1110,1.0,False)
    c.rect(200,1650,880,1770,CREME,r=20,w=LW); c.text(540,1710,"LE 24 DÉCEMBRE",56,fill=ROUGE,stroke=0)
    c.text(540,1040,"COMME LE PÈRE NOËL",60,fill=JAUNE,stroke=6)
    save(c,'pere_noel_cheminee.jpg')
def scene_serrurier_non():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    cordonnier_perso(c,280,1420,3.0)
    bulle(c,480,980,1050,1300,"JE LA FAIS\nFAIRE PAR LE\nCORDONNIER.",46,tail=(470,1300))
    tampon(c,700,1650,"NON MERCI",ROUGE,-8,100)
    save(c,'serrurier_non.jpg')
def scene_vingt_heures():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(50,45,80))
    c.circ(780,1250,170,BLANC,w=LW); c.line([(780,1250),(780,1120)],K,int(12*SS)); c.line([(780,1250),(680,1250)],K,int(12*SS))
    talkie(c,300,1600,1.2)
    c.text(540,1880,"20:00 PILE",80,fill=ROUGE,stroke=8)
    save(c,'vingt_heures.jpg')
def scene_talkie_trouve():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(40,90,60)); talkie(c,300,1560,1.3)
    bulle(c,470,1000,1050,1400,"CHEF… LE\nMAIRE A\nTROUVÉ LE\nTALKIE.",48,tail=(440,1400))
    save(c,'talkie_trouve.jpg')
def scene_cetait_prevu():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,110)); talkie(c,780,1600,1.2)
    bulle(c,40,1000,700,1320,"PARFAIT.\nC'ÉTAIT PRÉVU.",54,col=BLEU,tail=(700,1380))
    c.text(540,1880,"…PRÉVU ?!",80,fill=ROUGE,stroke=8)
    save(c,'cetait_prevu.jpg')
def scene_atchoum_voix():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,110)); talkie(c,540,1650,1.3)
    c.text(540,1150,"« ATCHOUM. »",130,fill=ROUGE,stroke=10); mouchoir(c,880,1800,0.5)
    save(c,'atchoum_voix.jpg')
def scene_detecteur_prison():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,30),(80,40,50))
    detecteur_atchoum(c,330,1880,0.8,alarme=True)
    c.rect(600,1300,1020,1860,(150,155,170),w=LW); cellule_barreaux(c,640,1360,980,1820)
    c.rect(620,1220,1000,1300,CREME,r=14,w=4*SS); c.text(810,1260,"PRISON",48,fill=ROUGE,stroke=0)
    c.text(540,1040,"CÔTÉ PRISON !",84,fill=JAUNE,stroke=8)
    save(c,'detecteur_prison.jpg')
def scene_madame_tricote():
    c=Canvas(); interieur_cellule(c)
    maman(c,330,1450,2.0); aiguilles(c,330,1700,1.2); pelote(c,180,1800,0.7,LAINE)
    bulle(c,500,1000,1050,1300,"CE N'EST\nPAS MOI,\nMON PETIT.",48,col=ROSE,tail=(480,1350))
    cellule_barreaux(c,40,1330,620,1880)
    save(c,'madame_tricote.jpg')
def scene_banquier_couverture():
    c=Canvas(); interieur_cellule(c)
    c.rect(150,1560,930,1700,BOIS,w=LW); c.d.ellipse(P(180,1380,900,1640),fill=(90,120,200),outline=K,width=int(6*SS))
    c.text(700,1300,"ZZZ…",80,fill=BLANC,stroke=7)
    cellule_barreaux(c,60,990,1020,1860)
    c.rect(220,990,860,1090,CREME,r=20,w=LW); c.text(540,1040,"LE BANQUIER DORT",50,fill=BLEU,stroke=0)
    save(c,'banquier_couverture.jpg')
def scene_oreiller_perruque():
    c=Canvas(); interieur_cellule(c); c.glow(540,1450,350,(255,240,200),120)
    c.rect(150,1600,930,1740,BOIS,w=LW); oreiller_perruque(c,540,1500,1.4)
    c.d.ellipse(P(600,1560,1000,1720),fill=(90,120,200),outline=K,width=int(6*SS))
    c.text(540,1040,"UN OREILLER !",90,fill=ROUGE,stroke=8); c.text(540,1880,"+ PERRUQUE EN LAINE",58,fill=JAUNE,stroke=6)
    save(c,'oreiller_perruque.jpg')
def scene_mot_innocent():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    papier_note(c,90,1000,990,1720,["JE SUIS","INNOCENT.","JE VAIS LE","PROUVER.","— B."],62)
    c.text(540,1850,"AU STYLO BLEU",60,fill=JAUNE,stroke=6)
    save(c,'mot_innocent.jpg')
def scene_qui_eternue():
    c=Canvas(); interieur_cellule(c)
    cellule_barreaux(c,300,1200,780,1820)
    c.text(540,1050,"CELLULE VIDE…",80,fill=BLANC,stroke=8)
    tampon(c,540,1500,"ÉVADÉ",ROUGE,-8,120)
    c.text(540,1880,"ALORS QUI A ÉTERNUÉ ?",56,fill=JAUNE,stroke=6)
    save(c,'qui_eternue.jpg')
def scene_question29():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 5 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question29.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
