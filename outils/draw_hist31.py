# Histoire 31 (21/12 soir) : plan E = E comme ÉTOILE. Le maire et le médecin surveillent le sapin géant, police + gendarmes
# les relèvent (dispute de couverture) et s'endorment. Minuit : l'étoile du sapin a disparu. Traces dans la neige : bottes 46
# + petits pas à TALONS pointure 36 → mairie, serrure ouverte (pas cassée). L'étoile clignote sur le fauteuil du maire comme une
# couronne + mot découpé « E comme Élu. Le 24 à minuit, la couronne change de tête. » Médecin : « encore chaude ».
# Alibis : Madame A en cellule à empreintes (pantoufles sans talons), banquier ronfle à la banque (bottes sèches), Arsène compte
# ses bonbons (pointure 39). Détecteur d'atchoum sonne en haut du sapin : liste stylo bleu « C cheminée raté / D dinde raté /
# E étoile fait » + « Le 24 : M comme… » (arraché). Vote chef A banquier / B Madame A / C Arsène. Plus que 3 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist31.py SCENES_DIR/ [noms...]
# Réutilisables : etoile(), trace_talon(), trace_46(), thermos(), couverture(), lit_banquier(), pantoufles_mamie(), liste_plans().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist30 import soir, soir_place, cartouche, dinde
from draw_hist15 import papier_note
from draw_jour24 import sapin_noel
from draw_jour25 import chalet_noel
from draw_jour23 import detecteur_atchoum
from draw_jour28 import botte46, medecin
from draw_hist29 import fauteuil
from draw_jour32 import serrure_empreinte, mot_decoupe
from draw_hist18 import zzz
import draw_jour32 as J32; J32.OUTD=OUTD
NEIGE=(245,248,255)

# ---------- éléments ----------
def etoile(c,x,y,r=120,col=JAUNE,glow=True):
    if glow: c.glow(x,y,r*2.2,(255,240,140),170)
    pts=[(x+math.cos(a*math.pi/5-math.pi/2)*(r if a%2==0 else r*0.43), y+math.sin(a*math.pi/5-math.pi/2)*(r if a%2==0 else r*0.43)) for a in range(10)]
    c.poly(pts,col,w=LW)
def sapin_sans_etoile(c,x,base,s=1.0):
    "Sapin géant de draw_jour24 sans l'étoile au sommet."
    c.rect(x-40*s,base-120*s,x+40*s,base,(120,75,40),r=6,w=LW)
    for k,(w,y) in enumerate(((330,-120),(270,-330),(200,-520),(130,-690))):
        c.poly([(x-w*s,base+y*s),(x+w*s,base+y*s),(x,base+(y-260)*s)],(40,150,70),w=LW)
    rnd=random.Random(3)
    for _ in range(18):
        yy=rnd.uniform(base-860*s,base-140*s)
        xx=x+rnd.uniform(-1,1)*((yy-(base-900*s))/ (760*s))*260*s
        c.circ(xx,yy,16*s,rnd.choice((ROUGE,JAUNE,BLEU,ROSE,BLANC)),w=3*SS)
def trace_46(c,x,y,s=1.0,ang=0):
    c.d.ellipse(P(x-30*s,y-62*s,x+30*s,y+62*s),fill=(150,160,200),outline=K,width=4*SS)
def trace_talon(c,x,y,s=1.0):
    c.d.ellipse(P(x-17*s,y-34*s,x+17*s,y+6*s),fill=(150,160,200),outline=K,width=3*SS)
    c.circ(x,y+30*s,9*s,(150,160,200),w=3*SS)
def thermos(c,x,base,s=1.0,col=ROUGE):
    c.rect(x-45*s,base-230*s,x+45*s,base,col,r=18,w=LW)
    c.rect(x-38*s,base-290*s,x+38*s,base-230*s,(200,200,210),r=10,w=4*SS)
    c.rect(x-45*s,base-150*s,x+45*s,base-110*s,BLANC,w=3*SS)
def couverture(c,x0,y0,x1,y1):
    c.rect(x0,y0,x1,y1,(200,70,70),r=20,w=LW)
    for k in range(1,5):
        xx=x0+(x1-x0)*k/5; c.line([(xx,y0),(xx,y1)],(240,220,120),int(6*SS))
