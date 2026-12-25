# Scènes ski Jour 10 (catapulte à boules de neige, tir sur la buvette, chocolat dans le tunnel).
# usage: python3 draw_ski_j10.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J10WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j9 import *
from draw_ski_j9 import mur, seau, pelle, bas, ICE, ICE2
def catapulte(c,x,y,s=1.0,arme=True):
    # cadre de balançoire (A) + bras + pelle à pizza
    col=(200,60,55)
    for sx in (-1,1):
        c.line([(x+sx*170*s,y),(x+sx*60*s,y-260*s)],col,14*SS); c.line([(x+sx*60*s,y),(x+sx*170*s,y-260*s)],col,0) if False else None
    c.line([(x-170*s,y),(x-40*s,y-260*s)],col,14*SS); c.line([(x+170*s,y),(x+40*s,y-260*s)],col,14*SS)
    c.line([(x-60*s,y-260*s),(x+60*s,y-260*s)],col,14*SS)
    if arme: a=(x-260*s,y-40*s); b=(x+200*s,y-330*s)
    else: a=(x-200*s,y-360*s); b=(x+240*s,y-160*s)
    c.line([a,b],(150,100,60),18*SS)
    # pelle à pizza au bout
    c.d.ellipse(P(a[0]-70*s,a[1]-45*s,a[0]+70*s,a[1]+45*s),fill=(220,180,110),outline=K,width=5*SS)
    # élastiques
    for k in range(3): c.line([(x-20*s+k*20*s,y),(x-130*s+k*10*s,y-90*s)],(60,150,90),6*SS)
    c.circ(x,y-260*s,16*s,(80,80,90),w=4*SS)
def scene_hook10():
    c=Canvas(); bg(c,True); buvette(c,620,1700); catapulte(c,260,1700,0.9,arme=False)
    c.d.arc(P(150,1000,900,1700),200,330,fill=W,width=8*SS); c.circ(800,1300,45,W,w=5*SS)
    c.text(540,1080,"MAMIE TIRE...",84,fill=YEL,stroke=9)
    bas(c,"SUR LA BUVETTE ?!",W,1850,64)
    c.save('hook10.jpg')
def scene_comcup():
    c=Canvas(); nuit(c); com7(c,"cupdom._suisse","BOUCHONS-LA","DE CHOCOLAT CHAUD",(60,110,200),"BONNE IDÉE !")
    c.save('comcup.jpg')
def scene_chocidee():
    c=Canvas(); nuit(c)
    c.rect(150,1080,930,1280,NAVY,r=24,w=7*SS); c.text(540,1180,"CHOCOLAT QUI GÈLE",60,fill=YEL,stroke=0)
    c.d.ellipse(P(300,1400,780,1700),fill=(25,25,35)); c.d.ellipse(P(330,1430,750,1670),fill=(110,60,30))
    bas(c,"ON LE FAIT CE SOIR",W,1850,60)
    c.save('chocidee.jpg')
def scene_caisse1110():
    c=Canvas(); bg(c)
    tableau(c,"CAISSE DE LA STATION","1110 EUROS",(130,230,110),"620 + 49 SKIEURS x 10 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('caisse1110.jpg')
def scene_choixA10():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"PERSONNE N'A VOTÉ",66,fill=W,stroke=8)
    c.shadow((150,1222,950,1372),120,8,shape='rect',r=30); c.rect(110,1210,970,1360,(200,60,55),r=30,w=7*SS)
    c.text(540,1285,"A · LA CATAPULTE",64,stroke=7)
    c.rect(170,1460,910,1570,NAVY,r=20,w=6*SS); c.text(540,1515,"À BOULES DE NEIGE",54,fill=YEL,stroke=0)
    bas(c,"CHOIX D'YVON",YEL,1840,64)
    c.save('choixA10.jpg')
