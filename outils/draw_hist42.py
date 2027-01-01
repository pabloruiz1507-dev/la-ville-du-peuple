# Histoire 42 (01/01/2027 soir, interface JOUR 43) : le feu d'artifice du 1er janvier marche (gardé par Anton) ; Zéphirin menotté se fait livrer une pizza par Alphonse.
# À chaque explosion : des ÉCHARPES VERTES dans la foule. Arsène distribue des bonbons verts « Votez Z ». Liste de Z lue par Aimé :
# 1 Mireille (habitait ici en 76), 2 Aimé, 3 Alphonse, 42 inconnus aux adresses disparues (rues SOUS la ville, dit Alphonse), loupe cassée par police/gendarmes.
# N°46 = LE PETIT MAIRE, au stylo vert « Le petit du CP. Toujours en retard. » Zéphirin : « Bienvenue chez toi, petit maire. »
# Vote : A j'habitais le village / B Zéphirin triche / C je suis son petit-fils.
# usage: HABITANTS=N JOUR=43 PYTHONPATH=outils python3 draw_hist42.py SCENES_DIR/ [noms...]
# Réutilisables : pizza(), echarpe_verte_foule(), bonbon_vert(), liste_noms(), loupe_cassee(), village_dessous().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour43 as J43
from draw_jour43 import *
OUTD=sys.argv[1]; J43.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)

# ---------- éléments ----------
def pizza(c,x,y,s=1.0):
    "Boîte de pizza ouverte avec une pizza."
    c.rect(x-150*s,y-20*s,x+150*s,y+20*s,(215,180,130),r=6,w=4*SS)
    c.rect(x-150*s,y-300*s,x+150*s,y-20*s,(230,200,150),r=6,w=4*SS)
    c.text(x,y-160*s,"PIZZA",int(56*s),fill=ROUGE,stroke=0)
    c.circ(x,y-5*s,125*s,(240,190,90),w=4*SS); c.circ(x,y-5*s,105*s,(220,70,50),w=0)
    r=random.Random(42)
    for _ in range(7): c.circ(x+r.uniform(-70,70)*s,y+r.uniform(-60,50)*s,14*s,(250,240,200),w=2*SS)
def echarpe_verte_foule(c,n=20,y0=1300,y1=1850,seed=42,eclaire=True):
    "Foule sombre de silhouettes, certaines avec une écharpe verte qui brille."
    r=random.Random(seed)
    for k in range(n):
        x=r.uniform(60,1020); y=r.uniform(y0,y1); s=r.uniform(0.6,1.0)
        c.circ(x,y-60*s,34*s,(25,25,45),w=3*SS); c.rect(x-40*s,y-25*s,x+40*s,y+90*s,(25,25,45),r=14,w=3*SS)
        if k%2==0 or not eclaire:
            if eclaire: c.glow(x,y-20*s,60*s,(80,255,140),110)
            c.rect(x-44*s,y-30*s,x+44*s,y-10*s,VZ,r=6,w=2*SS); c.rect(x+8*s,y-20*s,x+22*s,y+30*s,VZ,r=4,w=2*SS)
def bonbon_vert(c,x,y,r=40): 
    c.circ(x,y,r,VZ,w=4*SS); c.text(x,y,"Z",int(r*1.1),fill=BLANC,stroke=0)
def liste_noms(c,x0,y0,x1,y1,noms,surligne=None,titre="ÉLECTEURS DE Z"):
    "Liste de Z avec des noms lisibles ; noms = [(numéro, texte, couleur)]."
    c.shadow((x0+12,y0+16,x1+12,y1+16),110,14,shape='rect',r=10)
    c.rect(x0,y0,x1,y1,(245,235,205),r=10,w=LW)
    c.text((x0+x1)/2,y0+60,titre,48,fill=VFONCE,stroke=0)
    h=(y1-y0-140)/max(len(noms),1)
    for i,(num,txt,col) in enumerate(noms):
        y=y0+140+i*h+h/2-20
        if surligne==i: c.rect(x0+30,y-h/2+8,x1-30,y+h/2-8,(255,240,120),r=8,w=0)
        c.text(x0+70,y,f"{num}.",40,fill=VFONCE,stroke=0,anchor='lm')
        if txt: c.text(x0+170,y,txt,48,fill=col,stroke=0,anchor='lm')
        else: c.line([(x0+170,y),(x0+170+random.Random(i).uniform(250,480),y)],VZ,int(6*SS))
