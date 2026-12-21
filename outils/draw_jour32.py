# Jour 32 (21/12) : pas de commentaires → piste de plumes jusqu'à la PATINOIRE : Madame A patine en tricotant (« la porte était ouverte »).
# La 13e clé a disparu de la poche du maire, remplacée par un bonbon rose. Caisse 4 940 + 3 520 = 8 460.
# Construit : SERRURE À EMPREINTES 600 (cellule mamie), ALARME ANTI-DINDE 300, BOUCHERIE 2 500 → RESTE 5 060 €.
# Boucher : la plume est du carton peint au stylo bleu. Arsène vend des bonbons-dindes (police + gendarmes en achètent).
# Bijoutier : montre en or commandée la semaine dernière, payée en bonbons roses, client signé « M. ».
# Midi : alarme sonne, costume de dinde VIDE pendu au sapin géant, 2 trous pour les yeux à 2 hauteurs → ils étaient DEUX.
# Mot découpé dans le journal : « Plus que 3 jours. Plan E. » Vote chef A banquier / B Madame A / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour32.py SCENES_DIR/ [noms...]
# Réutilisables : serrure_empreinte(), alarme_dinde(), boucherie(), boucher(), bonbon_dinde(), costume_dinde(), mot_decoupe().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist30 import dinde, plume, soir, cartouche, DINDE, PLUME
from draw_hist15 import papier_note
import draw_jour16; draw_jour16.OUTD=OUTD
from draw_jour16 import montre_or, bijoutier
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import patinoire, patineur
from draw_jour24 import sapin_noel
from draw_jour28 import botte46
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=4940
DEP=[("Serrure à empreintes",600),("Alarme anti-dinde",300),("Boucherie",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
GLACE=(200,235,255)

# ---------- éléments ----------
def serrure_empreinte(c,x,y,s=1.0):
    "Boîtier de serrure avec écran d'empreinte digitale (spirale)."
    c.rect(x-140*s,y-200*s,x+140*s,y+200*s,(70,75,90),r=24,w=LW)
    c.rect(x-100*s,y-150*s,x+100*s,y+60*s,(120,220,160),r=16,w=4*SS)
    for k in range(5): c.d.arc(P(x-15*s-k*14*s,y-60*s-k*14*s,x+15*s+k*14*s,y-30*s+k*14*s),200,520,fill=(30,110,70),width=int(4*SS))
    c.circ(x,y+130*s,28*s,(255,60,60),w=4*SS)
def alarme_dinde(c,x,base,s=1.0,sonne=False):
    "Poteau d'alarme avec gyrophare et pancarte plume barrée."
    c.rect(x-18*s,base-520*s,x+18*s,base,GRIS,r=6,w=4*SS)
    if sonne: c.glow(x,base-600*s,200*s,(255,80,60),200)
    c.d.chord(P(x-90*s,base-680*s,x+90*s,base-520*s),180,360,fill=(255,60,50) if sonne else (180,60,60),outline=K,width=LW)
    c.rect(x-110*s,base-525*s,x+110*s,base-495*s,(60,60,70),r=6,w=3*SS)
    c.rect(x-150*s,base-430*s,x+150*s,base-250*s,BLANC,r=16,w=LW)
    plume(c,x,base-340*s,0.45*s,ang=-30)
    c.line([(x-110*s,base-410*s),(x+110*s,base-270*s)],ROUGE,int(12*SS))
    if sonne:
        for a in (-1,1):
            for k in range(3): c.d.arc(P(x-(150+k*50)*s*1,base-(680+k*40)*s,x+(150+k*50)*s,base-(520-k*40)*s),200 if a<0 else 300,240 if a<0 else 340,fill=JAUNE,width=int(7*SS))
def boucherie(c,cx,base,s=1.0):
    w,h=620*s,480*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(250,235,225),r=16,w=LW)
    for k in range(8):
        col=ROUGE if k%2==0 else BLANC
        c.poly([(cx-w/2-20+k*(w+40)/8,base-h-10),(cx-w/2-20+(k+1)*(w+40)/8,base-h-10),(cx-w/2-20+(k+1)*(w+40)/8,base-h+90*s),(cx-w/2-20+k*(w+40)/8,base-h+90*s)],col,w=3*SS)
    c.rect(cx-w/2+30,base-h-130*s,cx+w/2-30,base-h-20*s,(170,40,50),r=14,w=LW)
    c.text(cx,base-h-75*s,"BOUCHERIE",int(70*s),fill=BLANC,stroke=0)
    c.rect(cx-240*s,base-300*s,cx+60*s,base-60*s,(200,230,255),r=10,w=4*SS)
    for k in range(3): c.d.ellipse(P(cx-220*s+k*90*s,base-180*s,cx-150*s+k*90*s,base-90*s),fill=(220,110,110),outline=K,width=3*SS)
    c.rect(cx+110*s,base-320*s,cx+240*s,base,(150,60,60),r=10,w=LW)
def boucher(c,x,y,s=1.0):
    "Boucher : grand tablier blanc taché, toque, gros couteau."
    person(c,x,y,s,seed=71)
    c.rect(x-45*s,y+45*s,x+45*s,y+190*s,BLANC,r=14,w=4*SS)
    c.circ(x-15*s,y+110*s,9*s,(220,90,90),w=0); c.circ(x+20*s,y+160*s,7*s,(220,90,90),w=0)
    c.rect(x-32*s,y-95*s,x+32*s,y-30*s,BLANC,r=12,w=4*SS)
def bonbon_dinde(c,x,y,s=1.0):
    "Sucette rose en forme de dinde."
    c.line([(x,y+60*s),(x,y+260*s)],BLANC,int(10*SS))
    for k in range(5):
        a=math.radians(200+k*35); c.d.ellipse(P(x+math.cos(a)*70*s-30*s,y+math.sin(a)*70*s-40*s,x+math.cos(a)*70*s+30*s,y+math.sin(a)*70*s+40*s),fill=(255,150,190),outline=K,width=3*SS)
    c.circ(x,y,70*s,ROSE,w=4*SS); c.circ(x+40*s,y-60*s,30*s,ROSE,w=3*SS)
    c.circ(x+48*s,y-66*s,6*s,K,w=0)
def costume_dinde(c,x,base,s=1.0):
    "Costume de dinde vide, pendu, avec 2 trous pour les yeux à 2 hauteurs."
    c.line([(x,base-1000*s),(x,base-760*s)],K,int(6*SS))
    for k in range(7):
        a=math.radians(210+k*20); r=260*s
        c.d.ellipse(P(x+math.cos(a)*r-55*s,base-520*s+math.sin(a)*r-90*s,x+math.cos(a)*r+55*s,base-520*s+math.sin(a)*r+90*s),fill=(170,110,55),outline=K,width=4*SS)
    c.poly([(x-200*s,base-760*s),(x+200*s,base-760*s),(x+230*s,base-120*s),(x+80*s,base-60*s),(x,base-120*s),(x-80*s,base-60*s),(x-230*s,base-120*s)],DINDE,w=LW)
    for (dx,dy) in ((-60,-620),(60,-620)): c.d.ellipse(P(x+dx*s-28*s,base+dy*s-20*s,x+dx*s+28*s,base+dy*s+20*s),fill=K)
    for (dx,dy) in ((-50,-360),(50,-360)): c.d.ellipse(P(x+dx*s-22*s,base+dy*s-16*s,x+dx*s+22*s,base+dy*s+16*s),fill=K)
def mot_decoupe(c,x0,y0,lignes,size=64):
    "Mot en lettres découpées dans le journal (chaque lettre sur un petit carré de couleur)."
    rnd=random.Random(7)
    for i,l in enumerate(lignes):
        n=len(l); w=size*0.78
        for j,ch in enumerate(l):
            if ch==' ': continue
            xx=x0-(n*w)/2+j*w+w/2; yy=y0+i*size*1.5+rnd.uniform(-8,8)
            col=rnd.choice(((245,245,235),(255,240,180),(220,230,250),(250,215,215)))
            c.rect(xx-w/2+3,yy-size*0.6,xx+w/2-3,yy+size*0.6,col,r=4,w=3*SS)
            c.text(xx,yy,ch,int(size*rnd.uniform(0.75,0.95)),fill=rnd.choice((K,(40,40,60),ROUGE,STYLO)),stroke=0)
def nuit_plumes(c):
    c.grad(0,0,1080,1920,(30,35,80),(90,70,140)); neige(c,30,4)

# ---------- scènes ----------
def scene_dinde_nuit():
    c=Canvas(); nuit_plumes(c); c.rect(0,1750,1080,1920,(240,245,255),w=4*SS)
    dinde(c,720,1800,0.75,bottes=True)
    rnd=random.Random(4)
    for k in range(9): plume(c,rnd.uniform(80,480),rnd.uniform(1150,1780),0.35,ang=rnd.uniform(-80,80))
    c.text(300,1060,"DES PLUMES",76,fill=JAUNE,stroke=8); c.text(300,1150,"PARTOUT !",76,fill=JAUNE,stroke=8)
    save(c,'dinde_nuit.jpg')
def scene_jour32():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 32",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"PLAN E",56,fill=BLEU,stroke=0)
    save(c,'jour32.jpg')
def scene_piste_plumes():
    c=Canvas(); sky(c,h=1920); grass(c,1700); neige(c,20,5); c.rect(0,1700,1080,1920,(245,248,255),w=0)
    patinoire(c,700,1880,0.7)
    for k in range(7): plume(c,120+k*70,1820-k*80,0.3,ang=-40+k*10)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,f"{HAB} HABITANTS",76,fill=BLEU,stroke=0)
    c.text(700,1560,"PATINOIRE",56,fill=BLEU,stroke=6)
    save(c,'piste_plumes.jpg')
