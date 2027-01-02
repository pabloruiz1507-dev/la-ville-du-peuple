# Jour 44 (02/01/2027) : vote Histoire 42 → A gagne : le petit maire a GRANDI dans le village d'avant (photo 1976, petit garçon en retard, cartable à l'envers).
# C (petit-fils) : Zéphirin éclate de rire « Moi, grand-père ? Jamais ! ». Aimé : « Tu étais dans ma classe. » Le maire ne se souvient de rien ;
# Alphonse : ce matin-là tout le monde est parti… et toi tu étais en retard. Caisse 5 980 + 3 520 = 9 500. Construit : ESTRADE DE DÉBAT 1 000,
# BADGES 300 (Arsène en mange un), CASQUES + LAMPES FRONTALES 500 → RESTE 7 700 €. Sondage police/gendarmes : 176 / 176 égalité.
# Zéphirin : vieille clé rouillée au Z vert « Si tu gagnes je te rends tes souvenirs, si je gagne je rends le village. » Nuit : toc toc ×46 au fond du VIEUX PUITS.
# Vote : la clé ouvre A le vieux puits / B mon ancienne maison / C l'école d'Aimé.
# usage: HABITANTS=N JOUR=44 PYTHONPATH=outils python3 draw_jour44.py SCENES_DIR/ [noms...]
# Réutilisables : photo_retard(), cle_z(), badge_maire(), casque_lampe(), vieux_puits(), sondage_mains().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist42 as H42
from draw_hist42 import *
import draw_hist14 as H14, draw_jour43 as J43
OUTD=sys.argv[1]
for m in (H42,H14,J43): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour40 import photo_classe, ecole_facade
from draw_jour24 import estrade
from draw_hist21 import micro
from draw_hist29 import fauteuil
from draw_jour31 import menottes
import draw_jour39 as J39
J39.OUTD=OUTD
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5980
DEP=[("Estrade de débat",1000),("Badges",300),("Casques et lampes",500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
J39.HAB=HAB
SEPIA=(205,180,140); SEPIA_F=(150,120,85); ROUILLE=(160,90,45)

# ---------- éléments ----------
def photo_retard(c,x,y,s=1.0,ang=0):
    "Vieille photo sépia 1976 : petit garçon qui court, cartable à l'envers, écharpe."
    c.shadow((x-330*s+14,y-260*s+18,x+330*s+14,y+260*s+18),110,14,shape='rect',r=8)
    c.rect(x-330*s,y-260*s,x+330*s,y+260*s,(240,225,195),r=8,w=LW)
    c.rect(x-295*s,y-225*s,x+295*s,y+180*s,SEPIA,w=4*SS)
    # maisons du vieux village en fond
    for k in range(4):
        hx=x-250*s+k*150*s
        c.rect(hx-55*s,y-60*s,hx+55*s,y+60*s,(185,155,115),w=3*SS)
        c.poly([(hx-70*s,y-60*s),(hx+70*s,y-60*s),(hx,y-130*s)],SEPIA_F,w=3*SS)
    c.rect(x-295*s,y+110*s,x+295*s,y+180*s,(175,145,105),w=0)
    # petit garçon qui court
    bx=x+40*s; by=y+20*s
    c.circ(bx,by-40*s,34*s,(235,205,170),w=3*SS)
    c.rect(bx-28*s,by-6*s,bx+28*s,by+80*s,(140,105,80),r=10,w=3*SS)
    c.line([(bx-10*s,by+80*s),(bx-45*s,by+135*s)],K,int(8*SS*s)); c.line([(bx+10*s,by+80*s),(bx+50*s,by+125*s)],K,int(8*SS*s))
    c.rect(bx-40*s,by+10*s,bx+40*s,by+22*s,(120,140,110),r=4,w=2*SS)           # écharpe
    c.rect(bx-95*s,by-30*s,bx-35*s,by+40*s,(130,85,55),r=6,w=3*SS)              # cartable
    for k in range(3): c.line([(bx+60*s,by-20*s+k*25*s),(bx+110*s,by-20*s+k*25*s)],SEPIA_F,int(4*SS*s))  # traits de vitesse
    c.text(x,y+222*s,"1976",int(40*s),fill=(90,70,50),stroke=0)
def cle_z(c,x,y,s=1.0):
    "Vieille clé rouillée avec un Z vert sur l'anneau."
    c.glow(x,y,180*s,(120,255,150),90)
    c.circ(x-160*s,y,80*s,ROUILLE,w=LW); c.circ(x-160*s,y,40*s,(30,35,60),w=4*SS)
    c.rect(x-90*s,y-20*s,x+200*s,y+20*s,ROUILLE,r=6,w=LW)
    c.rect(x+130*s,y+15*s,x+160*s,y+70*s,ROUILLE,w=4*SS); c.rect(x+175*s,y+15*s,x+200*s,y+55*s,ROUILLE,w=4*SS)
    c.text(x-160*s,y-120*s,"Z",int(80*s),fill=VZ,stroke=5)
def badge_maire(c,x,y,s=1.0,croque=False):
    c.circ(x,y,110*s,BLANC,w=LW); c.circ(x,y,90*s,BLEU,w=4*SS)
    c.text(x,y-25*s,"VOTEZ",int(34*s),fill=BLANC,stroke=0); c.text(x,y+25*s,"P'TIT MAIRE",int(26*s),fill=JAUNE,stroke=0)
    if croque:
        for k in range(3): c.circ(x+90*s,y-60*s+k*45*s,32*s,(255,225,240),w=0)
def casque_lampe(c,x,y,s=1.0,on=True):
    if on: c.poly([(x,y-40*s),(x-220*s,y-400*s),(x+220*s,y-400*s)],(255,250,190),w=0)
    c.d.chord(P(x-110*s,y-100*s,x+110*s,y+100*s),180,360,fill=JAUNE,outline=K,width=LW)
    c.rect(x-130*s,y-8*s,x+130*s,y+14*s,(230,180,40),r=6,w=4*SS)
    c.circ(x,y-60*s,26*s,(255,255,220),w=4*SS)
def vieux_puits(c,x,base,s=1.0,nuit=True):
    c.shadow((x-240*s,base-20,x+240*s,base+30),110,12)
    c.rect(x-220*s,base-260*s,x+220*s,base,(150,150,160),r=12,w=LW)
    for k in range(3):
        for j in range(4): c.rect(x-220*s+j*110*s+(k%2)*30*s,base-260*s+k*86*s,x-220*s+(j+1)*110*s+(k%2)*30*s,base-260*s+(k+1)*86*s,None,w=3*SS)
    c.d.ellipse(P(x-220*s,base-300*s,x+220*s,base-220*s),fill=(15,15,25) if nuit else (40,40,50),outline=K,width=LW)
    c.rect(x-200*s,base-620*s,x-170*s,base-260*s,BOIS,w=4*SS); c.rect(x+170*s,base-620*s,x+200*s,base-260*s,BOIS,w=4*SS)
    c.poly([(x-260*s,base-600*s),(x+260*s,base-600*s),(x,base-760*s)],(150,70,50),w=LW)
    c.line([(x,base-600*s),(x,base-380*s)],(90,70,50),int(5*SS))
    c.rect(x-40*s,base-380*s,x+40*s,base-320*s,BOIS,r=6,w=4*SS)
def sondage_mains(c,n=30,y0=1350,y1=1850,seed=44):
    r=random.Random(seed)
    for k in range(n):
        x=r.uniform(60,1020); y=r.uniform(y0,y1); s=r.uniform(0.6,1.0)
        col=r.choice([(200,90,80),(80,130,200),(230,180,60),(120,170,100)])
        c.circ(x,y-60*s,32*s,(250,215,180),w=3*SS); c.rect(x-38*s,y-25*s,x+38*s,y+90*s,col,r=14,w=3*SS)
        c.line([(x+30*s,y-10*s),(x+55*s,y-130*s)],col,int(14*SS*s)); c.circ(x+57*s,y-140*s,16*s,(250,215,180),w=2*SS)
def _prix(c,txt,y=1830):
    c.rect(300,y-50,780,y+50,CREME,r=14,w=4*SS); c.text(540,y,txt,52,fill=ROUGE,stroke=0)

# ---------- scènes ----------
def scene_hook44():
    c=Canvas(); c.grad(0,0,1080,1920,(120,95,65),(60,45,30))
    photo_retard(c,540,1380,1.35)
    c.text(540,1000,"J'AI GRANDI ICI…",92,fill=JAUNE,stroke=9)
    c.text(540,1790,"ET JE L'AVAIS OUBLIÉ",60,fill=BLANC,stroke=7)
    save(c,'hook44.jpg')
def scene_jour44():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,440)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 44",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"2 JANVIER",54,fill=STYLO,stroke=0)
    save(c,'jour44.jpg')
def scene_photo_tendue():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,330,1900,0.9)
    zephirin(c,330,1470,2.3)
    menottes(c,520,1640,0.6)
    photo_retard(c,770,1350,0.5,)
    c.text(540,1010,"UNE VIEILLE PHOTO…",80,fill=JAUNE,stroke=8)
    save(c,'photo_tendue.jpg')
