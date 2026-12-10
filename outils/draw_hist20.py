# Histoire 20 (10/12 soir, suite du Jour 21) : « le dépouillement ». 20h on ouvre l'urne : cadenas intact, détecteur jamais sonné, mais
# 704 bulletins pour 352 habitants ; la moitié au stylo bleu, tous pour Monsieur A. Sous l'urne : un trou dans le plancher = 4e tunnel
# (BUREAU DE VOTE), les bulletins montaient par en dessous. Dans le trou : un des 2 talkies disparus. Voix : « Bien joué… demain à midi
# cette ville sera à moi. » ATCHOUM dans le talkie ET dans la salle. 3 suspects : banquier (journal), cordonnier (répare une chaussure
# pointure 46), Arsène (mouchoir rose). Porte fermée à clé, noir total, le talkie disparaît de la main du maire. Bulletins bleus annulés,
# vrai résultat (votes du Jour 21) demain midi. Vote : qui a éternué ? A banquier / B cordonnier / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist20.py SCENES_DIR/ [noms...]
# Réutilisables : pile_bulletins(), trou_plancher(), fond_salle_vote(), mouchoir(), journal(), chaussure46().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, RED, GREEN, GOLD
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_jour14
from draw_jour14 import cordonnier_perso
import draw_hist18; draw_hist18.OUTD=OUTD
from draw_hist18 import pyjama_banquier
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import urne, isoloir
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import fond_tunnel, talkie
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import stylo_bleu, lampe_poche
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene, cadenas, detecteur, bulletin
HAB=int(os.environ.get('HABITANTS','352'))
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BOIS=(150,95,55)

# ---------- éléments ----------
def fond_salle_vote(c,nuit=False):
    c.grad(0,0,1080,1920,(235,240,255) if not nuit else (60,65,95),(200,215,245) if not nuit else (35,38,60))
    c.rect(0,1760,1080,1920,(190,150,105),w=5*SS)
    for x in range(0,1080,135): c.line([(x,1760),(x,1920)],(150,110,75),4*SS)
def pile_bulletins(c,x,base,n=8,s=1.0,bleu=False,seed=1):
    r=random.Random(seed)
    for k in range(n):
        xx=x+r.uniform(-30,30)*s; yy=base-k*34*s
        c.rect(xx-110*s,yy-26*s,xx+110*s,yy+26*s,(255,255,255),r=4,w=3*SS)
        c.line([(xx-80*s,yy),(xx+60*s,yy-4*s)],STYLO if bleu else (60,60,70),6*SS)
def trou_plancher(c,x,y,s=1.0):
    c.d.ellipse(P(x-260*s,y-90*s,x+260*s,y+90*s),fill=(20,15,12),outline=K,width=LW)
    for a in range(0,360,40):
        xa=x+250*s*math.cos(math.radians(a)); ya=y+85*s*math.sin(math.radians(a))
        c.poly([(xa,ya),(xa+30*s,ya-20*s),(xa+50*s,ya+10*s)],(170,125,85),w=3*SS)
def mouchoir(c,x,y,s=1.0):
    c.poly([(x-70*s,y-60*s),(x+70*s,y-70*s),(x+80*s,y+60*s),(x-60*s,y+70*s)],(255,170,205),w=4*SS)
    c.circ(x,y,20*s,ROSE,w=0)
def journal(c,x,y,s=1.0):
    c.rect(x-190*s,y-140*s,x+190*s,y+140*s,(245,245,235),r=6,w=LW); c.line([(x,y-140*s),(x,y+140*s)],(180,180,170),4*SS)
    c.text(x,y-95*s,"LE JOURNAL",int(34*s),fill=(40,40,60),stroke=0)
    for k in range(4):
        for sx in (-1,1): c.line([(x+sx*170*s,y-40*s+k*40*s),(x+sx*30*s,y-40*s+k*40*s)],(150,150,150),5*SS)
