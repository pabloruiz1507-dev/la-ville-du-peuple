# Histoire 36 (26/12 soir) : MINUIT AU CINÉMA. Le maire caché derrière le rideau avec police + gendarmes (un seul pop-corn).
# Le banquier arrive en pyjama avec sa cravate A ; Alphonse a ouvert sa cellule avec la 13e clé ; chacun au bout du rang.
# Le projecteur s'allume seul : suite du film du mariage EN COULEUR, le marié dit oui mais un bouquet cache son visage ;
# à la porte de l'église un 2e homme en bottes 46 crie « Arrêtez tout ! », le film se coupe. L'écran se lève : Mireille + couronne.
# « Il y a 50 ans, l'un de vous m'a dit oui. L'autre est parti avec ma bague. » Les 2 nient, ATCHOUM ensemble, le détecteur explose.
# Arsène vend du pop-corn au bonbon rose 2 €, la police achète tout. Poches : banquier = vieux ticket de cinéma, Alphonse = écharpe
# « MIREILLE » tricotée. Pas de bague… elle est dans la poche DU MAIRE, avec un mot au stylo bleu « Pour le futur maire. »
# Vote : qui a mis la bague dans ma poche ? A banquier / B Alphonse / C Mireille.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist36.py SCENES_DIR/ [noms...]
# Réutilisables : bague(), rideau(), rangees(), eglise_porte(), ecran_couleur(), boum().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour37 as J37
from draw_jour37 import *
OUTD=sys.argv[1]
for m in (J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
from draw_hist27 import pop_corn
from draw_jour10 import bouquet
from draw_jour29 import projecteur
from draw_hist16 import ticket_caisse
from draw_hist23 import tricot
from draw_hist19 import stylo_bleu
HAB=int(os.environ.get('HABITANTS','352'))
VELOURS=(150,20,40)

# ---------- éléments ----------
def bague(c,x,y,s=1.0,glow=True):
    "Bague en or avec un gros diamant."
    if glow: c.glow(x,y-60*s,240*s,(255,240,170),150)
    c.d.ellipse(P(x-110*s,y-80*s,x+110*s,y+120*s),outline=K,width=int(34*s*SS))
    c.d.ellipse(P(x-104*s,y-74*s,x+104*s,y+114*s),outline=OR2,width=int(22*s*SS))
    c.poly([(x-60*s,y-90*s),(x+60*s,y-90*s),(x+80*s,y-140*s),(x,y-230*s),(x-80*s,y-140*s)],(200,240,255),w=int(4*SS))
    c.line([(x-80*s,y-140*s),(x+80*s,y-140*s)],K,int(3*SS)); c.line([(x,y-230*s),(x,y-90*s)],(150,200,230),int(3*SS))
def rideau(c,x0,x1,y0=940,y1=1920,col=VELOURS):
    "Rideau de velours avec plis."
    c.rect(x0,y0,x1,y1,col,w=LW)
    n=max(2,int((x1-x0)/70))
    for k in range(1,n): xx=x0+(x1-x0)*k/n; c.line([(xx,y0+10),(xx,y1-10)],tuple(max(0,v-60) for v in col),int(6*SS))
def rangees(c,y0=1500,n=3,col=VELOURS):
    for k in range(n):
        for j in range(6): c.rect(70+j*160,y0+k*110,190+j*160,y0+80+k*110,col,r=12,w=3*SS)
def eglise_porte(c,cx,base,s=1.0):
    c.rect(cx-260*s,base-620*s,cx+260*s,base,(235,225,205),w=LW)
    c.poly([(cx-300*s,base-620*s),(cx+300*s,base-620*s),(cx,base-860*s)],(200,120,90),w=LW)
    c.line([(cx,base-960*s),(cx,base-860*s)],K,int(8*SS)); c.line([(cx-40*s,base-920*s),(cx+40*s,base-920*s)],K,int(8*SS))
    c.d.pieslice(P(cx-140*s,base-520*s,cx+140*s,base-240*s),180,360,fill=(120,70,40),outline=K,width=LW)
    c.rect(cx-140*s,base-380*s,cx+140*s,base,(120,70,40),w=LW)
def ecran_couleur(c,y0=980,y1=1700):
    c.rect(60,y0,1020,y1,(255,235,240),r=10,w=LW)
def boum(c,x,y,s=1.0,txt="BOUM !"):
    pts=[]
    for k in range(16):
        r=(220 if k%2==0 else 120)*s; a=k*math.pi/8
        pts.append((x+math.cos(a)*r,y+math.sin(a)*r))
    c.poly(pts,(255,200,40),w=LW); c.text(x,y,txt,int(70*s),fill=ROUGE,stroke=5)
def mot_poche(c,x,y,s=1.0):
    c.rect(x-300*s,y-90*s,x+300*s,y+90*s,(250,245,230),r=10,w=LW)
    c.text(x,y,"« POUR LE FUTUR MAIRE. »",int(42*s),fill=STYLO,stroke=0)

# ---------- scènes ----------
def scene_hook_h36():
    c=Canvas(); noir(c); rangees(c,1560,3)
    banquier_pyjama(c,200,1400,1.5); alphonse(c,880,1400,1.5,joues=False)
    bague(c,540,1300,1.0)
    texte_bloc(c,"MINUIT AU CINÉMA.","2 JUMEAUX, 1 BAGUE VOLÉE",JAUNE,BLANC,90,54)
    save(c,'hook_h36.jpg')
def scene_titre_h36():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,50),(120,30,60))
    c.text(540,1020,"HISTOIRE 36",80,fill=BLANC,stroke=8)
    cinema(c,540,1650,0.75,affiche=False)
    c.text(540,1800,"MINUIT AU CINÉMA",86,fill=JAUNE,stroke=9)
    save(c,'titre_h36.jpg')
