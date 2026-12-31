import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",37,{"prochain":["DEMAIN SOIR · 1ER JANVIER","as.pas.de.bol"],
 "comms":{"comm_cherki":["goat.cherki10","JE VOUDRAIS LE N°19","ET ÊTRE TITULAIRE",""],
          "comm_fabio":["fabio_coppolino","A ! JE MARQUE DE LA TÊTE","SUR CORNER (JE SUIS DC)",""]},
 "cartes":{"choc":K("COUP DUR",["NOTRE N°11","VEUT PARTIR"],"LA VEILLE DU MATCH","nuit"),
  "resol":K("RÉSOLUTION : A",["IBRAHIM NE DORT","PLUS JAMAIS"],"DÉJÀ 3 CAFÉS","violet"),
  "nouveau":K("+1 JOUEUR",["37 JOUEURS","AU CLUB"],"GENOUX PLUS OU MOINS OK","stade"),
  "vote":P("ON GAGNE","MATCH NUL","CHERKI MARQUE CONTRE NOUS","TON PRONO POUR DEMAIN ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "choc:- stade:wave comm_cherki:- resol:- comm_fabio:- nouveau:- prochain:- vote:- tague:-",
 dict(SHAKE="veut partir",BANDEAU="Demain soir, premier",HOOK="NOTRE N°11 VEUT PARTIR !",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE PRONO...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN SOIR · 1ER JANVIER","real.madrimanche"],
 "comms":{"comm_nat":["natgito4","OUI FÉLICITATIONS","A",""]},
 "cartes":{"dodo":K("RÉVEILLON",["TOUTE L'ÉQUIPE","DORT DÉJÀ"],"IL EST 20 H","nuit"),
  "decompte":K("DÉCOMPTE",["10... 9... 8...","ZZZZZZ"],"BONNE ANNÉE QUAND MÊME","nuit"),
  "classe":K("CLASSEMENT",["1. SIESTE 6 PTS","GENOU 3 · REAL 3"],"PAS DE BOL 0","violet"),
  "decret":K("DÉCRET DU REAL",["LE 1ER JANVIER","C'EST DIMANCHE"],"NOUS : C'EST SIESTE","violet"),
  "vote":P("LA SIESTE GAGNE","MATCH NUL","ON ARRIVE EN PYJAMA","TON PRONO POUR DEMAIN ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "dodo:- stade:wave decompte:- comm_nat:- classe:- prochain:- decret:- vote:- tague:-",
 dict(SHAKE="ronflement",BANDEAU="Leur président",HOOK="ILS DORMENT AVANT MINUIT !",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE PRONO...")),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN SOIR · 1ER JANVIER","fc.genou.en.vrac"],
 "comms":{"comm_cherki":["goat.cherki10","JE VOUDRAIS LE N°19","ET ÊTRE TITULAIRE",""],
          "comm_steph":["st_ephane7341","IL FAUDRAIT QUE LE","CHAT NOIR REVIENNE",""]},
 "cartes":{"cadeau":K("CADEAU",["TOMBÉ DU CIEL","(PAS LA PLUIE)"],"RÉVEILLON","nuit"),
  "croquettes":K("OPÉRATION CHAT",["CROQUETTES DEVANT","LE STADE"],"POUR L'INSTANT : 1 PIGEON","nuit"),
  "vote":P("TITULAIRE AVEC LE 19","D'ABORD REMPLAÇANT","ESPION DU GENOU","ON SIGNE CHERKI ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "cadeau:- stade:wave comm_cherki:- comm_steph:- croquettes:- prochain:- vote:- tague:-",
 dict(SHAKE="enfin répondu",BANDEAU="Demain soir, premier",HOOK="CADEAU DU GENOU ?!",CTA="ON SIGNE CHERKI : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE VOTE...")),
"real":("real.madrimanche",77,{"prochain":["DEMAIN SOIR · 1ER JANVIER","olympique.de.la.sieste"],
 "comms":{"comm_noah":["noah.maury.792","ON KLAXONNE AVEC TOUTES","LES VOITURES + LE BUS DORÉ",""]},
 "cartes":{"minuit":K("MINUIT PILE",["LE BUS DORÉ","VA KLAXONNER"],"RÉVEILLON","nuit"),
  "fenetres":K("DIRECTION",["SOUS LES FENÊTRES","DE LA SIESTE"],"ILS DORMENT DEPUIS 20 H","nuit"),
  "pouet":K("POUET POUET !",["BONNE ANNÉE","LA SIESTE"],"BONNE NUIT... OU PAS","nuit"),
  "decret":K("DÉCRET SIGNÉ",["LE 1ER JANVIER","C'EST DIMANCHE"],"DONC ON JOUE","violet"),
  "vote":P("LE REAL GAGNE","MATCH NUL","LA SIESTE DORT SUR LE TERRAIN","TON PRONO POUR DEMAIN ?"),
  "tague":T("QUI NE JOUE QUE","LE DIMANCHE")}},
 "minuit:- stade:wave comm_noah:- pouet:- decret:- prochain:- vote:- tague:-",
 dict(SHAKE="Pouet",BANDEAU="Demain soir, on reçoit",HOOK="KLAXON À MINUIT CHEZ LA SIESTE",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE PRONO...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep32soir'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='32',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