def scene_madame_patine():
    c=Canvas(); sky(c,h=1920); neige(c,20,5)
    patinoire(c,540,1900,1.1)
    maman(c,540,1380,2.0); aiguilles(c,540,1620,1.2); pelote(c,800,1760,0.7,LAINE)
    for k in range(3): c.d.arc(P(260-k*30,1620-k*30,820+k*30,1860+k*30),200,340,fill=BLANC,width=int(6*SS))
    c.text(540,1060,"ELLE PATINE…",72,fill=ROSE,stroke=8); c.text(540,1160,"EN TRICOTANT",60,fill=BLANC,stroke=7)
    save(c,'madame_patine.jpg')
def scene_porte_ouverte():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    maman(c,300,1500,2.0); aiguilles(c,300,1740,1.0)
    bulle(c,420,980,1050,1330,"JE SUIS SORTIE\nPRENDRE L'AIR,\nMON PETIT. LA\nPORTE ÉTAIT\nOUVERTE.",40,col=ROSE,tail=(440,1400))
    save(c,'porte_ouverte.jpg')
def scene_poche():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    c.rect(300,1050,800,1700,(60,70,120),r=40,w=LW); c.rect(360,1250,740,1650,(45,55,100),r=30,w=LW)
    c.text(550,1180,"?",120,fill=JAUNE,stroke=8)
    c.text(550,1850,"AVEC QUELLE CLÉ ?",60,fill=ROUGE,stroke=7)
    save(c,'poche.jpg')
