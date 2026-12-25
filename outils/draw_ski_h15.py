# Scènes ski HISTOIRE 15 (Yvon répond au talkie, rendez-vous au sommet, madame Goudron, "chérie tu parles trop", badge doré)
import sys, os, math, random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
H15WANT=sys.argv[2:]; sys.argv=sys.argv[:2]
from draw_ski_j16 import *
from draw_ski_j16 import nuit, sol_n, talkie, petit, bulldozer, goudron, wyeti, demi, RED, BLUE, VIO, ORG, GRN, CHOC, bas, bg
import draw_ski as S
ROSE=(240,120,170); OR=(240,200,60)
def neige_n(c,y=1600):
    c.rect(0,y,1080,1920,(205,215,240),w=0); c.line([(0,y),(1080,y)],K,LW)
def gsapin(c,x,y,s=1.6): S.sapin(c,x,y,s,True)
def lanterne(c,x,y,s=1.0,on=True):
    if on: c.glow(x,y,200*s,(255,230,140),150)
    c.line([(x,y-90*s),(x,y-140*s)],K,int(6*SS))
    c.rect(x-45*s,y-90*s,x+45*s,y+70*s,(255,235,150) if on else (70,70,80),r=10,w=5*SS)
    c.rect(x-55*s,y-100*s,x+55*s,y-80*s,(60,60,70),r=6,w=4*SS); c.rect(x-55*s,y+60*s,x+55*s,y+80*s,(60,60,70),r=6,w=4*SS)
def sac(c,x,y,s=1.0):  # sac à main en forme de bulldozer
    c.rect(x-80*s,y-50*s,x+80*s,y+40*s,(250,200,40),r=int(14*s),w=5*SS)
    c.rect(x-30*s,y-100*s,x+40*s,y-50*s,(250,200,40),r=8,w=5*SS); c.rect(x-18*s,y-90*s,x+28*s,y-62*s,(170,220,250),r=4,w=3*SS)
    c.rect(x-95*s,y+40*s,x+95*s,y+75*s,(60,60,70),r=int(16*s),w=4*SS)
    c.d.arc(P(x-60*s,y-170*s,x+60*s,y-40*s),200,340,fill=K,width=int(6*SS))
def madame(c,x,y,s=1.0,capuche=False,sac_on=True):
    # manteau rose (y = pieds)
    c.poly([(x-170*s,y),(x+170*s,y),(x+95*s,y-420*s),(x-95*s,y-420*s)],ROSE)
    c.line([(x,y-410*s),(x,y-10*s)],(200,80,130),int(5*SS))
    for k in range(3): c.circ(x+18*s,y-340*s+k*100*s,10*s,(250,230,240),w=2*SS)
    hy=y-500*s
    if capuche:
        c.circ(x,hy,115*s,ROSE); c.circ(x,hy+15*s,70*s,(30,30,40),w=0)
        c.circ(x-25*s,hy+5*s,9*s,W,w=0); c.circ(x+25*s,hy+5*s,9*s,W,w=0)
    else:
        for (dx,dy) in ((-80,-40),(-55,-90),(0,-110),(55,-90),(80,-40)): c.circ(x+dx*s,hy+dy*s,42*s,(160,90,50),w=3*SS)
        c.circ(x,hy,85*s,(255,214,172))
        c.circ(x-30*s,hy-10*s,9*s,K,w=0); c.circ(x+30*s,hy-10*s,9*s,K,w=0)
        c.d.arc(P(x-30*s,hy+10*s,x+30*s,hy+45*s),10,170,fill=(200,40,60),width=int(6*SS))
        c.circ(x-50*s,hy+25*s,14*s,(255,170,170),w=0); c.circ(x+50*s,hy+25*s,14*s,(255,170,170),w=0)
    if sac_on: sac(c,x+200*s,y-150*s,0.8*s)
def badge(c,x,y,s=1.0):
    c.glow(x,y,170*s,(255,230,120),140)
    pts=[(x+math.cos(math.pi/2+k*math.pi/5)*(110 if k%2==0 else 55)*s, y-math.sin(math.pi/2+k*math.pi/5)*(110 if k%2==0 else 55)*s) for k in range(10)]
    c.poly(pts,OR); c.text(x,y+8*s,"?",int(70*s),fill=K,stroke=0)