def scene_petit_retard():
    c=Canvas(); c.grad(0,0,1080,1920,(120,95,65),(60,45,30))
    photo_retard(c,540,1400,1.45)
    c.text(540,990,"C'EST MOI !",110,fill=JAUNE,stroke=9)
    c.text(540,1830,"CARTABLE À L'ENVERS",56,fill=BLANC,stroke=7)
    save(c,'petit_retard.jpg')
def scene_vote_a44():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1180,300,(255,255,220),170)
    c.rect(390,980,690,1280,BLANC,r=30,w=LW); c.text(540,1130,"A",220,fill=ROUGE,stroke=0)
    c.text(540,1370,"J'HABITAIS LE VILLAGE",64,fill=BLANC,stroke=8)
    c.text(540,1480,"GAGNÉ !",110,fill=VERT,stroke=9)
    save(c,'vote_a44.jpg')
def scene_grand_pere():
    c=Canvas(); c.grad(0,0,1080,1920,(20,60,40),(60,120,80))
    zephirin(c,540,1560,2.8)
    for k,(x,y) in enumerate(((180,1400),(900,1350),(160,1700),(920,1680))): c.text(x,y,"HA",70,fill=JAUNE,stroke=6)
    bulle(c,40,960,1040,1220,"« MOI, GRAND-PÈRE ?\nJAMAIS DE LA VIE ! »",54,col=VFONCE,tail=(540,1370))
    save(c,'grand_pere.jpg')
