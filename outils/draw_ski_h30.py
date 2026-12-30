# Scènes ski Histoire 30 (30/12 soir : pas de vote -> C, mamie tricote une barrière géante devant le parking souterrain ; 2h du matin le maire + Bitume + Goudron, ciseaux en or inutiles (laine anti-ciseaux) ; le maire trouve un fil qui dépasse et tire : la barrière se détricote. Vote Jour 32 : A grand yéti s'assoit sur le fil / B petit yéti fait un nœud géant / C porte blindée en acier)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H30WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j31 import *
from draw_ski_j31 import SC31, SC29, coffre, grotte, ruban, maire, taupe, tunnel, petit_lampe, eclairs, jour, nuit, bas, bg, petit, wyeti, RED, BLUE, VIO, ORG, GRN, GRIS, GOLD, SOMBRE
from draw_ski_j20 import pelote, aiguilles, LAINE
from draw_ski_h17 import bitume
from draw_ski_hist08 import goudron
from draw_ski_h18 import ciseaux
import draw_ski as S
def barriere(c,x0,y0,x1,y1,trou=0):
    # mur tricoté : rangs de laine colorés avec mailles en V ; trou = nb de rangs du bas déjà défaits
    h=60; n=int((y1-y0)/h)
    for k in range(n-trou):
        y=y0+k*h; col=LAINE[k%len(LAINE)]
        c.rect(x0,y,x1,y+h,col,r=0,w=3*SS)
        for x in range(int(x0)+20,int(x1)-20,60):
            c.line([(x,y+10),(x+20,y+h-10),(x+40,y+10)],K,int(3*SS))
def fil(c,pts,col=None): c.line(pts,K,int(18*SS)); c.line(pts,col or LAINE[0],int(11*SS))
def nuitgrotte(c):
    grotte(c); c.rect(-20,0,1100,1940,(0,0,0),r=0,w=0) if False else None
def scene_hook30():
    c=Canvas(); grotte(c); barriere(c,60,1150,1020,1900); c.text(540,1060,"UNE BARRIÈRE EN LAINE",82,fill=W,stroke=11)
    bas(c,"CONTRE UN PARKING GÉANT",YEL,1240,58) if False else None; c.save('hook30.jpg')
def scene_aiguilles30():
    c=Canvas(); nuit(c); S.mamie(c,540,1760); aiguilles(c,540,1350,2.6)
    c.text(540,1060,"DEUX SAPINS ENTIERS !",88,fill=W,stroke=11); c.save('aiguilles30.jpg')
def scene_pelote30():
    c=Canvas(); nuit(c); c.rect(-20,1700,1100,1940,(230,240,250),r=0,w=0); pelote(c,700,1560,300,LAINE[1]); wyeti(c,240,1820,0.55,bras_haut=True)
    c.text(540,1060,"GROSSE COMME LE CHALET",80,fill=W,stroke=11); c.save('pelote30.jpg')
def scene_tricot30():
    c=Canvas(); nuit(c); barriere(c,80,1450,1000,1900); S.mamie(c,160,1430); aiguilles(c,540,1300,1.8)
    c.text(540,1060,"TRICOT, TRICOT !",120,fill=YEL,stroke=11); bas(c,"PLUS VITE QU'UN BULLDOZER",W,1180,54); c.save('tricot30.jpg')
def scene_minuit30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920)
    c.rect(300,1350,780,1530,W,r=30,w=7*SS); c.text(540,1440,"10 MÈTRES !",80,fill=RED,stroke=0)
    c.text(540,1060,"MINUIT",170,fill=W,stroke=11); c.save('minuit30.jpg')
def scene_noeuds30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920)
    for x,y in ((220,1300),(820,1300),(540,1700)): c.circ(x,y,60,LAINE[2],w=6*SS); c.text(x,y,"x3",44,fill=K,stroke=0)
    c.text(540,1060,"MÊME PAS UN DINOSAURE",80,fill=YEL,stroke=11); c.save('noeuds30.jpg')
def scene_pancarte30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920); c.rect(150,1300,930,1620,W,r=30,w=8*SS)
    c.text(540,1380,"DÉFENSE D'ENTRER",64,fill=RED,stroke=0); c.text(540,1490,"PROPRIÉTÉ DU",50,fill=K,stroke=0); c.text(540,1560,"MONT ABONNÉ",56,fill=BLUE,stroke=0)
    petit(c,900,1900,0.3); c.text(540,1060,"UNE PANCARTE",128,fill=W,stroke=11); c.save('pancarte30.jpg')
