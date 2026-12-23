# Scènes ski Jour 24 (23/12 midi : aucun vote -> C concours de hurlement sur un TREMPLIN 400 € ; Gontran triche avec le haut-parleur de l'hélico, son vrai hurlement = « couic » ; le grand yéti gagne 10/10 ; Gontran : seule preuve = certificat ; à midi un AIGLE DORÉ tient le certificat dans son bec)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J24WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h22 import *
from draw_ski_h22 import gontran, helico, papier, vent, couronne, jour, patinoire, bulle, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, skieur, wyeti, maire, nuitsol, FURD
from draw_ski_j2 import tableau
import draw_ski as S
def tremplin(c,x0=80,y0=1900,x1=900,y1=1330,s=1.0):
    c.poly([(x0,y0),(x1,y1),(x1+120,y1),(x1+120,y0)],(250,252,255),w=6*SS)
    for k in range(6): c.line([(x0+80+k*140,y0),(x0+80+k*140,y0-(k+1)*80)],(150,100,60),int(12*SS))
    c.rect(x1-30,y1-30,x1+150,y1+10,(190,130,70),r=6,w=5*SS)
    c.line([(x0,y0),(x1,y1)],RED,int(10*SS))
def micro(c,x,y,s=1.0):
    c.line([(x,y),(x,y+300*s)],(60,60,70),int(12*SS)); c.line([(x-60*s,y+300*s),(x+60*s,y+300*s)],(60,60,70),int(12*SS))
    c.circ(x,y-30*s,45*s,(80,80,90),w=5*SS)
    for k in range(3): c.line([(x-35*s,y-45*s+k*16*s),(x+35*s,y-45*s+k*16*s)],(150,150,160),int(3*SS))
def ondes(c,x,y,n=4,col=W,dirn=1):
    for k in range(n): r=90+k*70; c.d.arc(P(x-r,y-r,x+r,y+r),-50 if dirn>0 else 130,50 if dirn>0 else 230,fill=col,width=int(9*SS))
def aigle(c,x,y,s=1.0,cert=True):
    for sx in (-1,1): c.poly([(x,y-20*s),(x+sx*330*s,y-200*s),(x+sx*300*s,y-120*s),(x+sx*360*s,y-90*s),(x+sx*260*s,y-20*s),(x+sx*120*s,y+40*s)],GOLD)
    c.d.ellipse(P(x-110*s,y-90*s,x+110*s,y+130*s),fill=GOLD,outline=K,width=int(6*SS))
    c.circ(x,y-130*s,70*s,(250,250,240),w=6*SS); c.circ(x+20*s,y-145*s,12*s,K,w=0)
    c.poly([(x+55*s,y-140*s),(x+120*s,y-115*s),(x+55*s,y-100*s)],ORG)
    couronne(c,x,y-215*s,0.35*s)
    if cert: papier(c,x+175*s,y-95*s,0.35*s,20)
    for dx in (-40,40): c.line([(x+dx*s,y+125*s),(x+dx*s,y+180*s)],ORG,int(9*SS))
def scene_hook24():
    c=Canvas(); jour(c); micro(c,540,1450,1.0); wyeti(c,230,1860,0.55); gontran(c,850,1860,0.55)
    c.text(540,1060,"LE PLUS VIEUX",120,fill=YEL,stroke=11); bas(c,"GARDE LA MONTAGNE",W,1250,62); c.save('hook24.jpg')
def scene_choixC24():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · CONCOURS",80,stroke=8); bas(c,"DE HURLEMENT !",W,1700,66); c.save('choixC24.jpg')
def scene_regle24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); wyeti(c,540,1880,0.75)
    c.rect(80,1080,1000,1330,W,r=36,w=7*SS); c.text(540,1160,"LE PLUS GRAVE",76,fill=BLUE,stroke=0); c.text(540,1260,"= LE PLUS VIEUX",70,fill=RED,stroke=0)
    c.save('regle24.jpg')
def scene_tremplin24():
    c=Canvas(); jour(c); tremplin(c); micro(c,960,1100,0.5)
    for k in range(25): random.seed(400+k); c.circ(random.randint(40,1040),random.randint(1100,1350),10,[RED,BLUE,YEL,GRN,VIO][k%5],w=0)
    c.rect(100,1060,700,1250,(30,80,190),r=24,w=7*SS); c.text(400,1120,"TREMPLIN",64,stroke=6); c.text(400,1200,"400 EUROS",60,fill=YEL,stroke=6)
    c.save('tremplin24.jpg')
def scene_gontran24():
    c=Canvas(); c.grad(0,0,1080,1920,(90,60,10),(220,170,60)); gontran(c,540,1760,0.9); ondes(c,760,1450,4,W,1); ondes(c,320,1450,4,W,-1)
    c.text(540,1060,"AOUUUUH !",150,fill=W,stroke=12); bas(c,"LA FORÊT TREMBLE",YEL,1250,62); c.save('gontran24.jpg')