def papier(c,x,y,s=1.0,ang=0):
    c.rect(x-150*s,y-200*s,x+150*s,y+200*s,(250,248,235),r=8,w=5*SS)
    for k,col in enumerate((RED,BLUE,GRN,ORG,VIO)):
        c.line([(x-110*s,y-130*s+k*60*s),(x+60*s+(k%2)*40*s,y-120*s+k*60*s)],col,int(9*SS))
    c.circ(x+80*s,y+130*s,45*s,None,w=5*SS); c.text(x+80*s,y+132*s,":)",int(40*s),fill=K,stroke=0)

def scene_hook15():
    c=Canvas(); nuit(c); neige_n(c,1650); talkie(c,540,1700,0.9)
    c.text(540,1080,"MINUIT PILE",120,fill=YEL,stroke=10); bas(c,"KRRR... KRRR...",W,1340,70); c.save('hook15.jpg')
def scene_voixgrave():
    c=Canvas(); nuit(c); neige_n(c,1650); wyeti(c,360,1900,0.9); talkie(c,760,1760,0.6)
    c.text(540,1080,"VOIX DE GOUDRON",96,fill=ORG,stroke=9); bas(c,"*VOIX TRÈS GRAVE*",W,1330,58); c.save('voixgrave.jpg')
def scene_reponse():
    c=Canvas(); nuit(c); neige_n(c,1650); talkie(c,540,1720,0.8)
    c.rect(90,1150,990,1360,W,r=40,w=7*SS); c.text(540,1215,"OUI, J'AI LES PAPIERS.",48,fill=K,stroke=0); c.text(540,1295,"ON SE RETROUVE OÙ ?",48,fill=K,stroke=0)
    c.text(540,1070,"MENSONGE !",100,fill=YEL,stroke=10); c.save('reponse.jpg')
def scene_sommet_rdv():
    c=Canvas(); nuit(c); S.montagnes(c,1250,True); neige_n(c,1700); gsapin(c,540,1680,2.0)
    c.text(540,1080,"AU SOMMET",120,fill=YEL,stroke=10); bas(c,"SOUS LE VIEUX SAPIN. VIENS SEUL.",W,1820,44); c.save('sommet_rdv.jpg')
def scene_trio():
    c=Canvas(); nuit(c); neige_n(c,1600); S.mamie(c,260,1650); wyeti(c,560,1900,0.75); petit(c,850,1900,0.7,casque=False,bras=True)
    c.text(540,1080,"SEUL ?",140,fill=YEL,stroke=11); bas(c,"PAS QUESTION !",W,1250,70); c.save('trio.jpg')
def scene_fauxpapiers():
    c=Canvas(); nuit(c); neige_n(c,1700); papier(c,400,1450,1.0); petit(c,820,1900,0.7,casque=False,bras=True)
    c.text(540,1080,"FAUX PAPIERS",110,fill=YEL,stroke=10); bas(c,"AUX CRAYONS DE COULEUR",W,1860,52); c.save('fauxpapiers.jpg')
def scene_lanterne():
    c=Canvas(); nuit(c); neige_n(c,1650); gsapin(c,250,1640,1.6); lanterne(c,720,1450,1.4)
    for k in range(4): c.text(150+k*240,1300+(k%2)*60,"~",80,fill=W,stroke=5)
    c.text(540,1080,"CLIC...",130,fill=YEL,stroke=10); c.save('lanterne.jpg')
def scene_silhouette():
    c=Canvas(); nuit(c); neige_n(c,1700); madame(c,470,1880,0.95,capuche=True)
    c.text(540,1080,"QUI EST-CE ?",120,fill=YEL,stroke=10); c.save('silhouette.jpg')
def scene_madame():
    c=Canvas(); nuit(c); neige_n(c,1700); c.glow(470,1350,330,(255,230,140),120); madame(c,470,1880,0.95)
    c.text(540,1080,"MADAME GOUDRON !",96,fill=ROSE,stroke=10); c.save('madame.jpg')
