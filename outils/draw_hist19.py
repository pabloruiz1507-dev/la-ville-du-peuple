# Histoire 19 (09/12 soir, suite du Jour 20) : « le bureau secret ». Le maire suit la branche BANQUE du tunnel (traces 46) jusqu'à la porte
# ronde du coffre-fort, entrouverte : derrière, un BUREAU SECRET sous la banque. Plan de la ville (bâtiments entourés en rouge, mairie barrée),
# stylos bleus, papiers de bonbons roses, affiche « VOTEZ POUR MOI » tête découpée, chargeur 3 talkies (2 disparus).
# Le banquier arrive en pyjama avec une bougie : « jamais descendu ici ! » (sincère ou bon acteur ?). Le talkie : « Vous êtes dans mon bureau…
# Demain c'est l'élection, et demain cette ville sera à moi. » BLAM, porte du coffre fermée : maire + banquier enfermés, un seul sandwich.
# Vote : qui parle dans le talkie ? A le cordonnier / B Arsène / C le banquier ment.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist19.py SCENES_DIR/ [noms...]
# Réutilisables : porte_coffre(), bougie(), affiche_vote(), chargeur(), stylo_bleu(), papier_bonbon(), lampe_poche().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw2
from draw2 import *
from draw_ep02 import save, from_bg, person, RED, GREEN, GOLD
from draw_hist02 import tampon
from draw_jour04 import bulle
from draw_hist05 import bonbon
from draw_hist08 import banquier
OUTD=sys.argv[1]
import draw_hist14; draw_hist14.OUTD=OUTD
from draw_hist14 import tete_maire
import draw_hist17; draw_hist17.OUTD=OUTD
from draw_hist17 import sandwich, silhouette, traces_farine
import draw_hist18; draw_hist18.OUTD=OUTD
from draw_hist18 import pyjama_banquier
import draw_jour20; draw_jour20.OUTD=OUTD
from draw_jour20 import fond_tunnel, talkie
HAB=int(os.environ.get('HABITANTS','0'))
BLEU=(45,90,215); ROUGE=(220,60,50); OR=(240,200,60); ROSE=(255,110,160); JAUNE=(255,210,60); ACIER=(150,160,175); STYLO=(30,70,200)

# ---------- éléments ----------
def porte_coffre(c,x,y,r=330,ouverte=0.0):
    "Porte ronde de coffre-fort ; ouverte = 0 (fermée) à 1 (entrouverte, lumière)."
    c.circ(x,y,r+40,(70,75,85),w=LW)
    if ouverte>0:
        c.circ(x,y,r,(255,225,150),w=LW); c.glow(x,y,r*0.9,(255,240,180),160)
        dx=-r*0.55*ouverte
        c.d.ellipse(P(x-r+dx,y-r,x+r*0.35+dx,y+r),fill=ACIER,outline=K,width=LW)
        return
    c.circ(x,y,r,ACIER,w=LW); c.circ(x,y,r*0.75,(170,180,195),w=5*SS)
    for a in range(0,360,45):
        rr=r*0.88; c.circ(x+rr*math.cos(math.radians(a)),y+rr*math.sin(math.radians(a)),16,(110,115,125),w=3*SS)
    c.circ(x,y,70,(110,115,125),w=5*SS)
    for a in (0,120,240):
        c.line([(x,y),(x+150*math.cos(math.radians(a)),y+150*math.sin(math.radians(a)))],K,14*SS)
        c.circ(x+150*math.cos(math.radians(a)),y+150*math.sin(math.radians(a)),22,ROUGE,w=3*SS)