def loupe_cassee(c,x,y,s=1.0):
    c.line([(x+70*s,y+70*s),(x+200*s,y+200*s)],BOIS,int(24*s*SS))
    c.circ(x,y,100*s,(200,230,255),w=int(10*SS))
    c.line([(x-60*s,y-50*s),(x+10*s,y+5*s),(x-20*s,y+70*s)],K,int(4*SS)); c.line([(x+10*s,y+5*s),(x+80*s,y-30*s)],K,int(4*SS))
def village_dessous(c,ysol=1350):
    "Coupe : la ville en haut, sous le sol les rues du vieux village (panneaux verts)."
    c.grad(0,0,1080,ysol,(120,170,230),(190,215,245))
    for k in range(5): c.rect(60+k*200,ysol-160,200+k*200,ysol,(240,200,150),r=4,w=4*SS); c.d.polygon(P(50+k*200,ysol-160,130+k*200,ysol-240,210+k*200,ysol-160),fill=ROUGE,outline=K,width=int(4*SS))
    c.rect(0,ysol,1080,1920,(110,80,55),w=LW)
    for k in range(4): c.rect(40+k*260,ysol+200,230+k*260,ysol+330,(80,60,45),r=4,w=3*SS)
    for k,t in enumerate(("RUE DU MOULIN","PLACE Z","RUE DES BOTTES")):
        x=200+k*340; y=ysol+450+(k%2)*80
        c.rect(x-150,y-40,x+150,y+40,VFONCE,r=8,w=4*SS); c.text(x,y,t,30,fill=BLANC,stroke=0)

# ---------- scènes ----------
def scene_hook_h42():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    liste_noms(c,140,1180,940,1860,[(44,"",VZ),(45,"",VZ),(46,"???",ROUGE)],surligne=2)
    texte_bloc(c,"46 NOMS…","LE DERNIER, C'EST LE MIEN",JAUNE,BLANC,100,58)
    save(c,'hook_h42.jpg')
def scene_titre_h42():
    c=Canvas(); nuit_bleue(c); neige(c,30,421)
    c.text(540,1050,"HISTOIRE 42",80,fill=BLANC,stroke=8)
    feu_artifice(c,540,1400,220,JAUNE,41)
    c.text(540,1730,"LE FEU D'ARTIFICE",74,fill=JAUNE,stroke=8); c.text(540,1830,"DU 1ER JANVIER",60,fill=BLANC,stroke=7)
    save(c,'titre_h42.jpg')
def scene_anton_garde():
    c=Canvas(); nuit_bleue(c); neige(c,20,422)
    for k,col in enumerate((ROUGE,BLEU,JAUNE,ROSE)): fusee(c,560+k*120,1720,0.9,col)
    pompier(c,260,1600,1.9); lance_incendie(c,300,1680,520,1560,jet=False)
    c.text(540,1050,"ANTON MONTE LA GARDE",66,fill=JAUNE,stroke=8)
    c.text(540,1160,"AU CAS OÙ…",60,fill=BLANC,stroke=7)
    save(c,'anton_garde.jpg')
def scene_zephirin_pizza():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,400,1900,1.0); zephirin(c,400,1460,2.4); menottes(c,620,1640,0.6)
    alphonse(c,860,1560,1.6)
    bureau_devant(c,1760); pizza(c,640,1770,0.8)
    texte_bloc(c,"TOUJOURS MENOTTÉ…","IL COMMANDE UNE PIZZA",JAUNE,BLANC,78,56)
    save(c,'zephirin_pizza.jpg')
def scene_compte_ensemble():
    c=Canvas(); nuit_bleue(c)
    policier(c,230,1640,1.9); gendarme(c,850,1640,1.9)
    bulle(c,20,960,520,1150,"« 3, 2, 1… »",54,tail=(230,1300))
    bulle(c,560,960,1060,1150,"« 3, 1, 2… »",54,tail=(850,1300))
    c.text(540,1870,"ENSEMBLE. PRESQUE.",62,fill=JAUNE,stroke=7)
    save(c,'compte_ensemble.jpg')