def scene_bonbon_poche():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(240,1200,840,1800,(60,70,120),r=40,w=LW); c.rect(300,1300,780,1760,(45,55,100),r=30,w=LW)
    bonbon(c,540,1450,ROSE,2.6)
    c.text(540,1040,"LA 13E CLÉ ?",80,fill=BLANC,stroke=8)
    c.text(540,1880,"DISPARUE !",64,fill=ROUGE,stroke=7)
    save(c,'bonbon_poche.jpg')
def scene_caisse32():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 31",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse32.jpg')
def scene_serrure_empreinte():
    c=Canvas(); interieur_cellule(c)
    cellule_barreaux(c,60,1250,1020,1860)
    serrure_empreinte(c,540,1500,1.2)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"EMPREINTES",58,fill=VERT,stroke=7)
    c.text(540,1180,"FINI LES CLÉS !",64,fill=JAUNE,stroke=7)
    save(c,'serrure_empreinte.jpg')
def scene_alarme_dinde():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    alarme_dinde(c,540,1820,1.4)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    c.text(270,1025,"ANTI-DINDE",58,fill=ROUGE,stroke=7)
    save(c,'alarme_dinde.jpg')
def scene_boucherie():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    boucherie(c,540,1820,1.0)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'boucherie.jpg')
def scene_reste32():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste32.jpg')
def scene_plume_carton():
    c=Canvas(); c.grad(0,0,1080,1920,(250,235,225),(230,200,190))
    boucher(c,260,1560,2.0)
    plume(c,760,1500,1.2,ang=-60,col=(200,170,120))
    for k in range(5): c.line([(700+k*20,1330+k*60),(780+k*20,1300+k*60)],STYLO,int(6*SS))
    bulle(c,40,970,1040,1220,"C'EST DU CARTON…\nPEINT AU STYLO BLEU !",52,tail=(250,1300))
    save(c,'plume_carton.jpg')
