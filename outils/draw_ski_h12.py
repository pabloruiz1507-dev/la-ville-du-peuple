# Scènes ski Histoire 12 (clé du grand yéti, acte de propriété 1924, Goudron bonhomme de neige vole le papier)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H12WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j13 import *
from draw_ski_j13 import coffre, congere, comcard, caravane, gaufre, RED, BLUE, VIO, casserole, wyeti, buvette, sol_nuit, bas, grotte, goudron, bg, mur_bois, plancher, cave, SNOW2
from draw_ski_hist05 import papier
from draw_ski_hist06 import cle
from draw_ski_hist01 import nuit
from draw_ski_j11 import motoneige
import draw_ski as S
def bonhomme(c,x,y,s=1.0,oeil=False,goud=False):
    col=(245,248,255)
    c.circ(x,y-130*s,130*s,col,w=6*SS); c.circ(x,y-330*s,95*s,col,w=6*SS); c.circ(x,y-490*s,70*s,col,w=6*SS)
    if oeil:
        c.circ(x-25*s,y-500*s,22*s,W,w=4*SS); c.circ(x-25*s,y-500*s,10*s,K,w=0)
        c.circ(x+25*s,y-500*s,22*s,W,w=4*SS); c.circ(x+25*s,y-500*s,10*s,K,w=0)
    else:
        for xx in (-25,25): c.circ(x+xx*s,y-500*s,9*s,K,w=0)
    c.poly([(x,y-480*s),(x+70*s,y-470*s),(x,y-460*s)],(240,130,40),w=3*SS)
    if goud: c.rect(x-60*s,y-450*s,x+60*s,y-440*s,(40,40,40),w=0)  # moustache
    for k in range(3): c.circ(x,y-370*s+k*45*s,9*s,K,w=0)
    c.rect(x-60*s,y-600*s,x+60*s,y-555*s,(230,130,40),r=6,w=4*SS)  # casque orange
def lignes_mvt(c,x,y):
    for k in range(3): c.line([(x-160-k*30,y-60+k*60),(x-110-k*30,y-60+k*60)],W,8*SS)
def collier(c,x,y,s=1.0):
    c.d.arc(P(x-150*s,y-150*s,x+150*s,y+150*s),20,160,fill=(110,70,40),width=int(8*SS))
    for k in range(7):
        a=math.radians(25+k*21); px=x+150*s*math.cos(a); py=y+150*s*math.sin(a)
        c.d.ellipse(P(px-18*s,py-26*s,px+18*s,py+26*s),fill=(140,90,50),outline=K,width=3*SS)
def scene_hook12():
    c=Canvas(); nuit(c); sol_nuit(c,1450); grotte(c,800,1600,0.6)
    bonhomme(c,380,1850,1.0); lignes_mvt(c,380,1500)
    c.text(540,1090,"IL A BOUGÉ !",120,fill=YEL,stroke=10); c.save('hook12.jpg')
def scene_cherche():
    c=Canvas(); bg(c,True); caravane(c,300,1820,0.6); gaufre(c,800,1800,1.2)
    for i,(x,y) in enumerate([(200,1400),(560,1350),(880,1450)]): c.text(x,y,"?",130,fill=YEL,stroke=9)
    c.text(540,1100,"OÙ EST LA CLÉ ?",96,fill=YEL,stroke=9); bas(c,"ON CHERCHE PARTOUT",W,1880,60)
    c.save('cherche.jpg')
def scene_bonbon():
    c=Canvas(); bg(c,True); goudron(c,420,1850,0.6,lampe=False)
    c.circ(780,1500,50,(240,90,150),w=5*SS); c.poly([(730,1500),(680,1460),(680,1540)],(240,90,150),w=4*SS); c.poly([(830,1500),(880,1460),(880,1540)],(240,90,150),w=4*SS)
    c.text(540,1100,"GÉRARD : RIEN",96,fill=YEL,stroke=9); bas(c,"JUSTE UN VIEUX BONBON",W,1300,50)
    c.save('bonbon.jpg')
def scene_atchoum():
    c=Canvas(); cave(c); wyeti(c,540,1900,0.9)
    for k in range(10): a=k*math.pi/5; c.line([(540+80*math.cos(a),1450+80*math.sin(a)),(540+140*math.cos(a),1450+140*math.sin(a))],YEL,8*SS)
    c.text(540,1090,"ATCHOUM !",130,fill=YEL,stroke=10); c.save('atchoum.jpg')
