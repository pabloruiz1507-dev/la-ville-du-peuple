# Scènes ski HISTOIRE 7 (le petit yéti au volant, papa yéti pousse, Thibau tient les phares, talkie de Goudron).
# usage: python3 draw_ski_hist07.py DOSSIER/scenes/ scene...
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H7WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_hist06 import *
from draw_ski_j8 import buvette
GOLD=(255,214,60)
def bulldo_nuit(c,x=520,y=1650,s=1.2,phares=True):
    if phares: c.poly([(x+200*s,y-40*s),(1080,y-330*s),(1080,y+120*s)],(255,250,190))
    bulldozer(c,x,y,s)
def petit_cab(c,x,y,s):  # petit yéti dans la cabine du bulldozer (x,y = bulldozer)
    wyeti(c,x-50*s,y-150*s,0.18*s)
def scene_hook7():
    c=Canvas(); nuit(c); sol(c,1700,True); bulldo_nuit(c,500,1640,1.5)
    c.circ(425,1400,40,(30,30,40),w=0)
    c.text(540,1120,"LE CONDUCTEUR",84,fill=YEL,stroke=9); c.text(540,1830,"DÉMASQUÉ !",90,fill=W,stroke=9)
    c.save('hook7.jpg')
def scene_cachette7():
    c=Canvas(); interieur(c)
    c.rect(0,1050,1080,1250,(60,40,25),w=0)
    S.mamie(c,330,1500)
    for x in (640,700): c.circ(x,1440,16,W,w=3*SS); c.circ(x,1444,7,K,w=0)
    c.rect(0,1700,1080,1920,(60,40,25),w=0)
    bas(c,"CACHÉS DANS LA BUVETTE",YEL,1820,52)
    c.save('cachette7.jpg')
def scene_volant():
    c=Canvas(); nuit(c); sol(c,1750,True); bulldo_nuit(c,520,1650,2.0)
    wyeti(c,430,1330,0.3)
    c.rect(140,1050,940,1170,(60,150,90),r=20,w=6*SS); c.text(540,1110,"LE PETIT YÉTI !",76,stroke=8)
    bas(c,"BRAVO BENJAMIN : C'ÉTAIT A",W,1850,48)
    c.save('volant.jpg')
def scene_pedales():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,55),(70,70,85))
    c.rect(150,1500,930,1920,(55,55,60),w=0)
    for x in (380,640): c.rect(x-60,1620,x+60,1700,(150,150,160),r=10,w=5*SS)
    wyeti(c,520,1250,0.55)
    c.line([(470,1460),(470,1560)],K,6*SS); c.line([(570,1460),(570,1560)],K,6*SS)
    c.text(540,1850,"TROP COURTES !",72,fill=YEL,stroke=9)
    c.text(860,1150,"?",160,fill=W,stroke=9)
    c.save('pedales.jpg')
def scene_pousse():
    c=Canvas(); nuit(c); sol(c,1700,True); bulldo_nuit(c,620,1640,1.3)
    wyeti(c,180,1440,0.75,bras_haut=False)
    c.text(250,1120,"VROUM",90,fill=YEL,stroke=9)
    bas(c,"PAPA YÉTI POUSSE",W)
    c.save('pousse.jpg')
def scene_sanscle():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,60),(80,40,110))
    for i,(t,col) in enumerate([("PAS DE CLÉ",(200,60,55)),("PAS DE MOTEUR",(200,60,55)),("JUSTE PAPA YÉTI",(60,150,90))]):
        y=1120+i*200; c.rect(110,y,970,y+150,col,r=30,w=7*SS); c.text(540,y+75,t,64,stroke=7)
    bas(c,"MYSTÈRE RÉSOLU",YEL,1820)
    c.save('sanscle.jpg')
def scene_lampes():
    c=Canvas(); nuit(c); sol(c,1700,True)
    bulldozer(c,380,1650,1.2)
    for y in (1450,1560): c.poly([(700,y),(1080,y-200),(1080,y+120)],(255,250,190))
    c.circ(640,1300,45,(250,215,180),w=5*SS); c.rect(590,1345,690,1560,(60,110,200),r=20,w=5*SS)
    for y in (1450,1560): c.rect(670,y-18,730,y+18,(60,60,70),r=6,w=3*SS)
    c.text(540,1120,"2 LAMPES DE POCHE",70,fill=YEL,stroke=9)
    bas(c,"TENUES PAR... THIBAU !",W,1850,56)
    c.save('lampes.jpg')