def lampe_poche(c,x,y,ang=-60,s=1.0):
    lay=Image.new('RGBA',c.img.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    a=math.radians(ang); L=900*s
    p1=(x+L*math.cos(a-0.25),y+L*math.sin(a-0.25)); p2=(x+L*math.cos(a+0.25),y+L*math.sin(a+0.25))
    d.polygon(P(x,y,*p1,*p2),fill=(255,240,160,110)); c.img.alpha_composite(lay); c.d=ImageDraw.Draw(c.img)
    c.rect(x-60*s,y-28*s,x+60*s,y+28*s,(220,60,50),r=10,w=4*SS)
def bougie(c,x,y,s=1.0):
    c.glow(x,y-80*s,180*s,(255,220,120),150)
    c.rect(x-22*s,y-60*s,x+22*s,y+60*s,(250,245,230),r=6,w=4*SS)
    c.d.ellipse(P(x-14*s,y-110*s,x+14*s,y-60*s),fill=(255,180,40),outline=K,width=int(3*SS))
def stylo_bleu(c,x,y,ang=20,s=1.0):
    a=math.radians(ang); dx,dy=160*s*math.cos(a),160*s*math.sin(a)
    c.line([(x-dx,y-dy),(x+dx,y+dy)],K,26*SS); c.line([(x-dx,y-dy),(x+dx,y+dy)],STYLO,18*SS)
    c.circ(x+dx,y+dy,9*s,(40,40,60),w=0)
def papier_bonbon(c,x,y,s=1.0,seed=0):
    r=random.Random(seed); pts=[]
    for k in range(8):
        a=k/8*2*math.pi; rr=r.uniform(28,50)*s; pts.append((x+rr*math.cos(a),y+rr*math.sin(a)))
    c.poly(pts,ROSE,w=3*SS)
def affiche_vote(c,x,y,s=1.0,trou=True):
    c.rect(x-200*s,y-290*s,x+200*s,y+290*s,(255,250,235),r=10,w=LW)
    c.rect(x-200*s,y-290*s,x+200*s,y-190*s,ROUGE,r=8,w=4*SS)
    c.text(x,y-240*s,"VOTEZ POUR MOI",int(46*s),stroke=4)
    if trou: c.circ(x,y-10*s,120*s,(25,20,18),w=5*SS)
    else: c.circ(x,y-10*s,120*s,(240,200,160),w=5*SS)
    c.text(x,y+200*s,"???",int(70*s),fill=BLEU,stroke=0)
def chargeur(c,x,y,plein=1,s=1.0):
    c.rect(x-300*s,y,x+300*s,y+120*s,(60,60,70),r=16,w=LW)
    for i in range(3):
        xx=x+(i-1)*190*s
        c.rect(xx-70*s,y-10*s,xx+70*s,y+30*s,(30,30,35),r=6,w=3*SS)
        c.circ(xx,y+80*s,12*s,(80,220,90) if i<plein else ROUGE,w=2*SS)
    talkie(c,x-190*s,y-60*s,0.75*s,ondes=False)

def fond_bureau(c):
    c.grad(0,0,1080,1920,(60,50,45),(30,25,22))
    c.rect(0,1600,1080,1920,(80,60,45),w=5*SS)
    c.glow(540,1100,300,(255,220,140),70)
def plan_mur(c,x0,y0,x1,y1,croix=True):
    c.rect(x0,y0,x1,y1,(240,230,200),r=8,w=LW)
    r=random.Random(4)
    for k in range(9):
        bx=r.uniform(x0+50,x1-110); by=r.uniform(y0+50,y1-110)
        c.rect(bx,by,bx+70,by+60,(200,190,170),r=4,w=3*SS)
        c.d.ellipse(P(bx-20,by-20,bx+90,by+80),outline=ROUGE,width=int(6*SS))
    mx,my=(x0+x1)/2,(y0+y1)/2
    c.rect(mx-70,my-60,mx+70,my+60,(120,160,230),r=6,w=4*SS); c.text(mx,my,"MAIRIE",30,fill=K,stroke=0)
    if croix:
        c.line([(mx-120,my-110),(mx+120,my+110)],ROUGE,26*SS); c.line([(mx+120,my-110),(mx-120,my+110)],ROUGE,26*SS)

# ---------- scènes ----------
def scene_tunnel_banque():
    c=Canvas(); fond_tunnel(c)
    c.rect(330,1080,750,1190,(255,248,230),r=16,w=LW); c.text(540,1135,"BANQUE",70,fill=(40,150,70),stroke=0)
    c.poly([(500,1210),(580,1210),(540,1280)],JAUNE,w=4*SS)
    traces_farine(c,4,280,1880,150,-70,0.8)
    c.text(540,1780,"JE LES SUIS…",90,fill=JAUNE,stroke=8)
    save(c,'tunnel_banque.jpg')
def scene_titre19():
    c=Canvas(); c.grad(0,0,1080,1920,(30,30,70),(80,60,120))
    porte_coffre(c,540,1520,280,0.6)
    c.text(540,980,"HISTOIRE 19",96,fill=JAUNE,stroke=9); c.text(540,1080,"LE BUREAU SECRET",66,stroke=6)
    save(c,'titre19.jpg')
def scene_lampe_tunnel():
    c=Canvas(); fond_tunnel(c,False)
    lampe_poche(c,300,1750,-65)
    sandwich(c,820,1800,0.9)
    c.text(540,1050,"MINUIT",110,fill=(255,255,255),stroke=9)
    save(c,'lampe_tunnel.jpg')
def scene_traces_46():
    c=Canvas(); fond_tunnel(c)
    traces_farine(c,5,180,1880,170,-90,1.0)
    c.rect(720,1060,1000,1220,(255,248,230),r=20,w=LW); c.text(860,1140,"46",120,fill=ROUGE,stroke=0)
    save(c,'traces_46.jpg')
def scene_porte_coffre():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,50),(20,20,28))
    porte_coffre(c,540,1450,360,0)
    tampon(c,540,1010,"LE COFFRE-FORT !",ROUGE,-4,72)
    save(c,'porte_coffre.jpg')
