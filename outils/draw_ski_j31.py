# Scènes ski Jour 31 (30/12 midi : vote A @l_agridu01 -> COFFRE-FORT EN ACIER 400 EUROS pour la caisse (buvette), code secret de mamie ; la Taupe 3 sort du plancher, foreuse tordue en spaghetti (3/3, plus aucune Taupe) ; 53 skieurs, caisse 2970 ; à midi le petit yéti descend dans le trou : parking souterrain DÉJÀ FINI (milliers de places, ruban rouge), pancarte « inauguration demain minuit, signé le maire ». Vote Histoire 30 : A inonder avec l'eau de la patinoire / B canon à neige le remplit / C mamie tricote une barrière géante)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J31WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h29 import *
from draw_ski_h29 import grande_radio, glacon, yeux, SC29, radio, ecran, coupe, taupe, tunnel, petit_lampe, eclairs, vapeur, jour, nuit, bas, bg, petit, wyeti, buvette, tasse, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD, SOMBRE
from draw_ski_j17 import maire
import draw_ski as S
ACIER=(120,130,145)
def coffre(c,x,y,s=1.0,ouvert=False):  # y = bas
    c.rect(x-230*s,y-460*s,x+230*s,y,ACIER,r=int(30*s),w=8*SS)
    c.rect(x-190*s,y-420*s,x+190*s,y-40*s,(150,160,175),r=int(20*s),w=5*SS)
    c.circ(x,y-240*s,90*s,(80,85,95),w=6*SS)
    for a in range(0,360,30):
        r=math.radians(a); c.line([(x+math.cos(r)*60*s,y-240*s+math.sin(r)*60*s),(x+math.cos(r)*85*s,y-240*s+math.sin(r)*85*s)],W,int(4*SS))
    c.line([(x,y-240*s),(x+55*s,y-290*s)],RED,int(8*SS))
    for dy in (-380,-100): c.rect(x+150*s,y+dy*s-30*s,x+200*s,y+dy*s+30*s,GRIS,r=8,w=4*SS)
    c.text(x,y-380*s,"ACIER",int(48*s),fill=W,stroke=5)
def billet(c,x,y,s=1.0,a=0):
    c.rect(x-90*s,y-45*s,x+90*s,y+45*s,(130,200,120),r=int(10*s),w=4*SS); c.circ(x,y,26*s,(90,160,90),w=3*SS)
def piece(c,x,y,s=1.0): c.circ(x,y,30*s,GOLD,w=4*SS); c.text(x,y,"€" if False else "1",int(30*s),fill=K,stroke=0)
def foreuse_tordue(c,x,y,s=1.0):
    pts=[(x+i*30*s,y+math.sin(i*0.9)*60*s) for i in range(12)]
    c.line(pts,(220,225,235),int(40*SS*s)); c.line(pts,K,int(6*SS*s))
def grotte(c):
    c.grad(0,0,1080,1920,(70,70,80),(140,140,150))
    c.d.chord(P(-300,900,1380,2600),180,360,fill=(110,110,120),outline=K,width=int(8*SS))
    c.rect(-20,1500,1100,1940,(80,80,90),r=0,w=0)
    for k in range(9):
        x=60+k*125; c.line([(x,1520),(x-40+k*10,1900)],W,int(7*SS))
    for x in (180,540,900): c.glow(x,1250,120,(255,245,200),120); c.circ(x,1250,24,(255,250,220),w=3*SS)
def ruban(c,y=1640):
    c.rect(-20,y-30,1100,y+30,RED,r=0,w=5*SS)
    c.poly([(540,y),(430,y-90),(430,y+90)],RED,w=5*SS); c.poly([(540,y),(650,y-90),(650,y+90)],RED,w=5*SS); c.circ(540,y,38,(200,30,40),w=5*SS)