def scene_boum():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,250,1250,210,ROUGE,43); feu_artifice(c,800,1180,230,(120,180,255),44); feu_artifice(c,560,1600,180,JAUNE,45)
    c.text(540,1000,"BOUM !",150,fill=JAUNE,stroke=10)
    c.text(540,1860,"ÇA MARCHE !",80,fill=BLANC,stroke=8)
    save(c,'boum.jpg')
def scene_echarpes_foule():
    c=Canvas(); c.grad(0,0,1080,1920,(20,25,55),(60,50,100))
    feu_artifice(c,540,1080,160,BLANC,46)
    echarpe_verte_foule(c,22,1350,1880,47)
    c.text(540,1290,"DES ÉCHARPES VERTES…",66,fill=(120,240,140),stroke=8)
    save(c,'echarpes_foule.jpg')
def scene_qui_sont():
    c=Canvas(); c.grad(0,0,1080,1920,(15,20,40),(40,40,80))
    echarpe_verte_foule(c,34,1250,1880,48)
    texte_bloc(c,"1, 2, 10, 20…","QUI SONT CES GENS ?",(120,240,140),BLANC,96,62)
    save(c,'qui_sont.jpg')
def scene_arsene_vert():
    c=Canvas(); c.grad(0,0,1080,1920,(220,255,225),(160,220,170))
    arsene(c,380,1560,2.5)
    for k in range(6): bonbon_vert(c,700+(k%2)*160,1230+k*105,44)
    c.text(540,1040,"« VOTEZ Z ! »",110,fill=VFONCE,stroke=9)
    c.text(540,1860,"DES BONBONS… VERTS",58,fill=BLANC,stroke=7)
    save(c,'arsene_vert.jpg')
def scene_zephirin_ricane():
    c=Canvas(); bureau_nuit(c)
    fauteuil(c,540,1900,1.1); zephirin(c,540,1500,2.8); menottes(c,790,1680,0.7)
    bulle(c,40,960,1040,1230,"« MA LISTE ?\nTU L'AS LUE JUSQU'AU BOUT ? »",46,col=VFONCE,tail=(540,1380))
    save(c,'zephirin_ricane.jpg')
def scene_aime_lit():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    liste_noms(c,60,980,1020,1400,[(1,"MIREILLE",ROUGE),(2,"",VZ),(3,"",VZ)],surligne=0)
    banquier(c,540,1660,2.2); cheveux_gris_tete(c,540,1660,2.2,coule=False)
    save(c,'aime_lit.jpg')
def scene_mireille_76():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,185,205))
    mireille(c,540,1580,2.6)
    bulle(c,40,960,1040,1220,"« OUI.\nJ'HABITAIS ICI, EN 76. »",50,tail=(540,1400))
    c.text(540,1880,"ELLE ROUGIT",60,fill=BLANC,stroke=7)
    save(c,'mireille_76.jpg')
def scene_noms_23():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    liste_noms(c,100,1000,980,1760,[(1,"MIREILLE",ROUGE),(2,"AIMÉ",BLEU),(3,"ALPHONSE",BRUN),(4,"",VZ)],surligne=None)
    c.text(540,1850,"ILS SONT TOUS LÀ",62,fill=JAUNE,stroke=7)
    save(c,'noms_23.jpg')
def scene_adresses():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    liste_noms(c,80,980,1000,1700,[(4,"RUE DU MOULIN",VFONCE),(5,"PLACE Z",VFONCE),(6,"RUE DES BOTTES",VFONCE),(7,"",VZ)],titre="ADRESSES")
    for k in range(3): c.text(880,1205+k*140,"?",70,fill=ROUGE,stroke=0)
    c.text(540,1820,"N'EXISTENT PLUS",72,fill=ROUGE,stroke=8)
    save(c,'adresses.jpg')
