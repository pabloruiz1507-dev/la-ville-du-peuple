# Jour 42 (31/12) : LE MARIAGE. Caisse 5 440 + 3 520 = 8 960. Construit : CALÈCHE 1 000, PHOTOGRAPHE 500, FEU D'ARTIFICE (réveillon) 2 000 → RESTE 5 460 €.
# Midi pile : enveloppe 1 = nom TRICOTÉ en laine rouge « Alphonse » = FAUSSE. Alphonse avoue (horloge, cravate, fausse enveloppe : « une minute de plus »),
# c'est lui qui a crié « Arrêtez tout ! » en 76 et qui est parti avec la bague. Enveloppe 2 au stylo bleu : « AIMÉ ». Teinture qui coule → cheveux gris :
# Aimé = le maître de CP du maire (1976), devenu banquier, écrit à Mireille depuis 50 ans, Alphonse (jumeau) = son facteur. NOCES D'OR, ils disent oui.
# Bouquet attrapé par police + gendarmes → déchiré. Carte au STYLO VERT : « Ce soir, à minuit, j'arrive dans votre ville. Signé : Z. »
# Vote : qui est Z ? A un touriste perdu / B un voleur de feu d'artifice / C un ancien maire.
# usage: HABITANTS=N JOUR=42 PYTHONPATH=outils python3 draw_jour42.py SCENES_DIR/ [noms...]
# Réutilisables : caleche(), appareil_photo(), feu_artifice(), nom_tricote(), carte_verte(), cheveux_gris_tete(), alliances().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_hist40 as H40
from draw_hist40 import *
OUTD=sys.argv[1]
for m in (H40,J41,H39,J40,H38,J39,H37,J38,H36,J37,H35,J36,H34,J35,J34,J,H,H32,J33,J32): m.OUTD=OUTD
def save(c,name): c.img.convert('RGB').resize((1080,1920),Image.LANCZOS).save(OUTD+name,quality=93)
from draw_jour10 import chaise
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5440
DEP=[("Calèche",1000),("Photographe",500),("Feu d'artifice",2000)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
GRIS=(165,163,170); BRUNC=(110,70,40); VERTS=(30,150,70); ORF=(240,190,50)

# ---------- éléments ----------
def caleche(c,x=540,base=1760,s=1.0):
    "Calèche blanche et dorée tirée par un cheval."
    # cheval
    hx=x-300*s
    c.d.ellipse(P(hx-150*s,base-330*s,hx+60*s,base-200*s),fill=BLANC,outline=K,width=int(4*SS))
    for dx in (-120,-60,0,40): c.line([(hx+dx*s,base-220*s),(hx+dx*s,base-40*s)],K,int(10*SS))
    c.poly([(hx-150*s,base-300*s),(hx-200*s,base-430*s),(hx-150*s,base-460*s),(hx-110*s,base-320*s)],BLANC,w=4*SS)
    c.circ(hx-170*s,base-430*s,8*s,K,w=0)
    c.line([(hx-140*s,base-440*s),(hx-100*s,base-330*s)],(250,200,120),int(14*SS))
    # caisse
    c.rect(x-140*s,base-520*s,x+300*s,base-200*s,BLANC,r=int(60*s),w=LW)
    c.rect(x-80*s,base-470*s,x+240*s,base-320*s,(200,230,255),r=20,w=4*SS)
    c.d.arc(P(x-160*s,base-600*s,x+320*s,base-420*s),180,360,fill=ORF,width=int(14*SS))
    for wx,wr in ((x-80*s,110*s),(x+220*s,140*s)):
        c.circ(wx,base-wr,wr,ORF,w=LW); c.circ(wx,base-wr,wr*0.75,BLANC,w=3*SS)
        for a in range(0,360,45):
            ra=math.radians(a); c.line([(wx,base-wr),(wx+math.cos(ra)*wr*0.75,base-wr+math.sin(ra)*wr*0.75)],K,int(3*SS))
    c.circ(x+80*s,base-560*s,22*s,ROSE,w=3*SS)
def appareil_photo(c,x,y,s=1.0,flash=True):
    c.rect(x-190*s,y-110*s,x+190*s,y+130*s,(50,50,60),r=24,w=LW)
    c.rect(x-80*s,y-160*s,x+20*s,y-105*s,(70,70,80),r=10,w=4*SS)
    c.circ(x,y+10*s,90*s,(120,130,150),w=LW); c.circ(x,y+10*s,55*s,(30,40,70),w=4*SS); c.circ(x-18*s,y-10*s,14*s,BLANC,w=0)
    if flash:
        for a in range(0,360,30):
            ra=math.radians(a); c.line([(x+130*s+math.cos(ra)*40*s,y-150*s+math.sin(ra)*40*s),(x+130*s+math.cos(ra)*110*s,y-150*s+math.sin(ra)*110*s)],JAUNE,int(8*SS))
        c.circ(x+130*s,y-150*s,36*s,BLANC,w=3*SS)
def feu_artifice(c,x,y,r=180,col=JAUNE,seed=0):
    rr=random.Random(seed)
    for k in range(18):
        a=math.radians(k*20+rr.uniform(-5,5)); L=r*rr.uniform(0.7,1.0)
        c.line([(x+math.cos(a)*r*0.25,y+math.sin(a)*r*0.25),(x+math.cos(a)*L,y+math.sin(a)*L)],col,int(7*SS))
        c.circ(x+math.cos(a)*L,y+math.sin(a)*L,10,BLANC,w=0)
def nom_tricote(c,x,y,txt="Alphonse",s=1.0):
    "Bande de tricot crème avec un nom en laine rouge (mailles)."
    c.rect(x-420*s,y-120*s,x+420*s,y+120*s,CREME,r=30,w=LW)
    for k in range(-8,9): c.line([(x+k*48*s,y-110*s),(x+k*48*s+16*s,y+110*s)],(230,215,190),int(3*SS))
    c.text(x,y,txt,int(120*s),fill=(205,35,45),stroke=0)
    for k in range(-6,7): c.circ(x+k*60*s,y+95*s,7*s,(205,35,45),w=0)
def carte_verte(c,x0,y0,x1,y1,lignes,size=56):
    c.shadow((x0+10,y0+16,x1+10,y1+16),110,14,shape='rect',r=10)
    c.rect(x0,y0,x1,y1,(250,255,245),r=10,w=LW)
    n=len(lignes)
    for i,l in enumerate(lignes):
        c.text((x0+x1)/2,y0+(i+0.8)*(y1-y0)/(n+0.6),l,size,fill=VERTS,stroke=0)
def stylo_vert(c,x,y,ang=35,s=1.0):
    a=math.radians(ang); dx,dy=math.cos(a)*170*s,math.sin(a)*170*s
    c.line([(x-dx,y-dy),(x+dx,y+dy)],VERTS,int(30*s*SS)); c.circ(x+dx,y+dy,14*s,K,w=0)
def cheveux_gris_tete(c,x,y,s=1.0,coule=True):
    "Chapeau de cheveux gris sur une tête person() (y = centre de tête), avec gouttes de teinture."
    c.d.chord(P(x-40*s,y-44*s,x+40*s,y+6*s),180,360,fill=GRIS,outline=K,width=int(4*SS))
    if coule:
        for dx in (-30,-8,20,34): c.d.ellipse(P(x+dx*s-6*s,y+dx%3*8*s,x+dx*s+6*s,y+20*s+dx%3*8*s),fill=BRUNC,outline=K,width=int(2*SS))
def alliances(c,x,y,s=1.0):
    for dx,col in ((-60,(205,35,45)),(60,ORF)):
        c.circ(x+dx*s,y,80*s,col,w=LW); c.circ(x+dx*s,y,52*s,(255,235,245),w=4*SS)
def _prix(c,txt,y=1830):
    c.rect(300,y-50,780,y+50,CREME,r=14,w=4*SS); c.text(540,y,txt,52,fill=ROUGE,stroke=0)

# ---------- scènes ----------
def scene_hook42():
    c=Canvas(); salle_mariages(c)
    enveloppe_scellee(c,320,1450,1.3,-8); enveloppe_scellee(c,760,1450,1.3,8)
    texte_bloc(c,"DEUX ENVELOPPES.","UN SEUL MARIÉ.",JAUNE,BLANC,86,80)
    save(c,'hook42.jpg')
def scene_jour42():
    c=from_bg(OUTD+'village.jpg'); neige(c,25,5)
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 42",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LE MARIAGE",54,fill=STYLO,stroke=0)
    arche_fleurs(c,540,1880,0.55)
    save(c,'jour42.jpg')