def scene_skieurs30():
    c=Canvas(); bg(c,True); c.rect(100,1100,980,1330,W,r=40,w=7*SS); c.text(540,1170,"53 SKIEURS",90,fill=BLUE,stroke=0); c.text(540,1270,"TOUJOURS LÀ !",60,fill=GRN,stroke=0)
    c.rect(100,1400,980,1560,GOLD,r=40,w=7*SS); c.text(540,1480,"ON VEILLE ENSEMBLE !",52,fill=K,stroke=0); c.save('skieurs30.jpg')
def scene_lumiere30():
    c=Canvas(); tunnel(c); c.glow(540,1500,300,(255,250,220),170); c.circ(540,1500,90,(255,250,225),w=0)
    c.text(540,1060,"2 HEURES DU MATIN",100,fill=W,stroke=11); bas(c,"UNE LUMIÈRE ARRIVE...",YEL,1240,58); c.save('lumiere30.jpg')
def scene_trio30():
    c=Canvas(); tunnel(c); maire(c,540,1910,0.42,mechant=True,plans=False); bitume(c,880,1820,0.6); goudron(c,190,1900,0.42,lampe=True); ciseaux(c,330,1320,0.9)
    c.text(540,1060,"CISEAUX EN OR !",120,fill=GOLD,stroke=11); c.save('trio30.jpg')
def scene_clic30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920); ciseaux(c,380,1450,1.3,ouvert=False)
    c.text(540,1060,"CLIC ! RIEN.",140,fill=YEL,stroke=11); bas(c,"LAINE ANTI-CISEAUX",W,1760,64); c.save('clic30.jpg')
def scene_pousse30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920); bitume(c,260,1830,0.5); goudron(c,800,1900,0.4,lampe=False)
    c.text(540,1060,"ÇA NE BOUGE PAS !",116,fill=W,stroke=11); c.save('pousse30.jpg')
def scene_rigole30():
    c=Canvas(); nuit(c); S.mamie(c,540,1760)
    c.text(540,1060,"ON NE PASSE PAS !",120,fill=YEL,stroke=11); c.save('rigole30.jpg')
def scene_fil30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1820); fil(c,[(540,1820),(600,1880),(760,1900)]); c.d.ellipse(P(380,1700,900,1960),outline=RED,width=int(10*SS))
    c.circ(620,1900,40,None,w=8*SS) if False else None
    c.text(540,1060,"UN PETIT FIL...",130,fill=RED,stroke=11); c.save('fil30.jpg')
def scene_tire30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1760,trou=1); maire(c,830,1910,0.42,mechant=True,plans=False); fil(c,[(400,1760),(560,1830),(760,1780)])
    c.text(540,1060,"IL TIRE... DOUCEMENT",92,fill=W,stroke=11); c.save('tire30.jpg')
def scene_detricote30():
    c=Canvas(); grotte(c); barriere(c,40,1130,1040,1920,trou=6)
    for k in range(5): fil(c,[(80+k*200,1560),(140+k*200,1700),(60+k*200,1860)],LAINE[k%len(LAINE)])
    eclairs(c,540,1700,60,140,YEL); c.text(540,1060,"ELLE SE DÉTRICOTE !",100,fill=RED,stroke=11); c.save('detricote30.jpg')
def scene_compte30():
    c=Canvas(); grotte(c); ruban(c,1640); c.rect(170,1180,910,1480,W,r=40,w=8*SS); c.text(540,1270,"PLUS QUE",70,fill=K,stroke=0); c.text(540,1390,"22 HEURES",100,fill=RED,stroke=0)
    c.text(540,1060,"INAUGURATION",130,fill=W,stroke=11); bas(c,"CE SOIR À MINUIT",YEL,1820,64); c.save('compte30.jpg')
def scene_vote30():
    c=Canvas(); grotte(c); barriere(c,40,1700,1040,1920,trou=0)
    c.text(540,1060,"À MIDI, ON FAIT QUOI ?",68,fill=GOLD,stroke=10)
    for i,(t,col) in enumerate([("A · GRAND YÉTI SUR LE FIL",VIO),("B · UN NŒUD GÉANT",ORG),("C · PORTE BLINDÉE",BLUE)]):
        y=1130+i*165; c.rect(40,y,1040,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,52,stroke=7)
    c.save('vote30.jpg')
def scene_tague30():
    c=Canvas(); nuit(c); pelote(c,540,1800,140,LAINE[1])
    c.rect(80,1130,1000,1330,W,r=40,w=7*SS); c.text(540,1230,"COMMENTE A, B OU C",66,fill=K,stroke=0)
    c.rect(80,1380,1000,1500,GOLD,r=40,w=7*SS); c.text(540,1440,"TAGUE UN POTE !",66,fill=K,stroke=0); c.save('tague30.jpg')
SC30={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H30WANT: (SC30.get(w) or SC31.get(w) or SC29.get(w))()
print('ok h30')
