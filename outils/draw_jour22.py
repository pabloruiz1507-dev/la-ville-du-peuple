# Jour 22 (11/12) : résultat de l'élection (votes des commentaires du Jour 21) : le maire reste maire, le banquier (enfin sans pyjama)
# serre la main. Midi : l'écharpe tricolore a disparu du bureau ; à sa place un bonbon rose + mot au stylo bleu
# « Tu as gagné l'élection. Moi, je vais gagner la mairie. Signé : A. ». Caisse 7 340 + 3 520 = 10 860. Construit : bouchon en béton
# du 4e tunnel 1 500 €, lampe de secours du bureau de vote 400 €, SALLE DES FÊTES 2 000 €. RESTE 6 960 €. Fête de la victoire ce soir ;
# sur la liste des invités, au stylo bleu : « Monsieur A. Plus un. » Vote : qui a volé l'écharpe ? A banquier / B cordonnier / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour22.py SCENES_DIR/ [noms...]
# Réutilisables : echarpe(), bouchon_beton(), lampe_secours(), salle_des_fetes(), guirlande(), liste_invites().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, RED, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import masque_maire, papier_note
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import silhouette
import draw_hist18; draw_hist18.OUTD=OUTD
from draw_hist18 import pyjama_banquier
import draw_jour14
from draw_jour14 import cordonnier_perso
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import urne
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import fond_tunnel, panneau_electoral
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import stylo_bleu, fond_bureau
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, bulletin, panneau_monsieur_a
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import fond_salle_vote, pile_bulletins, trou_plancher
HAB=int(os.environ.get('HABITANTS','0'))
CAISSE=7340
DEP=[("Bouchon du 4e tunnel",1500),("Lampe de secours",400),("Salle des fêtes",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200)
FR=[(0,85,164),(255,255,255),(239,65,53)]

# ---------- éléments ----------
def echarpe(c,x,y,s=1.0,ang=0):
    "Écharpe tricolore en diagonale (bandes bleu/blanc/rouge + pompon doré)."
    for i,col in enumerate(FR):
        dx=(i-1)*44*s
        c.poly([(x-260*s+dx,y-260*s),(x-200*s+dx,y-260*s),(x+260*s+dx,y+200*s),(x+200*s+dx,y+200*s)],col,w=3*SS)
    c.circ(x+250*s,y+230*s,40*s,OR,w=4*SS)
    for k in range(5): c.line([(x+230*s+k*10*s,y+260*s),(x+225*s+k*10*s,y+320*s)],(200,160,40),6*SS)
def contour_echarpe(c,x,y,s=1.0):
    "Contour en pointillés là où l'écharpe était."
    for t in range(0,20,2):
        a=(x-230*s+t*24*s,y-230*s+t*23*s); b=(x-230*s+(t+1)*24*s,y-230*s+(t+1)*23*s)
        c.line([a,b],(255,255,255),8*SS)
def bouchon_beton(c,x,y,s=1.0):
    c.d.ellipse(P(x-270*s,y-95*s,x+270*s,y+95*s),fill=(170,170,165),outline=K,width=LW)
    c.d.ellipse(P(x-230*s,y-75*s,x+230*s,y+60*s),fill=(195,195,190))
    r=random.Random(4)
    for _ in range(14): c.circ(x+r.uniform(-200,200)*s,y+r.uniform(-50,40)*s,r.uniform(5,11)*s,(140,140,135),w=0)
def lampe_secours(c,x,y,s=1.0,on=True):
    if on: c.glow(x,y+120*s,330*s,(255,250,200),150)
    c.rect(x-170*s,y-60*s,x+170*s,y+60*s,(240,240,235),r=16,w=LW)
    c.rect(x-140*s,y-35*s,x+140*s,y+35*s,(255,250,190) if on else (150,150,140),r=10,w=3*SS)
    c.rect(x-60*s,y+60*s,x+60*s,y+95*s,(60,170,80),r=6,w=3*SS)
def guirlande(c,y=1000,n=11,seed=2):
    r=random.Random(seed); cols=[ROUGE,JAUNE,BLEU,(70,200,90),ROSE]
    pts=[(k*1080/(n-1),y+40*math.sin(k*0.9)) for k in range(n)]
    c.line(pts,K,5*SS)
    for k,(px,py) in enumerate(pts[:-1]):
        c.poly([(px+20,py+8),(px+90,py+8),(px+55,py+90)],cols[k%5],w=3*SS)
def salle_des_fetes(c,cx,base,s=1.0,nuit=False):
    w=380*s; h=420*s
    c.shadow((cx-w+20,base-h+20,cx+w+20,base+20),120,16,shape='rect',r=10)
    c.rect(cx-w,base-h,cx+w,base,(255,215,140),r=8,w=LW)
    c.poly([(cx-w-30*s,base-h),(cx,base-h-170*s),(cx+w+30*s,base-h)],(210,70,70),w=LW)
    c.rect(cx-w+40*s,base-h+30*s,cx+w-40*s,base-h+120*s,(255,248,230),r=12,w=5*SS)
    c.text(cx,base-h+76*s,"SALLE DES FÊTES",int(54*s),fill=ROUGE,stroke=0)
    c.rect(cx-90*s,base-190*s,cx+90*s,base,(150,95,55),r=10,w=5*SS)
    for dx in (-260,170):
        c.rect(cx+dx*s,base-300*s,cx+(dx+90)*s,base-190*s,(255,240,150) if nuit else (170,215,255),r=8,w=4*SS)
    for k in range(7): c.circ(cx-w+30*s+k*(2*w-60*s)/6,base-h+150*s,14*s,[ROUGE,JAUNE,BLEU,(70,200,90)][k%4],w=2*SS)
def liste_invites(c,x0,y0,x1,y1,extra=True):
    c.shadow((x0+10,y0+20,x1+10,y1+20),110,14,shape='rect',r=8)
    c.rect(x0,y0,x1,y1,(252,250,235),r=6,w=LW)
    c.text((x0+x1)/2,y0+70,"INVITÉS",60,fill=(40,40,60),stroke=0)
    noms=["Le banquier","Le cordonnier","Arsène","La police","Les gendarmes","Toute la ville !"]
    for i,n in enumerate(noms):
        yy=y0+170+i*78; c.text((x0+x1)/2,yy,n,44,fill=(60,60,70),stroke=0)
    if extra: c.text((x0+x1)/2,y0+170+len(noms)*78+20,"Monsieur A. + 1",58,fill=STYLO,stroke=0)

def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_echarpe_volee():
    c=Canvas(); fond_bureau(c)
    maire(c,540,1330,420,'worried')
    contour_echarpe(c,540,1560,0.9)
    tampon(c,540,1030,"VOLÉE !",ROUGE,-6,110)
    c.text(540,1850,"MON ÉCHARPE ?!",86,fill=(255,255,255),stroke=8)
    save(c,'echarpe_volee.jpg')
def scene_jour22():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,(255,248,230),r=30,w=LW); c.text(540,1050,"JOUR 22",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LES RÉSULTATS",48,fill=BLEU,stroke=0)
    save(c,'jour22.jpg')
def scene_mairie22():
    c=from_bg(OUTD+'mairie.jpg')
    c.rect(150,1000,930,1110,(255,248,230),r=24,w=LW); c.text(540,1055,"C'EST VOUS QUI VOTEZ",52,fill=BLEU,stroke=0)
    c.text(540,1820,f"{HAB} HABITANTS",80,fill=(255,255,255),stroke=8)
    save(c,'mairie22.jpg')
def scene_annule22():
    c=Canvas(); fond_salle_vote(c)
    pile_bulletins(c,330,1700,12,1.3,bleu=True,seed=3); pile_bulletins(c,760,1700,10,1.3,bleu=True,seed=5)
    c.line([(140,1150),(940,1750)],ROUGE,34*SS); c.line([(940,1150),(140,1750)],ROUGE,34*SS)
    tampon(c,540,1030,"ANNULÉS",ROUGE,-6,110)
    save(c,'annule22.jpg')
def scene_score_banquier():
    c=Canvas(); c.grad(0,0,1080,1920,(220,245,225),(150,210,160))
    banquier(c,380,1330,2.0)
    person(c,820,1400,1.9,seed=63)   # sa maman
    bulle(c,560,1020,1050,1180,"JE VOTE\nPOUR MON FILS",44,col=ROSE,tail=(820,1290))
    c.rect(80,1020,500,1140,(255,248,230),r=16,w=LW); c.text(290,1080,"B : 3 %",70,fill=GREEN,stroke=0)
    save(c,'score_banquier.jpg')
def scene_score_monsieur_a():
    c=Canvas(); c.grad(0,0,1080,1920,(40,25,60),(110,50,110))
    panneau_monsieur_a(c,540,1880,1.0)
    stylo_bleu(c,860,1150,30,1.0)
    c.rect(150,980,660,1100,(255,248,230),r=16,w=LW); c.text(405,1040,"C : 4 %",70,fill=(120,40,120),stroke=0)
    save(c,'score_monsieur_a.jpg')
def scene_resultat22():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1400,360,(255,255,220),170)
    data=[("A","MAIRE",93,BLEU),("B","BANQUIER",3,GREEN),("C","MONSIEUR A",4,(120,40,120))]
    for i,(l,n,p,col) in enumerate(data):
        x=220+i*320; h=min(7*p,560)
        c.rect(x-100,1800-h,x+100,1800,col,r=12,w=LW)
        c.text(x,1800-h-60,f"{p} %",60,fill=(40,40,60),stroke=0)
        c.text(x,1860,n,38,fill=(40,40,60),stroke=0)
    c.rect(150,980,930,1110,ROUGE,r=24,w=6*SS); c.text(540,1045,"LE MAIRE RESTE MAIRE !",54,stroke=6)
    save(c,'resultat22.jpg')