def scene_salle_pleine():
    c=Canvas(); salle_mariages(c)
    for k in range(7): person(c,120+k*140,1700+(k%2)*40,1.05,seed=80+k)
    gendarme(c,240,1500,1.1); gendarme(c,840,1500,1.1)
    c.text(540,1880,"TOUTE LA VILLE EST LÀ",62,fill=JAUNE,stroke=7)
    save(c,'salle_pleine.jpg')
def scene_caisse42():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 41",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse42.jpg')
def scene_caleche42():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,240),(250,205,220)); neige(c,20,6)
    caleche(c,620,1700,0.95)
    c.text(540,1080,"UNE CALÈCHE",90,fill=ROUGE,stroke=8); _prix(c,"1 000 EUROS",1840)
    save(c,'caleche42.jpg')
def scene_photographe42():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    appareil_photo(c,540,1400,1.5)
    texte_bloc(c,"UN PHOTOGRAPHE","SANS VISAGE DÉCOUPÉ",JAUNE,BLANC,84,60)
    _prix(c,"500 EUROS",1850)
    save(c,'photographe42.jpg')
def scene_feu42():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,300,1250,200,JAUNE,1); feu_artifice(c,780,1150,230,ROSE,2); feu_artifice(c,620,1550,160,(120,220,255),3)
    c.text(540,1730,"FEU D'ARTIFICE",88,fill=JAUNE,stroke=8); _prix(c,"2 000 EUROS",1850)
    save(c,'feu42.jpg')