def scene_rideau_cache():
    c=Canvas(); noir(c)
    rideau(c,0,560)
    J.maire(c,700,1640,260,'worried')
    policier(c,860,1560,1.4); gendarme(c,1010,1560,1.4)
    pop_corn(c,935,1330,0.45)
    c.text(830,1180,"C'EST À MOI !",50,fill=ROUGE,stroke=6)
    texte_bloc(c,"CACHÉS DERRIÈRE","LE RIDEAU…",JAUNE,BLANC,86,66)
    save(c,'rideau_cache.jpg')
def scene_banquier_arrive():
    c=Canvas(); noir(c); rangees(c,1640,2)
    c.glow(540,1400,320,(255,230,170),110)
    banquier_pyjama(c,540,1420,2.1)
    cravate_a(c,820,1250,0.8)
    texte_bloc(c,"LE BANQUIER,","EN PYJAMA + CRAVATE A",JAUNE,BLANC,86,56)
    save(c,'banquier_arrive.jpg')
def scene_alphonse_cle():
    c=Canvas(); interieur_cellule(c)
    for x in range(60,560,140): c.rect(x,1180,x+26,1920,(90,95,110),r=6,w=3*SS)
    alphonse(c,760,1460,2.2,joues=False)
    cle(c,520,1500,1.1)
    c.rect(400,1640,640,1730,BLANC,r=16,w=4*SS); c.text(520,1685,"N°13",54,fill=ROUGE,stroke=0)
    c.text(300,1250,"CLIC !",70,fill=JAUNE,stroke=7)
    texte_bloc(c,"ALPHONSE OUVRE","SA CELLULE !",JAUNE,BLANC,86,70)
    save(c,'alphonse_cle.jpg')
def scene_rang_cinema():
    c=Canvas(); noir(c)
    banquier_pyjama(c,170,1450,1.5); alphonse(c,910,1450,1.5,joues=False)
    rangees(c,1560,3)
    c.line([(330,1300),(750,1300)],(255,255,255),int(4*SS))
    c.text(540,1250,"…",90,fill=BLANC,stroke=6)
    texte_bloc(c,"CHACUN AU BOUT","DU RANG.",JAUNE,BLANC,86,70)
    save(c,'rang_cinema.jpg')