def scene_fil24():
    c=Canvas(); jour(c); gontran(c,700,1860,0.7); S.mamie(c,220,1660)
    c.line([(700,1530),(560,1420),(420,1560),(330,1540)],GOLD,int(9*SS))
    c.text(540,1060,"UN FIL DORÉ ?",120,fill=GOLD,stroke=11); c.save('fil24.jpg')
def scene_hp24():
    c=Canvas(); nuitsol(c); helico(c,520,1560,1.0); c.rect(700,1380,900,1560,(60,60,70),r=20,w=6*SS); c.circ(800,1470,60,(30,30,35),w=4*SS)
    c.line([(690,1360),(910,1580)],RED,int(14*SS))
    c.text(540,1060,"CLIC !",170,fill=YEL,stroke=12); bas(c,"HAUT-PARLEUR ÉTEINT",W,1250,56); c.save('hp24.jpg')
def scene_couic24():
    c=Canvas(); c.grad(0,0,1080,1920,(250,200,220),(255,235,245)); gontran(c,540,1800,0.8)
    c.rect(560,1300,900,1420,W,r=30,w=6*SS); c.text(730,1360,"couic",64,fill=K,stroke=0)
    c.text(540,1060,"COUIC !",180,fill=VIO,stroke=12); bas(c,"UN HURLEMENT DE BÉBÉ",W,1250,56); c.save('couic24.jpg')
def scene_grand24():
    c=Canvas(); jour(c); tremplin(c,40,1900,760,1500); wyeti(c,830,1500,0.55)
    for k in range(3): c.circ(650-k*60,1250+k*40,18+k*6,(220,235,255),w=3*SS)
    c.text(540,1060,"IL RESPIRE...",130,fill=BLUE,stroke=11); c.save('grand24.jpg')
def scene_hurle24():
    c=Canvas(); c.grad(0,0,1080,1920,(60,90,160),(150,180,230)); S.chalet(c,620,1880,420,260)
    for k in range(4): S.sapin(c,90+k*150,1880,1.0,False)
    for k in range(45): random.seed(500+k); c.circ(random.randint(20,1060),random.randint(1300,1880),random.randint(10,20),W,w=2*SS)
    ondes(c,540,1500,5,YEL,1); ondes(c,540,1500,5,YEL,-1)
    c.text(540,1060,"AOOOOOUUUH !",120,fill=W,stroke=12); bas(c,"LES VITRES VIBRENT",YEL,1250,62); c.save('hurle24.jpg')
def scene_note24():
    c=Canvas(); bg(c,True); petit(c,540,1880,0.7,casque=False,bras=True)
    c.rect(220,1080,860,1360,W,r=30,w=8*SS); c.text(540,1220,"10 / 10",150,fill=GRN,stroke=0)
    bas(c,"LE GRAND YÉTI GAGNE !",YEL,1450,56); c.save('note24.jpg')
def scene_tape24():
    c=Canvas(); c.grad(0,0,1080,1920,(120,20,20),(220,80,60)); gontran(c,540,1780,0.8)
    for k in range(5): c.line([(330+k*100,1870),(300+k*110,1910)],W,int(8*SS))
    bulle(c,"« ÇA NE COMPTE PAS !","MON CERTIFICAT ! »"); c.save('tape24.jpg')
def scene_skieurs24():
    c=Canvas(); bg(c); tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"49 × 10 = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs24.jpg')
def scene_caisse24():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","2220 EUROS",GRN,"1730 + 490 = 2220")
    c.rect(140,1520,940,1720,W,r=30,w=7*SS); c.text(540,1580,"- TREMPLIN 400",54,fill=RED,stroke=0); c.text(540,1665,"RESTE 1820 EUROS",60,fill=GRN,stroke=0)
    c.save('caisse24.jpg')
def scene_aigle24():
    c=Canvas(); jour(c); tremplin(c,0,1920,700,1720); aigle(c,560,1500,1.15)
    c.text(540,1060,"MIDI PILE",140,fill=YEL,stroke=11); bas(c,"UN AIGLE DORÉ !",GOLD,1250,70); c.save('aigle24.jpg')
def scene_vote24():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); aigle(c,540,1840,0.45)
    c.text(540,1060,"COMMENT LE RÉCUPÉRER ?",68,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · LA CATAPULTE",RED),("B · PETIT YÉTI EN TÉLÉCABINE",BLUE),("C · ÉPOUVANTAIL DE MAMIE",VIO)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,42 if len(t)>22 else 54,stroke=7)
    c.save('vote24.jpg')
def scene_like24():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE CE SOIR",60,fill=K,stroke=0)
    c.circ(540,1620,170,RED,w=8*SS); c.text(540,1625,"LIKE",90,fill=W,stroke=6); c.save('like24.jpg')
def scene_tague24():
    c=Canvas(); c.grad(0,0,1080,1920,(250,200,220),(255,235,245)); gontran(c,540,1860,0.6)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI HURLE COMME UN BÉBÉ",VIO,1330,50); c.save('tague24.jpg')
SC24={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J24WANT: SC24[w]()
print('ok j24')
