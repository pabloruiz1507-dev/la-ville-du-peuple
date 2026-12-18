# Scènes ski Jour 19 (vote A @yns_mcd : télécabine depuis la vallée ; coussin rouge de Bitume dans la cabine d'essai : « je coupe le câble »)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
J19WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_h17 import *
from draw_ski_h17 import bitume, route, barriere, papier, GRIS, voiture, petit, wyeti, bas, bg, RED, BLUE, VIO, ORG, GRN, OR, NOIR, com_card
from draw_ski_j2 import tableau
from draw_ski_hist05 import bulldozer
from draw_ski_j16 import mamie_cab
import draw_ski as S
def pylone(c,x,ybas,h,s=1.0):
    c.poly([(x-50*s,ybas),(x+50*s,ybas),(x+14*s,ybas-h),(x-14*s,ybas-h)],(150,155,165),w=5*SS)
    for k in range(1,5):
        yy=ybas-h*k/5; c.line([(x-40*s+k*7*s,yy),(x+40*s-k*7*s,yy)],(90,90,100),int(4*SS))
    c.rect(x-70*s,ybas-h-20*s,x+70*s,ybas-h+10*s,(90,90,100),r=6,w=4*SS)
def cabine(c,x,y,s=1.0,col=None):
    col=col or RED
    c.line([(x,y-110*s),(x,y-50*s)],(60,60,70),int(6*SS))
    c.rect(x-60*s,y-50*s,x+60*s,y+90*s,col,r=int(18*s),w=5*SS)
    c.rect(x-42*s,y-30*s,x+42*s,y+20*s,(170,220,250),r=6,w=3*SS)
    for k in range(3): c.line([(x-50*s+k*50*s,y+30*s),(x-50*s+k*50*s,y+85*s)],W,int(3*SS))
def telecab(c,x0=120,y0=1800,x1=960,y1=1250,n=4):
    pylone(c,x0,y0+40,260,0.9); pylone(c,x1,y1+40,260,0.9)
    a=(x0,y0-220); b=(x1,y1-220)
    c.line([a,b],(40,40,45),int(5*SS))
    for k in range(1,n+1):
        t=k/(n+1); cabine(c,a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t+110*0.6,0.6)
def montee(c):
    c.poly([(0,1920),(0,1700),(1080,1150),(1080,1920)],(240,245,255),w=5*SS)
def scene_hook19():
    c=Canvas(); bg(c,True); montee(c); telecab(c)
    c.text(540,1060,"EN UNE MATINÉE !",110,fill=YEL,stroke=10); c.save('hook19.jpg')
def scene_comA19():
    c=Canvas(); bg(c,True); com_card(c,"@yns_mcd","A"); bas(c,"LA TÉLÉCABINE !",W,1620,70); c.save('comA19.jpg')
def scene_ciel19():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c); barriere(c,1750)
    c.line([(0,1250),(1080,1120)],(40,40,45),int(5*SS)); cabine(c,560,1250,0.8)
    c.text(540,1060,"NOUS, PAR LE CIEL !",96,fill=YEL,stroke=10); c.save('ciel19.jpg')
