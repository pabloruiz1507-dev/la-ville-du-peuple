# Histoire 26 (16/12 soir, Jour 27) : la lettre n°12. Le postier l'a livrée « au chalet du Père Noël » du marché de Noël. Le maire entre
# par la fenêtre : lettre 12 ouverte et VIDE (plus de clé) ; costume de Père Noël + bottes 46 ; boîte de mouchoirs presque vide ;
# bonbon rose (Arsène) ; pelote de laine rouge (Madame A) ; tasse « Meilleur papa du monde » (banquier, 6 enfants). Talkie dans le
# costume : Lulu « Chef ? Le maire est dans le chalet ! » — chef : « Laisse-le chercher. À minuit, il comprendra… ou presque. »
# Minuit : le manège s'allume seul, 3 masques sur 3 chevaux (banquier, Madame A, Arsène) ; karaoké : « Devine lequel est moi. Tu as
# jusqu'au 24. » ATCHOUM, le détecteur sonne dans le chalet que le maire vient de quitter. Vote : qui est le chef ? A banquier/B Madame A/C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist26.py SCENES_DIR/ [noms...]
# Réutilisables : masque_tete(), chalet_pn(), costume_pn(), boite_mouchoirs(), tasse_papa(), postier().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire, fond_mairie_nuit
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum, karaoke, note_musique
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import maman
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import lulu, neige, chalet_noel, marche_noel
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import masque_pn
import draw_hist25; draw_hist25.OUTD=OUTD
from draw_hist25 import pelote
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import manege, lettre_fermee, bonnet_pn
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55)

# ---------- éléments ----------
def masque_tete(c,x,y,h,qui='banquier'):
    "Masque en carton (avec élastique) d'un habitant : banquier / madame_a / arsene."
    s=h/72; lay=Canvas()
    if qui=='banquier': person(lay,540,960,s,seed=40); top=40
    elif qui=='madame_a': maman(lay,540,960,s); top=66
    else: person(lay,540,960,s,seed=5); top=40
    box=(int((540-(80 if qui=='madame_a' else 38)*s)*SS),int((960-top*s)*SS),int((540+(80 if qui=='madame_a' else 38)*s)*SS),int((960+36*s)*SS))
    m=lay.img.crop(box)
    c.line([(x-h*0.6,y),(x+h*0.6,y)],K,6*SS)
    c.img.alpha_composite(m,(int(x*SS-m.width/2),int(y*SS-m.height/2))); c.d=ImageDraw.Draw(c.img)
def chalet_pn(c,x,base,s=1.0,fumee=True,lumiere=False):
    chalet_noel(c,x,base,s,(160,90,50),"PÈRE NOËL")
    c.rect(x+60*s,base-420*s,x+110*s,base-300*s,(150,60,50),r=4,w=4*SS)
    if fumee:
        for k in range(4): c.circ(x+85*s+k*25*s,base-450*s-k*60*s,(30+k*12)*s,(220,220,230),w=0)
    if lumiere: c.glow(x,base-130*s,160*s,(255,220,120),150)
def costume_pn(c,x,y,s=1.0):
    "Costume de Père Noël vide sur un cintre + bottes 46."
    c.line([(x-120*s,y-260*s),(x,y-320*s),(x+120*s,y-260*s)],K,int(8*SS)); c.d.arc(P(x-20*s,y-370*s,x+20*s,y-320*s),180,90,fill=K,width=int(6*SS))
    c.poly([(x-150*s,y-260*s),(x+150*s,y-260*s),(x+190*s,y+150*s),(x-190*s,y+150*s)],ROUGE,w=LW)
    c.rect(x-190*s,y+110*s,x+190*s,y+160*s,BLANC,r=14,w=4*SS); c.rect(x-15*s,y-260*s,x+15*s,y+110*s,BLANC,r=6,w=3*SS)
    c.rect(x-190*s,y-20*s,x+190*s,y+20*s,K,r=4,w=0); c.rect(x-35*s,y-30*s,x+35*s,y+30*s,OR,r=6,w=4*SS)
    for dx in (-110,110):
        c.d.rounded_rectangle(P(x+dx*s-80*s,y+250*s,x+dx*s+80*s,y+320*s),radius=int(25*s*SS),fill=K)
        c.rect(x+dx*s-45*s,y+180*s,x+dx*s+45*s,y+280*s,K,r=8,w=0)