def scene_comthibau():
    c=Canvas(); bg(c,True); com7(c,"thibau_d2012","C'EST MOI QUI","L'AI AMENÉ ICI",(60,110,200),"MERCI THIBAU !")
    c.save('comthibau.jpg')
def scene_sommet():
    c=Canvas(); nuit(c)
    c.poly([(0,1920),(540,1150),(1080,1920)],(220,228,245))
    bulldo_nuit(c,540,1300,0.7)
    c.text(540,1080,"TOUT EN HAUT",76,fill=YEL,stroke=9)
    bas(c,"ABANDONNÉ PAR GOUDRON",W,1840,52)
    c.save('sommet.jpg')
def scene_descente():
    c=Canvas(); nuit(c); sol(c,1650,True)
    buvette(c,600,1700)
    bulldozer(c,330,1680,0.9); wyeti(c,120,1540,0.45); wyeti(c,300,1470,0.15)
    c.circ(500,1500,30,(250,215,180),w=4*SS); c.rect(470,1530,530,1640,(60,110,200),r=14,w=4*SS)
    c.text(540,1100,"À L'ABRI",96,fill=(120,230,140),stroke=9)
    bas(c,"DEVANT LA BUVETTE",W)
    c.save('descente.jpg')
def scene_reste2():
    c=Canvas(); hangar_fond(c)
    for x in (300,780): bulldozer(c,x,1600,0.95)
    c.rect(470,1450,610,1650,(90,90,100),r=10,w=4*SS); c.text(540,1550,"?",110,fill=W,stroke=6)
    c.text(540,1120,"PLUS QUE 2",100,fill=YEL,stroke=9)
    bas(c,"ET LUNDI APPROCHE...",W)
    c.save('reste2.jpg')
def scene_talkie():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,55),(70,70,85))
    c.rect(400,1250,680,1750,(40,40,45),r=30,w=6*SS); c.rect(440,1300,640,1450,(120,200,120),r=10,w=4*SS)
    c.rect(600,1050,630,1260,(40,40,45),r=8,w=4*SS)
    for k in range(4): c.line([(460,1500+k*45),(620,1500+k*45)],(90,90,95),6*SS)
    for k,(x,y) in enumerate([(200,1250),(860,1350),(230,1600)]): c.text(x,y,"KSSHH",50+k*8,fill=W,stroke=6)
    bas(c,"LE TALKIE GRÉSILLE",YEL)
    c.save('talkie.jpg')
def scene_planb():
    c=Canvas(); c.grad(0,0,1080,1920,(90,20,25),(40,10,15))
    c.rect(110,1100,970,1450,W,r=40,w=7*SS)
    c.text(540,1190,"M. GOUDRON :",54,fill=(60,60,80),stroke=0)
    c.text(540,1290,"DEMAIN,",64,fill=(200,60,55),stroke=5); c.text(540,1380,"ON PASSE AU PLAN B",56,fill=(200,60,55),stroke=5)
    c.text(540,1650,"PLAN B",150,fill=YEL,stroke=10)
    bas(c,"C'EST QUOI ?!",W)
    c.save('planb.jpg')
def scene_vote7():
    c=Canvas(); nuit(c); montagnes(c,1100,True); sol(c,1300,True)
    c.text(540,1100,"ON EN FAIT QUOI ?",74,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · EN DAMEUSE",(60,150,90)),("B · RENDU À GOUDRON",(150,80,210)),("C · CACHÉ SOUS LA NEIGE",(200,60,55))]):
        y=1210+i*190
        c.shadow((150,y+12,950,y+152),120,8,shape='rect',r=30)
        c.rect(110,y,970,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50 if len(t)<20 else 42,stroke=7)
    c.text(540,1830,"UNE LETTRE EN COMMENTAIRE",48,fill=W,stroke=6)
    c.save('vote7.jpg')
def scene_tague7():
    c=Canvas(); nuit(c); sol(c,1650,True); wyeti(c,540,1430,0.6)
    c.text(800,1250,"VROUM",70,fill=YEL,stroke=8)
    c.text(540,1100,"TAGUE UN POTE",80,fill=W,stroke=9)
    bas(c,"QUI FAIT VROUM AVEC LA BOUCHE",YEL,1850,44)
    c.save('tague7.jpg')
SC7={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
ALL={k[6:]:v for k,v in globals().items() if k.startswith('scene_')}
for w in H7WANT: (SC7.get(w) or ALL[w])()
print('ok hist07')
