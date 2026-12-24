# Histoire 34 (24/12 soir, minuit) : LE COURONNEMENT. Maire caché derrière le gâteau géant avec police + gendarmes (qui se
# disputent). Minuit : le réveil de la valise sonne ; petite silhouette en chaussettes rouges écrit un prénom sur le gâteau ;
# grand monsieur bottes 46 + boîte dorée passe le détecteur de masques : vrai visage = celui du banquier, mais le banquier est
# chez lui → c'est ALPHONSE, le Chef. Il lève la couronne (62 cm) mais la petite la lui arrache : « Merci, mon chéri. »
# Masque enlevé = MIREILLE, femme du banquier, jamais partie en train, cachée dans la cave de la mairie. Couronne trop grande,
# tombe sur son nez. Alphonse triste « tu avais dit que c'était pour moi ». Banquier en pyjama + Lulu « Maman a gagné le jeu ! ».
# Gâteau : « Vive le nouveau maire : Mireille ». Écharpe « Madame la Maire » : « Demain c'est Noël… et c'est moi. »
# Vote : A prison / B maire pour Noël / C nouvelle élection.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist34.py SCENES_DIR/ [noms...]
# Réutilisables : mireille(c,x,y,s,couronne_=None), boite_doree(), gendarmes_dispute().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour35 as J35
from draw_jour35 import *
OUTD=sys.argv[1]
for m in (J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
from draw_hist33 import gateau_couronne, chaussettes_rouges, LAINE
from draw_hist32 import reveil, echarpe_madame, noir, sombre
from draw_hist13 import banquier_pyjama
from draw_jour08 import gendarme
from draw_hist07 import policier
from draw_jour18 import cave_mairie
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_jour17 import tour_horloge
HAB=int(os.environ.get('HABITANTS','352'))
NUIT=((15,15,40),(50,40,80))
CHEV=(120,50,30)

# ---------- éléments ----------
def mireille(c,x,y,s=1.0,couronne_=None):
    "Mireille, femme du banquier : longs cheveux roux, rouge à lèvres, boucles d'oreilles, robe rouge, chaussettes rouges."
    c.d.rounded_rectangle(P(x-60*s,y-30*s,x+60*s,y+90*s),radius=int(40*s*SS),fill=CHEV,outline=K,width=int(4*SS))
    c.d.rounded_rectangle(P(x-40*s,y+20*s,x+40*s,y+120*s),radius=int(30*s*SS),fill=ROUGE,outline=K,width=int(4*SS))
    c.circ(x,y,32*s,(255,215,185),w=4*SS)
    c.d.chord(P(x-36*s,y-38*s,x+36*s,y+4*s),180,360,fill=CHEV,outline=K,width=int(4*SS))
    for ex in (-11,11):
        c.circ(x+ex*s,y+2*s,4.5*s,K,w=0); c.line([(x+ex*s-6*s,y-6*s),(x+ex*s-9*s,y-11*s)],K,int(2*SS))
        c.circ(x+ex*3.1*s,y+16*s,6*s,OR2,w=2*SS)
    c.d.chord(P(x-11*s,y+8*s,x+11*s,y+22*s),0,180,fill=ROUGE,outline=K,width=int(2*SS))
    if couronne_=='nez':
        couronne(c,x,y+18*s,0.42*s)
    elif couronne_=='tete':
        couronne(c,x,y-34*s,0.3*s)
def boite_doree(c,x,y,s=1.0,ouverte=False):
    c.rect(x-150*s,y-90*s,x+150*s,y+90*s,OR2,r=14,w=LW)
    c.rect(x-20*s,y-90*s,x+20*s,y+90*s,ROUGE,w=3*SS)
    if ouverte:
        c.glow(x,y-160*s,200*s,(255,240,150),170); couronne(c,x,y-110*s,0.9*s)
    else:
        c.rect(x-165*s,y-120*s,x+165*s,y-80*s,OR2,r=10,w=LW)
def grand_monsieur(c,x,base,s=1.0,visage=False):
    "Grand monsieur en manteau long + bottes 46 (Alphonse)."
    c.poly([(x-140*s,base-80*s),(x+140*s,base-80*s),(x+90*s,base-700*s),(x-90*s,base-700*s)],(25,25,40),w=LW)
    bottes(c,x,base,1.6*s,(40,30,25))
    if visage: alphonse(c,x,base-780*s,2.0*s,joues=False)
    else: c.circ(x,base-780*s,95*s,(25,25,40),w=LW)
def bottes(c,x,y,s=1.0,col=(40,30,25)):
    for dx in (-30,30):
        c.rect(x+dx*s-18*s,y-70*s,x+dx*s+18*s,y,col,r=8,w=4*SS)
        c.d.rounded_rectangle(P(x+dx*s-18*s,y-22*s,x+dx*s+38*s,y+8*s),radius=int(10*s*SS),fill=col,outline=K,width=int(4*SS))
def salle_mairie(c):
    c.grad(0,0,1080,1920,(60,40,70),(120,70,90)); c.rect(0,1700,1080,1920,(110,70,50),w=4*SS)
    for k in range(3): c.rect(120+k*320,250,300+k*320,700,(40,40,90),r=10,w=4*SS)
def texte_bloc(c,l1,l2=None,col1=JAUNE,col2=BLANC,s1=86,s2=66):
    c.text(540,1010,l1,s1,fill=col1,stroke=8)
    if l2: c.text(540,1120,l2,s2,fill=col2,stroke=7)

# ---------- scènes ----------
def scene_hook_h34():
    c=Canvas(); salle_mairie(c); sombre(c,90)
    c.glow(540,1450,340,(255,220,120),170)
    silhouette_m(c,540,1880,1.0); couronne(c,540,1150,0.75)
    texte_bloc(c,"MINUIT.","UNE COURONNE… DANS MA MAIRIE !",ROUGE,BLANC,110,50)
    save(c,'hook_h34.jpg')
def scene_titre_h34():
    c=Canvas(); c.grad(0,0,1080,1920,(110,20,40),(230,150,50)); neige(c,20,5)
    c.text(540,1020,"HISTOIRE 34",80,fill=BLANC,stroke=8)
    couronne(c,540,1480,2.2)
    c.text(540,1720,"LE COURONNEMENT",92,fill=JAUNE,stroke=9)
    save(c,'titre_h34.jpg')
def scene_cachette_gateau():
    c=Canvas(); salle_mairie(c)
    J.maire(c,170,1560,260,'worried'); policier(c,900,1560,2.0); gendarme(c,760,1600,1.8)
    gateau_couronne(c,500,1880,1.25)
    c.text(540,1010,"23 H 50.",90,fill=JAUNE,stroke=8); c.text(540,1110,"CACHÉS DERRIÈRE LE GÂTEAU",54,fill=BLANC,stroke=7)
    save(c,'cachette_gateau.jpg')
def scene_dispute_police():
    c=Canvas(); salle_mairie(c)
    policier(c,300,1450,3.0); gendarme(c,780,1450,3.0)
    bulle(c,40,1110,500,1230,"C'EST MOI !",48,tail=(260,1250)); bulle(c,560,1110,1040,1230,"NON, MOI !",48,col=BLEU,tail=(800,1250))
    c.text(540,1020,"CHUT !",100,fill=ROUGE,stroke=9)
    save(c,'dispute_police.jpg')
def scene_reveil_minuit():
    c=Canvas(); c.grad(0,0,1080,1920,(40,20,60),(150,40,70))
    for k in range(6):
        a=k*math.pi/3; c.line([(540+math.cos(a)*300,1500+math.sin(a)*300),(540+math.cos(a)*400,1500+math.sin(a)*400)],JAUNE,int(10*SS))
    reveil(c,540,1500,200,12,0)
    texte_bloc(c,"DRIIIING !","MINUIT PILE.",JAUNE,BLANC,110,70)
    save(c,'reveil_minuit.jpg')
def scene_porte_chaussettes():
    c=Canvas(); noir(c)
    c.rect(300,1080,780,1880,(60,40,60),r=10,w=LW); c.poly([(780,1080),(900,1040),(900,1920),(780,1880)],(90,70,90),w=LW)
    c.poly([(300,1880),(780,1880),(1080,1920),(0,1920)],(255,240,180),w=0)
    silhouette_m(c,540,1820,0.7); chaussettes_rouges(c,520,1860,0.8)
    texte_bloc(c,"LA PORTE S'OUVRE…","CHAUSSETTES ROUGES !",JAUNE,ROUGE,80,64)
    save(c,'porte_chaussettes.jpg')
def scene_prenom_cache():
    c=Canvas(); salle_mairie(c)
    gateau_couronne(c,540,1860,1.5,nom="??????")
    c.poly([(900,1640),(980,1600),(760,1760),(720,1730)],(25,25,40),w=LW)
    c.rect(700,1700,760,1800,STYLO,r=8,w=4*SS)
    texte_bloc(c,"ELLE ÉCRIT","UN PRÉNOM… LEQUEL ?",JAUNE,BLANC,86,62)
    save(c,'prenom_cache.jpg')
def scene_grand_bottes():
    c=Canvas(); salle_mairie(c)
    grand_monsieur(c,540,1860,1.0); boite_doree(c,540,1420,0.9)
    c.rect(700,1700,960,1790,BLANC,r=14,w=4*SS); c.text(830,1745,"TAILLE 46",44,fill=ROUGE,stroke=0)
    texte_bloc(c,"UN GRAND MONSIEUR","AVEC UNE BOÎTE DORÉE",JAUNE,OR2,72,62)
    save(c,'grand_bottes.jpg')
def scene_detecteur_aie():
    c=Canvas(); c.grad(0,0,1080,1920,(220,225,240),(170,180,210))
    alphonse(c,540,1500,2.6,joues=False); detecteur_masques(c,540,1900,0.95,tire=True)
    texte_bloc(c,"AÏE !","C'EST UN VRAI VISAGE !",ROUGE,VERT,120,60)
    save(c,'detecteur_aie.jpg')
def scene_visage_banquier():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,200),(240,170,140))
    banquier(c,290,1480,2.2)
    c.rect(560,1250,1020,1800,(60,60,110),r=24,w=LW); c.text(790,1300,"CHEZ LUI :",44,fill=JAUNE,stroke=4)
    banquier_pyjama(c,790,1480,1.6)
    for i in range(3): c.text(930+i*25,1420-i*50,"Z",40+i*10,fill=BLANC,stroke=4)
    texte_bloc(c,"LE BANQUIER ?!","MAIS IL DORT CHEZ LUI…",ROUGE,BLANC,90,58)
    save(c,'visage_banquier.jpg')
