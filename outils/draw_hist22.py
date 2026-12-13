# Histoire 22 (12/12 soir, minuit de l'anniversaire) : dans le bureau = ARSÈNE endormi dans ses bonbons (allergique à la poussière,
# c'est lui qui a fait sonner le détecteur ; « le client m'a dit d'attendre ici jusqu'à minuit ») ; mais pointure 39, pas 46.
# Minuit : les haut-parleurs du KARAOKÉ diffusent la voix du maire « je démissionne, je laisse la mairie à Monsieur A ».
# Au karaoké : un magnétophone = bouts des vidéos du maire découpés mot par mot (comment A imite sa voix).
# Mot bleu : « Demain midi, sur la place, je montre mon visage. Prépare ton discours d'adieu. » Mouchoir rose brodé « M. B. »
# (Monsieur le Banquier ? Maman du Banquier ?). Cellule d'Alphonse vide : « Je reviens. »
# Vote : qui est Monsieur A ? A le banquier / B sa maman / C Alphonse.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist22.py SCENES_DIR/ [noms...]
# Réutilisables : magnetophone(), bande_mots(), maman_banquier(), haut_parleur(), mouchoir_brode().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon, horloge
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
import draw_jour18
from draw_jour18 import cellule_barreaux
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import serrure_code
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import fond_bureau
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, sac_bonbons
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import chaussure46
import draw_jour22; draw_jour22.OUTD=OUTD
import draw_hist21; draw_hist21.OUTD=OUTD
from draw_hist21 import micro
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum, karaoke, nez
HAB=int(os.environ.get('HABITANTS','352'))
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)

# ---------- éléments ----------
def nuit(c,top=(10,12,35),bot=(40,30,70),etoiles=True):
    c.grad(0,0,1080,1920,top,bot)
    if etoiles:
        rnd=random.Random(5)
        for _ in range(40): c.circ(rnd.randint(20,1060),rnd.randint(960,1500),rnd.choice((3,4,6)),(255,250,200),w=0)
def magnetophone(c,x,y,s=1.0):
    "Vieux magnétophone à deux bobines."
    c.shadow((x-300*s+20,y-170*s+20,x+300*s+20,y+170*s+20),120,16,shape='rect',r=20)
    c.rect(x-300*s,y-170*s,x+300*s,y+170*s,(90,90,105),r=24,w=LW)
    for dx in (-140,140):
        c.circ(x+dx*s,y-40*s,95*s,(40,40,50),w=LW); c.circ(x+dx*s,y-40*s,30*s,(200,200,210),w=4*SS)
    c.line([(x-140*s,y+55*s),(x+140*s,y+55*s)],(110,70,40),10*SS)
    for k in range(4): c.rect(x-180*s+k*100*s,y+90*s,x-110*s+k*100*s,y+145*s,(220,220,230) if k else ROUGE,r=8,w=3*SS)
def bande_mots(c,x,y,mot,ang=0,s=1.0):
    "Petit bout de bande magnétique avec un mot."
    w=len(mot)*30*s+60*s
    lay=Canvas(); lay.rect(540-w/2,930,540+w/2,990,(110,70,40),r=6,w=3*SS); lay.text(540,961,mot,int(40*s),fill=BLANC,stroke=3)
    im=lay.img.rotate(ang,center=(540*SS,960*SS),resample=Image.BICUBIC)
    c.img.alpha_composite(im,(int((x-540)*SS),int((y-960)*SS))); c.d=ImageDraw.Draw(c.img)
def maman_banquier(c,x,y,s=1.0):
    "La maman du banquier : collier de perles, chapeau rose."
    person(c,x,y,s,seed=63)
    for k in range(7): c.circ(x-60*s+k*20*s,y+75*s+abs(k-3)*-6*s+18*s,9*s,BLANC,w=2*SS)
    c.d.ellipse(P(x-110*s,y-95*s,x+110*s,y-55*s),fill=ROSE,outline=K,width=int(4*SS))
    c.d.chord(P(x-65*s,y-160*s,x+65*s,y-40*s),180,360,fill=ROSE,outline=K,width=int(4*SS))
