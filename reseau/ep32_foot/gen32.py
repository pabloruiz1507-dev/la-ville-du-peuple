import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN SOIR · 1ER JANVIER","as.pas.de.bol"],
 "comms":{"comm_cherki":["goat.cherki10","3-0","DOUBLÉ DE MOI",""]},
 "cartes":{"reveillon":K("RÉVEILLON",["NOTRE GARDIEN","A PEUR DE DORMIR"],"31 DÉCEMBRE","nuit"),
  "personne":K("0 VOTE",["ALORS LE COACH","DÉCIDE"],"DÉFENSE DEBOUT","stade"),
  "regle":K("NOUVELLE RÈGLE",["0 OREILLER","DANS LE STADE"],"MÊME À L'INFIRMERIE","violet"),
  "ibrahim":K("IBRAHIM",["RÉVEILLON DEBOUT","POUR NE PAS DORMIR"],"ENTRAÎNEMENT","nuit"),
  "vote":P("IBRAHIM NE DORT PLUS","CHERKI : LE DOUBLÉ","JÉREM MARQUE ENCORE","RÉSOLUTION DU CLUB ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "reveillon:- stade:wave personne:- regle:- ibrahim:- comm_cherki:- prochain:- vote:- tague:-",
 dict(SHAKE="plus aucun oreiller",BANDEAU="Demain soir",HOOK="RÉVEILLON SANS OREILLER",CTA="RÉSOLUTION : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LA RÉSOLUTION...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN SOIR · 1ER JANVIER","real.madrimanche"],
 "comms":{"comm_nat":["natgito4","OUI FÉLICITATIONS","A",""]},
 "cartes":{"reveillon":K("RÉVEILLON",["JAMAIS TENU","JUSQU'À MINUIT"],"LA SIESTE","nuit"),
  "attaque":K("LA MÊME ATTAQUE",["YANIS - ILYAS - ELK","+ NAT EN 10"],"VOTE A","stade"),
  "decret":K("DÉCRET DU REAL",["LE 1ER JANVIER","C'EST DIMANCHE"],"SIGNÉ DON DIMANCHE","violet"),
  "midi":K("PROBLÈME",["APRÈS UN RÉVEILLON","ON DORT JUSQU'À MIDI"],"MATCH DEMAIN SOIR","nuit"),
  "vote":P("AU LIT À 21 H","ON TIENT JUSQU'À MINUIT","ON DORT AU DÉCOMPTE","CE SOIR ON FAIT COMMENT ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "reveillon:- stade:wave comm_nat:- attaque:- decret:- midi:- vote:- tague:-",
 dict(SHAKE="Problème",BANDEAU="Problème",HOOK="TENIR JUSQU'À MINUIT ?!",CTA="CE SOIR : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE VOTE...")),
"pasdebol":("as.pas.de.bol",73,{"prochain":["DEMAIN SOIR · 1ER JANVIER","fc.genou.en.vrac"],
 "comms":{"comm_pep":["m.tsalazi","TIKI TAKA POUR","MAÎTRISER LE BALLON",""],
          "comm_boy":["boylitlleking","A. PRESSING","À FOND ET TIKI TAKA",""]},
 "cartes":{"feu":K("RÉVEILLON",["LE FEU D'ARTIFICE","A PRIS LA PLUIE"],"PAS DE BOL","nuit"),
  "messi":K("BOY PROMET",["UNE PERF JAMAIS VUE","DEPUIS MESSI"],"RONALDO ET NEYMAR","violet"),
  "melange":K("LE PLAN",["TIKI-TAKA","+ PRESSING À FOND"],"ON ATTAQUE","stade"),
  "champion":K("EN FACE",["LE CHAMPION","DÉFENSE DEBOUT"],"+ UN GARDIEN QUI MARQUE","nuit"),
  "vote":P("ENFIN UN POINT","LE N°8 POUR BOY","LE RETOUR DU CHAT NOIR","ON SOUHAITE QUOI ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "feu:- stade:wave comm_pep:- comm_boy:- messi:- melange:- champion:- vote:- tague:-",
 dict(SHAKE="pressing à fond",BANDEAU="En face, le champion",HOOK="MÊME LE FEU D'ARTIFICE...",CTA="ON SOUHAITE : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE VŒU...")),
"real":("real.madrimanche",77,{"prochain":["DEMAIN SOIR · 1ER JANVIER","olympique.de.la.sieste"],
 "comms":{"comm_faye":["faye_7_sn","À","",""],
          "comm_diag":["diag.ana9","ON VA GAGNER","",""]},
 "cartes":{"plan":K("RÉVEILLON",["LE PRÉSIDENT","A UN PLAN DORÉ"],"31 DÉCEMBRE","nuit"),
  "decret":K("NOUVEAU DÉCRET",["LE 1ER JANVIER","C'EST DIMANCHE"],"SIGNÉ DON DIMANCHE","violet"),
  "sieste":K("EN FACE",["LA SIESTE, 1ERS","AU LIT TRÈS TÔT"],"HÉHÉ...","nuit"),
  "vote":P("KLAXON SOUS LEURS FENÊTRES","BARBECUE GÉANT DE LORIS","TOUT LE MONDE AU LIT","À MINUIT, ON FAIT QUOI ?"),
  "tague":T("QUI NE JOUE QUE","LE DIMANCHE")}},
 "plan:- stade:wave comm_faye:- decret:- sieste:- comm_diag:- vote:- tague:-",
 dict(SHAKE="nouveau décret",BANDEAU="Diag l'a dit",HOOK="UN PLAN DORÉ POUR MINUIT",CTA="À MINUIT : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE PLAN...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep32'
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