def lit_banquier(c,x,base,s=1.0):
    c.rect(x-380*s,base-140*s,x+380*s,base,(140,90,50),r=10,w=LW)
    c.rect(x-400*s,base-380*s,x-340*s,base,(120,75,40),r=10,w=LW)
    c.rect(x-330*s,base-260*s,x-130*s,base-150*s,BLANC,r=30,w=4*SS)
    c.rect(x-200*s,base-230*s,x+360*s,base-120*s,(90,130,210),r=30,w=LW)
def pantoufles_mamie(c,x,y,s=1.0):
    for dx in (-90,90):
        c.d.ellipse(P(x+dx*s-80*s,y-40*s,x+dx*s+80*s,y+40*s),fill=ROSE,outline=K,width=LW)
        c.circ(x+dx*s+40*s,y-30*s,26*s,BLANC,w=3*SS)
def liste_plans(c,x0,y0,x1,y1,dechire=False):
    papier_note(c,x0,y0,x1,y1,[""])
    L=[("C : CHEMINÉE","RATÉ",ROUGE),("D : DINDE","RATÉ",ROUGE),("E : ÉTOILE","FAIT",VERT)]
    for i,(a,b,col) in enumerate(L):
        y=y0+110+i*120
        c.text(x0+(x1-x0)*0.38,y,a,54,fill=STYLO,stroke=0); c.text(x0+(x1-x0)*0.8,y,b,54,fill=col,stroke=0)
    y=y0+110+3*120+30
    c.text((x0+x1)/2-60,y,"LE 24 : M COMME…",56,fill=STYLO,stroke=0)
    if dechire:
        pts=[(x1,y-60)]+[(x1-k*40,y+(-40 if k%2 else 30)) for k in range(1,7)]+[(x1-240,y+200),(x1,y+200)]
        c.poly(pts,(30,35,80),w=4*SS)
def nuit_sapin(c):
    c.grad(0,0,1080,1920,(25,30,75),(80,65,130)); neige(c,30,4); c.rect(0,1760,1080,1920,NEIGE,w=4*SS)

# ---------- scènes ----------
def scene_etoile_hook():
    c=Canvas(); soir_place(c)
    etoile(c,540,1380,130)
    c.text(540,1040,"L'ÉTOILE DU SAPIN…",72,fill=BLANC,stroke=8)
    c.text(540,1800,"DANS MA MAIRIE ?!",80,fill=JAUNE,stroke=8)
    save(c,'etoile_hook.jpg')
def scene_plan_e_etoile():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,85),(100,80,150))
    c.text(540,1350,"E",420,fill=JAUNE,stroke=14); etoile(c,830,1150,80)
    c.text(540,1720,"COMME ÉTOILE",90,fill=BLANC,stroke=8)
    save(c,'plan_e_etoile.jpg')
def scene_surveille():
    c=Canvas(); nuit_sapin(c); sapin_noel(c,780,1880,0.85)
    medecin(c,250,1460,1.4); thermos(c,470,1840,0.9); thermos(c,560,1840,0.9,BLEU)
    couverture(c,120,1700,620,1800)
    c.text(400,1040,"ON SURVEILLE",76,fill=JAUNE,stroke=8)
    save(c,'surveille.jpg')
def scene_couverture_dispute():
    c=Canvas(); nuit_sapin(c)
    agent(c,190,1400,1.6,sleep=False); agent(c,890,1400,1.6,gendarme=True,sleep=False)
    couverture(c,300,1480,780,1600)
    c.rect(780,1000,1040,1090,(20,20,40),r=16,w=4*SS); c.text(910,1047,"22:00",54,fill=(255,80,80),stroke=0)
    cartouche(c,"LA COUVERTURE… À MOI !")
    save(c,'couverture_dispute.jpg')
def scene_dorment():
    c=Canvas(); nuit_sapin(c); sapin_noel(c,800,1880,0.7)
    agent(c,220,1560,1.4); agent(c,470,1580,1.4,gendarme=True)
    couverture(c,100,1640,600,1780); zzz(c,380,1300,90)
    c.rect(780,1000,1040,1090,(20,20,40),r=16,w=4*SS); c.text(910,1047,"23:00",54,fill=(255,80,80),stroke=0)
    c.text(300,1060,"TOUS.",90,fill=JAUNE,stroke=8)
    save(c,'dorment.jpg')
