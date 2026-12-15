# Histoire 25 (15/12 soir, Jour 26) : la 12e clé. 23h, lumière dans le bureau du maire, clé « 12 » dans la serrure, odeur de bonbon rose,
# chariot volé d'Arsène dans le bureau, un petit Père Noël masqué (pieds qui ne touchent pas le sol) signe au stylo bleu avec la signature
# du maire « Mairie fermée pour Noël. Nouveau maire le 25 décembre ». Indices : fil de laine rouge (Madame A), tétine (Lulu/garderie),
# montre de banquier tic-tac. Talkie : « La 12e clé est au chaud ? » — « Oui, chef. » → il y a un CHEF. Le maire éternue, détecteur
# d'atchoum, le Père Noël descend l'escalier en chariot-luge avec la 12e clé, enferme le maire dans la mairie. Mot « Plus que neuf jours ».
# Vote : qui portait le masque ? A banquier / B Madame A / C Lulu.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist25.py SCENES_DIR/ [noms...]
# Réutilisables : petit_pere_noel(), tetine(), pelote(), pancarte_fermee(), escalier_mairie().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire, fond_mairie_nuit
import draw_hist16; draw_hist16.OUTD=OUTD
from draw_hist16 import bureau_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import cle
import draw_jour16; draw_jour16.OUTD=OUTD
from draw_jour16 import montre_or
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist22; draw_hist22.OUTD=OUTD
from draw_hist22 import nuit, lune
import draw_jour23; draw_jour23.OUTD=OUTD
from draw_jour23 import detecteur_atchoum
import draw_jour25; draw_jour25.OUTD=OUTD
from draw_jour25 import neige
import draw_hist24; draw_hist24.OUTD=OUTD
from draw_hist24 import pere_noel, chariot, ROSE_BAP
import draw_jour26; draw_jour26.OUTD=OUTD
from draw_jour26 import masque_pn
BLEU=(45,90,215); ROUGE=(220,60,50); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BLANC=(255,255,255)
CREME=(255,248,230); OR=(240,200,60); BOIS=(150,95,55)

# ---------- éléments ----------
def petit_pere_noel(c,x,y,s=1.0):
    "Petit Père Noël masqué (de face), jambes courtes qui pendent."
    pere_noel(c,x,y,s,barbe=BLANC,chaussures=False)
    for dx in (-40,40):
        c.rect(x+dx*s-18*s,y+315*s,x+dx*s+18*s,y+380*s,ROUGE,r=6,w=3*SS)
        c.d.ellipse(P(x+dx*s-28*s,y+370*s,x+dx*s+28*s,y+400*s),fill=K)
def fauteuil_dos(c,x,base,s=1.0):
    c.shadow((x-200*s,base-20,x+200*s,base+30),100,14)
    c.rect(x-180*s,base-560*s,x+180*s,base-120*s,(190,50,60),r=int(70*s),w=LW)
    c.rect(x-210*s,base-160*s,x+210*s,base-60*s,(170,40,50),r=30,w=LW)
    c.rect(x-15*s,base-60*s,x+15*s,base,(60,60,70),r=4,w=3*SS)
def tetine(c,x,y,s=1.0):
    c.d.ellipse(P(x-90*s,y-50*s,x+90*s,y+50*s),fill=(130,200,255),outline=K,width=LW)
    c.d.ellipse(P(x-30*s,y-20*s,x+30*s,y+20*s),fill=(90,160,230),outline=K,width=int(3*SS))
    c.d.arc(P(x-70*s,y-150*s,x+70*s,y-20*s),180,360,fill=K,width=int(18*s*SS)); c.d.arc(P(x-70*s,y-150*s,x+70*s,y-20*s),180,360,fill=(255,230,120),width=int(10*s*SS))
    c.d.ellipse(P(x-40*s,y+40*s,x+40*s,y+130*s),fill=(250,220,180),outline=K,width=int(4*SS))
def pelote(c,x,y,s=1.0,col=ROUGE):
    c.circ(x,y,90*s,col,w=LW)
    for k in range(5): c.d.arc(P(x-80*s,y-70*s+k*10*s,x+80*s,y+60*s+k*12*s),200+k*8,340-k*6,fill=dark(col,0.7),width=int(5*SS))