def scene_banquier_perdant():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    maire(c,330,1350,330,'happy'); banquier(c,760,1300,1.8)
    c.circ(545,1560,46,(255,214,180),w=5*SS)
    tampon(c,540,1030,"BON PERDANT",BLEU,-5,90)
    c.text(540,1850,"ENFIN HABILLÉ",72,fill=(255,255,255),stroke=7)
    save(c,'banquier_perdant.jpg')
def scene_bureau_midi():
    c=Canvas(); fond_bureau(c)
    c.rect(100,1650,980,1920,(150,95,55),w=LW)
    c.rect(60,980,460,1080,(255,248,230),r=14,w=LW); c.text(260,1030,"12 H 00",60,fill=BLEU,stroke=0)
    maire(c,540,1380,380,'worried')
    c.text(540,1840,"OÙ EST MON ÉCHARPE ?",62,fill=(255,255,255),stroke=7)
    save(c,'bureau_midi.jpg')
def scene_bonbon_mot():
    c=Canvas(); c.grad(0,0,1080,1920,(150,95,55),(110,70,40))
    contour_echarpe(c,540,1420,1.0)
    bonbon(c,360,1480,ROSE,2.2)
    papier_note(c,520,1180,960,1560,["Tu as","gagné…"],60)
    stylo_bleu(c,760,1700,20,1.0)
    tampon(c,540,1030,"DISPARUE !",ROUGE,-5,100)
    save(c,'bonbon_mot.jpg')
