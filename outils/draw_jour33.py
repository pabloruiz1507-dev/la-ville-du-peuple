# Jour 33 (22/12) : pas de commentaires → traces de TALONS 36 jusqu'à la banque (maison du banquier). Six enfants en pyjama,
# Lulu : « Chut, Maman dort, rentrée très tard ». Le banquier a une FEMME que personne n'a jamais vue : MIREILLE.
# Caisse 5 060 + 3 520 = 8 580. Construit : TAPIS À GRELOTS 400, CADENAS ÉTOILE 200, MAGASIN DE CHAUSSURES 2 500 → RESTE 5 480 €.
# Vendeuse : talons rouges 36 payés en bonbons roses, cliente « Madame M. » (stylo bleu). Banquier : « Mireille ? en voyage
# depuis un mois ! ». Arsène : « Madame M, ma meilleure cliente, achète toujours pour deux ». Midi : grelots sonnent,
# talons rouges posés sur une VALISE devant la mairie, étiquette « M comme Mireille ? Trop facile, monsieur le maire. »
# + « Plus que 2 jours. » Vote : qui est M ? A Madame A / B Mireille / C quelqu'un d'autre.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour33.py SCENES_DIR/ [noms...]
# Réutilisables : talons_rouges(), tapis_grelots(sonne=), magasin_chaussures(), vendeuse(), silhouette_m(), etiquette_valise().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist30 import soir, soir_place
from draw_hist15 import papier_note
from draw_hist09 import valise
from draw_hist24 import grelot
from draw_hist23 import enfant_pyjama
from draw_jour25 import lulu
from draw_jour24 import sapin_noel, maman
from draw_jour28 import banquier
from draw_jour21 import arsene, cadenas
from draw_hist31 import etoile, trace_talon
from draw_jour32 import mot_decoupe
import draw_jour32 as J32; J32.OUTD=OUTD
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5060
DEP=[("Tapis à grelots",400),("Cadenas étoile",200),("Magasin de chaussures",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
NEIGE=(245,248,255)
TALON=(220,30,50)

# ---------- éléments ----------
def talons_rouges(c,x,y,s=1.0):
    "Paire d'escarpins rouges vus de profil (centre x,y = semelle)."
    for dx in (-90,90):
        xx=x+dx*s
        c.poly([(xx-110*s,y),(xx-110*s,y-50*s),(xx-40*s,y-60*s),(xx+60*s,y-120*s),(xx+110*s,y-110*s),(xx+100*s,y-20*s),(xx+90*s,y)],TALON,w=LW)
        c.rect(xx+80*s,y-10*s,xx+100*s,y+90*s,TALON,r=4,w=4*SS)
        c.d.ellipse(P(xx-60*s,y-80*s,xx+40*s,y-45*s),fill=(120,10,25))
def tapis_grelots(c,x0,x1,y,sonne=False):
    "Tapis rouge bordé de grelots dorés."
    c.rect(x0,y-60,x1,y+60,(190,40,50),r=14,w=LW)
    c.rect(x0+20,y-40,x1-20,y+40,(220,70,70),r=10,w=3*SS)
    n=int((x1-x0)/90)
    for k in range(n+1):
        gx=x0+k*(x1-x0)/n
        grelot(c,gx,y-70,0.7); grelot(c,gx,y+70,0.7)
        if sonne:
            for r in (40,62): c.d.arc(P(gx-r,y-70-r,gx+r,y-70+r),220,320,fill=JAUNE,width=int(5*SS))
def magasin_chaussures(c,cx,base,s=1.0):
    w,h=640*s,500*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(255,230,240),r=16,w=LW)
    for k in range(8):
        col=ROSE if k%2==0 else BLANC
        c.poly([(cx-w/2-20+k*(w+40)/8,base-h-10),(cx-w/2-20+(k+1)*(w+40)/8,base-h-10),(cx-w/2-20+(k+1)*(w+40)/8,base-h+90*s),(cx-w/2-20+k*(w+40)/8,base-h+90*s)],col,w=3*SS)
    c.rect(cx-w/2+20,base-h-130*s,cx+w/2-20,base-h-20*s,(150,40,110),r=14,w=LW)
    c.text(cx,base-h-75*s,"CHAUSSURES",int(64*s),fill=BLANC,stroke=0)
    c.rect(cx-260*s,base-310*s,cx+60*s,base-60*s,(200,230,255),r=10,w=4*SS)
    talons_rouges(c,cx-150*s,base-170*s,0.45*s)
    c.rect(cx-230*s,base-110*s,cx+30*s,base-90*s,(150,100,60),r=4,w=3*SS)
    c.rect(cx+110*s,base-330*s,cx+250*s,base,(150,40,110),r=10,w=LW)
def vendeuse(c,x,y,s=1.0):
    "Vendeuse de chaussures : chignon, foulard rose, mètre ruban."
    person(c,x,y,s,seed=133)
    c.circ(x,y-48*s,20*s,(90,50,30),w=3*SS)
    c.poly([(x-36*s,y+24*s),(x+36*s,y+24*s),(x,y+60*s)],ROSE,w=3*SS)
    c.line([(x-40*s,y+60*s),(x-20*s,y+150*s)],JAUNE,int(8*SS))
def silhouette_m(c,x,base,s=1.0):
    "Silhouette noire mystérieuse en manteau long, chapeau, talons rouges, gros M."
    c.poly([(x-120*s,base-60*s),(x+120*s,base-60*s),(x+70*s,base-560*s),(x-70*s,base-560*s)],(25,25,40),w=LW)
    c.circ(x,base-640*s,80*s,(25,25,40),w=LW)
    c.rect(x-150*s,base-720*s,x+150*s,base-690*s,(25,25,40),r=10,w=LW)
    c.rect(x-80*s,base-830*s,x+80*s,base-700*s,(25,25,40),r=16,w=LW)
    c.rect(x-80*s,base-740*s,x+80*s,base-710*s,TALON,r=4,w=3*SS)
    talons_rouges(c,x,base,0.5*s)
    c.text(x,base-340*s,"M",int(200*s),fill=STYLO,stroke=8)
def etiquette_valise(c,x,y,lignes,size=46,w=760,h=420):
    c.line([(x,y-h/2-80),(x,y-h/2)],K,int(6*SS))
    c.rect(x-w/2,y-h/2,x+w/2,y+h/2,(255,245,215),r=24,w=LW); c.circ(x,y-h/2+40,16,BLANC,w=4*SS)
    for i,l in enumerate(lignes): c.text(x,y-h/2+110+i*size*1.45,l,size,fill=STYLO,stroke=0)
def neige_sol(c,y=1800): c.rect(0,y,1080,1920,NEIGE,w=4*SS)

# ---------- scènes ----------
def scene_talons_hook():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(90,70,140)); neige(c,30,4); neige_sol(c)
    silhouette_m(c,540,1880,0.95)
    for k in range(4): trace_talon(c,150+k*60,1860-k*20,0.7)
    c.text(540,1000,"QUI MARCHE",80,fill=JAUNE,stroke=8); c.text(540,1100,"EN TALONS ?",80,fill=ROSE,stroke=8)
    save(c,'talons_hook.jpg')