def boite_mouchoirs(c,x,y,s=1.0):
    c.rect(x-200*s,y-90*s,x+200*s,y+110*s,(130,200,255),r=14,w=LW)
    c.d.ellipse(P(x-80*s,y-110*s,x+80*s,y-70*s),fill=(60,100,160),outline=K,width=int(4*SS))
    c.poly([(x-30*s,y-90*s),(x+30*s,y-90*s),(x+10*s,y-190*s),(x-40*s,y-170*s)],BLANC,w=3*SS)
    c.text(x,y+20*s,"MOUCHOIRS",int(46*s),fill=BLANC,stroke=4)
def tasse_papa(c,x,y,s=1.0):
    c.rect(x-150*s,y-170*s,x+150*s,y+170*s,BLANC,r=int(30*s),w=LW)
    c.d.arc(P(x+110*s,y-90*s,x+250*s,y+90*s),270,90,fill=K,width=int(30*s*SS)); c.d.arc(P(x+110*s,y-90*s,x+250*s,y+90*s),270,90,fill=BLANC,width=int(18*s*SS))
    c.text(x,y-60*s,"MEILLEUR",int(40*s),fill=ROUGE,stroke=0); c.text(x,y,"PAPA",int(60*s),fill=ROUGE,stroke=0); c.text(x,y+60*s,"DU MONDE",int(36*s),fill=ROUGE,stroke=0)
    for k in range(3): c.d.arc(P(x-60*s+k*40*s,y-300*s,x-20*s+k*40*s,y-190*s),100,260,fill=(220,220,230),width=int(8*SS))
def postier(c,x,y,s=1.0):
    person(c,x,y,s,seed=77)
    c.d.chord(P(x-36*s,y-44*s,x+36*s,y+0*s),180,360,fill=BLEU,outline=K,width=int(4*SS))
    c.rect(x-44*s,y-18*s,x+20*s,y-6*s,(30,50,120),r=4,w=2*SS)
    c.rect(x+20*s,y+40*s,x+70*s,y+100*s,(230,180,60),r=6,w=3*SS)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def soir_marche(c):
    nuit(c,(15,20,55),(50,40,100)); lune(c); c.rect(0,1760,1080,1920,(235,240,250),w=0); neige(c,35,26)
def interieur_chalet(c):
    c.grad(0,0,1080,1920,(120,75,45),(85,50,30))
    for k in range(10): c.line([(0,1000+k*95),(1080,1000+k*95)],(95,58,34),int(5*SS))
    c.rect(0,1760,1080,1920,(110,70,40),w=4*SS)

# ---------- scènes ----------
def scene_lettre12_pn():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,50),(120,30,50))
    lettre_fermee(c,540,1430,2.6,"12"); bonnet_pn(c,700,1300,0.8)
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"LA LETTRE N°12…",64,stroke=6)
    c.text(540,1830,"CHEZ LE PÈRE NOËL ?!",64,fill=JAUNE,stroke=7)
    save(c,'lettre12_pn.jpg')
def scene_postier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    postier(c,260,1480,3.2)
    bulle(c,450,990,1050,1420,"LIVRÉE AU\nCHALET DU\nPÈRE NOËL,\nÉVIDEMMENT !",46,tail=(400,1420))
    c.text(540,1850,"LE POSTIER",60,fill=BLEU,stroke=6)
    save(c,'postier.jpg')
def scene_marche_nuit():
    c=Canvas(); soir_marche(c); marche_noel(c,1820)
    c.rect(130,980,950,1090,CREME,r=24,w=LW); c.text(540,1035,"22 H… LE MARCHÉ DE NOËL",50,fill=BLEU,stroke=0)
    save(c,'marche_nuit.jpg')