def scene_projecteur_dong():
    c=Canvas(); noir(c)
    projecteur(c,220,1500,1.2,ang=-30)
    c.text(700,1500,"DONG !",120,fill=JAUNE,stroke=9)
    texte_bloc(c,"MINUIT.","LE PROJECTEUR S'ALLUME SEUL",BLANC,JAUNE,100,52)
    save(c,'projecteur_dong.jpg')
def scene_film_bouquet():
    c=Canvas(); noir(c); ecran_couleur(c,1150,1880)
    eglise_porte(c,540,1870,0.55)
    mireille(c,330,1560,2.2,couronne_='tete')
    c.rect(640,1380,800,1800,(40,40,60),r=20,w=LW); bottes(c,720,1860,1.4)
    bouquet(c,720,1330,1.6)
    c.text(900,1620,"OUI !",56,fill=ROUGE,stroke=6)
    texte_bloc(c,"LE FILM CONTINUE…","EN COULEUR !",JAUNE,BLANC,86,70)
    save(c,'film_bouquet.jpg')
def scene_film_deuxieme():
    c=Canvas(); noir(c); ecran_couleur(c,1150,1880)
    eglise_porte(c,540,1870,0.6)
    c.circ(540,1410,70,(30,30,45),w=0); c.rect(460,1480,620,1780,(30,30,45),r=40,w=0)
    bottes(c,540,1860,1.6)
    for k in range(3): c.line([(300-k*40,1450+k*90),(400-k*40,1450+k*90)],K,int(6*SS))
    c.rect(700,1300,1000,1400,BLANC,r=14,w=4*SS); c.text(850,1350,"46 AUSSI !",44,fill=ROUGE,stroke=0)
    texte_bloc(c,"UN 2E HOMME","ARRIVE EN COURANT !",ROUGE,BLANC,90,62)
    save(c,'film_deuxieme.jpg')
def scene_film_coupe():
    c=Canvas(); noir(c); ecran_film(c,1150,1880)
    c.text(540,1500,"« ARRÊTEZ TOUT ! »",72,fill=ROUGE,stroke=8)
    for k in range(6): c.line([(120+k*160,1180),(200+k*150,1860)],(60,60,60),int(4*SS))
    c.text(540,1750,"CLAC… FIN DU FILM",50,fill=BLANC,stroke=6)
    texte_bloc(c,"ET LE FILM","SE COUPE !",JAUNE,BLANC,90,80)
    save(c,'film_coupe.jpg')
def scene_ecran_mireille():
    c=Canvas(); noir(c)
    c.glow(540,1450,380,(255,220,240),140)
    rideau(c,0,240,1100,1920); rideau(c,840,1080,1100,1920)
    mireille(c,540,1460,2.8,couronne_='tete')
    texte_bloc(c,"L'ÉCRAN SE LÈVE…","MIREILLE !",JAUNE,ROSE,86,96)
    save(c,'ecran_mireille.jpg')
def scene_mireille_bague():
    c=Canvas(); c.grad(0,0,1080,1920,(80,30,60),(160,60,100))
    mireille(c,300,1520,2.4,couronne_='tete')
    bague(c,800,1600,0.8); c.line([(660,1440),(940,1720)],ROUGE,int(14*SS)); c.line([(940,1440),(660,1720)],ROUGE,int(14*SS))
    bulle(c,40,960,1040,1120,"« L'UN DE VOUS M'A DIT OUI… »",50,col=ROSE,tail=(300,1300))
    c.text(540,1200,"L'AUTRE A PRIS MA BAGUE !",56,fill=JAUNE,stroke=7)
    save(c,'mireille_bague.jpg')
def scene_pas_moi():
    c=Canvas(); noir(c)
    banquier_pyjama(c,280,1500,1.9); alphonse(c,800,1500,1.9,joues=False)
    bulle(c,20,1000,520,1150,"PAS MOI !",48,tail=(280,1200))
    bulle(c,560,1000,1060,1150,"MOI NON PLUS !",42,tail=(800,1200))
    save(c,'pas_moi.jpg')
