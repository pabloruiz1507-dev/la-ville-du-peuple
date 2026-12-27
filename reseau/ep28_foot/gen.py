import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN · SAISON 3","real.madrimanche"],
 "comms":{"comm_benji":["benjip648","C : DANS LA CHAMBRE","D'OYAN",""],
          "comm_jerem":["jerem64160","C : DANS LES CAGES","POUR M'AIDER",""]},
 "cartes":{"coupe":K("CHAMPIONS !",["LA COUPE","DORT OÙ ?"],"QUESTION DU MATIN","nuit"),
  "chambre":K("LA NUIT",["CHEZ OYAN","AVEC UNE BOUILLOTTE"],"L'HOMME DE LA SAISON","nuit"),
  "cage":K("PENDANT LES MATCHS",["DANS LA CAGE","DE JÉREM"],"DEUX À DÉFENDRE","stade"),
  "zero":K("SAISON 3",["TOUT LE MONDE","À 0 POINT"],"MÊME LES CHAMPIONS","violet"),
  "vote":P("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE","JÉREM TIRE DE SA CAGE","DEMAIN CONTRE LE REAL ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "coupe:- stade:wave comm_benji:- comm_jerem:- chambre:- cage:- prochain:- zero:- vote:- tague:-",
 dict(SHAKE="Comme ça",BANDEAU="Tout le monde repart",HOOK="LA COUPE DORT OÙ ?",CTA="DEMAIN : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS JÉREM...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN · SAISON 3","as.pas.de.bol"],
 "comms":{"comm_elk":["nz.elk","J'ÉTAIS BLESSÉ, JE REVIENS","JE VAIS MARQUER",""]},
 "cartes":{"reveil":K("IL SE RÉVEILLE",["APRÈS UNE TRÈS","LONGUE BLESSURE"],"DRIIIIING","nuit"),
  "hier":K("HIER SOIR",["0 VOTE","= ATTAQUE RÉVEILLÉE"],"POUR LA SAISON 3","violet"),
  "couverture":K("ON L'AVAIT OUBLIÉ",["À L'INFIRMERIE","SOUS UNE COUVERTURE"],"ELK EST DE RETOUR","nuit"),
  "revanche":K("LA DERNIÈRE FOIS",["SIESTE 1 - 3 PAS DE BOL","LE 24/12"],"PERSONNE NE DORT","stade"),
  "vote":P("TITULAIRE EN ATTAQUE","JOKER À LA MI-TEMPS","ENCORE UNE SIESTE","ELK, ON LE MET OÙ ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "reveil:- stade:wave hier:- comm_elk:- couverture:- prochain:- revanche:- vote:- tague:-",
 dict(SHAKE="Je vais marquer",BANDEAU="Demain, premier match",HOOK="IL SE RÉVEILLE...",CTA="ELK : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS SON RETOUR...")),
"pasdebol":("as.pas.de.bol",73,{"prochain":["DEMAIN · SAISON 3","olympique.de.la.sieste"],
 "comms":{"comm_tilio":["tilio.dmg","ON JOUE EN CONTRE","ON LES ENDORT",""],
          "comm_boy":["boylitlleking","NUMÉRO 8 STP","ALORS POUR MOI",""]},
 "cartes":{"depart":K("74 PUIS 73",["UN JOUEUR NOUS","A QUITTÉS"],"PAS DE BOL...","nuit"),
  "dodo":K("ENDORMIR LA SIESTE ?",["C'EST FACILE","ILS DORMENT TOUT LE TEMPS"],"ZZZ","violet"),
  "toit":K("DEMAIN À LA MAISON",["CONTRE-ATTAQUE","SOUS NOTRE TOIT"],"STADIUM PAS DE BOL","nuit"),
  "vote":P("JORMICHE","SNOW","STUDIO (N° 0,5)","QUI LANCE LA CONTRE-ATTAQUE ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "depart:- stade:wave comm_tilio:- dodo:- toit:- comm_boy:- prochain:- vote:- tague:-",
 dict(SHAKE="Pas de bol, même",BANDEAU="Demain, premier match",HOOK="UN JOUEUR EST PARTI...",CTA="A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE PLAN...")),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · SAISON 3","fc.genou.en.vrac"],
 "comms":{"comm_noah1":["noah.maury.792","A : LE BUS DORÉ","+ DOUBLE GARDIEN",""],
          "comm_noah2":["noah.maury.792","C : LE GOAL TIRE","DE SA CAGE UNE FOIS",""]},
 "cartes":{"lundi":K("DEMAIN",["ON JOUE","UN LUNDI"],"LE PRÉSIDENT N'EST PAS D'ACCORD","nuit"),
  "bus":K("LE PLAN",["BUS DORÉ + SARR","1 TIR DE SA CAGE"],"ON FAIT LES DEUX","stade"),
  "zero":K("SAISON 3",["TOUT LE MONDE","À 0 POINT"],"PAS DERNIERS !","violet"),
  "vote":P("C'EST DIMANCHE","PYJAMA DU DIMANCHE","TA PROPRE IDÉE","ET CE LUNDI ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "lundi:- stade:wave comm_noah1:- comm_noah2:- bus:- prochain:- zero:- vote:- tague:-",
 dict(SHAKE="pas d'accord",BANDEAU="Saison trois :",HOOK="ON JOUE UN LUNDI ?!",CTA="CE LUNDI : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE PLAN...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep28'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='28',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