def chaussure46(c,x,y,s=1.0):
    c.d.rounded_rectangle(P(x-180*s,y-40*s,x+170*s,y+60*s),radius=int(40*s*SS),fill=(110,70,40),outline=K,width=LW)
    c.d.rounded_rectangle(P(x-180*s,y-130*s,x-20*s,y+20*s),radius=int(30*s*SS),fill=(110,70,40),outline=K,width=LW)
    c.rect(x-60*s,y-190*s,x+120*s,y-110*s,(255,248,230),r=10,w=3*SS); c.text(x+30*s,y-150*s,"46",int(50*s),fill=ROUGE,stroke=0)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_urne_pleine():
    c=Canvas(); fond_salle_vote(c)
    urne(c,540,1780,1.5)
    r=random.Random(4)
    for _ in range(22):
        x=540+r.uniform(-330,330); y=r.uniform(1000,1300); bulletin(c,x,y,0.32)
    c.text(540,1460,"704",150,fill=ROUGE,stroke=10)
    save(c,'urne_pleine.jpg')
def scene_titre20():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,70),(80,60,120))
    urne(c,540,1800,1.4)
    c.text(540,1100,"HISTOIRE 20",96,fill=JAUNE,stroke=9); c.text(540,1200,"LE DÉPOUILLEMENT",66,stroke=6)
    c.rect(330,1270,750,1360,(255,248,230),r=14,w=4*SS); c.text(540,1315,"20 H 00",56,fill=BLEU,stroke=0)
    save(c,'titre20.jpg')
def scene_cadenas_ok():
    c=Canvas(); fond_salle_vote(c)
    detecteur(c,800,1780,0.85,alarme=False)
    cadenas(c,330,1400,1.2)
    tampon(c,330,1700,"INTACT",GREEN,-6,64)
    c.text(800,1050,"JAMAIS SONNÉ",56,fill=(40,150,70),stroke=6)
    save(c,'cadenas_ok.jpg')
def scene_compte704():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,215,160))
    c.rect(110,990,970,1430,(255,255,250),r=24,w=LW)
    c.text(540,1080,"BULLETINS",60,fill=(40,40,60),stroke=0); c.text(540,1210,"704",150,fill=ROUGE,stroke=0)
    c.text(540,1350,f"HABITANTS : {HAB}",56,fill=BLEU,stroke=0)
    pile_bulletins(c,300,1880,10,1.0,False,1); pile_bulletins(c,780,1880,10,1.0,True,2)
    c.text(540,1560,"×2 ?!",120,fill=JAUNE,stroke=9)
    save(c,'compte704.jpg')
def scene_bulletins_bleus():
    c=Canvas(); fond_salle_vote(c)
    pile_bulletins(c,300,1740,16,1.0,True,3); pile_bulletins(c,780,1740,16,1.0,True,5)
    c.rect(170,980,910,1100,(120,40,120),r=20,w=LW); c.text(540,1040,"MONSIEUR A",76,stroke=6)
    stylo_bleu(c,540,1250,15,1.2)
    save(c,'bulletins_bleus.jpg')
def scene_banquier_triche():
    c=Canvas(); fond_salle_vote(c)
    pyjama_banquier(c,540,1300,2.4)
    bulle(c,60,960,1020,1130,"TRICHE !!!",80,col=ROUGE)
    save(c,'banquier_triche.jpg')
def scene_trou_plancher():
    c=Canvas(); fond_salle_vote(c)
    c.rect(0,1300,1080,1920,(190,150,105),w=0)
    for x in range(0,1080,135): c.line([(x,1300),(x,1920)],(150,110,75),4*SS)
    trou_plancher(c,540,1560,1.3)
    c.d.rounded_rectangle(P(620,1000,960,1330),radius=28,fill=(225,240,255),outline=K,width=LW)
    c.text(790,1170,"URNE",50,fill=BLEU,stroke=0)
    c.text(540,1080,"UN TROU !",110,fill=ROUGE,stroke=9)
    save(c,'trou_plancher.jpg')
