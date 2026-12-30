# Ville qui grandit (réutilisable d'un jour à l'autre). usage: JOUR=N HABITANTS=N python3 draw_ville.py SCENES_DIR/ [noms...]
# Éléments réutilisables : grande_roue(), auto_tamponneuse(), stand_barbe(), coffre(), billet(), batiment_banque(), facade_pmu(),
# plan de la ville (scene_plan) avec la liste CUMULATIVE des bâtiments publics BATIMENTS (ajouter les nouveaux chaque jour).
# Jour 40 (29/12) : école, piste de danse ; scènes dans draw_jour40.py.
# Jour 37 (26/12) : parloir, musée des indices ; scènes dans draw_jour37.py.
# Jour 26 (15/12) : patinoire, poste (+ cadenas cellule) ; scènes dans draw_jour26.py.
# Jour 25 (14/12) : garderie, marché de Noël ; scènes dans draw_jour25.py.
# Jour 15 (publié 04/12) : photocopieur géant (affiches « Recherché »), rails rallongés à 30 m ; scènes dans draw_jour15.py.
# Jour 14 (24/11) : cordonnier, rails rallongés à 20 m ; scènes dans draw_jour14.py.
# Jour 13 (23/11) : labo scientifique, locomotive (TRAIN sur les rails) ; scènes dans draw_jour13.py.
# Jour 12 (22/11) : agence de voyages, rails (10 m) ; scènes dans draw_jour12.py.
# Jour 11 (21/11) : salle des fêtes, photographe ; scènes dans draw_jour11.py.
# Jour 8 (18/11) : salle de muscu (pwlmath), supermarché (sans caddies), cabinet d'avocat (1er client Arsène) ; scènes dans draw_jour08.py.
# Jour 7 (17/11) : hôpital (dre.saintly), concession (juliendlt33), parking police ; scènes dans draw_jour07.py.
# Jour 5 (15/11) : hôtel (dida.azza+jonaselfassy), karting (luis_fdeo), café future gare (bastien.aa), garage (di_vrs) ; scènes dans draw_jour05.py.
# Jour 4 (14/11) : école (tess.zmp), laverie (basile_clt), piscine gonflable (dino_spoke_leetchi) ; scènes du jour dans draw_jour04.py.
# Jour 3 (13/11) : fête foraine, bar PMU (raphaa234), épicerie (arthur_pfr47), banque (_l_kchr).
import sys, os, math, random
from PIL import Image
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, crowd, facade, car, small_building, ledger, board, coins, flag, SHIRT, ROOFS, WALLS, GREEN, RED, GOLD
from draw_histoires import panneau, zzz, point_interrogation
OUTD=sys.argv[1]
HAB=int(os.environ.get('HABITANTS','0'))
def fr(n): return f"{n:,}".replace(',',' ')

# ---------- éléments ----------
def grande_roue(c,x,y,R=260,turn=0.0,stuck=False):
    c.line([(x,y),(x-R*0.7,y+R*1.45)],(120,120,140),14*SS); c.line([(x,y),(x+R*0.7,y+R*1.45)],(120,120,140),14*SS)
    c.circ(x,y,R,None,w=10*SS); c.circ(x,y,R*0.6,None,w=5*SS)
    for a in range(12):
        ang=a*math.pi/6+turn; c.line([(x,y),(x+math.cos(ang)*R,y+math.sin(ang)*R)],K,4*SS)
    for a in range(12):
        ang=a*math.pi/6+turn; px,py=x+math.cos(ang)*R,y+math.sin(ang)*R
        c.rect(px-32,py,px+32,py+50,SHIRT[a%len(SHIRT)],r=12,w=4*SS)
    c.circ(x,y,28,(255,210,60),w=5*SS)
