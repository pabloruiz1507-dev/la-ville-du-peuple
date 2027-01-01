import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["olympique.de.la.sieste",6,3],["fc.genou.en.vrac",3,1],["real.madrimanche",3,-2],["as.pas.de.bol",0,-2]]
C={
"genou":("fc.genou.en.vrac",38,{"prochain":["CE SOIR · S3 J3","as.pas.de.bol"],"classement":CL,
 "comms":{"comm_cherki":["goat.cherki10","MON FRÈRE M'A DIT","DE NE PAS PARTIR",""],"comm_rayan":["goat_rayan_10","JE PEUX LUI DIRE","DE RESTER",""],
          "comm_benji":["benjip648","ON TOUCHE À MON","POSTE DE DC ? ADIEU",""]},
 "cartes":{"choc":K("CE SOIR",["GENOU - PAS DE BOL","CHERKI A DÉCIDÉ"],"IL RESTE OU IL PART ?","nuit"),
  "defense":K("CE SOIR",["BENJI + FABIO","DEUX DC"],"DÉFENSE DEBOUT","stade"),
  "vote":P("1-0 POUR NOUS","1-1","2-1 PAS DE BOL","TON SCORE EXACT ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "choc:- stade:wave comm_cherki:- comm_rayan:- comm_benji:- defense:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="Benji",BANDEAU="Alors ce soir",HOOK="CHERKI A DÉCIDÉ !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE SCORE...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["CE SOIR · S3 J3","real.madrimanche"],"classement":CL,
 "comms":{},
 "cartes":{"klaxon":K("MINUIT",["LE REAL A KLAXONNÉ","SOUS NOS FENÊTRES"],"POUET POUET","nuit"),
  "bus":K("ET NOUS ?",["ON N'A RIEN","ENTENDU"],"ZZZ","violet"),
  "dodo":K("RECORD",["12 HEURES","DE SOMMEIL"],"TOUTE L'ÉQUIPE","nuit"),
  "frais":K("CE SOIR",["NOUS : FRAIS","EUX : FATIGUÉS"],"CHEZ LE REAL","stade"),
  "attaque":K("ATTAQUE",["YANIS - ILYAS - ELK","+ NAT EN 10"],"PAS DE SIESTE AVANT LA FIN","violet"),
  "vote":P("2-0 POUR NOUS","1-1","1-0 POUR LE REAL","TON SCORE EXACT ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "klaxon:- stade:wave bus:- dodo:- frais:- attaque:- recette:- vote:- classement:- tague:-",
 dict(SHAKE="Record",BANDEAU="Même attaque",HOOK="LE REAL A KLAXONNÉ !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE SCORE...")),
"pasdebol":("as.pas.de.bol",74,{"prochain":["CE SOIR · S3 J3","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_cherki":["goat.cherki10","DÉSOLÉ, MON FRÈRE","M'A DIT DE RESTER",""],
          "comm_boy":["boylitlleking","D : UN DUO DE FOU","ENTRE NOUS 2",""],
          "comm_studio":["studiotest_yt","TITULAIRE CONTRE","MON ANCIEN CLUB",""]},
 "cartes":{"reponse":K("LA RÉPONSE",["EST TOMBÉE"],"PAS DE BOL...","nuit"),
  "contre":K("CE SOIR",["ON JOUE LE GENOU","DONC CONTRE CHERKI"],"CLASSIQUE","violet"),
  "studio":K("STUDIO",["ANCIEN CLUB : REAL","CE SOIR : GENOU"],"RATÉ","nuit"),
  "pigeon":K("CHAT NOIR",["TOUJOURS PAS LÀ","LE PIGEON MANGE"],"LES CROQUETTES","violet"),
  "vote":P("1-0 POUR NOUS","1-1","2-0 POUR LE GENOU","TON SCORE EXACT ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "reponse:- stade:wave comm_cherki:- contre:- comm_boy:- comm_studio:- studio:- pigeon:- recette:- vote:- tague:-",
 dict(SHAKE="pigeon",BANDEAU="Et devant le stade",HOOK="CHERKI A RÉPONDU...",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE SCORE...")),
"real":("real.madrimanche",77,{"prochain":["CE SOIR · S3 J3","olympique.de.la.sieste"],"classement":CL,
 "comms":{},
 "cartes":{"klaxon":K("CETTE NUIT",["1 HEURE","DE KLAXON"],"LA SIESTE DORT TOUJOURS","nuit"),
  "bus":K("POUET POUET",["RIEN.","PAS UNE LUMIÈRE"],"CHEZ LA SIESTE","violet"),
  "sarr":K("6 H DU MATIN",["SARR DORT","DANS LE BUS DORÉ"],"NOTRE GARDIEN","nuit"),
  "decret":K("DÉCRET",["1ER JANVIER","= DIMANCHE"],"SIGNÉ : LE PRÉSIDENT","stade"),
  "reglo":K("CE SOIR",["PAS DE BUS","PAS DE LUNETTES"],"ON JOUE RÉGLO","violet"),
  "vote":P("1-0 POUR LE REAL","1-1","2-0 POUR LA SIESTE","TON SCORE EXACT ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "klaxon:- stade:wave bus:- sarr:- decret:- reglo:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="Sarr",BANDEAU="Donc ce soir",HOOK="1 HEURE DE KLAXON...",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE SCORE...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep33'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='33',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
