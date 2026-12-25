# Histoire 35 (25/12 soir, minuit) : LA FIN DU MANDAT. Toute la ville attend devant la mairie avec des bougies ; Mireille collée
# sur son trône en chocolat qui fond. Minuit : le maire réclame son écharpe ; Mireille invente une règle au stylo bleu (« le maire de
# Noël choisit son successeur ») ; 3 enveloppes (banquier / Alphonse / Arsène), une seule contient la 13e clé. Banquier = facture de
# dinde, Arsène = bonbon rose (mangé), Alphonse en cellule (enveloppe fermée). Noir ; le cinéma s'allume seul : vieux film de
# mariage en noir et blanc, mariée = Mireille jeune avec la même couronne trop grande, marié = on ne voit que ses bottes 46.
# Atchoum au fond du cinéma ; farine + traces vers la cellule. Lumières : trône vide, Mireille disparue. Mot sur le chocolat :
# « Je reviendrai quand mon vrai chéri dira la vérité. » Écharpe de maire autour du cou de la statue de Mireille.
# Vote : qui est le marié aux bottes 46 ? A banquier / B Alphonse / C Arsène.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist35.py SCENES_DIR/ [noms...]
# Réutilisables : enveloppe3(), ecran_film(), mot_chocolat(), traces_farine().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour36 as J36
from draw_jour36 import *
OUTD=sys.argv[1]
for m in (J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
from draw_hist06 import enveloppe
from draw_hist19 import bougie, stylo_bleu, lampe_poche
from draw_hist02 import tampon
from draw_jour09 import cle
HAB=int(os.environ.get('HABITANTS','352'))
GRIS=(200,200,200)

# ---------- éléments ----------
def enveloppe3(c,x,y,nom,s=1.0,col=CREME):
    "Grande enveloppe avec un nom écrit dessus."
    c.rect(x-150*s,y-100*s,x+150*s,y+100*s,col,r=8,w=LW)
    c.line([(x-150*s,y-96*s),(x,y+10*s),(x+150*s,y-96*s)],K,int(5*SS))
    c.circ(x,y+10*s,20*s,ROUGE,w=3*SS)
    c.text(x,y+140*s,nom,int(40*s),fill=BLANC,stroke=5)
def ecran_film(c,y0=980,y1=1700):
    "Grand écran de cinéma noir et blanc avec rayures de vieux film."
    c.rect(60,y0,1020,y1,(225,225,225),r=10,w=LW)
    r=random.Random(7)
    for _ in range(9):
        x=r.uniform(90,990); c.line([(x,y0+10),(x+r.uniform(-8,8),y1-10)],(150,150,150),int(2*SS))
def mot_chocolat(c,x,y,lignes,s=1.0):
    c.rect(x-420*s,y-200*s,x+420*s,y+200*s,(250,245,230),r=10,w=LW)
    for i,l in enumerate(lignes): c.text(x,y-120*s+i*80*s,l,int(52*s),fill=STYLO,stroke=0)
def traces_farine(c,x0,y0,x1,y1,n=6):
    for k in range(n):
        t=k/(n-1); x=x0+(x1-x0)*t+(25 if k%2 else -25); y=y0+(y1-y0)*t
        c.d.ellipse(P(x-26,y-44,x+26,y+44),fill=(245,245,245),outline=K,width=int(3*SS))
def gris(c):
    c.img=c.img.convert('L').convert('RGBA'); c.d=ImageDraw.Draw(c.img)

# ---------- scènes ----------
def scene_hook_h35():
    c=Canvas(); salle_mairie(c); sombre(c,60)
    trone_chocolat(c,700,1880,0.7,fond=True); mireille(c,700,1380,2.2,couronne_='tete')
    J.maire(c,230,1600,260,'worried')
    texte_bloc(c,"MINUIT.","ELLE GARDE MA MAIRIE !",ROUGE,BLANC,110,58)
    save(c,'hook_h35.jpg')
def scene_titre_h35():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(140,40,70)); neige(c,25,5)
    c.text(540,1020,"HISTOIRE 35",80,fill=BLANC,stroke=8)
    J34.couronne(c,540,1420,1.8)
    c.text(540,1700,"LA FIN DU MANDAT",86,fill=JAUNE,stroke=9)
    save(c,'titre_h35.jpg')
def scene_bougies_mairie():
    c=from_bg(OUTD+'mairie.jpg'); sombre(c,120); neige(c,25,6)
    for k in range(7): bougie(c,110+k*143,1820-(k%2)*40,0.9)
    c.text(540,1010,"23 H 59.",100,fill=JAUNE,stroke=8); c.text(540,1120,"TOUTE LA VILLE ATTEND",58,fill=BLANC,stroke=7)
    save(c,'bougies_mairie.jpg')