def scene_aime_classe():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(235,200,150))
    c.rect(120,1500,960,1880,(40,80,60),r=10,w=LW); c.text(820,1580,"CP 1976",50,fill=BLANC,stroke=0)
    banquier(c,540,1600,2.5); cheveux_gris_tete(c,540,1600,2.5,coule=False)
    bulle(c,40,960,1040,1230,"« TU ÉTAIS DANS MA CLASSE.\nTOUJOURS\nLE DERNIER ARRIVÉ. »",44,tail=(540,1420))
    save(c,'aime_classe.jpg')
def scene_souvenir_vide():
    c=Canvas(); c.grad(0,0,1080,1920,(60,60,90),(120,110,150))
    r=random.Random(8)
    for _ in range(9): c.text(r.uniform(120,960),r.uniform(1250,1850),"?",r.randint(80,150),fill=BLANC,stroke=6)
    texte_bloc(c,"JE NE ME SOUVIENS","DE RIEN…",JAUNE,BLANC,80,80)
    save(c,'souvenir_vide.jpg')
def scene_alphonse_retard():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    alphonse(c,540,1590,2.4,joues=False)
    bulle(c,40,960,1040,1260,"« CE MATIN-LÀ, TOUT LE MONDE\nEST PARTI… ET TOI,\nTU ÉTAIS EN RETARD. »",42,tail=(540,1420))
    save(c,'alphonse_retard.jpg')
def scene_caisse44():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 43",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse44.jpg')
def scene_estrade44():
    c=from_bg(OUTD+'village.jpg'); neige(c,20,441)
    estrade(c,540,1720,820,190)
    micro(c,340,1150,1.0); micro(c,740,1150,1.0)
    c.text(540,1010,"ESTRADE DE DÉBAT",76,fill=JAUNE,stroke=8)
    _prix(c,"1 000 EUROS")
    save(c,'estrade44.jpg')
def scene_badges44():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    for k,(x,y) in enumerate(((250,1250),(540,1200),(830,1250),(250,1520),(830,1520))): badge_maire(c,x,y,0.9)
    arsene(c,540,1560,1.6); badge_maire(c,610,1620,0.55,croque=True)
    c.text(540,1010,"DES BADGES",96,fill=BLEU,stroke=8)
    _prix(c,"300 EUROS")
    save(c,'badges44.jpg')
def scene_casques44():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,35),(50,45,70))
    for k,x in enumerate((250,540,830)): casque_lampe(c,x,1620,1.0)
    c.text(540,1010,"SOUS LA VILLE…",90,fill=JAUNE,stroke=8)
    c.text(540,1110,"CASQUES + LAMPES",60,fill=BLANC,stroke=6)
    _prix(c,"500 EUROS")
    save(c,'casques44.jpg')
