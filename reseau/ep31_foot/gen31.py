import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["fc.genou.en.vrac",3,3],["olympique.de.la.sieste",3,1],["as.pas.de.bol",0,-1],["real.madrimanche",0,-3]]
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["CE SOIR · S3 J2","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_cherki":["goat.cherki10","A","",""],"comm_jerem":["jerem64160","A ET C","",""]},
 "cartes":{"choc":K("CE SOIR",["1ER CONTRE 2E","LE CHOC"],"CHERKI A RÉPONDU","nuit"),
  "oreiller":K("ATTENTION",["NAT A OFFERT","L'OREILLER D'ELK"],"À NOTRE GARDIEN","violet"),
  "cage":K("JÉREM",["SI TU DORS","TU NE MARQUES PAS"],"ET TU N'ARRÊTES RIEN","nuit"),
  "vote":P("1-0 POUR NOUS","2-2","3-2 SIESTE (NAT)","TON SCORE EXACT ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "choc:- stade:wave comm_cherki:- comm_jerem:- oreiller:- cage:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="oreiller",BANDEAU="Jérem, si tu dors",HOOK="CHERKI A RÉPONDU !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE SCORE...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["CE SOIR · S3 J2","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_nat":["natgito4","OUI OUI JE SUIS","SÛR : A ET C",""]},
 "cartes":{"choc":K("CE SOIR",["ON REÇOIT","LE CHAMPION"],"NAT EST SÛR DE LUI","nuit"),
  "oreiller":K("LIVRÉ",["L'OREILLER D'ELK","DANS LEUR CAGE"],"BIEN GONFLÉ","violet"),
  "passes":K("PRONO DE NAT",["3 - 2","+ 3 PASSES D"],"DE LUI","nuit"),
  "attaque":K("ATTAQUE",["YANIS - ILYAS - ELK","+ NAT EN 10"],"PAS DE SIESTE AVANT LA FIN","stade"),
  "vote":P("3-2 COMME NAT","1-1","0-2, LE CHAMPION","TON SCORE EXACT ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "choc:- stade:wave comm_nat:- oreiller:- passes:- attaque:- recette:- vote:- classement:- tague:-",
 dict(SHAKE="trois passes",BANDEAU="Même attaque",HOOK="NAT EST SÛR DE LUI...",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE SCORE...")),
"pasdebol":("as.pas.de.bol",72,{"prochain":["CE SOIR · S3 J2","real.madrimanche"],"classement":CL,
 "comms":{"comm_pep":["m.tsalazi","JE SIGNE EN","DÉFENSEUR CENTRAL",""],
          "comm_boy":["boylitlleking","B : LE 71 POUR","UN MILIEU, BIZARRE",""]},
 "cartes":{"coach":K("CE SOIR",["LE COACH","VEUT JOUER"],"EN DÉFENSE","nuit"),
  "pep":K("PEP MATH",["DÉFENSEUR CENTRAL","À CÔTÉ DE TITOUAN"],"CE SOIR","stade"),
  "dos":K("ÉGALITÉ",["71 DEVANT","24 DANS LE DOS"],"BOY EST CONTENT ?","violet"),
  "studio":K("STUDIO",["VEUT LE 12","PRIS PAR KYLNSS"],"DÉSOLÉ STUDIO","nuit"),
  "cherki":K("CHERKI ?",["PAS DE RÉPONSE","IL A VOTÉ GENOU"],"ÇA SENT LE NON","violet"),
  "vote":P("0-1 POUR NOUS","0-0","PEP MATH DE LA TÊTE","TON SCORE EXACT ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "coach:- stade:wave comm_pep:- pep:- comm_boy:- dos:- studio:- cherki:- recette:- vote:- tague:-",
 dict(SHAKE="Égalité",BANDEAU="Et Cherki",HOOK="LE COACH VEUT JOUER !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS CHERKI...")),
"real":("real.madrimanche",77,{"prochain":["CE SOIR · S3 J2","as.pas.de.bol"],"classement":CL,
 "comms":{"comm_noah":["noah.maury.792","A : ON VA GAGNER","SARR, NE DORS PAS",""]},
 "cartes":{"mercredi":K("CE SOIR",["ON JOUE","UN MERCREDI"],"LE PRÉSIDENT A UN PLAN","nuit"),
  "parti":K("77 JOUEURS",["UN EST PARTI","CETTE NUIT"],"IL CROYAIT DIMANCHE","violet"),
  "decret":K("DÉCRET",["MERCREDI","= DIMANCHE"],"SIGNÉ : LE PRÉSIDENT","stade"),
  "bus":K("PROBLÈME",["SARR A DORMI","DANS LE BUS DORÉ"],"AU GARAGE","nuit"),
  "reglo":K("CE SOIR",["PAS DE BUS","PAS DE LUNETTES"],"ON JOUE RÉGLO","violet"),
  "vote":P("1-0 POUR LE REAL","0-0","2-1 PAS DE BOL","TON SCORE EXACT ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "mercredi:- stade:wave parti:- decret:- comm_noah:- bus:- reglo:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="présidentiel",BANDEAU="Pas de bus",HOOK="UN MERCREDI ?!",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE DÉCRET...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep31'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='31',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