def scene_skieurs19():
    c=Canvas(); bg(c)
    tableau(c,"AUJOURD'HUI","49 SKIEURS",BLUE,"x 10 EUROS = 490 EUROS")
    for i in range(49):
        x=50+(i%12)*82; y=1450+(i//12)*85
        c.rect(x,y,x+74,y+64,(120,200,120),r=8,w=4*SS); c.text(x+37,y+32,"10",24,fill=W,stroke=3)
    c.save('skieurs19.jpg')
def scene_pylones19():
    c=Canvas(); bg(c,True); pylone(c,780,1880,520,1.3); wyeti(c,330,1560,1.0,bras_haut=True)
    c.text(540,1060,"COMME DES CURE-DENTS",76,fill=YEL,stroke=9); c.save('pylones19.jpg')
def scene_cable19():
    c=Canvas(); bg(c,True); c.line([(0,1500),(1080,1300)],(40,40,45),int(7*SS)); petit(c,540,1700,0.6,casque=True)
    c.rect(160,1110,920,1250,GRN,r=30,w=7*SS); c.text(540,1180,"1 KM = 900 EUROS",64,stroke=7)
    bas(c,"ENTRE SES DENTS !",W,1860,64); c.save('cable19.jpg')
def scene_cabines19():
    c=Canvas(); bg(c,True); S.mamie(c,170,1620)
    for i in range(4):
        cabine(c,400+i*170,1520,0.9); cabine(c,400+i*170,1790,0.9)
    c.text(540,1060,"8 CABINES DE PLAGE",84,fill=YEL,stroke=9); bas(c,"300 EUROS",GRN,1230,70); c.save('cabines19.jpg')
def scene_moteur19():
    c=Canvas(); bg(c,True); bulldozer(c,450,1700,1.6); mamie_cab(c,450,1700,1.6)
    c.line([(620,1500),(1080,1250)],(40,40,45),int(6*SS)); cabine(c,900,1420,0.6)
    for k in range(3): c.text(160+k*120,1400-k*60,"VROUM",44,fill=YEL,stroke=6)
    c.text(540,1060,"ÇA MARCHE !",130,fill=GRN,stroke=11); c.save('moteur19.jpg')
def scene_caisse1965():
    c=Canvas(); bg(c); tableau(c,"CAISSE DE LA STATION","1965 EUROS",GRN,"3165 - 1200 = 1965"); c.save('caisse1965.jpg')
def scene_dimanche19():
    c=Canvas(); S.sky(c,(120,130,150),(200,205,215)); S.montagnes(c,1150,True); S.sol(c,1350,True); route(c); barriere(c,1750)
    c.line([(0,1450),(1080,1200)],(40,40,45),int(5*SS))
    for k in range(3): cabine(c,220+k*320,1450-k*75+60,0.6)
    c.text(540,1060,"PAR-DESSUS",120,fill=YEL,stroke=10); bas(c,"SA BARRIÈRE !",W,1230,70); c.save('dimanche19.jpg')
def scene_essai19():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=1)
    c.text(540,1060,"MIDI : L'ESSAI",110,fill=YEL,stroke=10); bas(c,"ELLE MONTE TOUTE SEULE",W,1860,56); c.save('essai19.jpg')
def scene_porte19():
    c=Canvas(); bg(c,True); cabine(c,640,1640,2.4); S.mamie(c,190,1640)
    c.text(540,1060,"PERSONNE...",120,fill=YEL,stroke=10); c.save('porte19.jpg')
def scene_coussin19():
    c=Canvas(); c.grad(0,0,1080,1920,(60,55,70),(120,110,130))
    c.d.ellipse(P(160,1480,920,1820),fill=(200,50,60),outline=K,width=int(8*SS))
    c.rect(400,1530,680,1680,(250,248,235),r=8,w=5*SS); c.text(540,1605,"UN MOT...",44,fill=K,stroke=0)
    c.text(540,1060,"LE COUSSIN ROUGE",96,fill=YEL,stroke=10); bas(c,"DE M. BITUME",W,1250,70); c.save('coussin19.jpg')
def scene_mot19():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    papier(c,90,1110,900,720,[("LE CIEL AU-DESSUS",52,K),("DE MA ROUTE",52,K),("EST À MOI AUSSI.",52,K),("DIMANCHE,",56,RED),("JE COUPE LE CÂBLE.",56,RED),("B.",70,GRIS)])
    c.save('mot19.jpg')
def scene_j2():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=3)
    c.rect(240,1080,840,1430,W,r=30,w=7*SS); c.rect(240,1080,840,1190,(200,60,55),r=30,w=7*SS)
    c.text(540,1135,"DIMANCHE 20",56,stroke=5); c.text(540,1315,"J - 2",130,fill=(40,40,50),stroke=0)
    c.save('j2.jpg')
def scene_vote19():
    c=Canvas(); bg(c,True)
    c.text(540,1060,"PROTÉGER LE CÂBLE ?",76,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · GRAND YÉTI AU PYLÔNE",RED),("B · MAMIE DANS UNE CABINE",BLUE),("C · PIÈGE À COUSSIN",VIO)]):
        y=1170+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,46 if len(t)>22 else 56,stroke=7)
    c.save('vote19.jpg')
def scene_tague19():
    c=Canvas(); bg(c,True); montee(c); telecab(c,n=2)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI A PEUR DES TÉLÉCABINES",W,1330,48); c.save('tague19.jpg')
SC19={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in J19WANT: SC19[w]()
print('ok j19')