def scene_pieces10():
    c=Canvas(); bg(c,True); catapulte(c,540,1560,0.8)
    c.text(540,1100,"110 EUROS",100,fill=(130,230,110),stroke=9)
    for i,l in enumerate(["BALANÇOIRE : 50","ÉLASTIQUES DE VÉLO : 40","PELLE À PIZZA : 20"]):
        c.text(540,1650+i*72,l,48,fill=W,stroke=6)
    c.save('pieces10.jpg')
def scene_munitions():
    c=Canvas(); bg(c,True); mur(c,30,1050,1250,1640,trou=True)
    random.seed(10)
    for k in range(9): c.circ(380+random.randint(-260,260),1450+random.randint(-150,120),random.randint(24,40),W,w=4*SS)
    c.text(540,1090,"LES MUNITIONS ?",74,fill=YEL,stroke=9)
    bas(c,"GRATUITES : LE TROU EN CRACHE",W,1850,44)
    c.save('munitions.jpg')
def scene_mamiecata():
    c=Canvas(); bg(c,True); catapulte(c,600,1700,1.0)
    S.mamie(c,300,1560)
    c.text(540,1080,"3... 2... 1...",96,fill=YEL,stroke=9)
    bas(c,"FEU !",(255,90,80),1850,90)
    c.save('mamiecata.jpg')
def scene_tir():
    c=Canvas(); bg(c,True); buvette(c,600,1720); catapulte(c,200,1720,0.7,arme=False)
    c.d.arc(P(150,950,960,1800),190,320,fill=W,width=8*SS)
    c.circ(800,1380,48,W,w=5*SS)
    for k in range(8):
        a=k*math.pi/4; c.line([(800+60*math.cos(a),1380+60*math.sin(a)),(800+100*math.cos(a),1380+100*math.sin(a))],YEL,7*SS)
    c.text(540,1080,"TRÈS HAUT...",84,fill=YEL,stroke=9)
    bas(c,"SUR LE TOIT DE LA BUVETTE",W,1850,48)
    c.save('tir.jpg')
def scene_encore():
    c=Canvas(); bg(c,True); buvette(c,560,1720); S.mamie(c,300,1580)
    c.rect(120,1060,960,1260,W,r=40,w=7*SS); c.poly([(300,1255),(280,1340),(380,1258)],W,w=0)
    c.text(540,1160,"ENCORE !",110,fill=(200,60,55),stroke=6)
    bas(c,"LE TOIT TIENT BON",YEL,1850,64)
    c.save('encore.jpg')
def scene_caisse1000():
    c=Canvas(); bg(c)
    tableau(c,"IL RESTE","1000 EUROS",(130,230,110),"1110 - 110 = PILE 1000")
    c.save('caisse1000.jpg')
def scene_chocolat():
    c=Canvas(); nuit(c)
    c.d.ellipse(P(240,1450,840,1760),fill=(25,25,35))
    for k in range(5):
        x=200+k*170; c.rect(x-60,1150,x+60,1250,(150,150,160),r=10,w=5*SS); c.line([(x+60,1180),(x+130,1170)],K,8*SS)
        c.line([(x,1250),(540+(x-540)//3,1520)],(110,60,30),12*SS)
    c.text(540,1080,"CE SOIR 20 H",80,fill=YEL,stroke=9)
    bas(c,"10 CASSEROLES DANS LE TUNNEL",W,1850,44)
    c.save('chocolat.jpg')
def scene_vote10():
    c=Canvas(); sky(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1080,"DEMAIN ON CONSTRUIT ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · CABINE EN CADDIE",(200,60,55)),("B · HÔTEL IGLOO",(60,110,200)),("C · TON IDÉE",(150,80,210))]):
        y=1190+i*200
        c.shadow((150,y+12,950,y+162),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,52,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote10.jpg')
def scene_tague10():
    c=Canvas(); bg(c,True); catapulte(c,300,1700,0.7,arme=False); c.circ(900,1250,40,W,w=5*SS)
    c.rect(130,1060,950,1240,(200,60,55),r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI VISE TOUJOURS À CÔTÉ",W,1850,52)
    c.save('tague10.jpg')
SC10={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
print(sorted(SC10), J10WANT)
for w in J10WANT: SC10[w]()
print('ok j10')