def scene_reste42(): J39._gros(Canvas(),"IL RESTE",RESTE,'reste42.jpg')
def scene_midi_pile():
    c=Canvas(); salle_mariages(c)
    horloge(c,540,1420,210,12,0)
    c.text(540,1700,"MIDI PILE",120,fill=ROUGE,stroke=10)
    enveloppe_scellee(c,540,1850,0.5,0)
    save(c,'midi_pile.jpg')
def scene_laine_alphonse():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    nom_tricote(c,540,1350,"Alphonse",1.0)
    c.text(540,1070,"PAS ÉCRIT… TRICOTÉ !",68,fill=ROUGE,stroke=7)
    c.text(540,1650,"EN LAINE ROUGE",80,fill=BLANC,stroke=8)
    save(c,'laine_alphonse.jpg')
def scene_fausse42():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    nom_tricote(c,540,1250,"Alphonse",0.8)
    c.line([(160,1060),(920,1440)],ROUGE,int(26*SS)); c.line([(920,1060),(160,1440)],ROUGE,int(26*SS))
    c.text(540,1640,"FAUSSE !",130,fill=ROUGE,stroke=10)
    c.text(540,1820,"MON MAÎTRE ÉCRIT AU STYLO BLEU",44,fill=BLANC,stroke=6)
    save(c,'fausse42.jpg')
def scene_alphonse_aveu42():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,190),(240,190,150))
    alphonse(c,540,1560,2.3,joues=True)
    bonnet_laine(c,250,1720,1.3); bonnet_laine(c,830,1720,1.3,col=CRAV)
    bulle(c,40,960,1040,1220,"« C'EST MOI. L'HORLOGE, LA CRAVATE,\nLA FAUSSE ENVELOPPE.\nJE VOULAIS UNE MINUTE DE PLUS. »",36,tail=(540,1320))
    save(c,'alphonse_aveu42.jpg')
def scene_arretez76():
    c=Canvas(); c.grad(0,0,1080,1920,(235,215,175),(200,170,120))
    eglise_porte(c,540,1820,1.0)
    bague(c,820,1650,1.0)
    bulle(c,40,960,1040,1140,"« ARRÊTEZ TOUT ! » … C'ÉTAIT LUI.",48,tail=(540,1250))
    c.text(540,1870,"1976 : PARTI AVEC LA BAGUE",50,fill=K,stroke=0)
    save(c,'arretez76.jpg')
def scene_stylo_aime():
    c=Canvas(); c.grad(0,0,1080,1920,(40,30,60),(90,60,90))
    mot_bleu(c,120,1080,960,1500,["Aimé."],170)
    stylo_bleu(c,900,1700,35,1.0)
    c.text(540,1760,"LA BONNE ENVELOPPE",62,fill=JAUNE,stroke=7)
    save(c,'stylo_aime.jpg')
def scene_cheveux_gris42():
    c=Canvas(); c.grad(0,0,1080,1920,(225,235,255),(180,200,245))
    banquier(c,540,1580,2.6); cheveux_gris_tete(c,540,1580,2.6)
    texte_bloc(c,"LA TEINTURE COULE…","CHEVEUX GRIS !",BLANC,JAUNE,70,100)
    save(c,'cheveux_gris42.jpg')
def scene_bonjour_eleve():
    c=Canvas(); c.grad(0,0,1080,1920,(220,240,220),(170,210,170))
    banquier(c,540,1600,2.4); cheveux_gris_tete(c,540,1600,2.4,coule=False)
    bulle(c,40,960,1040,1230,"« BONJOUR, MON ÉLÈVE.\nCLASSE DE CP, 76.\nTOUJOURS EN RETARD. »",42,tail=(540,1350))
    save(c,'bonjour_eleve.jpg')
