import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN SOIR · S3 J2","olympique.de.la.sieste"],
 "comms":{"comm_benji":["benjip648","REMETTEZ-NOUS","LA COMPO AVANT",""],
          "comm_jerem":["jerem64160","LE MEILLEUR BUTEUR","ALORS QUE GARDIEN",""]},
 "cartes":{"compo":K("LA COMPO",["DU CHAMPION","AVANT LE MATCH"],"BENJI LA RÉCLAME","nuit"),
  "defense":K("DERRIÈRE",["JÉREM DANS LA CAGE","BENJI + OYAN"],"DÉFENSE DEBOUT","stade"),
  "attaque":K("DEVANT",["RAYAN - RAPHAËL","CHERKI"],"1ER BUT : ÉGALITÉ","violet"),
  "offre":K("ATTENTION",["PAS DE BOL VEUT","SIGNER CHERKI"],"LEURS FANS : OUI","nuit"),
  "vote":P("LE GENOU GAGNE","MATCH NUL","JÉREM MARQUE ENCORE","QUEL SCORE DEMAIN ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "compo:- stade:wave comm_benji:- defense:- attaque:- comm_jerem:- offre:- prochain:- vote:- tague:-",
 dict(SHAKE="une offre",BANDEAU="Alors demain soir",HOOK="LA COMPO DU CHAMPION !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS L'OFFRE...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN SOIR · S3 J2","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","C ! ON L'OFFRE","À JÉREM",""],
          "comm_nat2":["natgito4","ON GAGNE 3-2","3 PASSES D DE MOI",""]},
 "cartes":{"oreiller":K("L'OREILLER",["D'ELK A UN NOUVEAU","PROPRIÉTAIRE"],"CADEAU !","nuit"),
  "plan":K("LE PLAN",["SI JÉREM DORT","IL NE MARQUE PLUS"],"MALIN","violet"),
  "passes":K("3 PASSES D ?",["NAT","T'ES SÛR ?"],"ON VERRA DEMAIN","nuit"),
  "attaque":K("ATTAQUE",["YANIS - ILYAS - ELK","+ NAT EN 10"],"LA MÊME","stade"),
  "vote":P("LA SIESTE GAGNE","MATCH NUL","JÉREM S'ENDORT","QUEL SCORE DEMAIN ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "oreiller:- stade:wave comm_nat:- plan:- comm_nat2:- passes:- attaque:- prochain:- vote:- tague:-",
 dict(SHAKE="Le plan est simple",BANDEAU="Demain soir, on reçoit",HOOK="UN CADEAU POUR L'ENNEMI ?",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE PRONO DE NAT...")),
"pasdebol":("as.pas.de.bol",72,{"prochain":["DEMAIN SOIR · S3 J2","real.madrimanche"],
 "comms":{"comm_boy":["boylitlleking","A ! ET LE NUMÉRO","24 POUR MOI",""]},
 "cartes":{"offre":K("TRANSFERT",["OFFRE À UN JOUEUR","DU CHAMPION"],"CE SOIR","nuit"),
  "oui":K("VOTE : OUI",["STUDIO : A","BOY : A"],"ON SIGNE CHERKI","violet"),
  "cherki":K("OFFRE ENVOYÉE",["CHERKI, N°11","À TOI DE RÉPONDRE"],"EN COMMENTAIRE","stade"),
  "numeros":K("BOY",["LE 8 : 4 FOIS","LE 71... LE 24 ?"],"IL VEUT TOUT","nuit"),
  "quel":K("ALORS BOY",["QUEL NUMÉRO ?"],"VOTE !","violet"),
  "vote":P("IL GARDE LE 71","LE 24","LES 3 NUMÉROS","LE NUMÉRO DE BOY ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "offre:- stade:wave oui:- cherki:- comm_boy:- numeros:- prochain:- quel:- vote:- tague:-",
 dict(SHAKE="vingt-quatre pour moi",BANDEAU="Demain soir",HOOK="ON VOLE UN JOUEUR DU CHAMPION ?",CTA="SON NUMÉRO : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE NUMÉRO...")),
"real":("real.madrimanche",78,{"prochain":["DEMAIN SOIR · S3 J2","as.pas.de.bol"],
 "classement":[["fc.genou.en.vrac",3,3],["olympique.de.la.sieste",3,1],["as.pas.de.bol",0,-1],["real.madrimanche",0,-3]],
 "comms":{"comm_noah":["noah.maury.792","B : ON LE GARDE","AU CAS OÙ",""],
          "comm_loris":["loris.gaba","SARR, TU VAS","ARRÊTER TOUS LES TIRS",""]},
 "cartes":{"garage":K("LE BUS DORÉ",["RESTE AU GARAGE","PAS POUR TOUJOURS"],"CE SOIR","nuit"),
  "moteur":K("DEMAIN",["PAS DE BUS","DEVANT LA CAGE"],"MOTEUR CHAUD","violet"),
  "sarr":K("SARR",["D'ACCORD.","... ZZZ"],"ENDORMI DANS LE BUS","nuit"),
  "vote":P("LE REAL GAGNE ENFIN","MATCH NUL","SARR ARRÊTE TOUT, ON PERD","QUEL SCORE DEMAIN ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "garage:- stade:wave comm_noah:- moteur:- comm_loris:- sarr:- prochain:- classement:- vote:- tague:-",
 dict(SHAKE="endormi",BANDEAU="Demain soir",HOOK="LE BUS DORÉ AU GARAGE ?!",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS SARR...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep30soir'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='30',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