def scene_sapin_noir():
    c=Canvas(); c.grad(0,0,1080,1920,(8,10,30),(30,25,60)); neige(c,30,4); c.rect(0,1800,1080,1920,(120,125,150),w=4*SS)
    sapin_sans_etoile(c,540,1900,0.95)
    ov=Image.new('RGBA',c.img.size,(0,0,20,150)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    c.text(540,1020,"MINUIT",90,fill=BLANC,stroke=8)
    c.text(540,1130,"PLUS D'ÉTOILE ?!",70,fill=ROUGE,stroke=8)
    save(c,'sapin_noir.jpg')
def scene_traces_46():
    c=Canvas(); c.grad(0,0,1080,1920,(200,210,240),(245,248,255))
    for k in range(5): trace_46(c,300+(k%2)*160,1820-k*170,1.6)
    c.text(780,1500,"46",220,fill=BLEU,stroke=10)
    c.text(540,1030,"DES BOTTES…",80,fill=K,stroke=0)
    save(c,'traces_46.jpg')
def scene_traces_talons():
    c=Canvas(); c.grad(0,0,1080,1920,(200,210,240),(245,248,255))
    for k in range(5): trace_46(c,200+(k%2)*130,1820-k*170,1.3)
    for k in range(8): trace_talon(c,640+(k%2)*90,1840-k*105,1.4)
    c.text(880,1350,"36",170,fill=ROSE,stroke=10)
    c.text(540,1030,"ET DES TALONS !",80,fill=ROSE,stroke=7)
    save(c,'traces_talons.jpg')
def scene_traces_mairie():
    c=Canvas(); soir_place(c); c.rect(0,1800,1080,1920,NEIGE,w=4*SS)
    for k in range(4): trace_46(c,200+k*120,1880-k*30,0.8)
    for k in range(6): trace_talon(c,250+k*100,1840-k*25,0.8)
    c.text(540,1040,"DROIT VERS LA MAIRIE",66,fill=JAUNE,stroke=8)
    save(c,'traces_mairie.jpg')
def scene_serrure_ouverte():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,40),(120,90,60))
    c.rect(240,1000,840,1900,(140,90,50),r=16,w=LW); c.rect(260,1020,820,1880,(160,105,60),r=10,w=4*SS)
    c.circ(740,1450,40,OR,w=4*SS); c.rect(725,1480,755,1560,K,r=6,w=0)
    c.rect(100,1640,980,1780,CREME,r=24,w=LW); c.text(540,1710,"PAS CASSÉE. OUVERTE.",64,fill=ROUGE,stroke=0)
    save(c,'serrure_ouverte.jpg')
