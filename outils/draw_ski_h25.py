# Scènes ski Histoire 25 (25/12 soir Noël : aucun vote -> C l'aigle doré : nid en haut du tremplin, couve les vraies clés, porte des bottes en or ; c'est l'aigle perdu de Gontran ; lettre du maire « 100 sardines en or » ; le maire arrive avec une grue géante pour emporter le tremplin)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H25WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j26 import *
from draw_ski_j26 import trousseau, buche, traineau, plume, gontran_noel, maire, wyeti, petit, jour, bas, bg, nuitsol, RED, BLUE, VIO, ORG, GRN, NOIR, GRIS, GOLD, couronne
from draw_ski_j24 import tremplin, aigle
import draw_ski as S
def nuit(c): c.grad(0,0,1080,1920,(20,25,60),(70,80,140)); [c.circ(random.Random(k).randint(40,1040),random.Random(k+99).randint(120,600),5,W,w=0) for k in range(30)]
def nid(c,x,y,s=1.0):
    c.d.chord(P(x-260*s,y-140*s,x+260*s,y+120*s),0,180,fill=(140,95,50),outline=K,width=int(6*SS))
    for k in range(9): c.line([(x-240*s+k*55*s,y-10*s),(x-200*s+k*55*s,y+70*s)],(100,65,30),int(6*SS))
def bottes(c,x,y,s=1.0):
    for dx in (-50,50):
        c.rect(x+dx*s-28*s,y-90*s,x+dx*s+28*s,y,GOLD,r=8,w=5*SS); c.rect(x+dx*s-28*s,y-25*s,x+dx*s+55*s,y+5*s,GOLD,r=10,w=5*SS)
def sardine(c,x,y,s=1.0,col=(160,180,200)):
    c.d.ellipse(P(x-80*s,y-25*s,x+60*s,y+25*s),fill=col,outline=K,width=int(4*SS)); c.poly([(x+55*s,y),(x+100*s,y-30*s),(x+100*s,y+30*s)],col,w=4*SS); c.circ(x-50*s,y-5*s,6*s,K,w=0)
def lettre(c,x,y,s=1.0):
    c.rect(x-300*s,y-200*s,x+300*s,y+200*s,(250,245,225),r=12,w=6*SS)
    for k in range(5): c.line([(x-240*s,y-120*s+k*55*s),(x+240*s,y-120*s+k*55*s)],(120,120,150),int(5*SS))
    c.circ(x+200*s,y+130*s,55*s,RED,w=5*SS); c.text(x+200*s,y+130*s,"M",50*s,fill=W,stroke=0)
def grue(c,x,y,s=1.0):
    c.rect(x-140*s,y-120*s,x+140*s,y,(230,180,30),r=14,w=6*SS)
    for k in (-90,90): c.circ(x+k*s,y,40*s,K,w=0)
    c.line([(x,y-120*s),(x-420*s,y-700*s)],(230,180,30),int(30*SS)); c.line([(x-420*s,y-700*s),(x-420*s,y-420*s)],K,int(5*SS))
    c.d.arc(P(x-470*s,y-440*s,x-370*s,y-340*s),0,200,fill=GRIS,width=int(14*SS))
def scene_hook25():
    c=Canvas(); nuit(c); tremplin(c,60,1900,780,1450); nid(c,880,1440,0.55); trousseau(c,880,1380,0.5)
    c.text(540,1060,"LE VOLEUR DES CLÉS",104,fill=GOLD,stroke=11); bas(c,"ENFIN TROUVÉ !",W,1250,70); c.save('hook25.jpg')
def scene_traces25():
    c=Canvas(); c.grad(0,0,1080,1920,(50,60,110),(150,170,210))
    for i in range(8): c.d.ellipse(P(380+(i%2)*120,1880-i*90-40,380+(i%2)*120+50,1880-i*90+40),fill=(90,90,110))
    plume(c,820,1500,1.2)
    c.text(540,1060,"ON SUIT",130,fill=W,stroke=11); bas(c,"LA PLUME DORÉE",GOLD,1250,64); c.save('traces25.jpg')
def scene_monte25():
    c=Canvas(); nuit(c); tremplin(c,60,1900,780,1350)
    for i in range(6): c.d.ellipse(P(160+i*110,1830-i*80,200+i*110,1870-i*80),fill=(90,90,110))
    c.text(880,1220,"?",160,fill=GOLD,stroke=10)
    c.text(540,1060,"EN HAUT DU TREMPLIN",86,fill=W,stroke=11); c.save('monte25.jpg')
def scene_nid25():
    c=Canvas(); nuit(c); nid(c,540,1700,1.6)
    for a in range(0,360,45): c.line([(540,1520),(540+math.cos(math.radians(a))*260,1520+math.sin(math.radians(a))*160)],GOLD,int(6*SS))
    c.text(540,1060,"UN NID GÉANT",120,fill=W,stroke=11); bas(c,"ÇA BRILLE...",GOLD,1250,70); c.save('nid25.jpg')
def scene_aigle25():
    c=Canvas(); nuit(c); nid(c,540,1830,1.5); trousseau(c,540,1740,0.9); aigle(c,540,1620,0.9,cert=False)
    c.text(540,1060,"L'AIGLE DORÉ !",120,fill=GOLD,stroke=11); bas(c,"ASSIS SUR LES CLÉS",W,1250,60); c.save('aigle25.jpg')