def scene_hook31():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); c.rect(-20,1560,1100,1940,(110,85,60),r=0,w=0)
    taupe(c,420,1900,0.6); c.rect(700,1300,1020,1540,GOLD,r=30,w=7*SS); c.text(860,1420,"CAISSE",50,fill=K,stroke=0)
    c.text(540,1060,"ELLE VISE NOTRE ARGENT",80,fill=RED,stroke=11); bas(c,"SOUS LA BUVETTE",W,1200,62); c.save('hook31.jpg')
def scene_coffre31():
    c=Canvas(); jour(c); coffre(c,600,1820,1.1); S.mamie(c,200,1700)
    c.text(540,1060,"LE PLUS GROS COFFRE",96,fill=W,stroke=11); bas(c,"UNE TONNE !",YEL,1180,72); c.save('coffre31.jpg')
def scene_porte31():
    c=Canvas(); jour(c); buvette(c,780,1720); wyeti(c,360,1880,0.6,bras_haut=True); coffre(c,360,1260+120,0.45)
    c.rect(560,1760,1020,1880,GOLD,r=30,w=6*SS); c.text(790,1820,"400 EUROS",60,fill=K,stroke=0)
    c.text(540,1060,"TOUT SEUL !",140,fill=W,stroke=11); c.save('porte31.jpg')
def scene_billets31():
    c=Canvas(); c.grad(0,0,1080,1920,(60,50,40),(110,90,70)); coffre(c,540,1900,1.2)
    for i in range(7): billet(c,200+i*110,1180+(i%3)*60,0.8)
    for i in range(5): piece(c,250+i*140,1350,1.0)
    c.text(540,1060,"CLAC, ON FERME !",112,fill=W,stroke=11); c.save('billets31.jpg')
def scene_code31():
    c=Canvas(); bg(c,True); S.mamie(c,300,1760); coffre(c,760,1840,0.7)
    c.rect(560,1150,1020,1300,W,r=30,w=6*SS); c.text(790,1225,"? ? ? ?",70,fill=K,stroke=0)
    c.text(540,1060,"CODE SECRET",130,fill=YEL,stroke=11); c.save('code31.jpg')
def scene_fend31():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); c.rect(-20,1500,1100,1940,(140,95,60),r=0,w=0)
    c.line([(100,1500),(300,1600),(420,1560),(560,1720),(720,1640),(980,1800)],K,int(18*SS)); coffre(c,820,1500,0.5)
    for x,y in ((200,1300),(540,1250),(880,1300)): c.text(x,y,"BIP",64,fill=RED,stroke=6)
    c.text(540,1060,"LE SOL SE FEND !",112,fill=W,stroke=11); c.save('fend31.jpg')
def scene_sort31():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); c.rect(-20,1700,1100,1940,(140,95,60),r=0,w=0)
    taupe(c,420,1880,0.85); eclairs(c,700,1550,60,140,W)
    c.text(540,1060,"LA TAUPE NUMÉRO 3",98,fill=RED,stroke=11); c.save('sort31.jpg')
def scene_crac31():
    c=Canvas(); c.grad(0,0,1080,1920,(60,20,20),(20,10,10)); taupe(c,260,1880,0.55); coffre(c,820,1880,0.8); eclairs(c,620,1640,70,170,YEL)
    c.text(540,1060,"CRAC !",200,fill=YEL,stroke=12); c.save('crac31.jpg')
def scene_spaghetti31():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); foreuse_tordue(c,200,1550,2.2); coffre(c,820,1880,0.6)
    c.text(540,1060,"COMME UN SPAGHETTI",90,fill=W,stroke=11); bas(c,"L'ACIER EST PLUS FORT !",GRN,1250,58); c.save('spaghetti31.jpg')
def scene_stop31():
    c=Canvas(); tunnel(c); taupe(c,420,1880,0.6); vapeur(c,500,1500,60); ecran(c,540,1250,0.45,"TAUPE 3/3")
    c.text(540,1060,"TROIS SUR TROIS !",108,fill=GRN,stroke=11); c.save('stop31.jpg')
