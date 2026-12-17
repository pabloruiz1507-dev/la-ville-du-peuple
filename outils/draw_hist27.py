# Histoire 27 (17/12 soir, Jour 28) : les images de la caméra du manège. Le maire les regarde avec le médecin (pop-corn).
# 2h03 : silhouette en costume de Père Noël + bottes 46 s'assoit sur le 4e cheval, sort une MONTRE EN OR (banquier ? Arsène ?),
# éternue en MORSE (court, court, long) ; le médecin décode : « La clé est dans le sapin. » Elle colle un mouchoir sur la caméra.
# Le maire trouve la 12e clé dans le sapin géant (étiquette 12) — mais mot en lettres de journal : « Bravo. Mais le cordonnier
# a fait une treizième clé. » Le cordonnier compte sur ses doigts : 13. Oups. Détecteur au loin : court, court, long.
# Vote : qui est le chef ? A banquier / B Madame A / C Arsène. Plus que 7 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist27.py SCENES_DIR/ [noms...]
# Réutilisables : ecran_cam() (habillage image de caméra : REC + heure), silhouette_pn(), pop_corn(), morse(), cle_etiquette(), doigts().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon
from draw_jour04 import bulle
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle, silhouette
import draw_jour14; draw_jour14.OUTD=OUTD
from draw_jour14 import cordonnier_perso
import draw_jour16; draw_jour16.OUTD=OUTD
from draw_jour16 import montre_or
import draw_jour17; draw_jour17.OUTD=OUTD
from draw_jour17 import camera_surveillance
import draw_hist20; draw_hist20.OUTD=OUTD
from draw_hist20 import mouchoir
import draw_jour20; draw_jour20.OUTD=OUTD
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import masque_pn
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import manege, bonnet_pn
import draw_jour28; draw_jour28.OUTD=OUTD
from draw_jour28 import botte46, medecin, ordonnance, lettre_journal
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); VERT=(60,170,90)

# ---------- éléments ----------
def ecran_cam(c,heure,cam="CAM MANÈGE"):
    "Habillage « image de caméra de surveillance » : teinte verte, lignes, REC, heure."
    ov=Image.new('RGBA',c.img.size,(40,90,60,70)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    for y in range(0,1920,14): c.line([(0,y),(1080,y)],(0,0,0),1*SS)
    c.rect(20,180,1060,1900,None,r=0,w=6*SS) if False else None
    c.circ(90,1170,18,(255,40,40),w=0); c.text(190,1172,"REC",44,fill=BLANC,stroke=4)
    c.text(860,1172,heure,48,fill=BLANC,stroke=4); c.text(540,1880,cam,36,fill=(200,255,200),stroke=4)
def silhouette_pn(c,x,y,s=1.0):
    "Silhouette en costume de Père Noël (visage dans l'ombre) + bottes 46."
    silhouette(c,x,y,s,a=235); bonnet_pn(c,x,y-60*s,0.9*s)
    c.poly([(x-95*s,y+90*s),(x+95*s,y+90*s),(x+120*s,y+380*s),(x-120*s,y+380*s)],ROUGE,w=LW)
    c.rect(x-120*s,y+340*s,x+120*s,y+385*s,BLANC,r=10,w=3*SS); c.rect(x-120*s,y+220*s,x+120*s,y+250*s,K,w=0)
    for dx in (-60,60): c.d.rounded_rectangle(P(x+dx*s-55*s,y+390*s,x+dx*s+75*s,y+450*s),radius=int(20*s*SS),fill=K)
def pop_corn(c,x,y,s=1.0):
    for k in range(5): c.rect(x-110*s+k*44*s,y-120*s,x-66*s+k*44*s,y+150*s,ROUGE if k%2==0 else BLANC,w=0)
    c.poly([(x-110*s,y-120*s),(x+110*s,y-120*s),(x+90*s,y+150*s),(x-90*s,y+150*s)],None,w=LW) if False else c.rect(x-110*s,y-120*s,x+110*s,y+150*s,None,r=6,w=LW)
    rnd=random.Random(7)
    for _ in range(22): c.circ(x+rnd.uniform(-100,100)*s,y-130*s-rnd.uniform(0,70)*s,rnd.uniform(18,26)*s,(255,245,200),w=3*SS)
def morse(c,cx,y,code,s=1.0,col=JAUNE):
    "Code morse : '.' = point, '-' = trait."
    w=sum((40 if ch=='.' else 110)+40 for ch in code)*s; x=cx-w/2
    for ch in code:
        if ch=='.': c.circ(x+20*s,y,20*s,col,w=4*SS); x+=80*s
        else: c.rect(x,y-20*s,x+110*s,y+20*s,col,r=int(18*s),w=4*SS); x+=150*s
def cle_etiquette(c,x,y,s=1.0,txt="12"):
    cle(c,x,y,s,0,OR)
    c.line([(x-80*s,y),(x-160*s,y+90*s)],K,int(4*SS)); c.rect(x-230*s,y+80*s,x-90*s,y+160*s,CREME,r=10,w=4*SS)
    c.text(x-160*s,y+120*s,txt,int(50*s),fill=ROUGE,stroke=0)
def doigts(c,x,y,n,s=1.0):
    "Une main qui compte : n doigts levés (max 5)."
    c.rect(x-80*s,y-40*s,x+80*s,y+110*s,(250,205,170),r=int(40*s),w=LW)
    for k in range(5):
        h=150 if k<n else 50; xx=x-64*s+k*32*s
        c.rect(xx-14*s,y-40*s-h*s,xx+14*s,y,(250,205,170),r=int(14*s),w=4*SS)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def nuit_place(c):
    nuit(c,(15,20,55),(50,40,100)); lune(c); c.rect(0,1760,1080,1920,(235,240,250),w=0); neige(c,35,27)

# ---------- scènes ----------
def scene_camera_chef():
    c=Canvas(); c.grad(0,0,1080,1920,(20,30,40),(40,70,60))
    camera_surveillance(c,300,1300,1.8,0); silhouette_pn(c,780,1330,0.9)
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"MA CAMÉRA A FILMÉ…",58,stroke=6)
    c.text(540,1850,"LE CHEF !",90,fill=JAUNE,stroke=8)
    save(c,'camera_chef.jpg')