def auto_tamponneuse(c,x,y,col,s=1.0,seed=0):
    c.shadow((x-90*s,y+30*s,x+90*s,y+60*s),80,8)
    c.d.rounded_rectangle(P(x-90*s,y-30*s,x+90*s,y+40*s),radius=int(30*s*SS),fill=col,outline=K,width=LW)
    c.d.rounded_rectangle(P(x-100*s,y+20*s,x+100*s,y+50*s),radius=int(14*s*SS),fill=(60,60,70),outline=K,width=4*SS)
    c.line([(x+40*s,y-30*s),(x+40*s,y-150*s)],K,5*SS); c.circ(x+40*s,y-150*s,8*s,(255,210,60),w=3*SS)
    person(c,x-20*s,y-70*s,0.7*s,seed)
def stand_barbe(c,x,y,s=1.0):
    c.rect(x-110*s,y-40*s,x+110*s,y+120*s,(255,250,235),r=10,w=5*SS)
    for i in range(5): c.poly([(x-110*s+i*44*s,y-40*s),(x-66*s+i*44*s,y-40*s),(x-88*s+i*44*s,y-100*s)],(255,110,160) if i%2==0 else (255,255,255),w=4*SS)
    c.text(x,y+20*s,"BARBE",30*s,fill=(220,60,120),stroke=0); c.text(x,y+60*s,"À PAPA",30*s,fill=(220,60,120),stroke=0)
    c.line([(x+140*s,y+120*s),(x+140*s,y-10*s)],(240,230,210),8*SS); c.circ(x+140*s,y-50*s,50*s,(255,170,210),w=4*SS)
    c.circ(x+125*s,y-65*s,18*s,(255,210,230),w=0)
def guirlande(c,y,x0=0,x1=1080,seed=2):
    r=random.Random(seed); pts=[(x,y+18*math.sin((x-x0)/(x1-x0)*math.pi*3)) for x in range(x0,x1+1,60)]
    c.line(pts,K,4*SS)
    for (px,py) in pts[1:-1]: c.circ(px,py+14,13,r.choice([(255,210,60),(255,110,130),(90,175,255),(130,220,110)]),w=3*SS)
def billet(c,x,y,val="50",ang=0,s=1.0):
    c.rect(x-80*s,y-42*s,x+80*s,y+42*s,(150,215,150),r=8,w=4*SS); c.circ(x,y,26*s,(110,185,110),w=3*SS)
    c.text(x-52*s,y-20*s,val,22*s,fill=(30,90,40),stroke=0); c.text(x+52*s,y+22*s,val,22*s,fill=(30,90,40),stroke=0)
def coffre(c,x,y,s=1.0,open_=True):
    "Coffre-fort vu de face, porte ouverte à droite."
    c.shadow((x-260*s,y+230*s,x+260*s,y+290*s),110,16)
    c.rect(x-250*s,y-250*s,x+250*s,y+260*s,(120,130,150),r=30,w=LW)
    c.rect(x-215*s,y-215*s,x+215*s,y+225*s,(40,40,55),r=20,w=5*SS)
    for k in range(3): c.line([(x-215*s,y-80*s+k*130*s),(x+215*s,y-80*s+k*130*s)],(90,90,110),6*SS)
    if open_:
        c.poly([(x+250*s,y-250*s),(x+400*s,y-200*s),(x+400*s,y+210*s),(x+250*s,y+260*s)],(150,160,180))
        c.circ(x+325*s,y+5*s,60*s,(200,205,215),w=5*SS)
        for a in range(4): c.line([(x+325*s,y+5*s),(x+325*s+math.cos(a*math.pi/2)*75*s,y+5*s+math.sin(a*math.pi/2)*75*s)],K,7*SS)
def toile(c,x,y,r=90):
    for a in range(5):
        ang=math.pi/2*a/4; c.line([(x,y),(x+math.cos(ang)*r,y+math.sin(ang)*r)],(230,230,240),3*SS)
    for k in (0.35,0.65,0.95):
        pts=[(x+math.cos(math.pi/2*a/4)*r*k,y+math.sin(math.pi/2*a/4)*r*k) for a in range(5)]; c.line(pts,(230,230,240),3*SS)
