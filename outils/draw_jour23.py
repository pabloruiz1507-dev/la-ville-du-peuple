# Jour 23 (12/12) : anniversaire du maire (« ton dernier jour »). Rappel : petit masque = cordonnier, le grand s'est enfui avec l'écharpe.
# Code de la mairie = date d'anniversaire → nouveau code secret. Caisse 6 960 + 3 520 = 10 480. Construit : nouvelle serrure 300 €,
# DÉTECTEUR D'ÉTERNUEMENTS 900 €, KARAOKÉ 2 000 €. RESTE 7 280 €. Midi : la ville chante ; banquier « parti chercher le cadeau »,
# Arsène « parti chercher des bonbons », Alphonse chante faux en cellule. Cadeau géant « De la part de A. » : écharpe pliée repassée
# + 3e talkie : « Ce soir, à minuit, je deviens toi. » Le détecteur sonne : lumière rouge DANS LE BUREAU DU MAIRE (vide).
# Vote : qui se cache dans le bureau ? A banquier / B Arsène / C Alphonse.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour23.py SCENES_DIR/ [noms...]
# Réutilisables : detecteur_atchoum(), karaoke(), cadeau(), note_musique().
import sys, os, math, random
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, ledger, coins, RED, GREEN, GOLD
from draw_ville import fr
from draw_hist02 import tampon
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
import draw_jour14
from draw_jour14 import cordonnier_perso
import draw_jour18
from draw_jour18 import alphonse, cellule_barreaux
import draw_jour19; draw_jour19.OUTD=OUTD
from draw_jour19 import serrure_code
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import talkie
import draw_hist19; draw_hist19.OUTD=OUTD
from draw_hist19 import stylo_bleu, fond_bureau
import draw_jour21; draw_jour21.OUTD=OUTD
from draw_jour21 import arsene
import draw_hist20; draw_hist20.OUTD=OUTD
import draw_jour22; draw_jour22.OUTD=OUTD
from draw_jour22 import echarpe, guirlande, contour_echarpe
import draw_hist21; draw_hist21.OUTD=OUTD
from draw_hist21 import gateau_bougie, calendrier, masque_sur, fond_salle_fetes
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=6960
DEP=[("Nouvelle serrure",300),("Détecteur d'atchoum",900),("Karaoké",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); STYLO=(30,70,200); BOIS=(150,95,55)

# ---------- éléments ----------
def nez(c,x,y,s=1.0):
    c.d.ellipse(P(x-50*s,y-40*s,x+50*s,y+50*s),fill=(255,190,160),outline=K,width=int(5*SS))
    c.circ(x-20*s,y+25*s,9*s,(80,40,40),w=0); c.circ(x+20*s,y+25*s,9*s,(80,40,40),w=0)
def detecteur_atchoum(c,x,base,s=1.0,alarme=False):
    "Poteau avec gros gyrophare, haut-parleur et pictogramme nez."
    if alarme: c.glow(x,base-760*s,260*s,(255,80,60),190)
    c.rect(x-25*s,base-640*s,x+25*s,base,(200,205,215),r=10,w=LW)
    c.rect(x-170*s,base-680*s,x+170*s,base-520*s,(80,110,200),r=20,w=LW)
    nez(c,x-80*s,base-610*s,0.8*s)
    c.text(x+55*s,base-600*s,"ATCHOUM",int(30*s),stroke=3)
    c.d.chord(P(x-80*s,base-840*s,x+80*s,base-680*s),180,360,fill=ROUGE if alarme else (240,120,110),outline=K,width=LW)
    c.rect(x-95*s,base-700*s,x+95*s,base-675*s,(60,60,70),r=6,w=3*SS)
def karaoke(c,cx,base,s=1.0):
    w=330*s; h=400*s
    c.shadow((cx-w+20,base-h+20,cx+w+20,base+20),120,16,shape='rect',r=10)
    c.rect(cx-w,base-h,cx+w,base,(255,225,235),r=8,w=LW)
    for k in range(8):   # store rayé
        x0=cx-w-20*s+k*(2*w+40*s)/8
        c.poly([(x0,base-h+40*s),(x0+(2*w+40*s)/8,base-h+40*s),(x0+(2*w+40*s)/8,base-h+130*s),(x0,base-h+130*s)],ROSE if k%2 else (255,255,255),w=3*SS)
    c.rect(cx-w+30*s,base-h-90*s,cx+w-30*s,base-h+20*s,(255,248,230),r=12,w=5*SS)
    c.text(cx,base-h-35*s,"KARAOKÉ",int(66*s),fill=ROSE,stroke=0)
    c.rect(cx-w+40*s,base-240*s,cx+40*s,base-60*s,(60,40,110),r=10,w=5*SS)
    for k in range(3): note_musique(c,cx-w+110*s+k*90*s,base-110*s-(k%2)*40*s,0.6*s,JAUNE)
    import draw_hist21 as h; h.micro(c,cx+190*s,base-330*s,0.5*s)
    c.rect(cx+110*s,base-250*s,cx+260*s,base,BOIS,r=10,w=5*SS)
def cadeau(c,x,base,s=1.0,ouvert=False):
    w=280*s; h=360*s
    c.shadow((x-w,base-30,x+w,base+30),110,14)
    c.rect(x-w,base-h,x+w,base,(80,130,230),r=10,w=LW)
    c.rect(x-35*s,base-h,x+35*s,base,ROUGE,w=3*SS)
    if not ouvert:
        c.rect(x-w-20*s,base-h-80*s,x+w+20*s,base-h,(100,150,245),r=10,w=LW)
        c.rect(x-35*s,base-h-80*s,x+35*s,base-h,ROUGE,w=3*SS)
        c.d.ellipse(P(x-130*s,base-h-200*s,x,base-h-70*s),fill=ROUGE,outline=K,width=LW)
        c.d.ellipse(P(x,base-h-200*s,x+130*s,base-h-70*s),fill=ROUGE,outline=K,width=LW)
    else:
        c.poly([(x+w,base-h),(x+w+200*s,base-h-260*s),(x+w+250*s,base-h-200*s),(x+w+40*s,base-h+20*s)],(100,150,245),w=LW)
def note_musique(c,x,y,s=1.0,col=(40,40,60)):
    c.circ(x,y,26*s,col,w=0); c.line([(x+24*s,y),(x+24*s,y-110*s)],col,int(8*SS)); c.line([(x+24*s,y-110*s),(x+70*s,y-80*s)],col,int(8*SS))
def maire(c,x,y,h,mood='happy'): tete_maire(c,x,y,h,mood)

# ---------- scènes ----------
def scene_dernier_jour():
    c=Canvas(); c.grad(0,0,1080,1920,(30,20,40),(80,40,80))
    gateau_bougie(c,300,1780,1.0)
    maire(c,700,1380,380,'worried')
    c.rect(80,960,1000,1090,ROUGE,r=24,w=6*SS); c.text(540,1025,"MON DERNIER JOUR ?",64,stroke=6)
    save(c,'dernier_jour.jpg')
def scene_jour23():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,(255,248,230),r=30,w=LW); c.text(540,1050,"JOUR 23",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"MON ANNIVERSAIRE",48,fill=BLEU,stroke=0)
    save(c,'jour23.jpg')