def haut_parleur(c,x,y,s=1.0,ondes=True):
    c.rect(x-60*s,y-90*s,x+60*s,y+90*s,(60,60,75),r=14,w=LW)
    c.circ(x,y+20*s,42*s,(30,30,40),w=4*SS); c.circ(x,y-55*s,18*s,(30,30,40),w=3*SS)
    if ondes:
        for k in range(3): c.d.arc(P(x+50*s+k*40*s,y-70*s-k*30*s,x+130*s+k*60*s,y+90*s+k*30*s),-60,60,fill=JAUNE,width=int(8*SS))
def mouchoir_brode(c,x,y,s=1.0):
    c.poly([(x-200*s,y-170*s),(x+200*s,y-190*s),(x+220*s,y+170*s),(x-180*s,y+190*s)],(255,170,205),w=LW)
    c.d.rectangle(P(x-160*s,y-140*s,x+170*s,y+150*s),outline=ROSE,width=int(6*SS))
    c.text(x,y+5*s,"M. B.",int(110*s),fill=(170,30,90),stroke=0)
def lune(c):
    c.circ(860,425,135,(22,32,62),w=0); c.circ(860,425,75,(255,250,210),w=4*SS); c.circ(890,405,62,(22,32,62),w=0)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_minuit_voix():
    c=Canvas(); nuit(c)
    horloge(c,540,1180,190,h=0,m=0)
    masque_maire(c,540,1580,300)
    c.rect(90,1790,990,1890,ROUGE,r=24,w=6*SS); c.text(540,1840,"IL A PRIS MA PLACE !",60,stroke=6)
    save(c,'minuit_voix.jpg')
def scene_titre22():
    c=from_bg(OUTD+'mairie.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(5,5,35,170))); c.d=ImageDraw.Draw(c.img)
    c.rect(170,1000,910,1180,(255,248,230),r=30,w=LW); c.text(540,1065,"HISTOIRE 22",96,fill=ROUGE,stroke=0)
    c.text(540,1145,"MINUIT PILE",48,fill=BLEU,stroke=0)
    save(c,'titre22.jpg')
def scene_detecteur_bureau():
    c=Canvas(); nuit(c,(50,15,25),(120,35,45),False)
    detecteur_atchoum(c,330,1840,0.95,alarme=True)
    c.rect(560,1100,1000,1700,(230,220,200),r=10,w=LW); c.rect(620,1200,940,1450,(255,90,70),r=8,w=5*SS)
    c.text(780,1520,"BUREAU",50,fill=(40,40,60),stroke=0); c.text(780,1590,"DU MAIRE",44,fill=(40,40,60),stroke=0)
    c.rect(60,980,520,1080,(255,248,230),r=14,w=LW); c.text(290,1030,"23 H 00",64,fill=BLEU,stroke=0)
    save(c,'detecteur_bureau.jpg')
def scene_porte_code():
    c=Canvas(); c.grad(0,0,1080,1920,(70,75,90),(40,42,55))
    c.rect(220,1000,860,1900,(140,145,160),r=14,w=LW)
    for y in (1150,1450,1750): c.rect(250,y-20,830,y+20,(110,115,130),r=6,w=3*SS)
    serrure_code(c,540,1420,1.1)
    tampon(c,540,1830,"CODE SECRET",ROUGE,-6,80)
    save(c,'porte_code.jpg')
def scene_noir_fraise():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,10),(20,15,25))
    c.glow(540,1400,260,(255,120,170),120)
    for (x,y) in [(380,1350),(700,1300),(540,1500),(820,1560)]: bonbon(c,x,y,ROSE,1.3)
    c.text(540,1060,"ÇA SENT…",90,fill=BLANC,stroke=8); c.text(540,1820,"LA FRAISE ?!",96,fill=ROSE,stroke=8)
    save(c,'noir_fraise.jpg')
def scene_arsene_dort():
    c=Canvas(); fond_bureau(c)
    c.rect(80,1180,1000,1300,(120,80,50),r=12,w=LW)    # plateau du bureau
    c.rect(120,1300,200,1720,(100,65,40),w=LW); c.rect(880,1300,960,1720,(100,65,40),w=LW)
    sac_bonbons(c,700,1540,1.1); arsene(c,420,1450,1.6)
    for (x,y) in [(620,1700),(820,1710),(300,1720)]: bonbon(c,x,y,ROSE,1.0)
    for i,(x,y) in enumerate([(560,1360),(620,1300),(690,1230)]): c.text(x,y,"Z",50+i*18,fill=BLANC,stroke=5)
    c.text(540,1060,"ARSÈNE ?!",100,fill=JAUNE,stroke=8)
    save(c,'arsene_dort.jpg')
