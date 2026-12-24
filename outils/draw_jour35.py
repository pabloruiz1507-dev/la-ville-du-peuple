# Jour 35 (24/12, veille du couronnement) : pas de commentaires → le FORGERON a fabriqué une COURONNE avec les 12 vieilles clés
# fondues, pour un client masqué payé en bonbons roses, TOUR DE TÊTE 62 cm. Têtes mesurées : Arsène 54, Madame A 56,
# banquier 62, Alphonse 62 (jumeaux !). Caisse 5 600 + 3 520 = 9 120. Construit : DÉTECTEUR DE MASQUES 800, BARRIÈRE DE SAPINS 400,
# CHOCOLATERIE 2 500 → RESTE 5 420 €. Test du détecteur : banquier et Alphonse = vrais visages. Lulu apporte un cadeau « du Chef » :
# mètre ruban + mot découpé « Ce soir, la couronne ira sur la bonne tête. 62. » Vote : qui est le Chef ? A banquier / B Alphonse / C autre.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour35.py SCENES_DIR/ [noms...]
# Réutilisables : metre_ruban(), detecteur_masques(), chocolaterie(), chocolatier(), barriere_sapins(), paquet_cadeau(), tete_mesuree().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour34 as J34
from draw_jour34 import *
OUTD=sys.argv[1]
for m in (J34,J,H,H32,J33,J32): m.OUTD=OUTD
from draw_jour31 import forge, forgeron, interieur_forge
from draw_jour28 import banquier
from draw_jour18 import alphonse
from draw_jour25 import lulu
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5600
DEP=[("Détecteur de masques",800),("Barrière de sapins",400),("Chocolaterie",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
CHOCO=(110,60,30)

# ---------- éléments ----------
def metre_ruban(c,x0,y0,x1,y1,label=True):
    "Mètre ruban jaune avec graduations, étiré entre deux points (horizontal conseillé)."
    c.rect(x0,y0,x1,y1,JAUNE,r=6,w=4*SS)
    n=int((x1-x0)/30)
    for k in range(n+1):
        xx=x0+k*30; hh=(y1-y0)*(0.6 if k%5==0 else 0.3)
        c.line([(xx,y0),(xx,y0+hh)],K,3*SS)
        if label and k%5==0 and k>0: c.text(xx,y1-14,str(k*2),22,fill=K,stroke=0)
def tete_mesuree(c,x,y,qui,cm,s=1.0):
    "Tête + mètre autour du front + étiquette du tour de tête."
    if qui=='arsene': arsene(c,x,y,s)
    elif qui=='madame_a': maman(c,x,y,s)
    elif qui=='banquier': banquier(c,x,y,s)
    else: alphonse(c,x,y,s,joues=False)
    c.rect(x-80*s,y-48*s,x+80*s,y-30*s,JAUNE,r=4,w=3*SS)
    c.rect(x-95*s,y-155*s,x+95*s,y-95*s,BLANC,r=14,w=4*SS)
    c.text(x,y-125*s,f"{cm} CM",int(40*s),fill=ROUGE if cm==62 else (40,40,60),stroke=0)
def detecteur_masques(c,cx,base,s=1.0,tire=False):
    "Portique gris avec voyant, et deux mains mécaniques qui tirent sur les joues."
    c.rect(cx-230*s,base-620*s,cx-170*s,base,FER,r=8,w=LW); c.rect(cx+170*s,base-620*s,cx+230*s,base,FER,r=8,w=LW)
    c.rect(cx-250*s,base-700*s,cx+250*s,base-600*s,(120,120,140),r=14,w=LW)
    c.text(cx,base-650*s,"DÉTECTEUR",int(46*s),fill=JAUNE,stroke=4)
    c.circ(cx,base-740*s,30*s,ROUGE if tire else VERT,w=4*SS)
    for k in (-1,1):
        x0=cx+k*170*s; x1=cx+k*(95 if tire else 120)*s
        c.line([(x0,base-420*s),(x1,base-420*s)],FER,int(16*SS))
        c.circ(x1,base-420*s,26*s,(255,220,180),w=4*SS)
def barriere_sapins(c,y,n=8,s=0.35):
    for k in range(n): sapin_noel(c,70+k*(940/(n-1)),y,s)
def chocolaterie(c,cx,base,s=1.0):
    w,h=640*s,500*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(240,215,190),r=16,w=LW)
    c.rect(cx-w/2+20,base-h-130*s,cx+w/2-20,base-h-20*s,CHOCO,r=14,w=LW)
    c.text(cx,base-h-75*s,"CHOCOLATERIE",int(56*s),fill=CREME,stroke=0)
    for k in range(7): c.circ(cx-w/2+45*s+k*92*s,base-h,26*s,CHOCO,w=3*SS)
    c.rect(cx-w/2+40*s,base-h+50*s,cx+60*s,base-70*s,(220,240,255),r=10,w=4*SS)
    for k in range(3):
        bx=cx-w/2+90*s+k*120*s; c.rect(bx-40*s,base-200*s,bx+40*s,base-120*s,CHOCO,r=6,w=3*SS)
        c.line([(bx,base-200*s),(bx,base-120*s)],(80,40,20),4*SS)
    c.rect(cx+120*s,base-330*s,cx+260*s,base,CHOCO,r=10,w=LW)
def paquet_cadeau(c,x,y,s=1.0,col=ROUGE):
    c.rect(x-110*s,y-100*s,x+110*s,y+100*s,col,r=10,w=LW)
    c.rect(x-18*s,y-100*s,x+18*s,y+100*s,JAUNE,r=0,w=3*SS); c.rect(x-110*s,y-18*s,x+110*s,y+18*s,JAUNE,r=0,w=3*SS)
    for k in (-1,1): c.d.ellipse(P(x+k*60*s-50*s,y-160*s,x+k*60*s+50*s,y-100*s),fill=JAUNE,outline=K,width=int(4*SS))
def nuit_bleue(c): c.grad(0,0,1080,1920,(30,35,80),(100,70,140))

# ---------- scènes ----------
def scene_hook35():
    c=Canvas(); nuit_bleue(c); neige(c,25,3)
    c.glow(540,1500,320,(255,230,120),170); couronne(c,540,1640,2.0)
    c.text(540,1010,"MINUIT :",96,fill=BLANC,stroke=8); c.text(540,1120,"ON VOLE MA MAIRIE",76,fill=ROUGE,stroke=8)
    c.rect(330,1200,750,1290,CREME,r=20,w=4*SS); c.text(540,1245,"PLUS QUE 12 H",54,fill=BLEU,stroke=0)
    save(c,'hook35.jpg')
def scene_jour35():
    c=from_bg(OUTD+'village.jpg'); neige(c,20,4)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 35",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"24 DÉCEMBRE",54,fill=STYLO,stroke=0)
    save(c,'jour35.jpg')
def scene_hab35():
    c=Canvas(); soir(c); neige(c,25,5); neige_sol(c)
    sapin_noel(c,540,1890,0.8)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,f"{HAB} HABITANTS",76,fill=BLEU,stroke=0)
    c.text(540,1200,"LA VEILLE DE NOËL",66,fill=JAUNE,stroke=7)
    save(c,'hab35.jpg')
