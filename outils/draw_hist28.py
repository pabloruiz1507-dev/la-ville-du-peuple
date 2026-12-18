# Histoire 28 (18/12 soir, Jour 29) : « J'ARRIVE ». Minuit, le maire caché sous son bureau avec le médecin. La porte (serrures neuves)
# s'ouvre avec une clé : les serrures du serrurier sont fabriquées par le cordonnier. Silhouette bottes 46 + bonnet PN + écharpe rouge
# rend « Le morse pour les nuls » et vole le TAMPON officiel du maire. Le médecin éternue, elle fuit, le maire attrape l'écharpe qui se
# détricote : fil rouge (place, patinoire, manège, Arsène qui vend des bonbons à la police) jusqu'à la BANQUE. Banquier en pyjama, montre
# en or, bottes 46 mouillées ; sur sa table pelote rouge + tampon + papier « Le 24/12 le maire est remplacé par… » (vide). Il jure qu'on l'a
# déposé ; un talkie grésille dans SA poche « Chef… le maire est chez vous ? » — « Ce n'est pas mon talkie ! ». Vote chef A/B/C, 6 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist28.py SCENES_DIR/ [noms...]
# Réutilisables : tampon_maire() (tampon encreur officiel), fil_rouge() (fil de laine qui serpente), echarpe_rouge().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist07 import policier, STYLO
from draw_hist05 import stand_bonbons
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist15; draw_hist15.OUTD=OUTD
from draw_hist15 import facade_nuit, BANQUE, papier_note, nuit
import draw_hist16; draw_hist16.OUTD=OUTD
from draw_hist16 import bureau_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle, silhouette
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import lampe_poche
import draw_jour14; draw_jour14.OUTD=OUTD
from draw_jour14 import cordonnier_perso
import draw_jour16; draw_jour16.OUTD=OUTD
from draw_jour16 import montre_or
import draw_jour18; draw_jour18.OUTD=OUTD
from draw_jour18 import porte_blindee
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour24; draw_jour24.OUTD=OUTD
from draw_jour24 import sapin_noel
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import patinoire
import draw_hist25; draw_hist25.OUTD=OUTD
from draw_hist25 import pelote
import draw_jour27; draw_jour27.OUTD=OUTD
from draw_jour27 import manege, bonnet_pn
import draw_jour28; draw_jour28.OUTD=OUTD
from draw_jour28 import botte46, medecin, banquier
import draw_jour29; draw_jour29.OUTD=OUTD
from draw_jour29 import livre, carte_fidelite
import draw_hist27; draw_hist27.OUTD=OUTD
from draw_hist27 import morse, silhouette_pn
from draw_hist13 import banquier_pyjama
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); VERT=(60,170,90); BOIS=(150,95,55); LAINE=(205,35,45)

# ---------- éléments ----------
def tampon_maire(c,x,y,s=1.0):
    "Tampon encreur officiel du maire (manche bois, semelle, marquage MAIRE)."
    c.circ(x,y-230*s,55*s,BOIS,w=LW); c.rect(x-22*s,y-190*s,x+22*s,y-80*s,BOIS,w=4*SS)
    c.rect(x-120*s,y-90*s,x+120*s,y,(60,60,70),r=int(14*s),w=LW); c.rect(x-110*s,y,x+110*s,y+30*s,(180,40,40),r=6,w=4*SS)
    c.text(x,y-45*s,"MAIRE",int(40*s),fill=OR,stroke=0)
def fil_rouge(c,pts,ep=10):
    "Fil de laine rouge qui serpente entre des points."
    for a,b in zip(pts,pts[1:]):
        c.line([a,b],K,int((ep+6)*SS)); 
    for a,b in zip(pts,pts[1:]):
        c.line([a,b],LAINE,int(ep*SS))
def echarpe_rouge(c,x,y,s=1.0,longueur=300):
    c.rect(x-40*s,y,x+40*s,y+longueur*s,LAINE,r=int(16*s),w=4*SS)
    for k in range(int(longueur/40)): c.line([(x-36*s,y+20*s+k*40*s),(x+36*s,y+20*s+k*40*s)],(160,20,30),int(4*SS))
def silhouette_echarpe(c,x,y,s=1.0):
    silhouette_pn(c,x,y,s); echarpe_rouge(c,x+40*s,y+70*s,s,240)
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def nuit_place(c):
    draw_hist27.nuit_place(c)
def heure(c,txt):
    c.rect(780,1110,1040,1200,(20,20,40),r=16,w=4*SS); c.text(910,1157,txt,54,fill=(255,80,80),stroke=0)