def scene_porte_grince():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,50),(20,20,28))
    porte_coffre(c,540,1450,360,0.8)
    c.text(540,1050,"GRIIIINC…",110,fill=JAUNE,stroke=9)
    save(c,'porte_grince.jpg')
def scene_bureau_secret():
    c=Canvas(); fond_bureau(c)
    plan_mur(c,120,1000,620,1400,True)
    affiche_vote(c,840,1250,0.55)
    c.rect(150,1500,930,1580,(130,85,50),r=10,w=LW); c.rect(190,1580,230,1820,(100,65,40),w=4*SS); c.rect(850,1580,890,1820,(100,65,40),w=4*SS)
    chargeur(c,540,1420,1,0.6)
    c.text(540,1880,"UN BUREAU SECRET",80,fill=JAUNE,stroke=8)
    save(c,'bureau_secret.jpg')
def scene_plan_entoure():
    c=Canvas(); fond_bureau(c)
    plan_mur(c,80,980,1000,1700,False)
    c.text(540,1830,"TOUT EST ENTOURÉ…",80,fill=(255,255,255),stroke=8)
    save(c,'plan_entoure.jpg')
def scene_mairie_croix():
    c=from_bg(OUTD+'mairie.jpg')
    c.line([(140,1000),(940,1800)],ROUGE,60*SS); c.line([(940,1000),(140,1800)],ROUGE,60*SS)
    save(c,'mairie_croix.jpg')
def scene_table_objets():
    c=Canvas(); c.grad(0,0,1080,1920,(130,85,50),(100,65,40))
    for k in range(5): stylo_bleu(c,300,1150+k*55,15-k*6,0.9)
    for k in range(9): papier_bonbon(c,620+(k%3)*130,1120+(k//3)*120,1.0,k)
    bonbon(c,880,1600,ROSE,1.0)
    affiche_vote(c,330,1650,0.45)
    c.text(540,1000,"STYLOS BLEUS + BONBONS ROSES",48,fill=JAUNE,stroke=6)
    save(c,'table_objets.jpg')
def scene_affiche_decoupee():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,80),(150,60,110))
    affiche_vote(c,540,1430,1.35)
    c.text(540,1880,"LA TÊTE EST DÉCOUPÉE !",62,fill=JAUNE,stroke=7)
    save(c,'affiche_decoupee.jpg')
def scene_chargeur_talkies():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    chargeur(c,540,1500,1,1.3)
    c.text(540,1050,"3 TALKIES",100,fill=(255,255,255),stroke=9)
    c.text(540,1800,"2 ONT DISPARU",90,fill=ROUGE,stroke=8)
    save(c,'chargeur_talkies.jpg')
def scene_banquier_bougie():
    c=Canvas(); c.grad(0,0,1080,1920,(20,18,30),(45,35,40))
    pyjama_banquier(c,480,1350,2.6)
    bougie(c,850,1650,1.3)
    tampon(c,540,1020,"LE BANQUIER !",ROUGE,-5,80)
    save(c,'banquier_bougie.jpg')
def scene_banquier_question():
    c=Canvas(); c.grad(0,0,1080,1920,(20,18,30),(45,35,40))
    pyjama_banquier(c,480,1420,2.5); bougie(c,860,1720,1.0)
    c.rect(60,960,1020,1150,(255,255,255),r=24,w=5*SS)
    c.text(540,1020,"« QU'EST-CE QUE VOUS FAITES",46,fill=(40,40,60),stroke=0); c.text(540,1090,"DANS MON COFFRE ? »",56,fill=ROUGE,stroke=0)
    save(c,'banquier_question.jpg')