def scene_forge35():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,6); neige_sol(c,1780)
    forge(c,540,1780,1.1)
    c.rect(140,980,940,1090,CREME,r=24,w=LW); c.text(540,1035,"À LA FORGE !",70,fill=(90,90,100),stroke=0)
    save(c,'forge35.jpg')
def scene_forgeron_couronne():
    c=Canvas(); interieur_forge(c)
    forgeron(c,260,1460,2.0)
    c.glow(780,1650,200,(255,220,120),150); couronne(c,780,1720,1.3)
    bulle(c,40,960,1040,1240,"UN CLIENT MASQUÉ M'A\nCOMMANDÉ UNE COURONNE.",46,col=(90,90,100),tail=(260,1320))
    save(c,'forgeron_couronne.jpg')
def scene_couronne_cles():
    c=Canvas(); interieur_forge(c)
    for k in range(12):
        a=k/12*2*math.pi; cle_bonbon(c,540+330*math.cos(a),1500+260*math.sin(a),0.8)
    c.glow(540,1500,220,(255,220,120),160); couronne(c,540,1580,1.6)
    c.text(540,1030,"FAITE AVEC LES",66,fill=BLANC,stroke=7); c.text(540,1120,"12 VIEILLES CLÉS !",76,fill=JAUNE,stroke=8)
    save(c,'couronne_cles.jpg')
def scene_tour_tete():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(240,200,140))
    for k in range(4): bonbon(c,200+k*220,1820,ROSE,1.3)
    metre_ruban(c,90,1420,990,1500)
    c.text(540,1030,"TOUR DE TÊTE :",72,fill=(90,60,30),stroke=0)
    c.text(540,1230,"62 CM",200,fill=ROUGE,stroke=12)
    save(c,'tour_tete.jpg')
def scene_grosse_tete():
    c=Canvas(); c.grad(0,0,1080,1920,(220,235,255),(170,200,240))
    c.glow(540,1500,360,(255,255,255),160)
    c.d.ellipse(P(240,1180,840,1800),fill=(255,215,180),outline=K,width=LW)
    c.rect(220,1300,860,1340,JAUNE,r=6,w=4*SS)
    for dx in (-120,120): c.circ(540+dx,1450,40,BLANC,w=4*SS); c.circ(540+dx,1455,16,K,w=0)
    c.text(540,1660,"?",120,fill=ROUGE,stroke=8)
    c.text(540,1040,"UNE TRÈS, TRÈS",72,fill=BLEU,stroke=7); c.text(540,1130,"GROSSE TÊTE !",80,fill=ROUGE,stroke=8)
    save(c,'grosse_tete.jpg')