def scene_trone_fond():
    c=Canvas(); salle_mairie(c)
    trone_chocolat(c,540,1880,0.85,fond=True); mireille(c,540,1330,2.6,couronne_='tete')
    c.text(860,1600,"SCHLURP",54,fill=JAUNE,stroke=6)
    texte_bloc(c,"LE TRÔNE FOND…","ELLE RESTE COLLÉE !",JAUNE,BLANC,86,62)
    save(c,'trone_fond.jpg')
def scene_minuit_main():
    c=Canvas(); c.grad(0,0,1080,1920,(40,25,70),(110,60,100))
    tour_horloge(c,820,1900,0.5); J.maire(c,300,1640,300,'worried')
    c.text(540,1010,"DONG !",120,fill=JAUNE,stroke=9)
    bulle(c,40,1110,700,1250,"MON ÉCHARPE, SVP.",46,tail=(260,1290))
    save(c,'minuit_main.jpg')
def scene_regle():
    c=Canvas(); salle_mairie(c)
    mireille(c,540,1460,3.0,couronne_='tete')
    bulle(c,40,960,1040,1220,"« LE MAIRE DE NOËL CHOISIT SON SUCCESSEUR. »",44,col=ROSE,tail=(540,1300))
    save(c,'regle.jpg')
def scene_stylo_regle():
    c=Canvas(); c.grad(0,0,1080,1920,(250,240,210),(230,210,170))
    decret(c,540,1480,4,["LE MAIRE DE NOËL","CHOISIT","SON SUCCESSEUR"],1.0)
    stylo_bleu(c,840,1700,-30,1.2)
    texte_bloc(c,"ÉCRIT IL Y A","2 SECONDES…",ROUGE,BLANC,80,66)
    save(c,'stylo_regle.jpg')
def scene_enveloppes():
    c=Canvas(); nuit_bleue(c); neige(c,15,7)
    for x,n in ((200,"BANQUIER"),(540,"ALPHONSE"),(880,"ARSÈNE")): enveloppe3(c,x,1450,n,0.9)
    c.text(540,1020,"3 ENVELOPPES",96,fill=JAUNE,stroke=8)
    save(c,'enveloppes.jpg')
def scene_treizieme_cle():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(110,80,40))
    c.glow(540,1450,320,(255,230,140),170); cle(c,540,1450,2.2)
    c.rect(400,1650,680,1760,BLANC,r=16,w=4*SS); c.text(540,1705,"N°13",64,fill=ROUGE,stroke=0)
    texte_bloc(c,"UNE SEULE CONTIENT","LA 13E CLÉ !",BLANC,JAUNE,70,90)
    save(c,'treizieme_cle.jpg')
def scene_env_banquier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    banquier_pyjama(c,300,1420,1.8)
    for dx in (-30,30): c.circ(300+dx*1.8,1440,12,(120,190,255),w=2*SS)
    c.rect(580,1200,1000,1800,BLANC,r=10,w=LW); c.text(790,1270,"FACTURE",50,fill=ROUGE,stroke=0)
    c.text(790,1400,"1 DINDE",44,fill=STYLO,stroke=0); c.text(790,1500,"89 EUROS",56,fill=STYLO,stroke=0)
    dinde(c,790,1760,0.22)
    texte_bloc(c,"LE BANQUIER :","UNE FACTURE DE DINDE",JAUNE,BLANC,80,56)
    save(c,'env_banquier.jpg')
def scene_env_arsene():
    c=Canvas(); c.grad(0,0,1080,1920,(255,220,235),(245,170,200))
    arsene(c,540,1500,3.0); bonbon(c,700,1520,ROSE,2.0)
    c.text(830,1350,"CROC !",60,fill=ROUGE,stroke=6)
    texte_bloc(c,"ARSÈNE :","UN BONBON ROSE",JAUNE,BLANC,86,66)
    save(c,'env_arsene.jpg')
def scene_env_alphonse():
    c=Canvas(); interieur_cellule(c)
    alphonse(c,540,1420,2.4,joues=False)
    for x in range(60,1080,140): c.rect(x,940,x+26,1920,(90,95,110),r=6,w=3*SS)
    enveloppe3(c,540,1760,"",0.8)
    c.rect(60,960,1020,1080,CREME,r=20,w=LW); c.text(540,1020,"ALPHONSE : FERMÉE",60,fill=ROUGE,stroke=0)
    save(c,'env_alphonse.jpg')