def batiment_banque(c,x0,x1,top,base,plaque):
    c.shadow((x0,base-20,x1,base+40),100,14,shape='rect')
    c.poly([(x0-30,top+10),((x0+x1)/2,top-120),(x1+30,top+10)],(235,230,215))
    c.rect(x0-30,top,x1+30,top+60,(225,220,205),w=LW); c.text((x0+x1)/2,top+32,"BANQUE",54,fill=(40,60,130),stroke=0)
    c.rect(x0,top+60,x1,base,(245,240,225),w=LW)
    n=5; step=(x1-x0)/n
    for i in range(n):
        cx=x0+step*(i+0.5)
        if i==n//2: c.rect(cx-55,base-220,cx+55,base,(130,75,45),r=50,w=5*SS); continue
        c.rect(cx-24,top+90,cx+24,base-20,(255,255,250),r=6,w=5*SS)
        for k in (-10,0,10): c.line([(cx+k,top+100),(cx+k,base-30)],(215,210,195),3*SS)
    c.rect(x0-40,base-20,x1+40,base+10,(210,205,190),w=5*SS)
    panneau(c,(x0+x1)/2,base+80,plaque,34,col=(45,90,215))

# ---------- scènes Jour 3 ----------
def scene_fete3():
    c=Canvas(); sky(c,top=(255,150,90),bot=(255,220,160)); sun(c,880,430,70)
    hills(c,1250); grass(c,1290,seed=9)
    grande_roue(c,260,1300,210)
    stand_barbe(c,850,1270,1.0)
    for i,(x,y,col) in enumerate([(160,1620,(239,65,53)),(470,1700,(60,140,240)),(800,1600,(60,195,115)),(930,1800,(255,200,60))]): auto_tamponneuse(c,x,y,col,1.0,i+3)
    c.rect(250,975,830,1075,(220,60,50),r=24,w=6*SS); c.text(540,1027,"FÊTE FORAINE",62,stroke=0)
    save(c,'fete3.jpg')
def scene_fete_panne():
    c=Canvas(); sky(c,top=(255,150,90),bot=(255,220,160)); hills(c,1300); grass(c,1340,seed=9)
    grande_roue(c,540,1240,300,turn=math.pi/12)
    x,y=540+math.cos(-math.pi/2+math.pi/12*0)*300,1240-300
    # nacelle tout en haut avec un passager inquiet + bulle
    c.rect(500,930,580,990,(255,200,60),r=12,w=4*SS); person(c,540,925,0.6,11)
    c.rect(600,960,960,1040,(255,255,255),r=24,w=5*SS); c.poly([(610,1010),(570,1000),(612,1030)],(255,255,255),w=0)
    c.text(780,1002,"AU SECOURS !",42,fill=(220,60,50),stroke=0)
    c.rect(60,1580,460,1680,(255,248,230),r=16,w=6*SS); c.text(260,1630,"EN PANNE",58,fill=(220,60,50),stroke=0)
    c.line([(140,1680),(140,1860)],(130,75,45),10*SS); c.line([(380,1680),(380,1860)],(130,75,45),10*SS)
    save(c,'fete_panne.jpg')