def scene_mot_a():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    papier_note(c,90,1000,990,1800,["Tu as gagné","l'élection.","Moi, je vais","gagner","la mairie.","Signé : A."],70)
    save(c,'mot_a.jpg')
def scene_comptes22():
    c=from_bg(OUTD+'mairie.jpg')
    c.rect(200,1000,880,1130,(255,248,230),r=24,w=LW); c.text(540,1065,"LES COMPTES !",76,fill=ROUGE,stroke=0)
    coins(c,200,1830,5); coins(c,880,1830,5)
    save(c,'comptes22.jpg')
def scene_budget22a():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 21",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'budget22a.jpg')
def scene_caisse22():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1300,fr(TOT),200,fill=(40,150,70),stroke=12); c.text(540,1490,"EUROS !",110,fill=(255,255,255),stroke=9)
    coins(c,300,1800,7); coins(c,780,1800,7)
    save(c,'caisse22.jpg')
def scene_bouchon_tunnel():
    c=Canvas(); fond_salle_vote(c)
    bouchon_beton(c,540,1700,1.3)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"1 500 EUROS",50,fill=ROUGE,stroke=0)
    tampon(c,540,1300,"TUNNEL BOUCHÉ",BLEU,-4,80)
    save(c,'bouchon_tunnel.jpg')