def scene_maitre_aime():
    c=Canvas(); c.grad(0,0,1080,1920,(60,110,80),(40,80,60))
    c.rect(90,1000,990,1500,(40,70,55),r=14,w=LW)
    c.text(540,1150,"MON MAÎTRE",90,fill=BLANC,stroke=0); c.text(540,1320,"= AIMÉ",120,fill=JAUNE,stroke=0)
    banquier(c,300,1760,1.4); cheveux_gris_tete(c,300,1760,1.4,coule=False)
    for k in range(3): enveloppe(c,650+k*110,1740-k*40,0.55,ang=-10+k*10)
    save(c,'maitre_aime.jpg')
def scene_facteur_jumeau():
    c=Canvas(); c.grad(0,0,1080,1920,(255,235,210),(240,200,160))
    alphonse(c,360,1600,2.0,joues=False); sac_facteur(c,640,1700,1.0)
    for k in range(4): enveloppe(c,700+k*60,1250+k*70,0.5,ang=-15+k*12)
    texte_bloc(c,"LE FACTEUR ?","SON JUMEAU !",JAUNE,BLANC,90,96)
    save(c,'facteur_jumeau.jpg')
def scene_noces_or():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,200),(245,205,120))
    mireille(c,540,1560,2.6,couronne_=None)
    bulle(c,40,960,1040,1200,"« CINQUANTE ANS APRÈS,\nON FINIT ENFIN CE MARIAGE ! »",42,col=ROSE,tail=(540,1340))
    c.text(540,1860,"NOCES D'OR !",100,fill=ORF,stroke=9)
    save(c,'noces_or.jpg')
def scene_oui42():
    c=Canvas(); salle_mariages(c)
    arche_fleurs(c,540,1800,0.8)
    banquier(c,420,1640,1.6); cheveux_gris_tete(c,420,1640,1.6,coule=False)
    mireille(c,660,1640,1.7)
    arsene(c,150,1760,1.1); alphonse(c,930,1760,1.1,joues=True)
    c.text(540,1300,"OUI !",150,fill=JAUNE,stroke=10)
    for k in range(6): coeur(c,200+k*140,1420+(k%2)*50,0.5)
    save(c,'oui42.jpg')
def scene_bouquet_dechire():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,255),(150,170,230))
    policier(c,200,1640,1.8); gendarme(c,880,1640,1.8)
    bouquet(c,430,1220,0.9); bouquet(c,650,1260,0.9)
    c.text(540,1080,"CRRRAC !",110,fill=JAUNE,stroke=10)
    c.text(540,1860,"LE BOUQUET EN DEUX",66,fill=BLANC,stroke=7)
    save(c,'bouquet_dechire.jpg')
def scene_carte_verte42():
    c=Canvas(); c.grad(0,0,1080,1920,(30,60,45),(70,110,80))
    bouquet(c,280,1700,0.8)
    c.shadow((500,1180,960,1520),110,14,shape='rect',r=10); c.rect(490,1170,950,1510,(250,255,245),r=10,w=LW)
    c.text(720,1340,"?",150,fill=VERTS,stroke=0)
    texte_bloc(c,"PAS AU STYLO BLEU…","AU STYLO VERT !",BLANC,(120,240,140),70,84)
    save(c,'carte_verte42.jpg')
def scene_signe_z():
    c=Canvas(); c.grad(0,0,1080,1920,(20,40,30),(50,90,60))
    carte_verte(c,80,1020,1000,1640,["Ce soir, à minuit,","j'arrive dans","votre ville.","Signé : Z."],66)
    stylo_vert(c,880,1760,35,1.0)
    save(c,'signe_z.jpg')
def scene_question42():
    c=Canvas(); nuit_bleue(c)
    feu_artifice(c,180,1880,110,JAUNE,7); feu_artifice(c,900,1880,110,ROSE,8)
    c.rect(40,960,1040,1080,VERTS,r=24,w=6*SS); c.text(540,1020,"QUI EST Z ?",64,stroke=6)
    for i,nom in enumerate(["UN TOURISTE PERDU","UN VOLEUR DE FEU D'ARTIFICE","UN ANCIEN MAIRE"]):
        y=1220+i*130; c.rect(60,y-55,1020,y+55,BLANC,r=20,w=5*SS)
        c.text(130,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(580,y,nom,44 if i==1 else 50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"CE SOIR : LE RÉVEILLON",46,fill=BLEU,stroke=0)
    save(c,'question42.jpg')
def scene_abonne(): J38.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