def pancarte_fermee(c,x0,y0,x1,y1):
    c.shadow((x0+12,y0+16,x1+12,y1+16),110,12,shape='rect',r=6)
    c.rect(x0,y0,x1,y1,BLANC,r=6,w=LW); cx=(x0+x1)/2
    c.text(cx,y0+70,"MAIRIE FERMÉE",56,fill=ROUGE,stroke=0)
    c.text(cx,y0+140,"POUR NOËL",56,fill=ROUGE,stroke=0)
    c.text(cx,y0+240,"Nouveau maire :",44,fill=STYLO,stroke=0)
    c.text(cx,y0+310,"le 25 décembre",50,fill=STYLO,stroke=0)
    c.d.line(P(cx-120,y1-60,cx-40,y1-90,cx+20,y1-50,cx+120,y1-80),fill=STYLO,width=int(6*SS))
def escalier_mairie(c):
    c.grad(0,0,1080,1920,(60,45,70),(30,25,45))
    for k in range(9):
        y=1040+k*100; x0=120+k*60
        c.rect(x0,y,1080,y+100,BOIS if k%2 else dark(BOIS,0.85),r=0,w=4*SS)
    c.line([(80,980),(620,1900)],K,int(18*SS)); c.line([(80,980),(620,1900)],(120,70,40),int(10*SS))
def maire(c,x,y,h,mood='worried'): tete_maire(c,x,y,h,mood)
def nuit_mairie(c):
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(10,10,40,170))); c.d=ImageDraw.Draw(c.img)

# ---------- scènes ----------
def scene_cle_douze():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,50),(100,30,60))
    c.glow(540,1400,280,(255,230,120),190); cle(c,540,1400,1.6,-20)
    c.rect(700,1520,900,1620,CREME,r=10,w=5*SS); c.text(800,1570,"12",70,fill=ROUGE,stroke=0)
    c.line([(640,1450),(720,1530)],K,int(5*SS))
    c.rect(60,960,1020,1080,ROUGE,r=22,w=6*SS); c.text(540,1020,"LA DOUZIÈME CLÉ…",64,stroke=6)
    save(c,'cle_douze.jpg')
def scene_lumiere_bureau():
    c=from_bg(OUTD+'mairie.jpg'); nuit_mairie(c)
    c.glow(540,1450,220,(255,230,120),210); c.rect(460,1380,620,1520,(255,230,120),r=8,w=5*SS)
    c.circ(900,1120,70,(250,245,210),w=4*SS)
    c.rect(170,980,910,1100,CREME,r=24,w=LW); c.text(540,1040,"23 H… MON BUREAU",62,fill=BLEU,stroke=0)
    save(c,'lumiere_bureau.jpg')
def scene_serrure_douze():
    c=Canvas(); c.grad(0,0,1080,1920,(120,80,50),(80,50,30))
    c.rect(240,1000,840,1920,(110,65,35),r=10,w=LW)
    c.rect(600,1300,760,1560,OR,r=20,w=LW); c.circ(680,1380,24,K,w=0)
    cle(c,560,1385,0.9,0)
    c.line([(470,1400),(440,1520)],K,int(5*SS)); c.rect(360,1520,520,1620,CREME,r=10,w=5*SS); c.text(440,1570,"12",70,fill=ROUGE,stroke=0)
    tampon(c,540,1800,"PAS FORCÉE",ROUGE,-6,72)
    save(c,'serrure_douze.jpg')
def scene_pointe_pieds():
    c=Canvas(); fond_mairie_nuit(c)
    for k in range(7): bonbon(c,180+k*120,1760-(k%2)*40,ROSE,0.8)
    c.glow(540,1350,260,(255,170,205),120)
    c.rect(110,980,970,1100,ROSE,r=22,w=6*SS); c.text(540,1040,"ÇA SENT… LE BONBON ROSE",48,stroke=5)
    save(c,'pointe_pieds.jpg')