def scene_banquier_blanc():
    c=Canvas(); c.grad(0,0,1080,1920,(220,225,235),(170,175,190))
    pyjama_banquier(c,540,1400,2.6)
    lay=Image.new('RGBA',c.img.size,(255,255,255,0)); d=ImageDraw.Draw(lay)
    d.ellipse(P(540-200,1400-200,540+200,1400+200),fill=(255,255,255,150)); c.img.alpha_composite(lay); c.d=ImageDraw.Draw(c.img)
    c.text(540,1050,"« JAMAIS DESCENDU ICI ! »",58,fill=ROUGE,stroke=6)
    save(c,'banquier_blanc.jpg')
def scene_acteur():
    c=Canvas(); c.grad(0,0,1080,1920,(255,230,200),(245,190,150))
    pyjama_banquier(c,540,1400,2.5)
    for x in (200,880): c.text(x,1300,"?",150,fill=JAUNE,stroke=9)
    c.text(540,1050,"SINCÈRE…",90,fill=(255,255,255),stroke=8)
    c.text(540,1850,"OU BON ACTEUR ?",80,fill=ROUGE,stroke=8)
    save(c,'acteur.jpg')
def scene_talkie_voix19():
    c=Canvas(); c.grad(0,0,1080,1920,(20,10,30),(70,20,50))
    talkie(c,540,1580,1.4,ondes=True)
    c.rect(60,960,1020,1150,(255,255,255),r=24,w=5*SS)
    c.text(540,1020,"« VOUS ÊTES",58,fill=(40,40,60),stroke=0); c.text(540,1090,"DANS MON BUREAU »",58,fill=ROUGE,stroke=0)
    save(c,'talkie_voix19.jpg')
def scene_ville_a_moi():
    c=Canvas(); c.grad(0,0,1080,1920,(30,5,15),(90,10,30))
    silhouette(c,540,1300,1.1,a=240)
    talkie(c,820,1700,0.8,ondes=True)
    c.text(540,1020,"DEMAIN : L'ÉLECTION",70,fill=JAUNE,stroke=8)
    c.text(540,1880,"« CETTE VILLE SERA À MOI »",52,fill=(255,255,255),stroke=6)
    save(c,'ville_a_moi.jpg')
def scene_blam():
    c=Canvas(); c.grad(0,0,1080,1920,(40,40,50),(20,20,28))
    porte_coffre(c,540,1450,380,0)
    c.text(540,1040,"BLAM !",160,fill=ROUGE,stroke=12)
    for k,x in enumerate((180,540,900)): c.text(x,1880,"CLIC",60,fill=JAUNE,stroke=6)
    save(c,'blam.jpg')
def scene_enfermes():
    c=Canvas(); c.grad(0,0,1080,1920,(5,5,8),(15,15,20))
    for x in (380,700):
        for dx in (-30,30): c.circ(x+dx,1350,22,(255,255,255),w=0); c.circ(x+dx,1352,9,K,w=0)
    sandwich(c,540,1650,1.1)
    c.text(540,1050,"ENFERMÉS !",120,fill=(255,255,255),stroke=9)
    c.text(540,1850,"UN SEUL SANDWICH",70,fill=JAUNE,stroke=7)
    save(c,'enfermes.jpg')
def scene_question19():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI PARLE DANS LE TALKIE ?",44,stroke=6)
    for i,nom in enumerate(["LE CORDONNIER","ARSÈNE","LE BANQUIER MENT"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,(255,255,255),r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,50,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,(255,248,230),r=24,w=LW); c.text(540,1665,"UNE LETTRE EN COMMENTAIRE",48,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=(255,255,255),stroke=6)
    save(c,'question19.jpg')
def scene_abonne():
    draw_jour20.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or ['tunnel_banque','titre19','lampe_tunnel','traces_46','porte_coffre','porte_grince','bureau_secret','plan_entoure',
                           'mairie_croix','table_objets','affiche_decoupee','chargeur_talkies','banquier_bougie','banquier_question','banquier_blanc',
                           'acteur','talkie_voix19','ville_a_moi','blam','enfermes','question19','abonne']
    for n in names: globals()['scene_'+n](); print(n)