def scene_budget3a():
    c=Canvas(); ledger(c,"CAISSE",[("Reste d'hier","1 500 EUROS",(40,40,60)),(f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(1500+HAB*10)} EUROS"),y0=1060)
    coins(c,170,1830,5); coins(c,910,1830,6)
    save(c,'budget3a.jpg')
def scene_budget3b():
    tot=1500+HAB*10
    c=Canvas(); ledger(c,"DÉPENSES",[("Caisse",f"{fr(tot)} EUROS",(40,40,60)),("Bar PMU","- 1 500 EUROS",RED),("Épicerie","- 800 EUROS",RED),("Banque","- 1 500 EUROS",RED)],("RESTE",f"{fr(tot-3800)} EUROS"))
    save(c,'budget3b.jpg')
def scene_pmu_ok():
    c=Canvas(); facade(c,"BAR PMU",(220,240,215),[(30,120,60),(255,255,255)],"PATRON : RAPHAA234",sign_bg=(30,120,60),sign_fg=(255,255,220))
    c.rect(60,1230,1020,1440,(165,215,255),r=16,w=LW)
    # écran courses de chevaux + tables
    c.rect(600,1250,980,1420,(40,40,55),r=12,w=5*SS); c.rect(620,1270,960,1400,(110,190,90),r=6,w=3*SS)
    for k in range(3): c.line([(620,1300+k*35),(960,1300+k*35)],(255,255,255),3*SS)
    for k,col in enumerate([(239,65,53),(60,140,240),(255,200,60)]): c.circ(700+k*90,1300+k*35,14,col,w=3*SS)
    for tx in (160,380):
        c.rect(tx-60,1350,tx+60,1370,(130,75,45),r=6,w=4*SS); c.line([(tx,1370),(tx,1430)],K,6*SS)
        c.rect(tx-20,1310,tx+5,1350,(255,200,60),r=4,w=3*SS)
    panneau(c,880,1190,"1 500 EUROS",40,col=RED)
    save(c,'pmu_ok.jpg')
def scene_epicerie_ok():
    c=Canvas(); facade(c,"ÉPICERIE",(210,240,180),[(60,170,90),(255,255,255)],"ÉPICIER : ARTHUR_PFR47",sign_bg=(30,110,60),sign_fg=(255,255,220))
    c.rect(60,1230,1020,1440,(165,215,255),r=16,w=LW)
    for k,col in enumerate([(240,80,60),(255,200,60),(130,200,90),(240,140,50)]):
        x=150+k*250; c.circ(x,1390,36,col,w=4*SS); c.circ(x+50,1400,30,col,w=4*SS)
    panneau(c,540,1300,"RAYON PAIN : VIDE",40,w=520)
    panneau(c,900,1190,"800 EUROS",40,col=RED)
    save(c,'epicerie_ok.jpg')
def scene_banque():
    c=Canvas(); sky(c,h=1920); cloud(c,80,560,0.7); cloud(c,760,700,0.6); cobbles(c,1600)
    batiment_banque(c,160,920,1110,1600,"DIRECTEUR : _L_KCHR")
    panneau(c,820,1800,"1 500 EUROS",44,col=RED)
    save(c,'banque.jpg')
def scene_banque_vide():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,70),(90,95,130))
    c.glow(540,1350,420,(255,230,150),70)
    coffre(c,470,1420,1.1)
    # 3 pauvres billets + 1 pièce au fond
    billet(c,400,1600,"50",s=0.8); billet(c,540,1590,"100",s=0.8); billet(c,470,1540,"20",s=0.75); c.circ(610,1630,22,GOLD,w=4*SS)
    toile(c,198,1148,100)
    c.rect(170,990,910,1100,(255,200,60),r=24,w=6*SS); c.text(540,1045,"COFFRE : "+fr(1500+HAB*10-3800)+" EUROS",66,fill=(40,40,60),stroke=0)
    save(c,'banque_vide.jpg')
def scene_demandes3():
    c=Canvas(); c.grad(0,0,1080,1920,(78,170,245),(200,236,255))
    c.rect(50,1030,1030,1640,(255,248,230),r=24,w=LW)
    c.rect(200,990,880,1080,(45,90,215),r=20,w=6*SS); c.text(540,1035,"PROCHAINS CHANTIERS",44,stroke=0)
    rows=[("ÉCOLE","TESS.ZMP"),("HÔPITAL","DRE.SAINTLY"),("STADE DE FOOT","KAAL.PRS"),("SALLE DE MUSCU","PWLMATH")]
    for i,(b,p) in enumerate(rows):
        y=1160+i*112; c.line([(90,y+50),(990,y+50)],(220,210,190),3*SS)
        c.text(100,y,b,50,fill=(30,30,40),stroke=0,anchor='lm'); c.text(980,y,p,36,fill=(220,60,50),stroke=0,anchor='rm')
    save(c,'demandes3.jpg')