def scene_jour33():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 33",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"MADAME M",56,fill=STYLO,stroke=0)
    save(c,'jour33.jpg')
def scene_etoile_cadenas_hab():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5); neige_sol(c)
    J32.sapin_noel(c,540,1890,0.8) if hasattr(J32,'sapin_noel') else sapin_noel(c,540,1890,0.8)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,f"{HAB} HABITANTS",76,fill=BLEU,stroke=0)
    save(c,'etoile_cadenas_hab.jpg')
def scene_traces_talons33():
    c=Canvas(); c.grad(0,0,1080,1920,(200,210,240),(245,248,255))
    for k in range(9): trace_talon(c,420+(k%2)*110,1860-k*100,1.5)
    c.text(860,1400,"36",200,fill=ROSE,stroke=10)
    c.text(540,1030,"DES TALONS…",84,fill=ROSE,stroke=8)
    save(c,'traces_talons33.jpg')
def scene_maison_banquier():
    c=from_bg(OUTD+'banque.jpg') if os.path.exists(OUTD+'banque.jpg') else Canvas()
    for k in range(6): trace_talon(c,180+k*110,1880-k*30,0.8)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,"CHEZ LE BANQUIER ?!",64,fill=ROUGE,stroke=0)
    save(c,'maison_banquier.jpg')
def scene_enfants_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,200),(230,180,150))
    c.rect(140,1080,940,1920,(150,95,55),r=20,w=LW); c.rect(180,1120,900,1920,(60,45,40),r=10,w=4*SS)
    for i in range(6):
        x=240+i*120; s=1.3-abs(i-2.5)*0.05
        if i==2: lulu(c,x,1640,1.4,bout=False)
        else: enfant_pyjama(c,x,1600+(i%2)*30,s,i)
    c.text(540,1010,"6 ENFANTS EN PYJAMA",62,fill=BLEU,stroke=7)
    save(c,'enfants_porte.jpg')
def scene_maman_dort():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    lulu(c,300,1550,2.4,bout=False)
    bulle(c,380,980,1050,1330,"CHUT ! MAMAN\nDORT ENCORE.\nELLE EST RENTRÉE\nTRÈS TARD.",44,col=ROSE,tail=(400,1420))
    save(c,'maman_dort.jpg')
def scene_femme_mystere():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    banquier(c,250,1500,2.0)
    c.text(250,1180,"?!",120,fill=JAUNE,stroke=8)
    silhouette_m(c,760,1880,0.8)
    c.text(540,1000,"LE BANQUIER",70,fill=BLANC,stroke=8); c.text(540,1090,"A UNE FEMME ?!",70,fill=ROSE,stroke=8)
    save(c,'femme_mystere.jpg')
