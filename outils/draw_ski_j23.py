# Scènes ski Jour 23 (22/12 midi : aucun vote -> C le petit yéti rappuie sur le bouton rouge -> marche arrière, bulldozer doré dans la patinoire PLOUF, acte sauvé ; 49 skieurs ; fosse de neige poudreuse 250 € ; enveloppe dorée à couronne « ce soir je viens chercher ma montagne. Signé : le vrai chef »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J23WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h21 import *
from draw_ski_h21 import gantc, bulle, pelle_bdore, bdore, piste, petit, bas, bg, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, skieur, wyeti, maire, tour_guet, coffre_glace, nuitsol
from draw_ski_j16 import patinoire
from draw_ski_j18 import splash
from draw_ski_j2 import tableau
from draw_ski_h12 import lignes_mvt
import draw_ski as S
def jour(c):
    c.grad(0,0,1080,1920,(110,180,240),(200,230,250)); S.montagnes(c,1250,True); S.sol(c,1450,True)
def couronne(c,x,y,s=1.0):
    c.poly([(x-110*s,y+50*s),(x-110*s,y-50*s),(x-55*s,y),(x,y-80*s),(x+55*s,y),(x+110*s,y-50*s),(x+110*s,y+50*s)],GOLD)
    for k,dx in enumerate((-55,0,55)): c.circ(x+dx*s,y+25*s,12*s,[RED,BLUE,GRN][k],w=2*SS)
def enveloppe(c,x,y,s=1.0):
    c.rect(x-260*s,y-170*s,x+260*s,y+170*s,GOLD,r=int(16*s),w=7*SS)
    c.line([(x-260*s,y-170*s),(x,y+20*s),(x+260*s,y-170*s)],K,int(6*SS))
    couronne(c,x,y+90*s,0.8*s)
def scene_hook23():
    c=Canvas(); nuitsol(c); c.circ(540,1620,240,RED,w=10*SS); c.circ(540,1620,160,(255,90,90),w=0)
    c.text(540,1620,"10",200,fill=W,stroke=10)
    c.text(540,1060,"10 SECONDES",120,fill=YEL,stroke=11); bas(c,"POUR SAUVER LA MONTAGNE",W,1250,52); c.save('hook23.jpg')
def scene_choixC23():
    c=Canvas(); bg(c,True); c.rect(100,1110,980,1300,W,r=40,w=7*SS); c.text(540,1205,"PAS DE VOTE",64,fill=(60,60,80),stroke=0)
    c.rect(120,1360,960,1580,VIO,r=40,w=7*SS); c.text(540,1470,"C · LE BOUTON",80,stroke=8); bas(c,"ROUGE, ENCORE !",W,1700,66); c.save('choixC23.jpg')
def scene_saute23():
    c=Canvas(); nuitsol(c); bdore(c,620,1780,1.5,bouton=True); petit(c,700,1560,0.6,casque=True,bras=True)
    c.text(540,1060,"CLIC !",200,fill=YEL,stroke=14); c.save('saute23.jpg')
def scene_arriere23():
    c=Canvas(); nuitsol(c); bdore(c,620,1700,1.3,bouton=True)
    for k in range(4): c.line([(860,1560+k*50),(1000,1560+k*50)],W,int(7*SS))
    c.text(540,1060,"MARCHE ARRIÈRE !",96,fill=YEL,stroke=10); bas(c,"BIP... BIP... BIP...",W,1250,62); c.save('arriere23.jpg')
def scene_mairecrie23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,70,20),(200,160,50)); c.rect(120,1330,960,1920,(40,30,30),r=30,w=7*SS)
    maire(c,540,2350,1.25,mechant=False,plans=False); gantc(c,830,1700,0.9,GOLD,halo=False)
    bulle(c,"« JE NE SAIS PAS","FAIRE LA MARCHE ARRIÈRE ! »"); c.save('mairecrie23.jpg')
def scene_descente23():
    c=Canvas(); jour(c); piste(c,1380); bdore(c,560,1720,1.0,bouton=True)
    for k in range(4): c.line([(330,1560+k*45),(420,1500+k*45)],W,int(7*SS))
    c.text(540,1060,"40 KM/H",150,fill=RED,stroke=12); bas(c,"À RECULONS !",W,1250,80); c.save('descente23.jpg')
def scene_plouf23():
    c=Canvas(); jour(c); patinoire(c,1700,470,170); splash(c,540,1680,1.3); bdore(c,540,1720,0.8,bouton=False)
    c.text(540,1060,"PLOUF !",210,fill=W,stroke=14); c.save('plouf23.jpg')
