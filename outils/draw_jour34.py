# Jour 34 (23/12) : pas de commentaires → les traces de PIEDS NUS (une grande, une petite) mènent au CABINET DU MÉDECIN.
# Cette nuit, 2 patients masqués aux pieds bleus, payés en bonbons roses, « à demain docteur » ; ordonnance stylo bleu
# « Monsieur et Madame… » déchirée. Caisse 5 480 + 3 520 = 9 000. Construit : CHAUSSETTES GRATUITES 300, VEILLEUR DE NUIT 600,
# PHARMACIE 2 500 → RESTE 5 600 €. Pharmacienne : une dame a acheté du sirop pour deux, « demain soir mon chéri aura une
# couronne ». Banquier enrhumé depuis lundi ; Madame A tricote des chaussettes pointure 46. Midi : l'horloge sonne seule,
# INVITATION dorée collée avec un bonbon rose : « 24 décembre minuit, couronnement du nouveau maire, toute la ville invitée.
# Signé : M… et le Chef. » Vote : qui est le Chef ? A banquier / B Alphonse / C quelqu'un d'autre.
# usage: HABITANTS=N PYTHONPATH=outils python3 draw_jour34.py SCENES_DIR/ [noms...]
# Réutilisables : chaussette(), pharmacie(), pharmacienne(), sirop(), veilleur(), invitation_doree(), couronne().
import sys, os, math, random
from PIL import Image, ImageDraw
import draw_jour31 as J
from draw_jour31 import *
OUTD=sys.argv[1]
J.OUTD=OUTD
import draw_hist30 as H; H.OUTD=OUTD
from draw_hist30 import soir, soir_place
from draw_hist15 import papier_note
from draw_hist23 import enfant_pyjama
from draw_jour24 import sapin_noel, fauteuil_bascule
from draw_jour28 import cabinet_medecin, medecin, ordonnance
from draw_jour21 import arsene
from draw_jour18 import alphonse
from draw_jour17 import tour_horloge
from draw_hist26 import masque_tete
import draw_hist32 as H32; H32.OUTD=OUTD
from draw_hist32 import trace_pied_nu, stetho
import draw_jour33 as J33; J33.OUTD=OUTD
from draw_jour33 import neige_sol, silhouette_m
import draw_jour32 as J32; J32.OUTD=OUTD
from draw_jour32 import mot_decoupe
HAB=int(os.environ.get('HABITANTS','352'))
CAISSE=5480
DEP=[("Chaussettes gratuites",300),("Veilleur de nuit",600),("Pharmacie",2500)]
TOT=CAISSE+HAB*10
RESTE=TOT-sum(v for _,v in DEP)
NEIGE=(245,248,255)
OR2=(240,190,40)

# ---------- éléments ----------
def chaussette(c,x,y,s=1.0,col=ROUGE,txt=None):
    "Chaussette de laine (rayures blanches), pointe à droite."
    c.rect(x-60*s,y-260*s,x+60*s,y,col,r=int(20*s),w=LW)
    c.d.rounded_rectangle(P(x-60*s,y-90*s,x+170*s,y+40*s),radius=int(60*s*SS),fill=col,outline=K,width=LW)
    c.rect(x-60*s,y-40*s,x+60*s,y-25*s,col,r=0,w=0)
    for k in range(3): c.rect(x-58*s,y-240*s+k*60*s,x+58*s,y-215*s+k*60*s,BLANC,r=4,w=0)
    c.rect(x-75*s,y-300*s,x+75*s,y-250*s,BLANC,r=14,w=4*SS)
    if txt: c.text(x+40*s,y-20*s,txt,int(46*s),fill=BLANC,stroke=4)
def couronne(c,x,y,s=1.0):
    pts=[(x-120*s,y),(x-140*s,y-130*s),(x-70*s,y-60*s),(x,y-160*s),(x+70*s,y-60*s),(x+140*s,y-130*s),(x+120*s,y)]
    c.poly(pts,OR2,w=LW); c.rect(x-125*s,y-20*s,x+125*s,y+30*s,OR2,r=8,w=LW)
    for dx,col in ((-70,ROUGE),(0,BLEU),(70,VERT)): c.circ(x+dx*s,y+5*s,13*s,col,w=3*SS)
    for dx,dy in ((-140,-130),(0,-160),(140,-130)): c.circ(x+dx*s,y+dy*s,14*s,BLANC,w=3*SS)