def scene_camera_manege():
    c=Canvas(); nuit_place(c); manege(c,620,1860,0.9); camera_surveillance(c,160,1250,1.2,0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(280,1025,"ENFIN UTILE",56,fill=JAUNE,stroke=7)
    save(c,'camera_manege.jpg')
def scene_popcorn():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,50),(60,50,80))
    c.rect(110,1000,970,1450,(20,40,30),r=20,w=LW); c.glow(540,1225,300,(120,220,160),90)
    manege(c,540,1420,0.45); c.text(540,1060,"REC ●",36,fill=(255,80,80),stroke=3)
    maire(c,280,1660,340,'happy'); medecin(c,820,1500,2.6); pop_corn(c,560,1780,0.7)
    c.text(540,1880,"SÉANCE CINÉMA",56,fill=JAUNE,stroke=6)
    save(c,'popcorn.jpg')
def scene_manege_2h():
    c=Canvas(); nuit_place(c); manege(c,540,1840,1.0); ecran_cam(c,"02:00")
    c.text(540,1040,"VIDE. IL NEIGE.",64,fill=BLANC,stroke=7)
    save(c,'manege_2h.jpg')
def scene_silhouette():
    c=Canvas(); nuit_place(c); manege(c,760,1840,0.7); silhouette_pn(c,330,1340,1.0); ecran_cam(c,"02:03")
    c.rect(560,1240,1020,1320,CREME,r=12,w=4*SS); c.text(790,1280,"BOTTES 46",46,fill=ROUGE,stroke=0)
    save(c,'silhouette.jpg')
def scene_quatrieme_cheval():
    c=Canvas(); nuit_place(c); manege(c,540,1880,1.0)
    silhouette_pn(c,840,1380,0.55); ecran_cam(c,"02:04")
    c.text(540,1040,"LE 4E CHEVAL…",68,fill=JAUNE,stroke=7)
    save(c,'quatrieme_cheval.jpg')
def scene_montre_or():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,50),(60,70,60))
    montre_or(c,540,1430,1.6); ecran_cam(c,"02:05")
    c.text(540,1040,"TIC… TAC…",80,fill=JAUNE,stroke=8)
    c.text(540,1800,"BANQUIER ? ARSÈNE ?",58,fill=BLANC,stroke=7)
    save(c,'montre_or.jpg')
def scene_atchoum_morse():
    c=Canvas(); nuit_place(c); silhouette_pn(c,540,1440,0.95); ecran_cam(c,"02:06")
    c.text(540,1040,"ATCHOUM !",120,fill=JAUNE,stroke=10)
    morse(c,540,1260,"..-",1.3,BLANC)
    save(c,'atchoum_morse.jpg')
def scene_medecin_morse():
    c=Canvas(); c.grad(0,0,1080,1920,(230,250,240),(190,230,210))
    medecin(c,280,1400,3.4)
    rnd=random.Random(3)
    for _ in range(12): c.circ(rnd.uniform(100,500),rnd.uniform(1720,1880),22,(255,245,200),w=3*SS)
    bulle(c,500,980,1050,1380,"C'EST PAS\nUN RHUME.\nC'EST DU\nMORSE !",50,tail=(450,1340))
    c.text(760,1600,"LE MÉDECIN",56,fill=VERT,stroke=6)
    save(c,'medecin_morse.jpg')