def scene_mesure_tetes():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,240),(240,190,210))
    tete_mesuree(c,290,1520,'arsene',54,2.4); tete_mesuree(c,790,1520,'madame_a',56,2.4)
    c.rect(90,980,990,1100,CREME,r=24,w=LW); c.text(540,1040,"JE MESURE LES TÊTES",60,fill=BLEU,stroke=0)
    save(c,'mesure_tetes.jpg')
def scene_jumeaux62():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,200),(240,170,140))
    tete_mesuree(c,290,1520,'banquier',62,2.4); tete_mesuree(c,790,1520,'alphonse',62,2.4)
    c.rect(90,980,990,1100,CREME,r=24,w=LW); c.text(540,1040,"BANQUIER… ALPHONSE…",56,fill=ROUGE,stroke=0)
    save(c,'jumeaux62.jpg')
def scene_jumeaux():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,90),(160,70,120)); neige(c,15,7)
    banquier(c,320,1500,2.1); alphonse(c,760,1500,2.1,joues=False)
    c.text(540,1880,"=",160,fill=JAUNE,stroke=10)
    c.text(540,1040,"ÉVIDEMMENT…",80,fill=BLANC,stroke=8); c.text(540,1140,"DES JUMEAUX !",88,fill=JAUNE,stroke=8)
    save(c,'jumeaux.jpg')
def scene_caisse35():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 34",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse35.jpg')
def scene_detecteur():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,15,8)
    ov=Image.new('RGBA',c.img.size,(0,0,0,50)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    detecteur_masques(c,540,1880,1.0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"800 EUROS",50,fill=ROUGE,stroke=0)
    c.text(290,1025,"ANTI-MASQUE",50,fill=JAUNE,stroke=7)
    save(c,'detecteur.jpg')
def scene_barriere():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,15,9)
    barriere_sapins(c,1900,8,0.32)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.text(290,1025,"BARRIÈRE",58,fill=VERT,stroke=7)
    save(c,'barriere.jpg')
def scene_chocolaterie():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,10); neige_sol(c,1800)
    chocolaterie(c,540,1820,1.0)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'chocolaterie.jpg')
def scene_reste35():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste35.jpg')
def scene_test_banquier():
    c=Canvas(); c.grad(0,0,1080,1920,(220,225,240),(170,180,210))
    banquier(c,540,1500,2.6); detecteur_masques(c,540,1900,0.95,tire=True)
    c.text(540,1020,"AÏE !",120,fill=ROUGE,stroke=9); c.text(540,1140,"VRAI VISAGE",72,fill=VERT,stroke=7)
    save(c,'test_banquier.jpg')
def scene_test_alphonse():
    c=Canvas(); c.grad(0,0,1080,1920,(230,220,240),(180,170,210))
    alphonse(c,540,1500,2.6,joues=False); detecteur_masques(c,540,1900,0.95,tire=True)
    c.text(540,1020,"AÏE !",120,fill=ROUGE,stroke=9); c.text(540,1140,"LE MÊME !",80,fill=JAUNE,stroke=8)
    save(c,'test_alphonse.jpg')
def scene_lulu_cadeau():
    c=Canvas(); soir(c); neige(c,20,11); neige_sol(c,1840)
    lulu(c,300,1520,2.6,bout=False); paquet_cadeau(c,700,1700,1.4)
    bulle(c,40,960,1040,1250,"C'EST POUR TOI.\nDE LA PART DU CHEF !",50,col=ROSE,tail=(330,1340))
    save(c,'lulu_cadeau.jpg')
def scene_metre_ruban():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,225),(235,170,170))
    paquet_cadeau(c,540,1700,1.6,ROUGE)
    metre_ruban(c,90,1330,990,1410)
    c.rect(300,1460,780,1560,BLANC,r=10,w=4*SS); c.text(540,1510,"+ UN MOT…",56,fill=STYLO,stroke=0)
    c.text(540,1030,"DEDANS :",80,fill=BLANC,stroke=8); c.text(540,1140,"UN MÈTRE RUBAN",72,fill=JAUNE,stroke=8)
    save(c,'metre_ruban.jpg')
def scene_mot62():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,50),(80,60,110))
    c.rect(60,980,1020,1880,(240,235,220),r=10,w=LW)
    mot_decoupe(c,540,1110,["CE SOIR","LA COURONNE","IRA SUR LA","BONNE TÊTE"],84)
    c.text(540,1760,"62",150,fill=ROUGE,stroke=10)
    save(c,'mot62.jpg')
def scene_question35():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",64,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","QUELQU'UN D'AUTRE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"CE SOIR MINUIT : LE COURONNEMENT",38,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question35.jpg')
def scene_abonne():
    J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