def scene_loupe_casse():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,220,1600,2.0); gendarme(c,860,1600,2.0)
    loupe_cassee(c,480,1700,0.9)
    c.text(540,1060,"LA LOUPE…",96,fill=BLEU,stroke=8); c.text(540,1190,"CASSÉE !",96,fill=ROUGE,stroke=8)
    save(c,'loupe_casse.jpg')
def scene_alphonse_sous():
    c=Canvas(); village_dessous(c,1350)
    alphonse(c,160,1240,1.2,joues=False)
    c.text(540,980,"SOUS TA VILLE…",86,fill=VFONCE,stroke=0)
    c.text(540,1880,"LE VIEUX VILLAGE",60,fill=JAUNE,stroke=7)
    save(c,'alphonse_sous.jpg')
def scene_zephirin_sourit():
    c=Canvas(); c.grad(0,0,1080,1920,(20,60,40),(60,120,80))
    zephirin(c,540,1560,2.8)
    bulle(c,40,960,1040,1220,"« ILS NE SONT JAMAIS\nPARTIS TRÈS LOIN. »",48,col=VFONCE,tail=(540,1370))
    save(c,'zephirin_sourit.jpg')
def scene_numero46():
    c=Canvas(); c.grad(0,0,1080,1920,(230,230,240),(190,190,210))
    c.text(540,1060,"NUMÉRO 46",120,fill=ROUGE,stroke=9)
    banquier(c,540,1600,2.6); cheveux_gris_tete(c,540,1600,2.6,coule=False)
    c.text(540,1870,"AIMÉ DEVIENT TOUT PÂLE",54,fill=BLANC,stroke=7)
    save(c,'numero46.jpg')
def scene_mon_nom():
    c=Canvas(); c.grad(0,0,1080,1920,(15,15,30),(50,20,30))
    liste_noms(c,100,860,980,1040,[(46,"LE PETIT MAIRE",ROUGE)],surligne=0,titre="")
    c.text(540,1110,"C'EST MOI ?!",80,fill=JAUNE,stroke=9)
    save(c,'mon_nom.jpg')
def scene_stylo_vert42():
    c=Canvas(); c.grad(0,0,1080,1920,(30,40,45),(70,90,80))
    carte_verte(c,90,1050,990,1650,["« LE PETIT DU CP.","TOUJOURS","EN RETARD. »"],70)
    stylo_vert(c,760,1780,30,1.0)
    c.text(540,980,"AU STYLO VERT…",70,fill=(120,240,140),stroke=7)
    save(c,'stylo_vert42.jpg')
def scene_bienvenue():
    c=Canvas(); bureau_nuit(c)
    zephirin(c,540,1560,2.8,chapeau=False)
    haut_de_forme_vert(c,860,1480,1.6)
    bulle(c,40,960,1040,1180,"« BIENVENUE CHEZ TOI,\nPETIT MAIRE. »",52,col=VFONCE,tail=(540,1400))
    save(c,'bienvenue.jpg')
def scene_question_h42():
    c=Canvas(); nuit_bleue(c)
    c.rect(40,930,1040,1100,VFONCE,r=24,w=6*SS); c.text(540,980,"POURQUOI MON NOM",54,stroke=6); c.text(540,1050,"EST SUR SA LISTE ?",54,stroke=6)
    for i,nom in enumerate(["J'HABITAIS LE VILLAGE","ZÉPHIRIN TRICHE","JE SUIS SON PETIT-FILS"]):
        y=1230+i*130; c.rect(60,y-55,1020,y+55,BLANC,r=20,w=5*SS)
        c.text(130,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,48,fill=(40,40,60),stroke=0)
    c.rect(110,1610,970,1740,CREME,r=24,w=LW); c.text(540,1675,"ÉLECTION DANS 3 JOURS",46,fill=BLEU,stroke=0)
    save(c,'question_h42.jpg')
def scene_abonne():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,250,1250,200,JAUNE,51); feu_artifice(c,820,1180,220,VZ,52)
    urne_transparente(c,540,1880,0.6)
    texte_bloc(c,"ABONNE-TOI !","1 ABONNÉ = 1 VOIX DE PLUS",JAUNE,BLANC,110,56)
    save(c,'abonne.jpg')

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