def scene_arsene_livre():
    c=Canvas(); fond_bureau(c)
    arsene(c,330,1450,2.0); sac_bonbons(c,560,1700,0.8)
    bulle(c,500,1020,1040,1300,"JE LIVRE !\nC'EST TOUT !",56,tail=(450,1360))
    c.rect(140,1780,940,1890,(255,248,230),r=20,w=LW); c.text(540,1835,"ATTENDS ICI JUSQU'À MINUIT",42,fill=STYLO,stroke=0)
    save(c,'arsene_livre.jpg')
def scene_arsene_atchoum():
    c=Canvas(); fond_bureau(c)
    arsene(c,330,1450,2.0)
    for k in range(25):
        rnd=random.Random(k); c.circ(rnd.randint(500,1050),rnd.randint(1050,1700),rnd.randint(6,16),(200,190,170),w=0)
    detecteur_atchoum(c,820,1840,0.6,alarme=True)
    c.text(540,1060,"ATCHOUM !",120,fill=JAUNE,stroke=9)
    c.text(330,1850,"ALLERGIQUE",56,fill=BLANC,stroke=6)
    save(c,'arsene_atchoum.jpg')
def scene_pointures():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    c.d.rounded_rectangle(P(130,1440,400,1520),radius=30,fill=(60,120,200),outline=K,width=LW)
    c.rect(170,1300,300,1440,(60,120,200),r=20,w=LW); c.text(265,1610,"39",110,fill=BLEU,stroke=7)
    chaussure46(c,770,1500,1.1)
    c.text(265,1760,"ARSÈNE",60,fill=(40,40,60),stroke=0); c.text(770,1760,"MONSIEUR A",60,fill=(40,40,60),stroke=0)
    tampon(c,540,1060,"PAS LUI !",ROUGE,-6,100)
    save(c,'pointures.jpg')
def scene_ville_dort():
    c=from_bg(OUTD+'village.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(5,5,35,205))); c.d=ImageDraw.Draw(c.img)
    lune(c)
    c.rect(170,1000,700,1120,(255,248,230),r=20,w=LW); c.text(435,1060,"23 H 59",86,fill=ROUGE,stroke=0)
    c.text(540,1830,"TOUT LE MONDE DORT",62,fill=BLANC,stroke=7)
    save(c,'ville_dort.jpg')
def scene_dong():
    c=Canvas(); nuit(c)
    c.rect(340,1250,740,1900,(200,180,150),w=LW); c.poly([(320,1250),(540,1050),(760,1250)],(170,70,60),w=LW)
    horloge(c,540,1430,150,h=0,m=0)
    for x,y,a in ((180,1250,-10),(900,1300,8),(200,1700,6),(890,1720,-6)): tampon(c,x,y,"DONG",JAUNE,a,64)
    save(c,'dong.jpg')
def scene_haut_parleurs():
    c=Canvas(); nuit(c)
    karaoke(c,540,1880,0.9)
    for (x,y) in ((150,1150),(860,1100),(150,1500)): haut_parleur(c,x,y,0.9)
    c.text(540,1040,"LE KARAOKÉ S'ALLUME !",58,fill=JAUNE,stroke=7)
    save(c,'haut_parleurs.jpg')
def scene_demission():
    c=Canvas(); nuit(c,(20,10,40),(70,30,90),False)
    micro(c,260,1350,1.1); haut_parleur(c,860,1700,1.0,ondes=False)
    bulle(c,400,1020,1040,1340,"« CHERS HABITANTS,\nJE DÉMISSIONNE. »",50,tail=(330,1380))
    c.text(600,1500,"MA VOIX ?!",90,fill=ROUGE,stroke=8)
    save(c,'demission.jpg')
def scene_mairie_a():
    c=from_bg(OUTD+'mairie.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(5,5,35,170))); c.d=ImageDraw.Draw(c.img)
    masque_maire(c,540,1400,360)
    c.rect(60,1000,1020,1150,(255,248,230),r=24,w=LW)
    c.text(540,1050,"LA MAIRIE",60,fill=(40,40,60),stroke=0); c.text(540,1115,"À MONSIEUR A.",60,fill=ROUGE,stroke=0)
    save(c,'mairie_a.jpg')
def scene_pyjamas():
    c=from_bg(OUTD+'village.jpg')
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(5,5,35,170))); c.d=ImageDraw.Draw(c.img); lune(c)
    for i,x in enumerate((150,330,540,750,930)):
        person(c,x,1620,0.85,seed=70+i)
        c.rect(x-55,1690,x+55,1840,(170,200,255) if i%2 else (255,200,220),r=16,w=4*SS)
        for k in range(3): c.line([(x-50,1720+k*40),(x+50,1720+k*40)],BLANC,4*SS)
    c.text(540,1060,"EN PYJAMA !",100,fill=JAUNE,stroke=8)
    save(c,'pyjamas.jpg')