def scene_chef_alphonse():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,80),(170,60,110)); neige(c,15,9)
    c.glow(540,1500,330,(255,220,120),150)
    alphonse(c,540,1500,3.0,joues=False)
    tampon(c,540,1830,"LE CHEF",ROUGE,-6,96)
    texte_bloc(c,"C'EST ALPHONSE !",None,JAUNE,BLANC,96)
    save(c,'chef_alphonse.jpg')
def scene_boite_couronne():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(110,70,40))
    boite_doree(c,540,1700,1.6,ouverte=True)
    texte_bloc(c,"LA COURONNE EN OR","FAITE AVEC LES 12 CLÉS",JAUNE,BLANC,74,60)
    save(c,'boite_couronne.jpg')
def scene_couronne_levee():
    c=Canvas(); salle_mairie(c)
    alphonse(c,540,1560,2.8,joues=False)
    for dx in (-1,1): c.line([(540+dx*120,1700),(540+dx*170,1250)],(25,25,40),int(26*SS))
    couronne(c,540,1240,1.0)
    c.rect(380,1760,700,1850,BLANC,r=14,w=4*SS); c.text(540,1805,"62 CM",50,fill=ROUGE,stroke=0)
    texte_bloc(c,"IL LA LÈVE…",None,JAUNE)
    save(c,'couronne_levee.jpg')