def scene_arsene_dinde():
    c=Canvas(); soir(c)
    arsene(c,540,1350,1.5); bonbon_dinde(c,800,1250,1.1); bonbon_dinde(c,280,1250,1.1)
    agent(c,170,1600,1.1,sleep=False); agent(c,910,1600,1.1,gendarme=True,sleep=False)
    c.text(540,1040,"BONBONS-DINDES",76,fill=ROSE,stroke=8)
    save(c,'arsene_dinde.jpg')
def scene_bijoutier_montre():
    c=Canvas(); c.grad(0,0,1080,1920,(225,210,245),(180,160,220))
    bijoutier(c,260,1450,1.8); montre_or(c,780,1500,0.9)
    bulle(c,40,970,1040,1220,"COMMANDÉE LA SEMAINE\nDERNIÈRE. PAYÉE EN\nBONBONS ROSES.",44,tail=(260,1300))
    save(c,'bijoutier_montre.jpg')
def scene_lettre_m():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    papier_note(c,240,1080,840,1700,[""])
    c.text(540,1180,"CLIENT :",56,fill=(40,40,60),stroke=0)
    c.text(540,1420,"M.",260,fill=STYLO,stroke=0)
    c.text(540,1850,"UNE SEULE LETTRE…",58,fill=JAUNE,stroke=6)
    save(c,'lettre_m.jpg')
def scene_alarme_sonne():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    ov=Image.new('RGBA',c.img.size,(255,40,40,60)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    alarme_dinde(c,540,1820,1.4,sonne=True)
    c.text(540,1040,"MIDI : DRING !!!",84,fill=JAUNE,stroke=9)
    save(c,'alarme_sonne.jpg')
def scene_costume_sapin():
    c=Canvas(); sky(c,h=1920); grass(c,1820); neige(c,25,6)
    sapin_noel(c,540,1880,0.95)
    costume_dinde(c,700,1720,0.65)
    c.text(540,1020,"LE COSTUME… VIDE",72,fill=ROUGE,stroke=8)
    save(c,'costume_sapin.jpg')
def scene_deux_trous():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    costume_dinde(c,540,1920,1.15)
    c.circ(475,1205,60,None,w=6*SS) if False else None
    c.text(880,1210,"ICI",56,fill=ROUGE,stroke=6); c.text(880,1500,"ET ICI",56,fill=ROUGE,stroke=6)
    c.line([(800,1210),(650,1210)],ROUGE,int(8*SS)); c.line([(780,1500),(640,1505)],ROUGE,int(8*SS))
    c.text(540,1020,"2 HAUTEURS ?",80,fill=JAUNE,stroke=8)
    save(c,'deux_trous.jpg')
def scene_deux_dedans():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.text(540,1400,"2",480,fill=ROUGE,stroke=14)
    c.text(540,1080,"ILS ÉTAIENT",80,fill=BLANC,stroke=8)
    c.text(540,1800,"DANS LA DINDE",80,fill=JAUNE,stroke=8)
    save(c,'deux_dedans.jpg')
def scene_plan_e():
    c=Canvas(); c.grad(0,0,1080,1920,(245,240,225),(220,210,190))
    c.rect(80,1000,1000,1720,(250,250,240),r=12,w=LW)
    mot_decoupe(c,540,1180,["PLUS QUE","3 JOURS.","PLAN E"],80)
    c.text(540,1850,"DÉCOUPÉ DANS LE JOURNAL",48,fill=ROUGE,stroke=6)
    save(c,'plan_e.jpg')
def scene_question_e():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.text(320,1380,"E",380,fill=JAUNE,stroke=14); c.text(760,1380,"M",380,fill=STYLO,stroke=14)
    c.text(540,1060,"E COMME QUOI ?",76,fill=BLANC,stroke=8)
    c.text(540,1800,"ET QUI EST M ?",76,fill=ROUGE,stroke=8)
    save(c,'question_e.jpg')
def scene_question32():
    J.scene_question31()
    c=from_bg(OUTD+'question31.jpg')
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 3 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    save(c,'question32.jpg'); os.remove(OUTD+'question31.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
