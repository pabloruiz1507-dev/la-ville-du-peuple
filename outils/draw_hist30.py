# Histoire 30 (20/12 soir) : plan D = D comme DINDE. Une dinde géante (2 m) livrée à la mairie, « payée en bonbons roses »,
# bon de livraison stylo bleu « Plan D. D comme Dinde. Ne pas ouvrir avant Noël ». Elle respire, éternue, se lève sur des bottes 46,
# court au marché de Noël, achète des bonbons roses à Arsène, laisse tomber une plume + une MONTRE EN OR gravée « Pour le futur maire ».
# Caméra prison : cellule de Madame A VIDE, à sa place une petite dinde en laine rouge. Vote chef A banquier / B Madame A / C Arsène. Plus que 4 jours.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_hist30.py SCENES_DIR/ [noms...]
# Réutilisables : dinde(), camion_livraison(), livreur(), plume(), dinde_laine(), bon_livraison().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
from draw_hist15 import papier_note
from draw_jour16 import montre_or
from draw_jour25 import chalet_noel, marche_noel
from draw_hist27 import ecran_cam
from draw_jour28 import botte46
PLUME=(150,95,55); DINDE=(130,80,45)

def dinde(c,x,base,s=1.0,bottes=False,col=DINDE):
    "Dinde géante debout (costume) : queue en éventail, corps rond, cou, tête bleue, caroncule rouge."
    cols=[(190,120,60),(150,90,40),(230,170,80),(120,70,35)]
    for k in range(9):
        a=math.radians(200+k*17.5); r=330*s
        c.d.ellipse(P(x+math.cos(a)*r-70*s,base-520*s+math.sin(a)*r-120*s,x+math.cos(a)*r+70*s,base-520*s+math.sin(a)*r+120*s),fill=cols[k%4],outline=K,width=4*SS)
    c.d.ellipse(P(x-240*s,base-720*s,x+240*s,base-180*s),fill=col,outline=K,width=LW)
    for k in range(3): c.d.arc(P(x-180*s+k*20*s,base-600*s+k*60*s,x+60*s,base-300*s+k*40*s),100,200,fill=(90,55,30),width=int(5*SS))
    c.d.rounded_rectangle(P(x+120*s,base-900*s,x+210*s,base-560*s),radius=int(40*s*SS),fill=(120,170,230),outline=K,width=LW)
    c.circ(x+170*s,base-910*s,75*s,(120,170,230),w=LW)
    c.circ(x+195*s,base-930*s,16*s,BLANC,w=3*SS); c.circ(x+200*s,base-930*s,7*s,K,w=0)
    c.poly([(x+235*s,base-915*s),(x+300*s,base-895*s),(x+235*s,base-875*s)],(250,190,40),w=4*SS)
    c.d.ellipse(P(x+215*s,base-880*s,x+260*s,base-780*s),fill=(225,40,40),outline=K,width=3*SS)
    if bottes:
        for dx in (-90,90): botte46(c,x+dx*s-40*s,base,0.55*s,papier=False)
    else:
        for dx in (-90,90):
            c.line([(x+dx*s,base-200*s),(x+dx*s,base-20*s)],(240,170,50),int(14*SS))
            for e in (-40,0,40): c.line([(x+dx*s,base-20*s),(x+dx*s+e*s,base)],(240,170,50),int(10*SS))
def plume(c,x,y,s=1.0,ang=-30,col=PLUME):
    a=math.radians(ang); dx,dy=math.cos(a),math.sin(a)
    pts=[]
    for t in range(0,11):
        u=t/10; w=math.sin(u*math.pi)*45*s
        pts.append((x+dx*(u-0.5)*300*s-dy*w,y+dy*(u-0.5)*300*s+dx*w))
    for t in range(10,-1,-1):
        u=t/10; w=math.sin(u*math.pi)*45*s
        pts.append((x+dx*(u-0.5)*300*s+dy*w,y+dy*(u-0.5)*300*s-dx*w))
    c.poly(pts,col,w=4*SS); c.line([(x-dx*170*s,y-dy*170*s),(x+dx*150*s,y+dy*150*s)],K,int(4*SS))
def camion_livraison(c,x,base,s=1.0):
    c.shadow((x-420*s+16,base-420*s+16,x+420*s+16,base+16),100,12)
    c.rect(x-420*s,base-420*s,x+180*s,base-60*s,BLANC,r=14,w=LW)
    c.rect(x+180*s,base-300*s,x+420*s,base-60*s,ROUGE,r=20,w=LW)
    c.rect(x+230*s,base-270*s,x+380*s,base-170*s,(190,225,255),r=10,w=4*SS)
    c.text(x-120*s,base-300*s,"LIVRAISON",int(70*s),fill=ROUGE,stroke=0)
    c.text(x-120*s,base-200*s,"SPÉCIAL NOËL",int(46*s),fill=VERT,stroke=0)
    for xx in (x-280*s,x+280*s): c.circ(xx,base-50*s,70*s,(40,40,45),w=LW); c.circ(xx,base-50*s,28*s,(180,180,190),w=3*SS)