def scene_etoile_fauteuil():
    c=Canvas(); salle_mairie(c)
    ov=Image.new('RGBA',c.img.size,(10,10,40,130)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    fauteuil(c,540,1880,1.3,recousu=True); etoile(c,540,1420,120)
    c.text(540,1040,"COMME UNE COURONNE",70,fill=JAUNE,stroke=8)
    save(c,'etoile_fauteuil.jpg')
def scene_mot_elu():
    c=Canvas(); c.grad(0,0,1080,1920,(245,240,225),(220,210,190))
    c.rect(50,990,1030,1890,(250,250,240),r=12,w=LW)
    mot_decoupe(c,540,1100,["E COMME ÉLU.","LE 24 À MINUIT,","LA COURONNE","CHANGE DE TÊTE."],58)
    save(c,'mot_elu.jpg')
def scene_medecin_etoile():
    c=Canvas(); salle_mairie(c); medecin(c,300,1400,1.9); etoile(c,780,1500,110,glow=False)
    c.rect(560,1480,700,1505,BLANC,r=8,w=3*SS); c.circ(560,1492,18,ROUGE,w=3*SS)
    bulle(c,60,970,1020,1200,"ELLE EST\nENCORE CHAUDE.",58,tail=(300,1300))
    save(c,'medecin_etoile.jpg')
def scene_prison_madame():
    c=Canvas(); interieur_cellule(c)
    maman(c,540,1450,1.7); aiguilles(c,540,1650,1.0); pelote(c,800,1780,0.7,LAINE)
    cellule_barreaux(c,60,1100,1020,1880); serrure_empreinte(c,930,1450,0.55)
    c.text(540,1030,"ELLE TRICOTE…",76,fill=ROSE,stroke=8)
    save(c,'prison_madame.jpg')
def scene_pantoufles():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    maman(c,300,1300,1.5)
    pantoufles_mamie(c,540,1760,1.6)
    bulle(c,500,980,1050,1260,"JE N'AI PAS\nBOUGÉ,\nMON PETIT.",44,col=ROSE,tail=(420,1300))
    c.text(540,1880,"SANS TALONS",60,fill=BLANC,stroke=7)
    save(c,'pantoufles.jpg')
def scene_banquier_lit():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(80,70,130))
    lit_banquier(c,520,1700,1.1)
    hx,hy=320,1440; c.circ(hx,hy,75,(255,214,172),w=LW)
    for ex in (-25,25): c.line([(hx+ex-14,hy),(hx+ex+14,hy)],K,4*SS)
    c.d.chord(P(hx-75,hy-80,hx+75,hy-10),180,360,fill=(120,90,60),outline=K,width=4*SS)
    c.text(520,1760,"BANQUIER",44,fill=BLANC,stroke=5)
    zzz(c,420,1200,90); botte46(c,780,1860,0.5,papier=False)
    c.text(780,1780,"SÈCHES",44,fill=JAUNE,stroke=5)
    c.text(540,1040,"IL RONFLE.",80,fill=BLANC,stroke=8)
    save(c,'banquier_lit.jpg')
def scene_arsene_compte():
    c=Canvas(); soir(c)
    chalet_noel(c,540,1880,1.5,(170,110,60),"BONBONS",ROSE)
    arsene(c,540,1450,1.2)
    for k in range(5): bonbon(c,250+k*140,1700,ROSE,1.2)
    c.rect(780,1000,1040,1110,CREME,r=16,w=4*SS); c.text(910,1055,"39",70,fill=BLEU,stroke=0)
    save(c,'arsene_compte.jpg')
def scene_qui_talons():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    for k in range(6): trace_talon(c,380+(k%2)*300,1850-k*120,2.2)
    c.text(540,1040,"QUI MARCHE",84,fill=BLANC,stroke=8); c.text(540,1140,"EN TALONS ?",84,fill=ROSE,stroke=8)
    save(c,'qui_talons.jpg')
def scene_detecteur_sapin():
    c=Canvas(); nuit_sapin(c)
    ov=Image.new('RGBA',c.img.size,(255,40,40,50)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    sapin_sans_etoile(c,700,1880,0.9); detecteur_atchoum(c,230,1880,1.0,alarme=True)
    c.text(700,1030,"EN HAUT !",80,fill=JAUNE,stroke=8)
    save(c,'detecteur_sapin.jpg')
def scene_grimpe():
    c=Canvas(); nuit_sapin(c); sapin_sans_etoile(c,540,2350,1.6)
    tete_maire(c,380,1330,260,'worried')
    c.rect(600,1050,800,1200,BLANC,r=6,w=4*SS); c.text(700,1125,"???",48,fill=STYLO,stroke=0)
    c.text(540,1880,"JE GRIMPE…",70,fill=JAUNE,stroke=8)
    save(c,'grimpe.jpg')
def scene_liste():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    liste_plans(c,80,1000,1000,1700)
    c.text(540,1830,"AU STYLO BLEU",60,fill=STYLO,stroke=6)
    save(c,'liste.jpg')
def scene_m_comme():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(80,70,130))
    liste_plans(c,80,1000,1000,1700,dechire=True)
    c.text(540,1830,"LE RESTE EST ARRACHÉ",58,fill=ROUGE,stroke=7)
    save(c,'m_comme.jpg')
def scene_plus_trois():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150)); neige(c,30,9)
    c.text(540,1400,"3",480,fill=ROUGE,stroke=14)
    c.text(540,1050,"PLUS QUE",84,fill=BLANC,stroke=8); c.text(540,1800,"JOURS",84,fill=JAUNE,stroke=8)
    save(c,'plus_trois.jpg')
def scene_question_h31():
    J32.scene_question32(); os.replace(OUTD+'question32.jpg',OUTD+'question_h31.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