def sirop(c,x,y,s=1.0):
    "Flacon de sirop brun avec étiquette."
    c.rect(x-25*s,y-200*s,x+25*s,y-150*s,BLANC,r=6,w=4*SS)
    c.rect(x-70*s,y-160*s,x+70*s,y+80*s,(150,80,40),r=int(24*s),w=LW)
    c.rect(x-55*s,y-80*s,x+55*s,y+20*s,CREME,r=8,w=3*SS); c.text(x,y-30*s,"SIROP",int(30*s),fill=VERT,stroke=0)
def pharmacie(c,cx,base,s=1.0):
    w,h=620*s,500*s
    c.shadow((cx-w/2+20,base-h+20,cx+w/2+20,base+20),110,14,shape='rect',r=16)
    c.rect(cx-w/2,base-h,cx+w/2,base,(235,252,240),r=16,w=LW)
    c.rect(cx-w/2+20,base-h-130*s,cx+w/2-20,base-h-20*s,(40,160,90),r=14,w=LW)
    c.text(cx,base-h-75*s,"PHARMACIE",int(62*s),fill=BLANC,stroke=0)
    gx=cx+190*s; gy=base-h-290*s
    c.rect(gx-40*s,gy-120*s,gx+40*s,gy+120*s,(60,220,110),r=6,w=LW); c.rect(gx-120*s,gy-40*s,gx+120*s,gy+40*s,(60,220,110),r=6,w=LW)
    c.rect(gx-36*s,gy-36*s,gx+36*s,gy+36*s,(60,220,110),r=0,w=0)
    c.rect(cx-w/2+40*s,base-h+40*s,cx+40*s,base-60*s,(200,240,255),r=10,w=4*SS)
    for k in range(3): sirop(c,cx-w/2+110*s+k*110*s,base-170*s,0.5*s)
    c.rect(cx-w/2+50*s,base-110*s,cx+30*s,base-90*s,(150,100,60),r=4,w=3*SS)
    c.rect(cx+110*s,base-330*s,cx+250*s,base,(40,160,90),r=10,w=LW)
def pharmacienne(c,x,y,s=1.0):
    "Pharmacienne : blouse blanche, lunettes, croix verte sur la poche."
    person(c,x,y,s,seed=147)
    c.poly([(x-55*s,y+45*s),(x+55*s,y+45*s),(x+65*s,y+190*s),(x-65*s,y+190*s)],BLANC,w=4*SS)
    c.rect(x+15*s,y+80*s,x+45*s,y+110*s,VERT,r=2,w=0)
    for dx in (-20,20): c.d.ellipse(P(x+dx*s-15*s,y-20*s,x+dx*s+15*s,y+5*s),outline=K,width=int(4*SS))
def veilleur(c,x,y,s=1.0):
    "Veilleur de nuit : casquette, lampe-torche, thermos."
    person(c,x,y,s,seed=158)
    c.rect(x-48*s,y-70*s,x+48*s,y-40*s,(40,60,120),r=8,w=3*SS); c.rect(x-10*s,y-55*s,x+70*s,y-40*s,(40,60,120),r=6,w=3*SS)
    c.rect(x+70*s,y+60*s,x+150*s,y+95*s,(90,95,110),r=8,w=3*SS)
    c.poly([(x+150*s,y+60*s),(x+420*s,y-30*s),(x+420*s,y+190*s),(x+150*s,y+95*s)],(255,250,180),w=0)
def invitation_doree(c,x0,y0,x1,y1,lignes,size=48):
    c.shadow((x0+16,y0+16,x1+16,y1+16),100,12,shape='rect',r=20)
    c.rect(x0,y0,x1,y1,(255,240,190),r=20,w=LW); c.rect(x0+22,y0+22,x1-22,y1-22,(255,240,190),r=14,w=4*SS)
    c.d.rounded_rectangle(P(x0+22,y0+22,x1-22,y1-22),radius=int(14*SS),outline=OR2,width=int(8*SS))
    couronne(c,(x0+x1)/2,y0+190,0.7)
    for i,l in enumerate(lignes): c.text((x0+x1)/2,y0+300+i*size*1.4,l,size,fill=STYLO,stroke=0)
    bonbon(c,(x0+x1)/2,y0+6,ROSE,1.1)
def labo(c): c.grad(0,0,1080,1920,(225,245,235),(180,225,200))