def scene_tunnel4():
    c=Canvas(); fond_tunnel(c)
    for i,(t,col) in enumerate([("MAIRIE",BLEU),("BANQUE",(40,150,70)),("CELLULE",(100,100,110)),("BUREAU DE VOTE",ROUGE)]):
        y=1080+i*150; c.rect(180,y-55,900,y+55,(255,248,230),r=16,w=5*SS); c.text(540,y,t+" →",52,fill=col,stroke=0)
    tampon(c,540,1760,"4E TUNNEL",ROUGE,-6,90)
    save(c,'tunnel4.jpg')
def scene_champignons():
    c=Canvas(); fond_salle_vote(c,True)
    trou_plancher(c,540,1700,1.2)
    r=random.Random(8)
    for k in range(9):
        x=540+r.uniform(-230,230); y=1580-k*70; bulletin(c,x,y,0.35)
    for k in range(5): c.line([(540+(k-2)*80,1680),(540+(k-2)*80,1560)],JAUNE,8*SS)
    c.text(540,1000,"PAR EN DESSOUS !",80,fill=JAUNE,stroke=8)
    save(c,'champignons.jpg')
def scene_bras_trou():
    c=Canvas(); fond_salle_vote(c,True)
    trou_plancher(c,540,1650,1.3)
    c.d.rounded_rectangle(P(500,1200,580,1660),radius=30,fill=(255,214,180),outline=K,width=LW)
    c.text(540,1050,"C'EST FROID…",90,fill=(180,220,255),stroke=8)
    save(c,'bras_trou.jpg')
def scene_talkie_trouve():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(90,70,130))
    c.glow(540,1450,320,(255,240,180),140)
    talkie(c,540,1480,1.8,ondes=False)
    tampon(c,540,1060,"TALKIE N°2",ROUGE,-5,80)
    save(c,'talkie_trouve.jpg')
def scene_talkie_voix20():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,50),(70,50,90))
    talkie(c,540,1580,1.6,ondes=True)
    bulle(c,60,960,1020,1150,"BIEN JOUÉ,\nMONSIEUR LE MAIRE…",52,col=(120,40,120))
    save(c,'talkie_voix20.jpg')
def scene_ville_a_moi():
    c=from_bg(OUTD+'village.jpg')
    ov=Image.new('RGBA',c.img.size,(20,0,40,140)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    c.text(540,1100,"DEMAIN MIDI…",90,fill=(255,255,255),stroke=8)
    c.text(540,1300,"CETTE VILLE",100,fill=ROUGE,stroke=9); c.text(540,1430,"SERA À MOI",100,fill=ROUGE,stroke=9)
    talkie(c,880,1780,0.7)
    save(c,'ville_a_moi.jpg')
def scene_atchoum_talkie():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(250,200,150))
    talkie(c,540,1550,1.8,ondes=True)
    c.text(540,1060,"ATCHOUM !",140,fill=ROUGE,stroke=10)
    save(c,'atchoum_talkie.jpg')
def scene_atchoum_salle():
    c=Canvas(); fond_salle_vote(c)
    maire(c,540,1450,480,'worried')
    c.text(540,1040,"ATCHOUM !",140,fill=JAUNE,stroke=10)
    c.text(540,1850,"…DANS LA SALLE !",70,fill=ROUGE,stroke=7)
    save(c,'atchoum_salle.jpg')
def scene_coupable_ici():
    c=Canvas(); fond_salle_vote(c)
    isoloir(c,250,1780,1.0); urne(c,800,1780,1.0)
    tampon(c,540,1150,"COUPABLE ICI !",ROUGE,-6,90)
    save(c,'coupable_ici.jpg')