def scene_trois31():
    c=Canvas(); c.grad(0,0,1080,1920,(110,180,240),(200,230,250)); S.montagnes(c,1250,True); c.rect(-20,1420,1100,1940,(90,70,50),r=0,w=0)
    for x,y in ((200,1700),(540,1860),(880,1700)): taupe(c,x-40,y,0.35)
    for x,y in ((200,1500),(540,1660),(880,1500)): c.text(x,y,"STOP",56,fill=RED,stroke=6)
    c.text(540,1060,"PLUS AUCUNE MACHINE",88,fill=W,stroke=11); c.save('trois31.jpg')
def scene_skieurs31():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"53 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"MERCI POUR LE VOTE !",52,fill=K,stroke=0); c.save('skieurs31.jpg')
def scene_caisse31():
    c=Canvas(); bg(c,True); coffre(c,540,1880,0.55); c.rect(130,1150,950,1330,GOLD,r=40,w=7*SS); c.text(540,1240,"CAISSE : 2970 EUROS",62,fill=K,stroke=0)
    c.text(540,1060,"LA CAISSE MONTE",112,fill=W,stroke=11); c.save('caisse31.jpg')
def scene_trou31():
    c=Canvas(); c.grad(0,0,1080,1920,(170,120,80),(120,80,50)); c.d.ellipse(P(240,1250,840,1960),fill=SOMBRE,outline=K,width=int(8*SS)); petit_lampe(c,540,1900,0.7)
    c.text(540,1060,"À MIDI...",150,fill=W,stroke=11); bas(c,"IL DESCEND DANS LE TROU",YEL,1200,56); c.save('trou31.jpg')
def scene_lumiere31():
    c=Canvas(); tunnel(c); c.glow(540,1500,360,(255,250,220),170); c.circ(540,1500,120,(255,250,225),w=0); petit_lampe(c,180,1920,0.5)
    c.text(540,1060,"UNE LUMIÈRE...",124,fill=W,stroke=11); c.save('lumiere31.jpg')
def scene_places31():
    c=Canvas(); grotte(c); ruban(c,1640)
    c.text(540,1060,"DES MILLIERS DE PLACES",80,fill=W,stroke=11); bas(c,"ET UN RUBAN ROUGE",RED,1820,64); c.save('places31.jpg')
def scene_pancarte31():
    c=Canvas(); grotte(c); c.rect(120,1150,960,1560,W,r=30,w=8*SS)
    c.text(540,1230,"INAUGURATION",70,fill=RED,stroke=0); c.text(540,1340,"DEMAIN MINUIT",62,fill=K,stroke=0); c.text(540,1460,"SIGNÉ : LE MAIRE",52,fill=BLUE,stroke=0)
    c.rect(520,1560,560,1900,(120,80,50),r=6,w=5*SS); c.text(540,1060,"UNE PANCARTE",128,fill=W,stroke=11); c.save('pancarte31.jpg')
def scene_fini31():
    c=Canvas(); grotte(c); ruban(c,1560); maire(c,800,1910,0.42,mechant=True,plans=False)
    c.text(540,1060,"DÉJÀ FINI !",150,fill=RED,stroke=11); bas(c,"LE PARKING SOUTERRAIN",W,1200,60); c.save('fini31.jpg')
def scene_vote31():
    c=Canvas(); grotte(c); ruban(c,1820)
    c.text(540,1060,"CE SOIR, ON FAIT QUOI ?",64,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · ON INONDE LE PARKING",VIO),("B · LE CANON À NEIGE",ORG),("C · BARRIÈRE TRICOTÉE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote31.jpg')
def scene_tague31():
    c=Canvas(); jour(c); coffre(c,540,1900,0.5)
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague31.jpg')
SC31={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J31WANT: (SC31.get(w) or SC29.get(w))()
print('ok j31')