def livreur(c,x,y,s=1.0):
    person(c,x,y,s,seed=63)
    c.rect(x-70*s,y-120*s,x+70*s,y-70*s,ROUGE,r=10,w=3*SS); c.rect(x-10*s,y-85*s,x+110*s,y-65*s,ROUGE,r=6,w=3*SS)
def bon_livraison(c,x0,y0,x1,y1,lignes,size=50):
    papier_note(c,x0,y0,x1,y1,[""]); c.rect(x0,y0,x1,y0+80,ROUGE,r=6,w=4*SS)
    c.text((x0+x1)/2,y0+42,"BON DE LIVRAISON",40,fill=BLANC,stroke=0)
    for i,l in enumerate(lignes): c.text((x0+x1)/2,y0+150+i*size*1.4,l,size,fill=STYLO,stroke=0)
def dinde_laine(c,x,base,s=1.0): dinde(c,x,base,s,False,LAINE)
def soir(c):
    c.grad(0,0,1080,1920,(40,50,100),(110,90,150)); neige(c,30,3)
def soir_place(c):
    c=c; c.img.alpha_composite(Image.open(OUTD+'mairie.jpg').convert('RGBA').resize(c.img.size)); c.d=ImageDraw.Draw(c.img)
    ov=Image.new('RGBA',c.img.size,(20,20,70,110)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
def cartouche(c,t,col=ROUGE,size=54):
    c.rect(60,1740,1020,1860,CREME,r=22,w=LW); c.text(540,1800,t,size,fill=col,stroke=0)

# ---------- scènes ----------
def scene_dinde_hook():
    c=Canvas(); soir_place(c); dinde(c,620,1840,1.05)
    c.text(280,1080,"2 MÈTRES !",84,fill=JAUNE,stroke=8)
    save(c,'dinde_hook.jpg')
def scene_toit_vide():
    c=Canvas(); toit_mairie(c); neige(c,25,7)
    for k in range(6):
        x=120+k*150; y=1480-k*60
        c.d.ellipse(P(x-26,y-50,x+26,y+50),fill=(110,120,160),outline=K,width=4*SS)
    c.text(860,1080,"BANQUE →",64,fill=BLEU,stroke=6)
    cartouche(c,"PLUS PERSONNE. JUSTE DES 46")
    save(c,'toit_vide.jpg')
def scene_grille_posee():
    c=Canvas(); salle_mairie(c); cheminee(c,540,1800,0.9); grille_cheminee(c,370,1520,710,1800)
    tampon(c,540,1150,"PLAN C : FINI",ROUGE,-8,90)
    save(c,'grille_posee.jpg')
def scene_plan_d_quoi():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    c.text(540,1250,"D",460,fill=STYLO,stroke=14); c.text(540,1650,"COMME QUOI ?",90,fill=ROUGE,stroke=8)
    save(c,'plan_d_quoi.jpg')
def scene_docteur():
    c=Canvas(); salle_mairie(c); medecin(c,540,1350,2.2)
    bulle(c,120,970,960,1180,"D COMME DOCTEUR ?",60,tail=(540,1250))
    save(c,'docteur.jpg')
def scene_deguisement():
    c=Canvas(); salle_mairie(c)
    rnd=random.Random(5)
    banquier_pyjama(c,540,1450,1.8)
    for k in range(14): c.circ(rnd.uniform(420,660),rnd.uniform(1380,1700),rnd.uniform(12,28),SUIE,w=0)
    bulle(c,60,970,1020,1200,"D COMME\nDÉGUISEMENT !",56,tail=(540,1300))
    c.text(540,1880,"PERSONNE NE L'ÉCOUTE",50,fill=JAUNE,stroke=6)
    save(c,'deguisement.jpg')
def scene_camion():
    c=Canvas(); soir_place(c); camion_livraison(c,540,1850,1.0)
    c.rect(780,1000,1040,1090,(20,20,40),r=16,w=4*SS); c.text(910,1047,"19:00",54,fill=(255,80,80),stroke=0)
    save(c,'camion.jpg')
def scene_livreur():
    c=Canvas(); soir_place(c); livreur(c,250,1480,1.7); dinde(c,780,1860,0.75)
    bulle(c,60,970,1020,1240,"PAYÉE EN\nBONBONS ROSES.",58,tail=(260,1330))
    save(c,'livreur.jpg')
def scene_evidemment():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,225),(235,160,185))
    for k in range(9): bonbon(c,150+(k%3)*390,1150+(k//3)*250,ROSE,2.0)
    c.text(540,1830,"ÉVIDEMMENT.",100,fill=BLANC,stroke=9)
    save(c,'evidemment.jpg')
def scene_bon_livraison():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    bon_livraison(c,110,990,970,1800,["PLAN D.","D COMME DINDE.","","NE PAS OUVRIR","AVANT NOËL."],62)
    save(c,'bon_livraison.jpg')
def scene_oreille():
    c=Canvas(); salle_mairie(c); dinde(c,640,1880,1.1)
    tete_maire(c,190,1500,330,'worried')
    c.text(400,1060,"ELLE… RESPIRE.",80,fill=JAUNE,stroke=8)
    save(c,'oreille.jpg')
def scene_atchoum_dinde():
    c=Canvas(); salle_mairie(c); dinde(c,540,1880,1.1)
    for k in range(3): plume(c,250+k*280,1150+(k%2)*120,0.7,ang=-40+k*35)
    c.text(540,1000,"« ATCHOUM. »",120,fill=ROUGE,stroke=10)
    save(c,'atchoum_dinde.jpg')
def scene_menottes_dispute():
    c=Canvas(); salle_mairie(c)
    agent(c,190,1420,1.6,sleep=False); agent(c,890,1420,1.6,gendarme=True,sleep=False)
    menottes(c,540,1420,1.2)
    cartouche(c,"UNE SEULE PAIRE… ENCORE !")
    save(c,'menottes_dispute.jpg')
def scene_dinde_bottes():
    c=Canvas(); salle_mairie(c); dinde(c,600,1880,1.0,bottes=True)
    c.text(280,1060,"POINTURE",80,fill=JAUNE,stroke=8); c.text(280,1160,"46 !",100,fill=JAUNE,stroke=8)
    save(c,'dinde_bottes.jpg')
def scene_dinde_court():
    c=Canvas(); soir(c); marche_noel(c,1880)
    dinde(c,780,1700,0.7,bottes=True)
    for k in range(4): c.line([(330+k*30,1250+k*90),(520,1250+k*90)],BLANC,int(8*SS))
    plume(c,250,1500,0.5)
    c.text(540,1000,"VITE !!!",110,fill=JAUNE,stroke=9)
    save(c,'dinde_court.jpg')
def scene_chalet_arsene():
    c=Canvas(); soir(c)
    chalet_noel(c,330,1850,1.6,(170,110,60),"BONBONS",ROSE)
    arsene(c,330,1450,1.1); dinde(c,820,1860,0.75,bottes=True)
    bonbon(c,600,1400,ROSE,1.6)
    save(c,'chalet_arsene.jpg')
def scene_arsene_paie():
    c=Canvas(); soir(c); arsene(c,300,1480,1.9); coins(c,820,1780,5)
    bulle(c,60,970,1020,1240,"ELLE PAIE BIEN,\nMONSIEUR LE MAIRE.",54,tail=(300,1330))
    save(c,'arsene_paie.jpg')
def scene_plume_montre():
    c=Canvas(); soir(c); c.rect(0,1700,1080,1920,(245,248,255),w=4*SS)
    plume(c,300,1600,1.3,ang=-20); montre_or(c,760,1450,1.0)
    c.text(540,1020,"UNE MONTRE EN OR",70,fill=OR,stroke=8)
    save(c,'plume_montre.jpg')
def scene_grave():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.glow(540,1400,330,(255,230,120),140)
    c.circ(540,1400,300,(250,215,90),w=LW); c.circ(540,1400,250,(235,190,70),w=4*SS)
    c.text(540,1340,"POUR LE",70,fill=(110,70,20),stroke=0); c.text(540,1450,"FUTUR MAIRE",70,fill=(110,70,20),stroke=0)
    c.text(540,1000,"AU DOS, GRAVÉ :",64,fill=BLANC,stroke=7)
    save(c,'grave.jpg')
def scene_camera_allume():
    c=Canvas(); interieur_cellule(c); cellule_barreaux(c,60,1300,1020,1860)
    camera_surveillance(c,780,1180,1.4,ang=40)
    c.text(330,1080,"CLIC.",90,fill=JAUNE,stroke=8)
    save(c,'camera_allume.jpg')
def scene_cellule_vide():
    c=Canvas(); interieur_cellule(c)
    dinde_laine(c,540,1800,0.6); aiguilles(c,250,1760,0.9); pelote(c,850,1770,0.8,LAINE)
    cellule_barreaux(c,60,990,1020,1860)
    ecran_cam(c,"20:00","CAM PRISON — CELLULE MAMIE")
    c.rect(200,990,880,1090,CREME,r=20,w=LW); c.text(540,1040,"VIDE !",64,fill=ROUGE,stroke=0)
    save(c,'cellule_vide.jpg')
def scene_qui_dinde():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    dinde(c,540,1880,0.7,bottes=True)
    c.text(540,1020,"QUI EST DANS",80,fill=BLANC,stroke=8); c.text(540,1110,"LA DINDE ?",80,fill=JAUNE,stroke=8)
    save(c,'qui_dinde.jpg')
def scene_question30():
    J.scene_question31()
    os.replace(OUTD+'question31.jpg',OUTD+'question30.jpg')

if __name__=='__main__':
    J.OUTD=OUTD
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names):
        (globals().get('scene_'+n) or getattr(J,'scene_'+n))(); print(n)