def scene_trois_suspects():
    c=Canvas(); fond_salle_vote(c)
    pyjama_banquier(c,200,1330,1.4); cordonnier_perso(c,540,1380,2.0); arsene(c,870,1330,2.6)
    for i,x in enumerate((220,540,850)): c.text(x,1840,"ABC"[i],90,fill=ROUGE,stroke=8)
    c.text(540,1040,"ILS SONT TROIS",90,fill=(40,40,60),stroke=0)
    save(c,'trois_suspects.jpg')
def scene_banquier_journal():
    c=Canvas(); fond_salle_vote(c)
    pyjama_banquier(c,540,1250,2.2)
    journal(c,540,1520,1.4)
    c.text(860,1080,"?",140,fill=ROUGE,stroke=9)
    c.text(540,1850,"IL FAIT SEMBLANT…",60,fill=(40,40,60),stroke=0)
    save(c,'banquier_journal.jpg')
def scene_cordonnier46():
    c=Canvas(); c.grad(0,0,1080,1920,(240,220,190),(215,190,160))
    cordonnier_perso(c,330,1300,3.0)
    chaussure46(c,720,1650,1.3)
    c.text(540,1040,"POINTURE 46…",90,fill=ROUGE,stroke=8)
    save(c,'cordonnier46.jpg')
def scene_arsene_mouchoir():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(255,190,215))
    arsene(c,430,1300,3.0)
    mouchoir(c,700,1550,1.5)
    c.text(540,1040,"UN MOUCHOIR ROSE",80,fill=ROSE,stroke=8)
    save(c,'arsene_mouchoir.jpg')
def scene_porte_cle():
    c=Canvas(); fond_salle_vote(c)
    c.rect(330,1000,750,1770,BOIS,r=14,w=LW); c.circ(700,1400,22,OR,w=4*SS)
    c.rect(600,1440,720,1480,OR,r=8,w=4*SS)
    tampon(c,540,1250,"FERMÉ À CLÉ",BLEU,-5,80)
    save(c,'porte_cle.jpg')
def scene_noir():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,10),(0,0,0))
    for (x,y) in [(300,1300),(360,1300),(700,1500),(760,1500)]: c.circ(x,y,20,(255,255,255),w=0); c.circ(x,y+2,8,K,w=0)
    c.text(540,1050,"CLAC !",120,fill=(255,255,255),stroke=8)
    c.text(540,1800,"NOIR TOTAL",70,fill=(150,150,170),stroke=5)
    save(c,'noir.jpg')
def scene_talkie_disparu():
    c=Canvas(); fond_salle_vote(c)
    c.d.ellipse(P(380,1300,700,1560),fill=(255,214,180),outline=K,width=LW)
    c.d.rounded_rectangle(P(420,1500,660,1780),radius=30,fill=(255,214,180),outline=K,width=LW)
    c.d.rounded_rectangle(P(450,1110,570,1400),radius=40,outline=(120,120,140),width=8*SS)
    c.text(510,1250,"?",110,fill=(150,150,170),stroke=0)
    tampon(c,540,1050,"DISPARU !",ROUGE,-6,100)
    save(c,'talkie_disparu.jpg')
def scene_annule():
    c=Canvas(); fond_salle_vote(c)
    pile_bulletins(c,540,1700,14,1.4,True,7)
    tampon(c,540,1420,"ANNULÉS",ROUGE,-12,120)
    c.rect(110,980,970,1120,(255,248,230),r=24,w=LW); c.text(540,1025,"RÉSULTAT : VOS VOTES",50,fill=BLEU,stroke=0); c.text(540,1085,"DEMAIN MIDI",50,fill=ROUGE,stroke=0)
    save(c,'annule.jpg')
def scene_question20():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A ÉTERNUÉ ?",64,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","LE CORDONNIER","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",48,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question20.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(os.path.join(OUTD,'..','plan.txt')) if l.strip()]
    for n in names: globals()['scene_'+n](); print(n)