# ---------- scènes ----------
def scene_pieds_hook():
    c=Canvas(); c.grad(0,0,1080,1920,(200,215,245),(245,248,255)); neige(c,30,4)
    for k in range(6): trace_pied_nu(c,330+(k%2)*90,1880-k*140,1.3)
    for k in range(7): trace_pied_nu(c,700+(k%2)*60,1880-k*110,0.8)
    c.text(540,1000,"PIEDS NUS…",90,fill=BLEU,stroke=8); c.text(540,1110,"ET MALADES !",80,fill=ROUGE,stroke=8)
    save(c,'pieds_hook.jpg')
def scene_jour34():
    c=from_bg(OUTD+'village.jpg')
    c.rect(170,980,910,1180,CREME,r=30,w=LW); c.text(540,1050,"JOUR 34",110,fill=ROUGE,stroke=0)
    c.text(540,1140,"LA VEILLE DE NOËL",50,fill=STYLO,stroke=0)
    save(c,'jour34.jpg')
def scene_pieds_hab():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5); neige_sol(c)
    sapin_noel(c,540,1890,0.8)
    c.rect(90,980,990,1110,CREME,r=24,w=LW); c.text(540,1045,f"{HAB} HABITANTS",76,fill=BLEU,stroke=0)
    save(c,'pieds_hab.jpg')
def scene_traces_pieds():
    c=Canvas(); c.grad(0,0,1080,1920,(200,210,240),(245,248,255))
    for k in range(7): trace_pied_nu(c,330+(k%2)*100,1880-k*120,1.6)
    for k in range(9): trace_pied_nu(c,760+(k%2)*70,1880-k*95,0.9)
    c.text(330,1290,"GRANDE",60,fill=BLEU,stroke=6); c.text(780,1100,"PETITE",60,fill=ROSE,stroke=6)
    c.text(540,1010,"PIEDS NUS",90,fill=BLEU,stroke=8)
    save(c,'traces_pieds.jpg')
def scene_cabinet34():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5); neige_sol(c,1780)
    cabinet_medecin(c,540,1780,1.1)
    for k in range(5): trace_pied_nu(c,160+k*80,1880-k*20,0.7)
    c.rect(90,980,990,1100,CREME,r=24,w=LW); c.text(540,1040,"CHEZ LE MÉDECIN !",64,fill=VERT,stroke=0)
    save(c,'cabinet34.jpg')
def scene_medecin_patients():
    c=Canvas(); labo(c)
    medecin(c,250,1500,2.0)
    for dx in (650,880):
        for sx in (-30,30): c.d.ellipse(P(dx+sx-28,1790,dx+sx+28,1860),fill=(110,160,255),outline=K,width=int(4*SS))
    masque_tete(c,650,1420,180,'banquier'); masque_tete(c,880,1500,120,'madame_a')
    c.rect(560,1300,1040,1380,CREME,r=14,w=4*SS); c.text(800,1340,"PIEDS TOUT BLEUS",40,fill=BLEU,stroke=0)
    bulle(c,40,960,1040,1220,"CETTE NUIT : DEUX\nPATIENTS MASQUÉS.",48,col=VERT,tail=(260,1300))
    save(c,'medecin_patients.jpg')