def scene_caisse33():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 32",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse33.jpg')
def scene_tapis_grelots():
    c=from_bg(OUTD+'mairie.jpg')
    tapis_grelots(c,140,940,1780)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.rect(40,980,540,1070,CREME,r=14,w=4*SS); c.text(290,1025,"TAPIS À GRELOTS",42,fill=ROUGE,stroke=0)
    save(c,'tapis_grelots.jpg')
def scene_cadenas_etoile():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(90,70,140)); neige(c,20,5)
    etoile(c,540,1400,230)
    cadenas(c,540,1560,1.3)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"200 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"CADENAS",58,fill=JAUNE,stroke=7)
    save(c,'cadenas_etoile.jpg')
def scene_chaussures():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    magasin_chaussures(c,540,1820,1.0)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'chaussures.jpg')
def scene_reste33():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste33.jpg')
def scene_vendeuse_cahier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,240),(235,190,215))
    vendeuse(c,230,1500,2.0)
    talons_rouges(c,740,1700,1.0)
    bulle(c,40,970,1040,1250,"TALONS ROUGES, POINTURE 36.\nPAYÉS EN BONBONS ROSES.",44,tail=(240,1330))
    save(c,'vendeuse_cahier.jpg')
def scene_madame_m():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    papier_note(c,200,1080,880,1720,[""])
    c.text(540,1180,"CLIENTE :",56,fill=(40,40,60),stroke=0)
    c.text(540,1350,"MADAME",90,fill=STYLO,stroke=0)
    c.text(540,1540,"M.",220,fill=STYLO,stroke=0)
    c.text(540,1850,"AU STYLO BLEU…",58,fill=JAUNE,stroke=6)
    save(c,'madame_m.jpg')
def scene_banquier_rouge():
    c=Canvas(); c.grad(0,0,1080,1920,(255,200,180),(240,130,110))
    banquier(c,280,1520,2.2)
    c.d.ellipse(P(200,1490,250,1520),fill=(255,120,120)); c.d.ellipse(P(310,1490,360,1520),fill=(255,120,120))
    bulle(c,400,980,1050,1330,"MIREILLE ?\nMA FEMME EST\nEN VOYAGE DEPUIS\nUN MOIS !",44,tail=(420,1420))
    save(c,'banquier_rouge.jpg')
def scene_arsene_cliente():
    c=Canvas(); soir(c)
    arsene(c,300,1500,2.0)
    for k in range(4): bonbon(c,700+(k%2)*140,1600+(k//2)*130,ROSE,1.2)
    bulle(c,60,970,1040,1250,"MA MEILLEURE CLIENTE.\nELLE ACHÈTE TOUJOURS\nPOUR DEUX.",44,col=ROSE,tail=(300,1330))
    save(c,'arsene_cliente.jpg')
def scene_grelots_sonne():
    c=from_bg(OUTD+'mairie.jpg')
    ov=Image.new('RGBA',c.img.size,(255,220,60,50)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    tapis_grelots(c,140,940,1780,sonne=True)
    c.text(540,1040,"DING DING DING !",84,fill=JAUNE,stroke=9)
    save(c,'grelots_sonne.jpg')
def scene_talons_valise():
    c=Canvas(); soir_place(c); neige_sol(c,1820)
    valise(c,540,1650,0.9,txt="M",col=(150,40,110))
    talons_rouges(c,540,1430,0.9)
    c.text(540,1020,"PERSONNE…",80,fill=BLANC,stroke=8); c.text(540,1120,"JUSTE DES TALONS",64,fill=ROSE,stroke=8)
    save(c,'talons_valise.jpg')
def scene_etiquette():
    c=Canvas(); c.grad(0,0,1080,1920,(245,240,225),(220,210,190))
    etiquette_valise(c,540,1450,["M COMME MIREILLE ?","TROP FACILE,","MONSIEUR","LE MAIRE."],54,w=880,h=560)
    c.text(540,1050,"L'ÉTIQUETTE",76,fill=ROUGE,stroke=8)
    save(c,'etiquette.jpg')
def scene_plus_deux():
    c=Canvas(); c.grad(0,0,1080,1920,(245,240,225),(220,210,190))
    c.rect(80,1000,1000,1720,(250,250,240),r=12,w=LW)
    mot_decoupe(c,540,1200,["PLUS QUE","2 JOURS."],90)
    c.text(540,1850,"AVANT LE 24 À MINUIT",52,fill=ROUGE,stroke=6)
    save(c,'plus_deux.jpg')
def scene_question33():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST M ?",64,stroke=6)
    for i,nom in enumerate(["MADAME A","MIREILLE","QUELQU'UN D'AUTRE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 2 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question33.jpg')
def scene_abonne():
    J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