def scene_mairie23():
    c=from_bg(OUTD+'mairie.jpg')
    c.rect(150,1000,930,1110,(255,248,230),r=24,w=LW); c.text(540,1055,"BON ANNIVERSAIRE : 0",56,fill=ROUGE,stroke=0)
    c.text(540,1820,f"{HAB} HABITANTS",80,fill=(255,255,255),stroke=8)
    save(c,'mairie23.jpg')
def scene_cordonnier_rappel():
    c=Canvas(); fond_salle_fetes(c)
    cordonnier_perso(c,380,1350,2.4,pale=True)
    masque_maire(c,800,1200,220)
    tampon(c,540,1830,"HIER : LE CORDONNIER",ROUGE,-4,66)
    save(c,'cordonnier_rappel.jpg')
def scene_grand_fuite():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,60),(60,50,100))
    masque_sur(c,620,1250,1.3,echarpe_=True)
    for k in range(4): c.line([(200-k*30,1150+k*120),(420-k*30,1150+k*120)],(255,255,255),8*SS)
    c.text(540,1830,"ENFUI AVEC MON ÉCHARPE",58,fill=(255,255,255),stroke=7)
    save(c,'grand_fuite.jpg')
def scene_trois_suspects23():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    banquier(c,200,1400,1.3); arsene(c,540,1450,1.3); alphonse(c,880,1400,1.1,joues=False)
    for x,l in ((200,"A ?"),(540,"B ?"),(880,"C ?")): c.text(x,1080,l,100,fill=JAUNE,stroke=8)
    c.text(540,1840,"QUI EST MONSIEUR A ?",64,fill=(255,255,255),stroke=7)
    save(c,'trois_suspects23.jpg')