def scene_noir_cinema():
    c=Canvas(); noir(c)
    cinema(c,540,1840,1.0,affiche=False)
    c.glow(540,1500,300,(255,255,230),150)
    texte_bloc(c,"CLAC ! LE NOIR.","LE CINÉMA S'ALLUME SEUL…",JAUNE,BLANC,86,56)
    save(c,'noir_cinema.jpg')
def scene_film_mariage():
    c=Canvas(); noir(c); ecran_film(c,1180,1880)
    mireille(c,420,1500,2.4,couronne_='tete'); H34.bottes(c,680,1840,2.0); c.rect(600,1300,760,1700,(40,40,40),r=20,w=LW)
    c.text(540,1250,"♥",80,fill=(120,120,120),stroke=0)
    gris(c)
    c.text(540,1020,"UN VIEUX FILM :",80,fill=BLANC,stroke=8); c.text(540,1120,"UN MARIAGE !",70,fill=JAUNE,stroke=7)
    save(c,'film_mariage.jpg')
def scene_mariee():
    c=Canvas(); c.grad(0,0,1080,1920,(230,230,230),(160,160,160))
    mireille(c,540,1520,3.4,couronne_='tete')
    gris(c)
    texte_bloc(c,"LA MARIÉE :","MIREILLE, TOUTE JEUNE",ROUGE,BLANC,90,60)
    save(c,'mariee.jpg')
def scene_bottes46():
    c=Canvas(); c.grad(0,0,1080,1920,(220,220,220),(150,150,150))
    H34.bottes(c,540,1860,4.0)
    c.rect(330,1290,750,1600,(40,40,40),r=10,w=LW)
    gris(c)
    c.rect(320,1150,760,1260,BLANC,r=16,w=4*SS); c.text(540,1205,"POINTURE 46",56,fill=ROUGE,stroke=0)
    texte_bloc(c,"LE MARIÉ ?",None,JAUNE,BLANC,100)
    save(c,'bottes46.jpg')
def scene_atchoum_cine():
    c=Canvas(); noir(c)
    for k in range(4):
        for j in range(6): c.rect(70+j*160,1500+k*100,190+j*160,1580+k*100,(120,20,40),r=12,w=3*SS)
    c.circ(540,1430,70,(10,10,18),w=0); c.rect(450,1500,630,1800,(10,10,18),r=40,w=0)
    c.text(540,1250,"ATCHOUM !",130,fill=ROUGE,stroke=10)
    c.text(540,1050,"AU FOND DU CINÉMA…",60,fill=BLANC,stroke=7)
    save(c,'atchoum_cine.jpg')
def scene_lampe_traces():
    c=Canvas(); noir(c)
    lampe_poche(c,150,1850,-50,1.0)
    traces_farine(c,350,1800,880,1250,6)
    c.rect(780,1100,1040,1220,BLANC,r=14,w=4*SS); c.text(910,1160,"CELLULE →",40,fill=ROUGE,stroke=0)
    texte_bloc(c,"DE LA FARINE…","VERS LA CELLULE !",JAUNE,BLANC,86,62)
    save(c,'lampe_traces.jpg')
def scene_trone_vide():
    c=Canvas(); salle_mairie(c)
    trone_chocolat(c,540,1880,0.85,fond=True)
    c.text(540,1400,"?",160,fill=JAUNE,stroke=10)
    texte_bloc(c,"LE TRÔNE EST VIDE.","MIREILLE A DISPARU !",ROUGE,BLANC,80,62)
    save(c,'trone_vide.jpg')
def scene_mot_chocolat():
    c=Canvas(); c.grad(0,0,1080,1920,(110,60,30),(70,35,15))
    mot_chocolat(c,540,1440,["« JE REVIENDRAI","QUAND MON","VRAI CHÉRI","DIRA LA VÉRITÉ. »"],1.0)
    coeur(c,540,1760,0.9)
    c.text(540,1050,"UN MOT…",90,fill=JAUNE,stroke=8)
    save(c,'mot_chocolat.jpg')
def scene_echarpe_statue():
    c=from_bg(OUTD+'mairie.jpg'); neige(c,20,9)
    ov=Image.new('RGBA',c.img.size,(0,0,0,70)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    statue_mireille(c,540,1900,0.72)
    echarpe_madame(c,450,1900-0.72*720,630)
    J.maire(c,170,1640,220,'worried')
    texte_bloc(c,"MON ÉCHARPE ?","SUR LA STATUE !",JAUNE,BLANC,86,66)
    save(c,'echarpe_statue.jpg')
def scene_question_h35():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE MARIÉ (46) ?",54,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","ARSÈNE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"DEMAIN MIDI : MA MAIRIE ?",42,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question_h35.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