def scene_objectifs3():
    c=Canvas(); sky(c,top=(60,60,140),bot=(150,120,220),h=1920)
    r=random.Random(4)
    for _ in range(60): x,y=r.randint(0,1080),r.randint(650,1920); c.circ(x,y,r.choice([2,3,4]),(255,255,225),w=0)
    steps=[("200","FÊTE FORAINE ✓".replace(' ✓',' : OK'),(130,220,110)),(str(HAB),"AUJOURD'HUI",(150,150,170)),("1000","MAIRE D'UN JOUR",GOLD)]
    for i,(n,t,col) in enumerate(steps):
        y=1760-i*260; x0=80+i*40
        c.shadow((x0+10,y-70,1010,y+90),110,12,shape='rect',r=24)
        c.rect(x0,y-80,1000,y+80,(255,250,235),r=24,w=6*SS); c.rect(x0,y-80,x0+250,y+80,col,r=24,w=6*SS)
        c.text(x0+125,y,n,72 if len(n)<4 else 62,stroke=7); c.text((x0+250+1000)/2,y,t,52 if len(t)<13 else 42,fill=(40,40,60),stroke=0)
    c.text(540,1035,"OBJECTIFS",90,fill=GOLD,stroke=9)
    save(c,'objectifs3.jpg')