def scene_anniv_code(): draw_hist21.scene_anniv_code()
def scene_cordonnier_demasque(): draw_hist21.scene_cordonnier_demasque()
def scene_gateau_code():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,240),(255,190,215))
    gateau_bougie(c,540,1700,1.4)
    c.rect(170,1000,910,1130,(255,248,230),r=24,w=LW); c.text(540,1065,"LE CODE ? 12/12 !",70,fill=ROUGE,stroke=0)
    c.text(540,1830,"TOUT LE MONDE LE SAIT",60,fill=(255,255,255),stroke=7)
    save(c,'gateau_code.jpg')
def scene_nouveau_code():
    c=Canvas(); c.grad(0,0,1080,1920,(235,240,255),(200,215,245))
    serrure_code(c,540,1420,1.4)
    tampon(c,540,1030,"TOP SECRET",ROUGE,-6,110)
    c.text(540,1860,"MÊME PAS À VOUS",66,fill=(255,255,255),stroke=7)
    save(c,'nouveau_code.jpg')
def scene_comptes23():
    c=from_bg(OUTD+'mairie.jpg')
    c.rect(200,1000,880,1130,(255,248,230),r=24,w=LW); c.text(540,1065,"LES COMPTES !",76,fill=ROUGE,stroke=0)
    coins(c,200,1830,5); coins(c,880,1830,5)
    save(c,'comptes23.jpg')
def scene_budget23a():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 22",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'budget23a.jpg')
def scene_caisse23():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1300,fr(TOT),200,fill=(40,150,70),stroke=12); c.text(540,1490,"EUROS !",110,fill=(255,255,255),stroke=9)
    coins(c,300,1800,7); coins(c,780,1800,7)
    save(c,'caisse23.jpg')
def scene_serrure23():
    c=Canvas(); c.grad(0,0,1080,1920,(150,95,55),(110,70,40))
    serrure_code(c,540,1450,1.3)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1860,"NOUVELLE SERRURE",70,fill=(255,255,255),stroke=7)
    save(c,'serrure23.jpg')
def scene_detecteur_atchoum():
    c=Canvas(); sky(c,h=1920); grass(c,1780)
    detecteur_atchoum(c,540,1820,1.1)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"900 EUROS",50,fill=ROUGE,stroke=0)
    c.text(540,1880,"DÉTECTEUR D'ATCHOUM",62,fill=(255,255,255),stroke=7)
    save(c,'detecteur_atchoum.jpg')