def scene_ordonnance_morse():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(150,170,210))
    ordonnance(c,540,1450,1.6)
    for k,code in enumerate(["..-",".-..","--.",".-"]): morse(c,540,1300+k*90,code,0.8,BLEU)
    c.text(540,1040,"COURT, COURT, LONG",64,fill=ROUGE,stroke=7)
    save(c,'ordonnance_morse.jpg')
def scene_message_sapin():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(40,90,60))
    c.text(540,1040,"30 ÉTERNUEMENTS PLUS TARD…",48,fill=BLANC,stroke=6)
    c.rect(80,1180,1000,1560,CREME,r=24,w=LW)
    c.text(540,1290,"« LA CLÉ",90,fill=ROUGE,stroke=0); c.text(540,1420,"EST DANS LE SAPIN »",64,fill=ROUGE,stroke=0)
    sapin_noel(c,540,1900,0.32)
    save(c,'message_sapin.jpg')
def scene_mouchoir_camera():
    c=Canvas(); c.grad(0,0,1080,1920,(235,235,235),(200,200,200))
    ecran_cam(c,"02:41")
    for k in range(3): mouchoir(c,540+(k-1)*90,1450+(k-1)*30,2.0)
    tampon(c,540,1700,"FIN DES IMAGES",ROUGE,-6,80)
    c.text(540,1040,"UN MOUCHOIR !",72,fill=(40,40,60),stroke=0)
    save(c,'mouchoir_camera.jpg')
def scene_place_sapin():
    c=Canvas(); nuit_place(c); c.glow(540,1450,420,(255,230,140),140); sapin_noel(c,540,1840,0.85)
    c.text(540,1040,"LE SAPIN GÉANT",72,fill=JAUNE,stroke=8)
    save(c,'place_sapin.jpg')
def scene_cle_sapin():
    c=Canvas(); c.grad(0,0,1080,1920,(20,80,40),(10,50,25))
    for k in range(6): c.poly([(0,1100+k*150),(540,1000+k*150),(1080,1100+k*150),(1080,1180+k*150),(0,1180+k*150)],(40,150,70) if k%2 else (30,125,60),w=0)
    c.circ(220,1250,70,ROUGE,w=LW); c.circ(860,1650,70,BLEU,w=LW)
    c.glow(560,1440,220,(255,240,150),170); cle_etiquette(c,620,1400,2.2,"12")
    c.text(540,1040,"ENTRE DEUX BOULES…",60,fill=BLANC,stroke=7)
    save(c,'cle_sapin.jpg')
def scene_cle_victoire():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90)); c.glow(540,1400,380,(255,255,220),180)
    maire(c,420,1500,460,'happy'); cle(c,850,1230,1.5,-20,OR)
    c.text(540,1040,"LA 12E CLÉ !",96,fill=ROUGE,stroke=9)
    c.text(540,1850,"MAIRIE SAUVÉE ?",66,fill=BLANC,stroke=7)
    save(c,'cle_victoire.jpg')
def scene_mot_journal():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    cle(c,250,1300,1.4,0,OR)
    lettre_journal(c,420,1150,1020,1650,["UN","MOT…"],90)
    c.text(540,1040,"DERRIÈRE LA CLÉ…",64,fill=JAUNE,stroke=7)
    save(c,'mot_journal.jpg')
def scene_treizieme_cle():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    lettre_journal(c,70,1000,1010,1780,["BRAVO","MAIS LE","CORDONNIER","A FAIT UNE","13E CLÉ"],62)
    c.text(540,1860,"SIGNÉ : LE CHEF",50,fill=JAUNE,stroke=6)
    save(c,'treizieme_cle.jpg')
def scene_cordonnier_doigts():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    cordonnier_perso(c,290,1330,3.4); doigts(c,760,1480,3,1.6)
    c.text(760,1180,"11… 12… 13",64,fill=ROUGE,stroke=7)
    tampon(c,540,1800,"OUPS.",ROUGE,-8,110)
    c.text(540,1040,"LE CORDONNIER",64,fill=BLEU,stroke=6)
    save(c,'cordonnier_doigts.jpg')
def scene_detecteur_loin():
    c=Canvas(); nuit_place(c); detecteur_atchoum(c,540,1880,1.1,alarme=True)
    morse(c,540,1180,"..-",1.6,JAUNE)
    c.text(540,1040,"AU LOIN…",72,fill=BLANC,stroke=7)
    save(c,'detecteur_loin.jpg')
def scene_question27():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 7 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question27.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