# ---------- plan vu du ciel (CUMULATIF : ajouter les nouveaux bâtiments ici) ----------
# (label, col0,row0,cols,rows, couleur, jour d'ouverture) ; coordonnées sur une grille centrée (0,0 = centre de la ville)
BATIMENTS=[
    ("MAIRIE",-2,-1,4,3,(250,234,200),1),
    ("COMMISSARIAT",3,-1,4,2,(150,190,255),2),
    ("BONBONS",4,3,2,1,(255,150,200),2),
    ("BOULANGERIE",-2,-5,2,2,(255,200,120),2),
    ("POMPIERS",0,-5,2,2,(240,90,80),2),
    ("FÊTE FORAINE",-7,-1,4,3,(255,170,90),3),
    ("BAR PMU",-7,3,2,2,(120,200,130),3),
    ("ÉPICERIE",-5,3,2,2,(190,230,150),3),
    ("BANQUE",3,-5,4,2,(235,230,215),3),
    ("ÉCOLE",-7,-5,4,2,(255,236,180),4),
    ("LAVERIE",-2,3,2,2,(200,225,255),4),
    ("PISCINE",1,3,2,1,(130,210,255),4),
    ("HÔTEL",-2,5,4,2,(250,220,170),5),
    ("KARTING",3,5,4,2,(170,170,180),5),
    ("CAFÉ",-7,5,2,2,(255,230,200),5),
    ("GARAGE",-5,5,2,2,(210,210,220),5),
    ("STADE",8,-1,5,3,(120,200,90),6),
    ("BAR À JEUX",8,3,2,2,(40,140,80),6),
    ("PÉPINIÈRE",10,3,2,2,(170,230,150),6),
    ("HÔPITAL",8,-5,4,2,(255,255,255),7),
    ("CONCESSION",8,5,4,2,(255,200,90),7),
    ("PARKING",3,1,2,1,(120,120,130),7),
    ("MUSCU",-11,-1,3,2,(239,120,100),8),
    ("SUPERMARCHÉ",-11,3,3,4,(255,240,140),8),
    ("AVOCAT",-11,-5,3,2,(200,180,240),8),
    ("SERRURIER",-2,-9,2,2,(250,215,120),9),
    ("GRAFFEUR",0,-9,3,2,(255,120,200),9),
    ("ROBES",3,-9,4,2,(255,210,225),9),
    ("PÂTISSERIE",-7,-9,2,2,(255,190,215),10),
    ("FLEURISTE",-5,-9,2,2,(170,230,160),10),
    ("GARE",8,-9,5,2,(240,225,190),10),
    ("SALLE DES FÊTES",-11,-9,3,2,(210,170,240),11),
    ("PHOTO",12,3,2,2,(200,205,225),11),
    ("VOYAGES",-2,-13,3,2,(150,215,240),12),
    ("RAILS",8,-11,5,1,(190,170,150),12),
    ("LABO",2,-13,3,2,(150,225,200),13),
    ("TRAIN",8,-12,3,1,(60,140,80),13),
    ("CORDONNIER",-5,-13,3,2,(200,150,100),14),
    ("RAILS",3,-11,5,1,(190,170,150),14),
    ("PHOTOCOPIE",-8,-13,3,2,(255,235,120),15),
    ("RAILS",-2,-11,5,1,(190,170,150),15),
    ("BIJOUTERIE",-11,-13,3,2,(210,180,240),16),
    ("HORLOGE",5,-13,2,2,(215,120,90),17),
    ("OBJETS TROUVÉS",-14,-13,3,2,(160,220,190),17),
    ("CELLULE",5,1,2,1,(150,155,170),18),
    ("DOUCHES",-14,-9,3,2,(190,225,250),18),
    ("VOTE",12,-5,3,2,(200,210,250),19),
    ("KARAOKÉ",-17,-13,3,2,(255,150,120),23),
    ("ESTRADE",-2,2,4,1,(200,140,90),24),
    ("CELLULE MAMIE",5,2,2,1,(255,180,210),24),
    ("SAPIN",-17,-9,2,2,(60,170,90),24),
    ("GARDERIE",-14,-5,3,2,(255,236,180),25),
    ("MARCHÉ NOËL",-14,-1,3,2,(200,80,70),25),
    ("PATINOIRE",-17,-5,3,2,(180,230,255),26),
    ("POSTE",-17,-1,3,2,(255,215,70),26),
    ("MANÈGE",12,-1,2,2,(255,170,200),27),
    ("MÉDECIN",12,-9,3,2,(235,250,240),28),
    ("BIBLIOTHÈQUE",12,-13,3,2,(190,150,110),29),
    ("MERCERIE",-17,3,3,2,(255,200,215),30),
    ("FORGE",-17,5,3,2,(120,110,110),31),
    ("BOUCHERIE",-14,3,3,2,(240,140,140),32),
    ("CHAUSSURES",12,3,3,2,(240,170,220),33),
    ("PHARMACIE",-14,5,3,2,(150,230,170),34),
    ("CHOCOLATERIE",12,5,3,2,(200,150,110),35),
    ("CINÉMA",-14,7,3,2,(170,130,210),36),
    ("PARLOIR",-17,7,3,2,(150,155,170),37),
    ("MUSÉE",12,7,3,2,(235,230,215),37),
    ("EXPERT ÉCRITURE",-14,9,3,2,(200,215,255),39),
    ("ÉCOLE",-17,9,3,2,(245,215,170),40),
    ("PISTE DE DANSE",12,9,3,2,(255,150,200),40),
    ("BANQUET",-14,11,3,2,(240,170,60),41),
    ("ARCHE FLEURS",12,11,3,2,(255,190,210),41),
]
def scene_plan():
    n=HAB; jour=int(os.environ.get('JOUR','99'))
    bats=[b for b in BATIMENTS if b[6]<=jour]
    # taille de cellule adaptée au nombre de maisons
    for cw in (52,48,44,40,36,32,28,24):
        C=(1080-40)//cw; R=(1920-950-20)//cw
        hc,hr=C//2,R//2
        road=lambda col,row: (col-hc)%5==4 or (row-hr)%4==3
        taken=set()
        for (_,c0,r0,w,h,_,_) in bats:
            for a in range(c0+hc,c0+hc+w):
                for b in range(r0+hr,r0+hr+h): taken.add((a,b))
        cells=[(a,b) for a in range(C) for b in range(R) if not road(a,b) and (a,b) not in taken]
        if len(cells)>=n+10: break
    rh=cw; x0=(1080-C*cw)/2; y0=950
    c=Canvas(); c.grad(0,0,1080,1920,(132,214,96),(110,196,84))
    cx=lambda col: x0+col*cw; cy=lambda row: y0+row*rh
    c.d.rectangle(P(x0-12,y0-12,x0+C*cw+12,y0+R*rh+12),fill=(150,205,110))
    for col in range(C):
        if (col-hc)%5==4:
            c.d.rectangle(P(cx(col),y0-12,cx(col)+cw,y0+R*rh+12),fill=(206,200,192))
            for yy in range(int(y0),int(y0+R*rh),40): c.d.rectangle(P(cx(col)+cw/2-2,yy,cx(col)+cw/2+2,yy+20),fill=(255,255,255))
    for row in range(R):
        if (row-hr)%4==3: c.d.rectangle(P(x0-12,cy(row),x0+C*cw+12,cy(row)+rh),fill=(206,200,192))
    cells.sort(key=lambda p:((p[0]-hc)**2+((p[1]-hr)*1.1)**2,p))
    rnd=random.Random(7); m=max(3,int(cw*0.1))
    for i,(a,b) in enumerate(cells):
        x,y=cx(a),cy(b)
        if i<n:
            wall=rnd.choice(ROOFS)
            c.shadow((x+8,y+10,x+cw-2,y+rh),70,4,shape='rect',r=6)
            c.d.rounded_rectangle(P(x+m,y+m,x+cw-m,y+rh-m),radius=6*SS,fill=wall,outline=K,width=3*SS)
            c.d.polygon([(v*SS) for v in (x+m,y+m,x+cw/2,y+rh/2,x+m,y+rh-m)],fill=dark(wall,0.8))
            c.d.polygon([(v*SS) for v in (x+cw-m,y+m,x+cw/2,y+rh/2,x+cw-m,y+rh-m)],fill=dark(wall,0.8))
            c.line([(x+m,y+m),(x+cw-m,y+rh-m)],K,2*SS); c.line([(x+cw-m,y+m),(x+m,y+rh-m)],K,2*SS)
        else:
            c.d.rounded_rectangle(P(x+m+2,y+m+2,x+cw-m-2,y+rh-m-2),radius=6*SS,outline=(110,170,80),width=3*SS)
    for (lab,c0,r0,w,h,col,j) in bats:
        x,y,X,Y=cx(c0+hc)+4,cy(r0+hr)+4,cx(c0+hc+w)-4,cy(r0+hr+h)-4
        c.shadow((x+6,y+8,X+6,Y+8),90,6,shape='rect',r=10)
        c.rect(x,y,X,Y,col,r=10,w=5*SS); c.rect(x+10,y+10,X-10,Y-10,light(col,0.35),r=6,w=3*SS)
        if lab=="MAIRIE": flag(c,(x+X)/2-20,(y+Y)/2+30,0.3)
        if lab=="FÊTE FORAINE":
            gx,gy=(x+X)/2,(y+Y)/2-10; c.circ(gx,gy,min(X-x,Y-y)*0.3,None,w=5*SS)
            for a in range(8): c.line([(gx,gy),(gx+math.cos(a*math.pi/4)*min(X-x,Y-y)*0.3,gy+math.sin(a*math.pi/4)*min(X-x,Y-y)*0.3)],K,2*SS)
        sz=min(28,int((X-x+6)/(max(1,len(lab))*0.62)))
        tw=len(lab)*sz*0.31+8
        new=(j==jour)
        c.rect((x+X)/2-tw,Y-30,(x+X)/2+tw,Y+4,(255,220,80) if new else (255,255,255),r=8,w=3*SS)
        c.text((x+X)/2,Y-13,lab,sz,fill=(30,30,40),stroke=0)
    save(c,'plan.jpg')

if __name__=='__main__':
    names=sys.argv[2:] or ['fete3','fete_panne','budget3a','budget3b','pmu_ok','epicerie_ok','banque','banque_vide','demandes3','objectifs3','plan']
    for n in names: globals()['scene_'+n](); print(n)