def scene_medecin_bonbons():
    c=Canvas(); labo(c)
    medecin(c,280,1520,2.0)
    for k in range(5): bonbon(c,660+(k%3)*120,1620+(k//3)*120,ROSE,1.3)
    bulle(c,40,960,1040,1250,"PAYÉ EN BONBONS ROSES…\n« À DEMAIN, DOCTEUR. »",44,col=VERT,tail=(280,1330))
    save(c,'medecin_bonbons.jpg')
def scene_ordonnance34():
    c=Canvas(); c.grad(0,0,1080,1920,(220,230,250),(170,190,230))
    c.rect(180,1040,900,1780,BLANC,r=8,w=LW)
    c.text(540,1110,"ORDONNANCE",60,fill=VERT,stroke=0)
    c.text(540,1260,"MONSIEUR",80,fill=STYLO,stroke=0); c.text(540,1380,"ET MADAME…",80,fill=STYLO,stroke=0)
    rnd=random.Random(7); pts=[(180,1480)]
    for k in range(1,13): pts.append((180+k*60,1480+rnd.uniform(-40,40)))
    pts+= [(900,1920),(180,1920)]
    c.poly(pts,(170,190,230),w=0); c.line(pts[:13],K,5*SS)
    c.text(540,1800,"LE RESTE EST DÉCHIRÉ !",56,fill=ROUGE,stroke=6)
    save(c,'ordonnance34.jpg')
def scene_caisse34():
    c=Canvas(); ledger(c,"CAISSE",[("Reste du jour 33",f"{fr(CAISSE)} EUROS",(40,40,60)),
                                    (f"Impôts ({HAB} × 10)",f"+ {fr(HAB*10)} EUROS",GREEN)],("TOTAL",f"{fr(TOT)} EUROS"),y0=1040)
    coins(c,170,1840,5); coins(c,910,1840,6)
    save(c,'caisse34.jpg')
def scene_chaussettes():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,225),(240,180,180)); neige(c,15,6)
    for i,(x,col) in enumerate(((220,ROUGE),(540,VERT),(860,BLEU))): chaussette(c,x-40,1760-(i%2)*80,1.3,col)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"300 EUROS",50,fill=ROUGE,stroke=0)
    c.rect(40,980,540,1070,CREME,r=14,w=4*SS); c.text(290,1025,"CHAUSSETTES",46,fill=ROUGE,stroke=0)
    c.text(540,1200,"GRATUITES !",90,fill=JAUNE,stroke=8)
    save(c,'chaussettes.jpg')
def scene_veilleur():
    c=Canvas(); soir(c); neige(c,15,7); neige_sol(c,1820)
    sapin_noel(c,780,1880,0.6)
    veilleur(c,260,1520,2.0)
    c.rect(560,980,1040,1070,CREME,r=14,w=4*SS); c.text(800,1025,"600 EUROS",50,fill=ROUGE,stroke=0)
    c.text(290,1025,"VEILLEUR",62,fill=JAUNE,stroke=7)
    save(c,'veilleur.jpg')
def scene_pharmacie():
    c=Canvas(); sky(c,h=1920); grass(c,1800); neige(c,20,5)
    pharmacie(c,540,1820,1.0)
    c.rect(340,990,740,1080,CREME,r=14,w=4*SS); c.text(540,1035,"2 500 EUROS",50,fill=ROUGE,stroke=0)
    save(c,'pharmacie.jpg')
def scene_reste34():
    c=Canvas(); c.grad(0,0,1080,1920,(255,240,170),(250,200,90))
    c.glow(540,1350,330,(255,255,220),170)
    c.text(540,1120,"IL RESTE",90,fill=BLANC,stroke=8)
    c.text(540,1320,fr(RESTE),200,fill=VERT,stroke=12); c.text(540,1500,"EUROS",110,fill=BLANC,stroke=9)
    coins(c,300,1800,5); coins(c,780,1800,5)
    save(c,'reste34.jpg')
def scene_pharmacienne():
    c=Canvas(); labo(c)
    pharmacienne(c,240,1500,2.0)
    sirop(c,700,1700,1.3); sirop(c,880,1720,1.1)
    bulle(c,40,960,1040,1250,"UNE DAME A ACHETÉ\nDU SIROP… POUR DEUX.",48,col=VERT,tail=(250,1330))
    save(c,'pharmacienne.jpg')
def scene_couronne_cheri():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150)); neige(c,15,8)
    c.glow(540,1500,300,(255,230,120),170)
    couronne(c,540,1600,2.2)
    c.text(540,1020,"« DEMAIN SOIR,",64,fill=BLANC,stroke=7); c.text(540,1110,"MON CHÉRI AURA",64,fill=ROSE,stroke=7)
    c.text(540,1200,"UNE COURONNE. »",64,fill=JAUNE,stroke=7)
    save(c,'couronne_cheri.jpg')
def scene_banquier_rhume():
    c=Canvas(); c.grad(0,0,1080,1920,(255,215,200),(235,160,140))
    banquier_pyjama(c,280,1520,2.2)
    c.d.ellipse(P(255,1500,305,1540),fill=(255,90,90),outline=K,width=int(3*SS))
    for k in range(3): mouchoir(c,700+k*110,1750-k*40,1.0) if 'mouchoir' in globals() else None
    bulle(c,400,960,1050,1330,"CE N'EST PAS MOI !\nJE SUIS ENRHUMÉ\nDEPUIS LUNDI !",44,tail=(420,1420))
    save(c,'banquier_rhume.jpg')