def scene_lampe_secours():
    c=Canvas(); fond_salle_vote(c,nuit=True)
    lampe_secours(c,540,1180,1.3)
    urne(c,540,1800,1.3)
    c.rect(60,980,480,1070,(255,248,230),r=14,w=4*SS); c.text(270,1025,"400 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1880,"PLUS JAMAIS DE NOIR",62,fill=(255,255,255),stroke=7)
    save(c,'lampe_secours.jpg')
def scene_salle_fetes():
    c=Canvas(); sky(c,h=1920); grass(c,1780)
    salle_des_fetes(c,540,1800,1.15)
    guirlande(c,1000)
    c.rect(560,1100,1040,1190,(255,248,230),r=14,w=4*SS); c.text(800,1145,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'salle_fetes.jpg')
def scene_budget22b():
    rows=[("Caisse",f"{fr(TOT)} EUROS",(40,40,60))]+[(n,f"- {fr(v)} EUROS",RED) for n,v in DEP]
    c=Canvas(); ledger(c,"DÉPENSES",rows,("RESTE",f"{fr(RESTE)} EUROS"),y0=1000)
    save(c,'budget22b.jpg')
def scene_fete_victoire():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,90),(120,60,140))
    salle_des_fetes(c,540,1620,0.9,nuit=True)
    guirlande(c,1000,seed=4)
    for i,x in enumerate((140,330,750,940)): person(c,x,1720,0.9,seed=10+i)
    c.text(540,1880,"CE SOIR : LA FÊTE !",72,fill=JAUNE,stroke=8)
    save(c,'fete_victoire.jpg')
def scene_liste_invites():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    liste_invites(c,150,980,930,1860,extra=False)
    stylo_bleu(c,860,1780,25,1.0)
    save(c,'liste_invites.jpg')
def scene_plus_un():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    liste_invites(c,150,980,930,1860,extra=True)
    c.d.ellipse(P(190,1585,890,1695),outline=ROUGE,width=10*SS)
    stylo_bleu(c,860,1780,25,1.0)
    save(c,'plus_un.jpg')
def scene_deux_silhouettes():
    c=Canvas(); c.grad(0,0,1080,1920,(30,25,60),(80,50,110))
    salle_des_fetes(c,540,1500,0.6,nuit=True)
    silhouette(c,380,1350,1.2,a=240); silhouette(c,700,1350,1.2,a=240)
    masque_maire(c,380,1350,170)
    c.text(700,1200,"?",160,fill=JAUNE,stroke=10)
    c.text(540,1050,"PAS SEUL…",100,fill=(255,255,255),stroke=9)
    save(c,'deux_silhouettes.jpg')
def scene_question22():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A VOLÉ L'ÉCHARPE ?",52,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","LE CORDONNIER","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question22.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