def scene_chariot_bureau():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(0,1700,1080,1920,(120,80,50),w=4*SS)
    chariot(c,540,1760,2.2)
    for k in range(8): bonbon(c,340+k*55,1330-(k%3)*25,ROSE,0.7)
    c.rect(60,980,1020,1100,CREME,r=24,w=LW); c.text(540,1040,"LE CHARIOT D'ARSÈNE !",58,fill=ROUGE,stroke=0)
    save(c,'chariot_bureau.jpg')
def scene_fauteuil_dos():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(0,1720,1080,1920,(120,80,50),w=4*SS)
    c.poly([(470,1180),(560,1000),(660,1060),(620,1180)],ROUGE,w=LW); c.circ(665,1060,26,BLANC,w=4*SS)
    c.rect(460,1160,640,1200,BLANC,r=12,w=4*SS)
    c.line([(400,1230),(680,1230)],K,int(5*SS))
    fauteuil_dos(c,540,1760,1.2)
    c.text(540,1850,"QUELQU'UN… DE DOS",64,fill=BLANC,stroke=7)
    save(c,'fauteuil_dos.jpg')
def scene_pieds_vide():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(0,1760,1080,1920,(120,80,50),w=4*SS)
    c.rect(180,1040,900,1300,(170,40,50),r=40,w=LW)
    for dx in (-90,90):
        c.rect(540+dx-28,1290,540+dx+28,1470,ROUGE,r=8,w=4*SS)
        c.d.ellipse(P(540+dx-45,1450,540+dx+45,1510),fill=K)
    c.poly([(470,1040),(560,880),(660,940),(620,1040)],ROUGE,w=LW)
    c.text(540,1650,"PIEDS DANS LE VIDE",58,fill=JAUNE,stroke=6)
    for dx in (-90,90): c.line([(540+dx,1530),(540+dx,1600)],BLANC,int(4*SS))
    save(c,'pieds_vide.jpg')
def scene_signature_bleue():
    c=Canvas(); c.grad(0,0,1080,1920,(235,225,210),(200,180,150))
    c.rect(140,1080,940,1820,BLANC,r=8,w=LW)
    c.text(540,1180,"LE MAIRE",56,fill=(40,40,60),stroke=0)
    c.d.line(P(260,1450,360,1360,420,1480,520,1380,600,1470,720,1400,820,1440),fill=STYLO,width=int(10*SS))
    c.line([(760,1700),(980,1300)],K,int(34*SS)); c.line([(760,1700),(980,1300)],STYLO,int(24*SS))
    tampon(c,540,1640,"MA SIGNATURE ?!",ROUGE,-6,66)
    save(c,'signature_bleue.jpg')
def scene_pancarte_fermee():
    c=Canvas(); fond_mairie_nuit(c)
    pancarte_fermee(c,170,1080,910,1600)
    c.text(540,1760,"FERMÉE ?!",90,fill=JAUNE,stroke=8)
    save(c,'pancarte_fermee.jpg')
def scene_fil_laine():
    c=Canvas(); c.grad(0,0,1080,1920,(120,80,50),(90,55,35))
    pts=[(1080,1180),(820,1300),(600,1250),(420,1450),(300,1600)]
    for i in range(len(pts)-1): c.line([pts[i],pts[i+1]],K,int(16*SS)); c.line([pts[i],pts[i+1]],ROUGE,int(9*SS))
    pelote(c,260,1640,1.2)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"LE TRICOT DE MADAME A ?",50,fill=ROUGE,stroke=0)
    save(c,'fil_laine.jpg')
def scene_tetine():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,30),(10,10,18))
    c.glow(540,1450,240,(255,240,180),150); tetine(c,540,1450,1.8)
    c.rect(60,960,1020,1080,(130,200,255),r=22,w=6*SS); c.text(540,1020,"UNE TÉTINE… LULU ?",56,fill=(30,40,80),stroke=0)
    save(c,'tetine.jpg')