def scene_madame_tricote():
    c=Canvas(); c.grad(0,0,1080,1920,(255,225,235),(240,190,210))
    c.rect(0,1700,1080,1920,(200,150,170),w=5*SS)
    fauteuil_bascule(c,420,1690,1.3); maman(c,400,1330,1.6); aiguilles(c,400,1500,1.0)
    chaussette(c,760,1660,1.1,ROUGE,"46")
    cellule_barreaux(c,150,1120,930,1700)
    c.rect(140,980,940,1080,CREME,r=14,w=4*SS); c.text(540,1030,"POINTURE 46 ?!",60,fill=ROUGE,stroke=0)
    save(c,'madame_tricote.jpg')
def scene_horloge_midi():
    c=Canvas(); sky(c,h=1920); grass(c,1820); neige(c,20,9)
    tour_horloge(c,540,1880,1.15,12,0)
    for r in (300,380):
        c.d.arc(P(540-r,1280-r,540+r,1280+r),200,340,fill=JAUNE,width=int(7*SS))
    c.text(540,1020,"DONG ! DONG ! DONG !",72,fill=JAUNE,stroke=8)
    c.text(540,1110,"TOUTE SEULE…",56,fill=BLANC,stroke=7)
    save(c,'horloge_midi.jpg')
def scene_invitation():
    c=from_bg(OUTD+'mairie.jpg')
    ov=Image.new('RGBA',c.img.size,(0,0,0,60)); c.img.alpha_composite(ov); c.d=ImageDraw.Draw(c.img)
    invitation_doree(c,170,1140,910,1800,["INVITATION"],70)
    c.text(540,1040,"SUR LA PORTE…",72,fill=JAUNE,stroke=8)
    save(c,'invitation.jpg')
def scene_couronnement():
    c=Canvas(); c.grad(0,0,1080,1920,(60,30,80),(150,60,110))
    invitation_doree(c,60,980,1020,1860,["24 DÉCEMBRE, MINUIT :","COURONNEMENT","DU NOUVEAU MAIRE.","TOUTE LA VILLE","EST INVITÉE."],52)
    save(c,'couronnement.jpg')
def scene_signe_m_chef():
    c=Canvas(); c.grad(0,0,1080,1920,(20,20,40),(70,50,100)); neige(c,20,10)
    silhouette_m(c,330,1880,0.75)
    c.poly([(720,1880),(940,1880),(900,1300),(760,1300)],(25,25,40),w=LW); c.circ(830,1220,90,(25,25,40),w=LW)
    c.rect(770,1180,890,1250,BLANC,r=20,w=4*SS); c.text(830,1215,"?",60,fill=K,stroke=0)
    c.text(830,1600,"CHEF",70,fill=JAUNE,stroke=6)
    c.text(540,1000,"SIGNÉ :",70,fill=BLANC,stroke=7); c.text(540,1090,"M… ET LE CHEF",72,fill=ROSE,stroke=8)
    save(c,'signe_m_chef.jpg')
def scene_question34():
    c=Canvas(); c.grad(0,0,1080,1920,(40,45,90),(110,80,150))
    c.rect(40,960,1040,1080,ROUGE,r=24,w=6*SS); c.text(540,1020,"QUI EST LE CHEF ?",64,stroke=6)
    for i,nom in enumerate(["LE BANQUIER","ALPHONSE","QUELQU'UN D'AUTRE"]):
        y=1220+i*130; c.rect(130,y-55,950,y+55,BLANC,r=20,w=5*SS)
        c.text(200,y,"ABC"[i],56,fill=ROUGE,stroke=0); c.text(570,y,nom,52,fill=(40,40,60),stroke=0)
    c.rect(110,1600,970,1730,CREME,r=24,w=LW); c.text(540,1665,"DEMAIN MINUIT : LE COURONNEMENT",38,fill=BLEU,stroke=0)
    c.text(540,1850,"TAGUE TON ENQUÊTEUR",56,fill=BLANC,stroke=6)
    save(c,'question34.jpg')
def scene_abonne():
    J32.scene_abonne()

if __name__=='__main__':
    names=sys.argv[2:] or [l.split(':')[0] for l in open(OUTD+'../plan.txt').read().split()]
    for n in dict.fromkeys(names): globals()['scene_'+n](); print(n)