def scene_arrache_couronne():
    c=Canvas(); salle_mairie(c)
    alphonse(c,780,1500,2.2,joues=False)
    silhouette_m(c,330,1880,0.75); couronne(c,420,1360,0.8)
    c.text(620,1300,"ZIP !",70,fill=JAUNE,stroke=7)
    bulle(c,40,960,1040,1200,"« MERCI, MON CHÉRI. »",60,col=ROSE,tail=(330,1260))
    save(c,'arrache_couronne.jpg')
def scene_mireille_masque():
    c=Canvas(); c.grad(0,0,1080,1920,(255,200,210),(220,90,120)); neige(c,15,4)
    c.glow(540,1480,340,(255,240,200),150)
    mireille(c,540,1450,3.2)
    texte_bloc(c,"C'EST MIREILLE !","LA FEMME DU BANQUIER",ROUGE,BLANC,96,62)
    save(c,'mireille_masque.jpg')
def scene_cave_mireille():
    c=Canvas(); cave_mairie(c)
    mireille(c,540,1500,2.4)
    c.rect(150,1700,930,1800,(150,120,200),r=20,w=LW); c.text(540,1750,"SON LIT DANS LA CAVE",46,fill=BLANC,stroke=4)
    c.rect(60,960,1020,1200,CREME,r=24,w=LW)
    c.text(540,1030,"JAMAIS PRIS LE TRAIN !",56,fill=ROUGE,stroke=0); c.text(540,1120,"CACHÉE DANS LA CAVE",54,fill=STYLO,stroke=0)
    save(c,'cave_mireille.jpg')