def scene_sauve23():
    c=Canvas(); jour(c); tour_guet(c,540,1900,0.95); coffre_glace(c,540,1395,0.62,acte_in=True)
    for k in range(30): random.seed(k); c.circ(random.randint(40,1040),random.randint(1320,1880),11,[RED,BLUE,YEL,GRN,VIO][k%5],w=0)
    c.rect(90,1060,990,1260,GRN,r=36,w=8*SS); c.text(540,1160,"ACTE SAUVÉ !",100,stroke=8); c.save('sauve23.jpg')
def scene_mouille23():
    c=Canvas(); c.grad(0,0,1080,1920,(150,200,240),(220,240,255)); maire(c,540,2350,1.25,mechant=False,plans=False)
    for k in range(9): random.seed(50+k); c.poly([(x:=random.randint(250,830),y:=random.randint(1450,1850)),(x+22,y),(x+11,y+45)],(200,235,255))
    for k in range(6): c.circ(300+k*95,1400+(k%2)*40,14,(120,180,240),w=2*SS)
    c.text(540,1060,"TOUT MOUILLÉ",120,fill=BLUE,stroke=11); bas(c,"GLAÇONS DANS LA MOUSTACHE",W,1250,48); c.save('mouille23.jpg')
def scene_skieurs23():
    c=Canvas(); bg(c); tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"UN SKIEUR EST PARTI...")
    for i in range(50):
        x=50+(i%12)*82; y=1450+(i//12)*85; col=(200,200,205) if i==49 else (120,200,120)
        c.rect(x,y,x+74,y+64,col,r=8,w=4*SS); c.text(x+37,y+32,"?" if i==49 else "10",24,fill=W,stroke=3)
    c.save('skieurs23.jpg')
def scene_caisse1980():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","1980 EUROS",GRN,"1490 + 490 = 1980"); c.save('caisse1980.jpg')
def scene_achat23():
    c=Canvas(); bg(c,True); tour_guet(c,760,1900,0.7)
    c.d.ellipse(P(80,1600,620,1880),fill=(250,252,255),outline=K,width=int(6*SS))
    for k in range(25): random.seed(200+k); c.circ(random.randint(130,570),random.randint(1630,1850),14,(225,235,250),w=0)
    c.rect(130,1070,950,1260,(30,80,190),r=24,w=7*SS); c.text(540,1130,"FOSSE DE POUDREUSE",56,stroke=6); c.text(540,1205,"250 EUROS",64,fill=YEL,stroke=6)
    c.save('achat23.jpg')
def scene_fosse23():
    c=Canvas(); bg(c,True); bdore(c,540,1560,1.0,bouton=True)
    c.rect(0,1560,1080,1920,(250,252,255),w=0)
    for k in range(40): random.seed(300+k); c.circ(random.randint(20,1060),random.randint(1550,1900),18,(225,235,250),w=0)
    c.text(540,1060,"JUSQU'AU TOIT !",110,fill=BLUE,stroke=10); bas(c,"RESTE 1730 EUROS",GRN,1250,70); c.save('fosse23.jpg')
def scene_enveloppe23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,70,20),(200,160,50)); S.mamie(c,250,1640); enveloppe(c,700,1620,0.8)
    c.text(540,1060,"MIDI PILE",140,fill=YEL,stroke=11); bas(c,"UNE ENVELOPPE DORÉE",W,1250,62); c.save('enveloppe23.jpg')
def scene_mot23():
    c=Canvas(); c.grad(0,0,1080,1920,(15,10,20),(60,45,20)); couronne(c,540,1680,1.8)
    c.rect(60,1060,1020,1330,W,r=30,w=7*SS); c.text(540,1120,"« CE SOIR, JE VIENS",54,fill=K,stroke=0); c.text(540,1195,"CHERCHER MA MONTAGNE »",54,fill=RED,stroke=0)
    c.text(540,1275,"SIGNÉ : LE VRAI CHEF",44,fill=(120,90,20),stroke=0); c.save('mot23.jpg')
def scene_vote23():
    c=Canvas(); c.grad(0,0,1080,1920,(90,30,30),(170,60,50)); couronne(c,540,1840,0.9)
    c.text(540,1060,"QUI EST LE VRAI CHEF ?",76,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · MONSIEUR BITUME",RED),("B · MADAME GOUDRON",BLUE),("C · UN COUSIN DU GRAND YÉTI",VIO)]):
        y=1170+i*170; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,44 if len(t)>22 else 54,stroke=7)
    c.save('vote23.jpg')
def scene_tague23():
    c=Canvas(); jour(c); patinoire(c,1720,470,170); bdore(c,540,1740,0.7,bouton=False)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI NE SAIT PAS RECULER",W,1330,52); c.save('tague23.jpg')
def scene_like23():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE CE SOIR",60,fill=K,stroke=0)
    c.circ(540,1620,170,RED,w=8*SS); c.text(540,1625,"LIKE",90,fill=W,stroke=6); c.save('like23.jpg')
SC23={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J23WANT: SC23[w]()
print('ok j23')