# ---------- scènes ----------
def scene_minuit_jarrive():
    c=Canvas(); nuit_place(c); detecteur_atchoum(c,540,1890,0.7,alarme=True)
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"MINUIT PILE",64,stroke=6)
    morse(c,540,1150,".---",1.1,JAUNE); c.text(540,1250,"« J'ARRIVE »",90,fill=BLANC,stroke=8)
    save(c,'minuit_jarrive.jpg')
def scene_sous_bureau():
    c=Canvas(); bureau_maire(c,False)
    maire(c,330,1760,300,'worried'); medecin(c,720,1640,2.0); lampe_poche(c,640,1770,-150,0.6)
    c.text(540,1040,"CACHÉS SOUS LE BUREAU",54,fill=JAUNE,stroke=6)
    save(c,'sous_bureau.jpg')
def scene_serrures():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,70),(80,70,110))
    porte_blindee(c,540,1880,1.0)
    c.rect(560,1000,1040,1090,CREME,r=14,w=4*SS); c.text(800,1045,"500 EUROS",50,fill=ROUGE,stroke=0)
    tampon(c,540,1250,"INVIOLABLE",VERT,-8,80)
    save(c,'serrures.jpg')
def scene_clic_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(50,45,80))
    porte_blindee(c,540,1880,1.0); c.glow(700,1450,200,(255,240,170),150); cle(c,760,1450,1.3,0,OR)
    c.text(540,1040,"CLIC.",130,fill=JAUNE,stroke=10)
    save(c,'clic_porte.jpg')
def scene_serrurier_cordonnier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    cordonnier_perso(c,300,1360,3.2)
    c.rect(560,1150,1030,1450,CREME,r=20,w=LW); c.text(795,1230,"SERRURES",50,fill=BLEU,stroke=0)
    c.text(795,1310,"FABRIQUÉES",44,fill=(40,40,60),stroke=0); c.text(795,1380,"PAR : MOI",50,fill=ROUGE,stroke=0)
    c.text(540,1040,"LE PETIT DÉTAIL…",64,fill=ROUGE,stroke=7)
    tampon(c,540,1780,"OUPS (BIS)",ROUGE,-6,90)
    save(c,'serrurier_cordonnier.jpg')
def scene_silhouette_entre():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,35),(40,35,70)); c.glow(540,1400,380,(255,230,160),90)
    silhouette_echarpe(c,540,1300,1.0)
    c.rect(40,1000,330,1080,CREME,r=12,w=4*SS); c.text(185,1040,"BOTTES 46",40,fill=ROUGE,stroke=0)
    c.rect(750,1000,1040,1080,CREME,r=12,w=4*SS); c.text(895,1040,"ÉCHARPE",40,fill=ROUGE,stroke=0)
    save(c,'silhouette_entre.jpg')
def scene_livre_rendu():
    c=Canvas(); bureau_maire(c,False); livre(c,540,1320,1.1,"LE MORSE\nPOUR\nLES NULS",BLEU)
    c.text(540,1040,"RENDU. MERCI.",76,fill=JAUNE,stroke=8)
    save(c,'livre_rendu.jpg')
def scene_tampon_vole():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,30),(90,40,50)); c.glow(540,1400,300,(255,220,140),160)
    tampon_maire(c,540,1500,1.8); c.d.ellipse(P(700,1150,1000,1300),fill=K)  # main gantée
    c.text(540,1040,"MON TAMPON !",90,fill=ROUGE,stroke=9)
    c.text(540,1850,"OFFICIEL DE MAIRE",56,fill=BLANC,stroke=6)
    save(c,'tampon_vole.jpg')
def scene_medecin_atchoum():
    c=Canvas(); bureau_maire(c,False); medecin(c,540,1640,2.4)
    c.text(540,1250,"ATCHOUM !",130,fill=JAUNE,stroke=10)
    tampon(c,540,1040,"BRAVO, DOCTEUR",ROUGE,-4,70)
    save(c,'medecin_atchoum.jpg')
def scene_attrape_echarpe():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(50,45,80))
    silhouette_pn(c,820,1300,0.8); fil_rouge(c,[(330,1560),(500,1480),(700,1420),(860,1380)],22)
    maire(c,250,1600,380,'worried')
    c.text(540,1040,"JE L'ATTRAPE !",84,fill=JAUNE,stroke=8)
    save(c,'attrape_echarpe.jpg')
def scene_fil_rouge():
    c=Canvas(); nuit_place(c)
    rnd=random.Random(2); pts=[(80,1860)]
    for k in range(9): pts.append((pts[-1][0]+100,1860-k*90+rnd.uniform(-60,60)))
    fil_rouge(c,pts,12); pelote(c,pts[-1][0],pts[-1][1],0.5,LAINE)
    c.text(540,1040,"ELLE SE DÉTRICOTE…",64,fill=BLANC,stroke=7)
    save(c,'fil_rouge.jpg')