def scene_couronne_nez():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,200),(235,170,150))
    mireille(c,540,1480,3.4,couronne_='nez')
    texte_bloc(c,"TROP GRANDE !","ELLE TOMBE SUR SON NEZ",ROUGE,BLANC,100,60)
    save(c,'couronne_nez.jpg')
def scene_alphonse_triste():
    c=Canvas(); c.grad(0,0,1080,1920,(70,80,130),(120,130,180))
    alphonse(c,540,1500,3.0,joues=False)
    for dx in (-40,40): c.circ(540+dx*3,1560,14,(120,190,255),w=3*SS)
    bulle(c,40,960,1040,1240,"« TU AVAIS DIT QUE\nC'ÉTAIT POUR MOI… »",52,col=BLEU,tail=(540,1300))
    save(c,'alphonse_triste.jpg')
def scene_atchoum_gateau():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,150),(255,200,80))
    r=random.Random(5)
    for _ in range(60): c.circ(r.uniform(0,1080),r.uniform(1250,1920),r.uniform(10,40),(255,255,255),w=0)
    J.maire(c,540,1500,380,'worried')
    c.text(540,1080,"ATCHOUM !",130,fill=ROUGE,stroke=10)
    save(c,'atchoum_gateau.jpg')
def scene_banquier_lulu():
    c=Canvas(); salle_mairie(c)
    banquier_pyjama(c,330,1420,2.4); lulu(c,760,1560,2.2,bout=False)
    bulle(c,40,960,1040,1220,"« MIREILLE ?! TU N'ÉTAIS\nPAS EN VOYAGE ? »",48,tail=(330,1290))
    save(c,'banquier_lulu.jpg')
def scene_lulu_applaudit():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,235),(250,160,200)); neige(c,25,12)
    lulu(c,540,1500,3.2,bout=False)
    for dx in (-1,1): c.text(540+dx*300,1450,"CLAP",64,fill=JAUNE,stroke=7)
    bulle(c,40,960,1040,1200,"« MAMAN A GAGNÉ LE JEU ! »",54,col=ROSE,tail=(540,1280))
    save(c,'lulu_applaudit.jpg')
def scene_gateau_mireille():
    c=Canvas(); salle_mairie(c); c.glow(540,1500,360,(255,230,150),150)
    gateau_couronne(c,540,1860,1.6,nom="MIREILLE")
    texte_bloc(c,"ENFIN, JE LIS…",None,JAUNE)
    save(c,'gateau_mireille.jpg')
def scene_echarpe_mireille():
    c=Canvas(); c.grad(0,0,1080,1920,(30,35,80),(140,60,110)); neige(c,30,6)
    mireille(c,540,1450,3.0,couronne_='tete')
    echarpe_madame(c,120,1780,960)
    bulle(c,40,960,1040,1180,"« DEMAIN C'EST NOËL…\nET C'EST MOI. »",52,col=ROUGE,tail=(540,1250))
    save(c,'echarpe_mireille.jpg')
def scene_question_h34():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"JE FAIS QUOI ?",68,stroke=6)
    for i,nom in enumerate(["LA PRISON","MAIRE POUR NOËL","NOUVELLE ÉLECTION"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"JOYEUX NOËL !",64,fill=JAUNE,stroke=7)
    save(c,'question_h34.jpg')
def scene_abonne(): J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