def scene_chalet_ferme():
    c=Canvas(); soir_marche(c); chalet_pn(c,540,1830,1.9,fumee=True)
    tampon(c,540,1190,"FERMÉ",ROUGE,-8,90)
    c.text(860,1100,"… ET ÇA FUME",44,fill=BLANC,stroke=6)
    save(c,'chalet_ferme.jpg')
def scene_fenetre_chalet():
    c=Canvas(); soir_marche(c)
    c.rect(180,1100,900,1700,(160,90,50),r=10,w=LW); c.rect(300,1200,780,1560,(255,220,150),r=8,w=LW)
    maire(c,540,1460,380,'worried')
    c.line([(300,1380),(780,1380)],K,int(8*SS))
    c.text(540,1810,"PAR LA FENÊTRE !",72,fill=JAUNE,stroke=8)
    save(c,'fenetre_chalet.jpg')
def scene_lettre_vide():
    c=Canvas(); interieur_chalet(c)
    c.rect(140,1400,940,1480,BOIS,r=8,w=LW)
    c.rect(300,1150,780,1420,BLANC,r=6,w=LW); c.poly([(300,1150),(540,1020),(780,1150)],(245,245,240),w=LW)
    c.text(660,1360,"12",60,fill=ROUGE,stroke=0)
    tampon(c,540,1650,"VIDE !",ROUGE,-6,120)
    c.text(540,1860,"PLUS DE CLÉ",64,fill=BLANC,stroke=7)
    save(c,'lettre_vide.jpg')
def scene_costume_pn():
    c=Canvas(); interieur_chalet(c); costume_pn(c,430,1350,1.1)
    c.rect(700,1560,1020,1660,CREME,r=14,w=4*SS); c.text(860,1610,"TAILLE 46",50,fill=ROUGE,stroke=0)
    c.line([(650,1700),(700,1640)],K,int(5*SS))
    save(c,'costume_pn.jpg')
def scene_mouchoirs():
    c=Canvas(); interieur_chalet(c)
    boite_mouchoirs(c,540,1450,1.4)
    for k,(x,y) in enumerate([(200,1750),(380,1800),(760,1770),(900,1720),(620,1830)]):
        c.poly([(x-50,y-30),(x+40,y-45),(x+55,y+30),(x-40,y+40)],BLANC,w=3*SS)
    c.rect(60,960,1020,1070,CREME,r=22,w=LW); c.text(540,1015,"PRESQUE VIDE…",62,fill=BLEU,stroke=0)
    save(c,'mouchoirs.jpg')
def scene_bonbon_rose():
    c=Canvas(); c.grad(0,0,1080,1920,(255,190,215),(230,140,180))
    c.glow(540,1420,260,(255,255,255),140); bonbon(c,540,1420,ROSE,3.0)
    c.rect(60,960,1020,1070,CREME,r=22,w=LW); c.text(540,1015,"COMME CEUX D'ARSÈNE",56,fill=ROSE,stroke=0)
    save(c,'bonbon_rose.jpg')
def scene_pelote():
    c=Canvas(); interieur_chalet(c)
    pelote(c,540,1420,2.0)
    c.line([(380,1500),(150,1800)],K,int(14*SS)); c.line([(380,1500),(150,1800)],ROUGE,int(8*SS))
    c.rect(60,960,1020,1070,CREME,r=22,w=LW); c.text(540,1015,"COMME MADAME A",62,fill=ROUGE,stroke=0)
    save(c,'pelote.jpg')
def scene_tasse_papa():
    c=Canvas(); c.grad(0,0,1080,1920,(200,225,255),(150,185,240))
    tasse_papa(c,500,1470,1.4)
    c.text(540,1830,"LE BANQUIER A 6 ENFANTS…",50,fill=BLANC,stroke=6)
    save(c,'tasse_papa.jpg')