def scene_reponseA():
    c=Canvas(); bg(c,True)
    c.rect(70,1150,1010,1300,RED,r=30,w=7*SS); c.text(540,1225,"A · MADAME GOUDRON",58,stroke=7)
    c.text(540,1070,"BRAVO !",140,fill=YEL,stroke=11); bas(c,"VOUS AVIEZ DEVINÉ ?",W,1420,64); c.save('reponseA.jpg')
def scene_rire():
    c=Canvas(); nuit(c); neige_n(c,1700); madame(c,380,1880,0.85,sac_on=False); papier(c,830,1480,0.7)
    c.text(540,1080,"HA HA HA !",130,fill=YEL,stroke=11); c.save('rire.jpg')
def scene_chuchote():
    c=Canvas(); nuit(c); neige_n(c,1700); madame(c,540,1880,0.9)
    c.rect(70,1110,1010,1300,W,r=40,w=7*SS); c.text(540,1170,"JE NE VEUX PAS",52,fill=K,stroke=0); c.text(540,1245,"DE PARKING !",52,fill=RED,stroke=0)
    c.text(540,1040,"CHUT...",90,fill=YEL,stroke=9); c.save('chuchote.jpg')
def scene_chef():
    c=Canvas(); nuit(c)
    c.circ(540,1420,260,(30,30,40)); c.text(540,1430,"?",320,fill=YEL,stroke=12)
    c.text(540,1080,"LE VRAI CHEF",120,fill=YEL,stroke=10); bas(c,"BIEN PLUS PUISSANT...",W,1820,60); c.save('chef.jpg')
def scene_talkie15():
    c=Canvas(); nuit(c); neige_n(c,1700); talkie(c,540,1680,0.9)
    c.rect(70,1100,1010,1290,(30,30,40),r=40,w=7*SS); c.text(540,1195,"« CHÉRIE, TU PARLES TROP »",50,fill=RED,stroke=0)
    c.text(540,1040,"KRRR !",90,fill=YEL,stroke=9); c.save('talkie15.jpg')
def scene_eteinte():
    c=Canvas(); c.rect(0,0,1080,1920,(5,5,12),w=0); lanterne(c,540,1500,1.3,on=False)
    c.text(540,1100,"NOIR TOTAL",130,fill=W,stroke=10); bas(c,"ELLE A DISPARU !",YEL,1820,70); c.save('eteinte.jpg')
def scene_badge():
    c=Canvas(); nuit(c); neige_n(c,1600); badge(c,540,1500,1.5)
    for (x,y) in ((200,1700),(300,1800),(800,1720),(900,1830)): c.d.ellipse(P(x-30,y-15,x+30,y+15),fill=(170,180,210),outline=None)
    c.text(540,1080,"UN BADGE DORÉ",110,fill=OR,stroke=10); bas(c,"PLUS QUE 5 JOURS",W,1860,64); c.save('badge.jpg')
def scene_vote15():
    c=Canvas(); bg(c,True)
    c.text(540,1080,"QUI EST LE VRAI CHEF ?",62,fill=YEL,stroke=8)
    for i,(t,col) in enumerate([("A · LE MAIRE DE LA VALLÉE",RED),("B · GÉRARD",BLUE),("C · MAMIE",VIO)]):
        y=1190+i*170; c.rect(70,y,1010,y+140,col,r=30,w=7*SS); c.text(540,y+70,t,50,stroke=7)
    c.save('vote15.jpg')
def scene_tague15():
    c=Canvas(); nuit(c); neige_n(c,1650); lanterne(c,270,1500,0.9); madame(c,760,1900,0.6,capuche=True,sac_on=False)
    c.rect(130,1060,950,1240,RED,r=30,w=7*SS); c.text(540,1150,"TAGUE UN POTE",80,stroke=8)
    bas(c,"QUI FERAIT UN SUPER ESPION",W,1330,46); c.save('tague15.jpg')
SC15={k[6:]:v for k,v in globals().items() if k.startswith('scene_') and getattr(v,'__module__','')==__name__}
for w in H15WANT: SC15[w]()
print('ok h15')