def scene_suivre_fil():
    c=Canvas(); nuit_place(c)
    sapin_noel(c,170,1700,0.35); manege(c,800,1700,0.45); patinoire(c,540,1890,0.8)
    fil_rouge(c,[(40,1800),(170,1720),(400,1760),(540,1700),(700,1720),(860,1680),(1060,1600)],10)
    c.text(540,1040,"JE SUIS LE FIL",72,fill=JAUNE,stroke=8)
    save(c,'suivre_fil.jpg')
def scene_arsene_police():
    c=Canvas(); nuit_place(c); stand_bonbons(c,20,560); arsene(c,290,1350,2.2)
    policier(c,820,1420,2.6); heure(c,"00:10")
    fil_rouge(c,[(0,1840),(540,1800),(1080,1830)],10)
    save(c,'arsene_police.jpg')
def scene_fil_banque():
    c=Canvas(); t,m,r,p,sb=BANQUE; facade_nuit(c,t,m,r,p,sign_bg=sb)
    fil_rouge(c,[(40,1900),(300,1860),(500,1880),(540,1760)],12); pelote(c,540,1740,0.45,LAINE)
    tampon(c,540,1300,"LA BANQUE.",ROUGE,-6,110)
    save(c,'fil_banque.jpg')
def scene_banquier_porte():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,60),(70,60,100))
    c.rect(200,980,880,1920,(120,80,50),r=0,w=LW); c.rect(250,1030,830,1920,(255,230,170),w=4*SS)
    banquier_pyjama(c,540,1450,1.8); montre_or(c,760,1560,0.45)
    c.text(540,1880,"EN PYJAMA",60,fill=BLEU,stroke=6)
    save(c,'banquier_porte.jpg')
def scene_bottes_mouillees():
    c=Canvas(); c.grad(0,0,1080,1920,(200,220,240),(150,175,210))
    botte46(c,330,1640,1.2,False); botte46(c,700,1640,1.2,False)
    for k in range(8): c.circ(260+k*80,1760+(k%2)*30,14,(90,160,230),w=3*SS)
    bulle(c,80,970,1000,1240,"« JE DORMAIS,\nMONSIEUR LE MAIRE »",48,tail=(500,1230))
    c.rect(330,1800,750,1890,CREME,r=14,w=4*SS); c.text(540,1845,"46. MOUILLÉES.",44,fill=ROUGE,stroke=0)
    save(c,'bottes_mouillees.jpg')
def scene_table_tampon():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,180),(230,190,130))
    c.rect(40,1500,1040,1600,BOIS,r=10,w=LW); pelote(c,300,1410,0.9,LAINE); tampon_maire(c,760,1490,1.2)
    c.text(540,1040,"SUR SA TABLE…",72,fill=ROUGE,stroke=7)
    c.text(540,1780,"MON TAMPON !",80,fill=BLANC,stroke=8)
    save(c,'table_tampon.jpg')
def scene_papier_tamponne():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,50),(120,50,70))
    papier_note(c,90,980,990,1720,["LE 24 DÉCEMBRE,","LE MAIRE","EST REMPLACÉ","PAR :","_ _ _ _ _ _"],56)
    tampon(c,720,1600,"MAIRIE",ROUGE,-14,60)
    c.text(540,1850,"LA SUITE EST VIDE",58,fill=JAUNE,stroke=6)
    save(c,'papier_tamponne.jpg')
def scene_banquier_jure():
    c=Canvas(); c.grad(0,0,1080,1920,(255,236,190),(240,200,140))
    banquier_pyjama(c,280,1480,1.8)
    bulle(c,520,980,1050,1420,"CE N'EST\nPAS MOI !\nON L'A\nDÉPOSÉ !",52,tail=(500,1360))
    save(c,'banquier_jure.jpg')
def scene_talkie_poche():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(40,90,60)); talkie(c,330,1500,1.3)
    bulle(c,500,1000,1050,1420,"CHEF… LE\nMAIRE EST\nCHEZ VOUS ?",50,tail=(470,1380))
    c.text(540,1850,"DANS SA POCHE",60,fill=JAUNE,stroke=6)
    save(c,'talkie_poche.jpg')
def scene_banquier_blanc():
    c=Canvas(); c.grad(0,0,1080,1920,(235,235,245),(200,200,220))
    banquier_pyjama(c,540,1500,1.9)
    ov=Image.new('RGBA',c.img.size,(255,255,255,90)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    c.rect(60,960,1020,1100,ROUGE,r=22,w=6*SS); c.text(540,1030,"« PAS MON TALKIE ! »",62,stroke=6)
    save(c,'banquier_blanc.jpg')
def scene_question28():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"PLUS QUE 6 JOURS AVANT NOËL",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question28.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