def scene_montre_tictac():
    c=Canvas(); c.grad(0,0,1080,1920,(255,190,215),(230,140,180))
    montre_or(c,540,1450,1.2)
    c.text(250,1250,"TIC",70,fill=BLANC,stroke=7); c.text(830,1650,"TAC",70,fill=BLANC,stroke=7)
    c.rect(60,960,1020,1080,CREME,r=22,w=LW); c.text(540,1020,"UNE MONTRE DE BANQUIER",50,fill=BLEU,stroke=0)
    save(c,'montre_tictac.jpg')
def scene_talkie_chef():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,60),(15,20,35))
    talkie(c,250,1500,1.4)
    bulle(c,420,1100,1050,1480,"ALLÔ ?\nLA 12E CLÉ\nEST AU CHAUD ?",48,tail=(380,1450))
    save(c,'talkie_chef.jpg')
def scene_oui_chef():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(0,1760,1080,1920,(120,80,50),w=4*SS)
    petit_pere_noel(c,330,1330,1.0)
    bulle(c,560,1050,1040,1330,"OUI,\nCHEF.",64,tail=(470,1300))
    save(c,'oui_chef.jpg')
def scene_un_chef():
    c=Canvas(); c.grad(0,0,1080,1920,(40,10,20),(120,20,40))
    c.circ(540,1420,230,(20,20,25),w=LW); c.text(540,1420,"?",300,fill=JAUNE,stroke=12)
    c.text(540,1060,"IL Y A UN…",80,fill=BLANC,stroke=8); c.text(540,1790,"CHEF !",130,fill=ROUGE,stroke=10)
    save(c,'un_chef.jpg')
def scene_atchoum_maire():
    c=Canvas(); fond_mairie_nuit(c)
    maire(c,540,1450,700,'worried')
    c.text(540,1050,"ATCHOUM !",130,fill=JAUNE,stroke=10)
    c.text(540,1860,"… C'ÉTAIT MOI",64,fill=BLANC,stroke=7)
    save(c,'atchoum_maire.jpg')
def scene_detecteur_ville():
    c=Canvas(); nuit(c,(20,25,60),(60,50,110)); lune(c); neige(c,40,9)
    c.rect(0,1800,1080,1920,(235,240,250),w=0)
    detecteur_atchoum(c,270,1880,1.0,alarme=True); detecteur_atchoum(c,810,1880,0.8,alarme=True)
    c.text(540,1050,"BRAVO, MONSIEUR LE MAIRE",54,fill=BLANC,stroke=7)
    save(c,'detecteur_ville.jpg')
def scene_luge_escalier():
    c=Canvas(); escalier_mairie(c)
    chariot(c,560,1560,1.5)
    petit_pere_noel(c,560,1090,0.6)
    for k in range(4): c.line([(300-k*40,1300+k*60),(420-k*40,1340+k*60)],BLANC,int(8*SS))
    c.text(540,1830,"EN LUGE !",100,fill=JAUNE,stroke=9)
    save(c,'luge_escalier.jpg')
def scene_enferme():
    c=Canvas(); fond_mairie_nuit(c)
    c.rect(200,1000,880,1920,(110,65,35),r=10,w=LW)
    c.rect(600,1350,740,1560,OR,r=18,w=LW); c.circ(670,1420,22,K,w=0)
    maire(c,330,1500,520,'worried')
    tampon(c,600,1150,"ENFERMÉ !",ROUGE,-8,96)
    c.text(540,1840,"DANS MA PROPRE MAIRIE",54,fill=BLANC,stroke=6)
    save(c,'enferme.jpg')
def scene_plus_neuf():
    c=Canvas(); c.grad(0,0,1080,1920,(110,65,35),(80,45,25))
    c.rect(170,1060,910,1700,CREME,r=6,w=LW)
    c.text(540,1180,"Plus que",64,fill=STYLO,stroke=0); c.text(540,1370,"9",230,fill=ROUGE,stroke=10)
    c.text(540,1540,"jours.",64,fill=STYLO,stroke=0); c.text(540,1640,"Signé : le Père Noël",42,fill=STYLO,stroke=0)
    masque_pn(c,870,1760,0.6)
    save(c,'plus_neuf.jpg')
def scene_question25():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI PORTAIT LE MASQUE ?",50,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","MADAME A","LULU"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question25.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