def scene_magneto():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,110),(130,70,150))
    magnetophone(c,540,1450,1.2)
    c.text(540,1060,"PERSONNE…",100,fill=BLANC,stroke=8)
    c.text(540,1830,"JUSTE UN MAGNÉTOPHONE",54,fill=JAUNE,stroke=6)
    save(c,'magneto.jpg')
def scene_bouts_videos():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,210,150))
    mots=["CHERS","HABITANTS","JE","DÉMISSIONNE","LA MAIRIE","À","MONSIEUR A"]
    for i,m in enumerate(mots): bande_mots(c,300+(i%2)*460,1050+i*110,m,ang=(-8,6,-4,9,-7,5,-3)[i],s=1.1)
    tampon(c,540,1860,"MOT PAR MOT",ROUGE,-5,80)
    save(c,'bouts_videos.jpg')
def scene_depuis_jour1():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,50),(60,60,90))
    c.rect(170,1000,910,1560,(40,40,50),r=40,w=LW); c.rect(210,1040,870,1520,(120,180,240),r=20,w=4*SS)
    maire(c,540,1300,230,'happy')
    c.rect(230,1060,500,1130,ROUGE,r=10,w=3*SS); c.text(365,1095,"JOUR 1",44,stroke=3)
    c.text(540,1720,"IL M'ÉCOUTE",80,fill=BLANC,stroke=7); c.text(540,1830,"DEPUIS LE DÉBUT",70,fill=JAUNE,stroke=7)
    save(c,'depuis_jour1.jpg')
def scene_mot_magneto():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,110),(130,70,150))
    magnetophone(c,540,1600,1.0)
    papier_note(c,300,1020,780,1340,["Mot au","stylo bleu…"],56)
    save(c,'mot_magneto.jpg')
def scene_mot_visage():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    papier_note(c,90,1000,990,1820,["Demain midi,","sur la place,","je montre","mon visage.","","Prépare ton","discours d'adieu."],60)
    save(c,'mot_visage.jpg')
def scene_mouchoir_mb():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,110),(130,70,150))
    micro(c,880,1150,0.9)
    mouchoir_brode(c,480,1450,1.4)
    c.text(540,1850,"BRODÉ…",80,fill=BLANC,stroke=7)
    save(c,'mouchoir_mb.jpg')
def scene_mb_suspects():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    banquier(c,300,1400,1.4); maman_banquier(c,780,1420,1.4)
    c.text(300,1070,"MONSIEUR",56,fill=JAUNE,stroke=6); c.text(300,1140,"BANQUIER ?",56,fill=JAUNE,stroke=6)
    c.text(780,1070,"MAMAN DU",56,fill=ROSE,stroke=6); c.text(780,1140,"BANQUIER ?",56,fill=ROSE,stroke=6)
    c.text(540,1850,"M. B. ?",100,fill=BLANC,stroke=8)
    save(c,'mb_suspects.jpg')
def scene_cellule_vide():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    c.rect(330,1500,800,1640,(240,240,250),r=20,w=LW); c.rect(360,1440,560,1530,BLANC,r=30,w=4*SS)
    c.rect(590,1400,780,1500,(252,250,235),r=6,w=4*SS); c.text(685,1450,"Je reviens.",30,fill=STYLO,stroke=0)
    cellule_barreaux(c,150,1080,930,1700)
    tampon(c,540,1840,"CELLULE VIDE !",ROUGE,-4,80)
    save(c,'cellule_vide.jpg')
def scene_question22():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST MONSIEUR A ?",56,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","SA MAMAN","ALPHONSE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question22.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