def scene_talkie_costume():
    c=Canvas(); interieur_chalet(c); costume_pn(c,600,1380,0.9)
    talkie(c,330,1560,1.2)
    for k in range(3): c.d.arc(P(330-60-k*40,1260-k*40,330+60+k*40,1380+k*40),220,320,fill=JAUNE,width=int(8*SS))
    c.text(540,1040,"KRRR… KRRR…",80,fill=JAUNE,stroke=8)
    save(c,'talkie_costume.jpg')
def scene_voix_lulu():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,60),(15,20,35))
    talkie(c,220,1560,1.2)
    lulu(c,820,1700,1.4,bout=False); bonnet_pn(c,820,1700-8*1.4,0.6*1.4)
    bulle(c,380,990,1050,1380,"CHEF ?\nLE MAIRE EST\nDANS LE CHALET !",46,tail=(330,1400))
    c.text(540,1860,"C'EST LULU !",64,fill=ROSE,stroke=7)
    save(c,'voix_lulu.jpg')
def scene_voix_chef():
    c=Canvas(); c.grad(0,0,1080,1920,(40,10,20),(110,20,40))
    c.d.ellipse(P(560,1540,1060,2200),fill=(20,15,25)); masque_pn(c,810,1380,1.2)
    bulle(c,40,990,700,1440,"LAISSE-LE\nCHERCHER.\nÀ MINUIT, IL\nCOMPRENDRA…",44,tail=(650,1420))
    c.text(330,1560,"… OU PRESQUE.",56,fill=JAUNE,stroke=7)
    c.text(540,1860,"LE CHEF",80,fill=ROUGE,stroke=8)
    save(c,'voix_chef.jpg')
def scene_manege_minuit():
    c=Canvas(); soir_marche(c)
    c.glow(540,1500,380,(255,220,120),150); manege(c,540,1840,1.0)
    for k in range(3): note_musique(c,150+k*380,1150+(k%2)*80,1.0,JAUNE)
    c.text(540,1040,"MINUIT. TOUT SEUL !",64,fill=BLANC,stroke=7)
    save(c,'manege_minuit.jpg')
def scene_manege_masques():
    c=Canvas(); soir_marche(c)
    c.glow(540,1500,380,(255,220,120),130); manege(c,540,1840,1.0)
    for k,q in enumerate(['banquier','madame_a','arsene']):
        px=540-700*0.38+k*700*0.253; hy=1840-230+(30 if k%2 else 0)
        masque_tete(c,px,hy-110,95,q)
    c.text(540,1040,"3 CHEVAUX… 3 MASQUES",58,fill=JAUNE,stroke=7)
    save(c,'manege_masques.jpg')
def scene_trois_masques():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,70),(100,60,130))
    for k,(q,nom) in enumerate([('banquier',"BANQUIER"),('madame_a',"MADAME A"),('arsene',"ARSÈNE")]):
        x=190+k*350; masque_tete(c,x,1380,250,q)
        c.rect(x-150,1620,x+150,1700,BLANC,r=16,w=4*SS); c.text(x,1660,nom,40,fill=(40,40,60),stroke=0)
        c.text(x,1800,"ABC"[k],90,fill=JAUNE,stroke=8)
    c.text(540,1030,"LEQUEL EST LE CHEF ?",62,fill=BLANC,stroke=7)
    save(c,'trois_masques.jpg')
def scene_karaoke_voix():
    c=Canvas(); soir_marche(c); karaoke(c,540,1800,1.0)
    bulle(c,70,980,1010,1300,"DEVINE LEQUEL EST MOI.\nTU AS JUSQU'AU 24.",46,tail=(700,1340))
    save(c,'karaoke_voix.jpg')
def scene_atchoum_chalet():
    c=Canvas(); soir_marche(c); chalet_pn(c,700,1830,1.5,fumee=False,lumiere=True)
    detecteur_atchoum(c,200,1880,0.9,alarme=True)
    c.text(540,1040,"ATCHOUM !",130,fill=JAUNE,stroke=10)
    c.text(700,1180,"DANS LE CHALET ?!",54,fill=BLANC,stroke=7)
    save(c,'atchoum_chalet.jpg')
def scene_question26():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 8 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question26.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