def scene_karaoke():
    c=Canvas(); sky(c,h=1920); grass(c,1780)
    karaoke(c,540,1800,1.15)
    c.rect(560,980,1040,1070,(255,248,230),r=14,w=4*SS); c.text(800,1025,"2 000 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'karaoke.jpg')
def scene_budget23b():
    rows=[("Caisse",f"{fr(TOT)} EUROS",(40,40,60))]+[(n,f"- {fr(v)} EUROS",RED) for n,v in DEP]
    c=Canvas(); ledger(c,"DÉPENSES",rows,("RESTE",f"{fr(RESTE)} EUROS"),y0=1000)
    save(c,'budget23b.jpg')
def scene_chorale():
    c=from_bg(OUTD+'mairie.jpg')
    guirlande(c,990,seed=7)
    for i,x in enumerate((110,280,800,970)): person(c,x,1760,0.8,seed=20+i)
    maire(c,540,1520,300,'happy')
    for x,y in ((230,1250),(860,1220),(400,1150),(700,1130)): note_musique(c,x,y,1.0,(255,255,255))
    c.text(540,1880,"JOYEUX ANNIVERSAIRE !",64,fill=JAUNE,stroke=8)
    save(c,'chorale.jpg')
def scene_chaises_vides23():
    c=from_bg(OUTD+'mairie.jpg')
    for x,lab,nom in ((290,"LE CADEAU ?","BANQUIER"),(790,"BONBONS ?","ARSÈNE")):
        silhouette(c,x,1450,0.9,a=90)
        c.rect(x-200,1080,x+200,1170,(255,248,230),r=14,w=4*SS); c.text(x,1125,lab,46,fill=ROUGE,stroke=0)
        c.text(x,1830,nom,56,fill=(255,255,255),stroke=6)
    save(c,'chaises_vides23.jpg')
def scene_alphonse_chante():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,240),(160,175,210))
    c.rect(0,1700,1080,1920,(130,135,150),w=5*SS)
    alphonse(c,540,1350,1.3,joues=False)
    cellule_barreaux(c,150,1080,930,1700)
    for x,y in ((250,1100),(820,1080),(900,1300)): note_musique(c,x,y,1.0,ROUGE)
    tampon(c,540,1840,"FAUX !",ROUGE,-6,100)
    save(c,'alphonse_chante.jpg')
def scene_cadeau_geant():
    c=from_bg(OUTD+'mairie.jpg')
    cadeau(c,540,1800,1.2)
    c.rect(700,1250,1030,1420,(255,255,235),r=10,w=4*SS)
    c.text(865,1300,"De la part",44,fill=STYLO,stroke=0); c.text(865,1370,"de A.",54,fill=STYLO,stroke=0)
    c.text(540,1020,"UN CADEAU GÉANT",80,fill=JAUNE,stroke=8)
    save(c,'cadeau_geant.jpg')
def scene_echarpe_retour():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    cadeau(c,450,1860,1.0,ouvert=True)
    echarpe(c,540,1300,0.8)
    tampon(c,540,1030,"PLIÉE. REPASSÉE.",BLEU,-5,80)
    save(c,'echarpe_retour.jpg')
def scene_talkie3():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    cadeau(c,540,1880,1.0,ouvert=True)
    talkie(c,540,1350,1.4)
    c.text(540,1020,"TALKIE N°3",100,fill=JAUNE,stroke=8)
    save(c,'talkie3.jpg')
def scene_minuit_toi():
    c=Canvas(); c.grad(0,0,1080,1920,(10,10,25),(40,20,50))
    masque_maire(c,540,1300,420)
    c.rect(60,1600,1020,1860,(255,248,230),r=24,w=LW)
    c.text(540,1680,"CE SOIR, MINUIT…",64,fill=STYLO,stroke=0); c.text(540,1780,"JE DEVIENS TOI.",72,fill=ROUGE,stroke=0)
    save(c,'minuit_toi.jpg')
def scene_bip_bip():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,30),(140,40,50))
    detecteur_atchoum(c,540,1820,1.1,alarme=True)
    c.text(540,1020,"BIP BIP BIP !",110,fill=(255,255,255),stroke=9)
    save(c,'bip_bip.jpg')
def scene_bureau_rouge():
    c=Canvas(); fond_bureau(c)
    c.img.alpha_composite(Image.new('RGBA',c.img.size,(255,0,0,70)))
    c.glow(540,1350,420,(255,60,40),170)
    silhouette(c,540,1450,1.0,a=110)
    c.text(540,1250,"?",220,fill=JAUNE,stroke=10)
    c.rect(100,980,980,1100,ROUGE,r=24,w=6*SS); c.text(540,1040,"DANS MON BUREAU !",64,stroke=6)
    c.text(540,1860,"PERSONNE… NORMALEMENT",54,fill=(255,255,255),stroke=6)
    save(c,'bureau_rouge.jpg')
def scene_question23():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST DANS MON BUREAU ?",46,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ARSÈNE","ALPHONSE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",44,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question23.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