def scene_collier():
    c=Canvas(); cave(c); collier(c,540,1350,1.6); cle(c,460,1650,1.6)
    c.text(540,1090,"UNE CLÉ !",130,fill=YEL,stroke=10); bas(c,"SUR UN COLLIER DE POMMES DE PIN",W,1880,40)
    c.save('collier.jpg')
def scene_clic():
    c=Canvas(); cave(c); coffre(c,540,1700,1.0); cle(c,560,1690,0.6)
    for k in range(10): a=k*math.pi/5; c.line([(540+230*math.cos(a),1600+120*math.sin(a)),(540+300*math.cos(a),1600+160*math.sin(a))],YEL,8*SS)
    c.text(540,1100,"CLIC !",150,fill=YEL,stroke=11); bas(c,"LE COFFRE S'OUVRE",W,1300,60)
    c.save('clic.jpg')
def scene_acte():
    c=Canvas(); c.grad(0,0,1080,1920,(60,40,40),(120,70,60))
    papier(c,110,1060,860,720,[("ACTE DE PROPRIÉTÉ",58,(200,60,55)),("LA MONTAGNE",76,K),("= FAMILLE YÉTI",66,K),("DEPUIS 1924",60,(60,60,140))])
    c.text(540,1860,"QUOI ?!",80,fill=YEL,stroke=9); c.save('acte.jpg')
def scene_pasparking():
    c=Canvas(); bg(c,True)
    c.rect(340,1300,740,1700,(40,90,200),r=40,w=8*SS); c.text(540,1500,"P",260,stroke=10)
    c.line([(320,1280),(760,1720)],RED,40*SS); c.line([(760,1280),(320,1720)],RED,40*SS)
    c.text(540,1100,"PAS DE PARKING !",96,fill=YEL,stroke=9); c.save('pasparking.jpg')
def scene_danse():
    c=Canvas(); cave(c); coffre(c,400,1800,0.8); S.mamie(c,400,1480); wyeti(c,840,1890,0.3,bras_haut=True)
    c.text(540,1100,"MAMIE DANSE !",110,fill=YEL,stroke=10); c.save('danse.jpg')
def scene_oeil():
    c=Canvas(); nuit(c); sol_nuit(c,1450); bonhomme(c,540,1880,1.0,oeil=True)
    c.text(540,1090,"IL BOUGE !!!",120,fill=YEL,stroke=10); c.save('oeil.jpg')
def scene_cetait():
    c=Canvas(); nuit(c); sol_nuit(c,1450); bonhomme(c,540,1880,1.0,oeil=True,goud=True)
    c.rect(110,1040,970,1240,RED,r=30,w=7*SS); c.text(540,1140,"C'ÉTAIT GOUDRON !",76,stroke=8)
    c.save('cetait.jpg')
def scene_fuite():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); S.montagnes(c,1150,True); congere(c,1400)
    motoneige(c,560,1800,1.1); bonhomme(c,480,1630,0.35,oeil=True,goud=True)
    papier(c,700,1330,200,140,[("ACTE",44,(200,60,55))])
    for k in range(4): c.line([(150,1600+k*50),(300,1600+k*50)],W,8*SS)
    c.text(540,1090,"IL VOLE LE PAPIER !",80,fill=YEL,stroke=9); c.save('fuite.jpg')
def scene_compteur12():
    c=Canvas(); bg(c,True)
    c.rect(190,1080,890,1460,NAVY,r=30,w=8*SS)
    c.text(540,1180,"SKIEURS",66,fill=YEL,stroke=0); c.text(540,1330,"49",170,fill=W,stroke=8)
    bas(c,"ET UN PAPIER À RÉCUPÉRER",YEL,1830,46); c.save('compteur12.jpg')
def scene_vote12():
    c=Canvas(); S.sky(c,(70,120,200),(170,205,240)); congere(c,1700); motoneige(c,780,1880,0.45)
    c.text(540,1080,"ON LE RATTRAPE COMMENT ?",58,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LA CATAPULTE",RED),("B · PETIT YÉTI EN LUGE",BLUE),("C · MAMIE CHASSE-NEIGE",VIO)]):
        y=1190+i*160
        c.rect(70,y,1010,y+135,col,r=30,w=7*SS); c.text(540,y+67,t,50,stroke=7)
    c.save('vote12.jpg')
def scene_tague12():
    c=Canvas(); nuit(c); sol_nuit(c,1450); bonhomme(c,540,1880,0.8,oeil=True)
    c.rect(130,1040,950,1220,RED,r=30,w=7*SS); c.text(540,1130,"TAGUE UN POTE",80,stroke=8)
    c.save('tague12.jpg')
SC12={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H12WANT: SC12[w]()
print('ok h12')