def scene_reste44(): J39._gros(Canvas(),"IL RESTE",RESTE,'reste44.jpg')
def scene_sondage44():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    sondage_mains(c,26,1500,1880)
    policier(c,220,1450,1.7); gendarme(c,860,1450,1.7)
    c.rect(60,1020,420,1160,BLANC,r=20,w=5*SS); c.text(240,1090,"173 !",80,fill=BLEU,stroke=0)
    c.rect(660,1020,1020,1160,BLANC,r=20,w=5*SS); c.text(840,1090,"181 !",80,fill=ROUGE,stroke=0)
    save(c,'sondage44.jpg')
def scene_egalite44():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.text(540,1010,"SONDAGE",96,fill=BLANC,stroke=8)
    c.rect(70,1120,520,1560,BLANC,r=24,w=LW); c.text(295,1190,"MOI",60,fill=BLEU,stroke=0); c.text(295,1370,"176",150,fill=BLEU,stroke=0)
    c.rect(560,1120,1010,1560,(235,255,235),r=24,w=LW); c.text(785,1190,"Z",60,fill=VFONCE,stroke=0); c.text(785,1370,"176",150,fill=VFONCE,stroke=0)
    c.text(540,1700,"ÉGALITÉ PARFAITE !",80,fill=ROUGE,stroke=8)
    save(c,'egalite44.jpg')
def scene_cle_z():
    c=Canvas(); bureau_nuit(c)
    cle_z(c,560,1450,1.6)
    c.text(540,1010,"UNE VIEILLE CLÉ…",86,fill=JAUNE,stroke=8)
    c.text(540,1800,"MARQUÉE D'UN Z",64,fill=(120,240,140),stroke=7)
    save(c,'cle_z.jpg')
def scene_promesse_z():
    c=Canvas(); c.grad(0,0,1080,1920,(20,60,40),(60,120,80))
    zephirin(c,540,1600,2.6)
    cle_z(c,830,1780,0.6)
    bulle(c,30,950,1050,1300,"« SI TU GAGNES, JE TE RENDS\nTES SOUVENIRS.\nSI JE GAGNE…\nJE RENDS LE VILLAGE. »",42,col=VFONCE,tail=(540,1420))
    save(c,'promesse_z.jpg')
def scene_puits_toc():
    c=Canvas(); nuit_bleue(c); neige(c,30,444)
    c.rect(0,1700,1080,1920,NEIGE,w=4*SS)
    vieux_puits(c,540,1820,1.1)
    c.text(230,1250,"TOC",80,fill=JAUNE,stroke=7); c.text(850,1200,"TOC",80,fill=JAUNE,stroke=7); c.text(540,1100,"TOC",90,fill=JAUNE,stroke=8)
    c.text(540,990,"AU FOND DU VIEUX PUITS…",60,fill=BLANC,stroke=7)
    save(c,'puits_toc.jpg')
def scene_coups46():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,20),(30,40,40))
    c.d.ellipse(P(140,1250,940,1650),fill=(5,5,10),outline=K,width=LW)
    r=random.Random(46)
    for k in range(23):
        x=r.uniform(250,830); y=r.uniform(1350,1560)
        for dx in (-12,12): c.circ(x+dx,y,8,VZ,w=0)
    c.text(540,1040,"46 COUPS",120,fill=JAUNE,stroke=9)
    c.text(540,1790,"46 VOISINS QUI RENTRENT ?",52,fill=BLANC,stroke=7)
    save(c,'coups46.jpg')
def scene_question44():
    c=Canvas(); nuit_bleue(c)
    cle_z(c,860,1860,0.4)
    c.rect(40,960,1040,1080,VFONCE,r=24,w=6*SS); c.text(540,1020,"LA CLÉ OUVRE QUOI ?",58,stroke=6)
    for i,nom in enumerate(["LE VIEUX PUITS","MON ANCIENNE MAISON","L'ÉCOLE D'AIMÉ"]):
        y=1220+i*130; c.rect(60,y-55,1020,y+55,BLANC,r=20,w=5*SS)
        c.text(130,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"ÉLECTION DANS 2 JOURS",46,fill=BLEU,stroke=0)
    save(c,'question44.jpg')
def scene_abonne(): H42.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