def scene_detecteur_boum():
    c=Canvas(); noir(c)
    detecteur_atchoum(c,540,1880,0.9,sonne=True)
    boum(c,540,1250,1.2,"BOUM !")
    c.text(200,1500,"ATCHOUM",56,fill=BLANC,stroke=6); c.text(880,1500,"ATCHOUM",56,fill=BLANC,stroke=6)
    texte_bloc(c,"2 ATCHOUMS…","LE DÉTECTEUR EXPLOSE !",JAUNE,BLANC,86,56)
    save(c,'detecteur_boum.jpg')
def scene_arsene_popcorn():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,235),(245,170,200))
    arsene(c,330,1500,2.6)
    pop_corn(c,640,1500,0.8); bonbon(c,640,1290,ROSE,1.2)
    policier(c,900,1560,1.5)
    c.rect(520,1700,760,1790,BLANC,r=14,w=4*SS); c.text(640,1745,"2 EUROS",46,fill=ROUGE,stroke=0)
    texte_bloc(c,"POP-CORN AU","BONBON ROSE !",JAUNE,BLANC,86,80)
    save(c,'arsene_popcorn.jpg')
def scene_videz_poches():
    c=Canvas(); c.grad(0,0,1080,1920,(80,30,60),(160,60,100))
    mireille(c,540,1520,3.0,couronne_='tete')
    bulle(c,90,980,990,1170,"« VIDEZ VOS POCHES. »",56,col=ROSE,tail=(540,1230))
    save(c,'videz_poches.jpg')
def scene_poches_jumeaux():
    c=Canvas(); noir(c)
    ticket_caisse(c,80,1150,480,1500,["CINÉMA","1 PLACE","1976"],46)
    tricot(c,[(600,1300),(760,1380),(920,1300),(1000,1420)],ROSE,60)
    c.text(800,1520,"MIREILLE",50,fill=BLANC,stroke=6)
    banquier_pyjama(c,280,1790,1.1); alphonse(c,800,1790,1.1,joues=False)
    texte_bloc(c,"UN TICKET…","ET UNE ÉCHARPE",JAUNE,BLANC,86,70)
    save(c,'poches_jumeaux.jpg')
def scene_pas_de_bague():
    c=Canvas(); noir(c); rideau(c,0,300)
    mireille(c,780,1500,2.2,couronne_='tete')
    c.text(780,1180,"SOUPIR…",56,fill=BLANC,stroke=6)
    texte_bloc(c,"PAS DE BAGUE.",None,ROUGE,BLANC,100)
    save(c,'pas_de_bague.jpg')
def scene_main_poche():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,90),(90,60,120))
    J.maire(c,480,1560,560,'worried')
    c.text(860,1300,"?!",130,fill=JAUNE,stroke=9)
    texte_bloc(c,"DANS MA POCHE…","QUELQUE CHOSE.",JAUNE,BLANC,86,66)
    save(c,'main_poche.jpg')
def scene_bague_mot():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(110,80,40))
    bague(c,540,1480,1.3)
    for k in range(10): c.circ(380+k*37,1660+(k%3)*8,10,(250,250,250),w=0)
    mot_poche(c,540,1780,1.0)
    texte_bloc(c,"LA BAGUE !","DANS MA POCHE !",JAUNE,ROUGE,110,70)
    save(c,'bague_mot.jpg')
def scene_tout_regarde():
    c=Canvas(); noir(c)
    mireille(c,540,1300,1.6,couronne_='tete')
    banquier_pyjama(c,170,1450,1.4); alphonse(c,910,1450,1.4,joues=False)
    policier(c,330,1700,1.2); gendarme(c,750,1700,1.2)
    texte_bloc(c,"TOUT LE MONDE","ME REGARDE…",JAUNE,BLANC,86,70)
    save(c,'tout_regarde.jpg')
def scene_question_h36():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI A MIS LA BAGUE ?",58,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","MIREILLE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"DEMAIN MIDI : JE M'EXPLIQUE",40,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question_h36.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names):
        if n=='abonne' and os.path.exists(OUTD+'abonne.jpg'): continue
        globals()['scene_'+n](); print(n)