def scene_bottes25():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,90),(150,110,170)); bottes(c,540,1750,2.2)
    c.text(540,1060,"DES BOTTES EN OR",104,fill=GOLD,stroke=11); bas(c,"VOILÀ LES TRACES !",W,1250,60); c.save('bottes25.jpg')
def scene_mamie25():
    c=Canvas(); nuit(c); S.mamie(c,280,1650); buche(c,700,1800,0.8); aigle(c,820,1450,0.5,cert=False)
    c.text(540,1060,"UNE PART DE BÛCHE ?",96,fill=W,stroke=11); bas(c,"PAS UNE PLUME NE BOUGE",YEL,1250,52); c.save('mamie25.jpg')
def scene_petit25():
    c=Canvas(); nuit(c); petit(c,300,1850,0.5,casque=False,bras=True); sardine(c,560,1600,1.4); aigle(c,830,1450,0.5,cert=False)
    c.text(540,1060,"UNE SARDINE ?",120,fill=W,stroke=11); bas(c,"RIEN À FAIRE",RED,1250,64); c.save('petit25.jpg')
def scene_gontran25():
    c=Canvas(); nuit(c); gontran_noel(c,400,1900,0.6); aigle(c,780,1480,0.6,cert=False)
    c.text(540,1060,"GONTRAN APPROCHE...",96,fill=W,stroke=11); bas(c,"CÂLIN D'AILES !",GOLD,1250,64); c.save('gontran25.jpg')
def scene_larmes25():
    c=Canvas(); c.grad(0,0,1080,1920,(120,60,90),(220,150,170)); gontran_noel(c,540,1900,0.95)
    for dx in (-60,60): c.d.ellipse(P(540+dx-14,1330,540+dx+14,1380),fill=(150,200,255),outline=K)
    c.text(540,1060,"C'EST SON AIGLE !",110,fill=W,stroke=11); bas(c,"PERDU À SON ARRIVÉE",YEL,1250,56); c.save('larmes25.jpg')
def scene_rend25():
    c=Canvas(); jour(c) if False else nuit(c); S.mamie(c,260,1650); gontran_noel(c,760,1900,0.55); trousseau(c,520,1420,1.0)
    c.text(540,1060,"LES VRAIES CLÉS",110,fill=GOLD,stroke=11); bas(c,"CETTE FOIS ON LE CROIT",GRN,1250,52); c.save('rend25.jpg')
def scene_lettre25():
    c=Canvas(); nuit(c); nid(c,540,1850,1.5); lettre(c,540,1580,0.9)
    c.text(540,1060,"AU FOND DU NID...",110,fill=W,stroke=11); bas(c,"LE TAMPON DE LA MAIRIE",RED,1250,52); c.save('lettre25.jpg')
def scene_texte25():
    c=Canvas(); c.grad(0,0,1080,1920,(240,230,200),(210,195,160))
    c.rect(110,1110,970,1700,(250,245,225),r=20,w=7*SS)
    for i,t in enumerate(["CHER AIGLE,","LES CLÉS CE SOIR","= 100 SARDINES","EN OR !","SIGNÉ : LE MAIRE"]): c.text(540,1190+i*110,t,64,fill=(RED if i==4 else K),stroke=0)
    sardine(c,300,1800,1.0,GOLD); sardine(c,760,1800,1.0,GOLD); c.save('texte25.jpg')
def scene_grue25():
    c=Canvas(); nuit(c); grue(c,780,1880,1.0); maire(c,900,1700,0.45,mechant=True,plans=False)
    c.text(540,1060,"UNE GRUE GÉANTE !",110,fill=RED,stroke=11); c.save('grue25.jpg')
def scene_emporte25():
    c=Canvas(); nuit(c); tremplin(c,60,1900,600,1500); nid(c,680,1490,0.4); grue(c,1000,1880,0.9)
    c.text(540,1060,"TOUT LE TREMPLIN !",104,fill=RED,stroke=11); bas(c,"AVEC LE NID ET L'AIGLE",W,1250,52); c.save('emporte25.jpg')
def scene_vote25():
    c=Canvas(); c.grad(0,0,1080,1920,(40,60,110),(110,140,200)); grue(c,700,1900,0.45)
    c.text(540,1060,"COMMENT ARRÊTER LE MAIRE ?",54,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · L'AIGLE ATTAQUE",ORG),("B · FILET DE MAMIE",VIO),("C · LE GRAND YÉTI S'ASSOIT",BLUE)]):
        y=1150+i*165; c.rect(60,y,1020,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote25.jpg')
def scene_like25():
    c=Canvas(); bg(c,True); c.rect(100,1080,980,1300,W,r=40,w=7*SS); c.text(540,1150,"LE + LIKÉ",80,fill=RED,stroke=0); c.text(540,1240,"DÉCIDE LE JOUR 27",60,fill=K,stroke=0)
    c.rect(130,1420,950,1600,RED,r=30,w=7*SS); c.text(540,1510,"TAGUE UN POTE",80,stroke=8); bas(c,"QUI ADORE NOËL",VIO,1700,56); c.save('like25.jpg')
SC25={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H25WANT: SC25[w]()
print('ok h25')
