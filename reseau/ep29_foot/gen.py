import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["CE SOIR · SAISON 3","real.madrimanche"],
 "comms":{"comm_benji":["benjip648","AAAAAAA","(7 FOIS A)",""]},
 "cartes":{"soir":K("CE SOIR",["SAISON 3","1ER MATCH"],"GENOU - REAL","nuit"),
  "bus":K("EN FACE",["UN BUS DORÉ","+ LUNETTES DE SOLEIL"],"LE REAL ARRIVE","stade"),
  "debout":K("NOUS",["DÉFENSE DEBOUT","+ 1 TIR DE JÉREM"],"UN SEUL. PROMIS.","violet"),
  "cage":K("LA COUPE",["DANS LA CAGE","DE JÉREM"],"AVEC SA BOUILLOTTE","nuit"),
  "vote":P("1 - 0","2 - 2","3 - 1 POUR NOUS","TON SCORE EXACT ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "soir:- stade:wave comm_benji:- bus:- debout:- recette:- cage:- vote:- prochain:- tague:-",
 dict(SHAKE="sept A",BANDEAU="Trente-six spectateurs",HOOK="1ER MATCH CE SOIR !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LA COUPE...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["CE SOIR · SAISON 3","as.pas.de.bol"],
 "comms":{"comm_nat":["natgito4","A","LA SIESTE GAGNE",""],
          "comm_elk":["nz.elk","C","JE MARQUE PUIS JE DORS",""]},
 "cartes":{"elk":K("CE SOIR",["ELK MARQUE...","PUIS IL DORT"],"C'EST LUI QUI LE DIT","nuit"),
  "oreiller":K("PRÉVU",["UN OREILLER","DERRIÈRE LE BUT"],"POUR APRÈS SON BUT","violet"),
  "toit":K("CHEZ PAS DE BOL",["SOUS LEUR TOIT","AU CHAUD"],"PARFAIT POUR DORMIR","nuit"),
  "vote":P("1 - 0 POUR NOUS","2 - 2","0 - 0, TOUT LE MONDE DORT","TON SCORE EXACT ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "elk:- stade:wave comm_nat:- comm_elk:- oreiller:- toit:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="Pendant le match",BANDEAU="Vingt-cinq spectateurs",HOOK="ELK VA MARQUER...",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS L'OREILLER...")),
"pasdebol":("as.pas.de.bol",73,{"prochain":["CE SOIR · SAISON 3","olympique.de.la.sieste"],
 "comms":{"comm_boy":["boylitlleking","A ... ET NUMÉRO 8","STP",""],
          "comm_steph":["st_ephane7341","C JORMICHE","C'EST LE GOAT",""]},
 "cartes":{"huit":K("4E DEMANDE",["BOY VEUT","LE NUMÉRO 8"],"ENCORE...","nuit"),
  "feutre":K("SOLUTION",["LE 71","+ UN 8 AU FEUTRE"],"BOY EST CONTENT ?","violet"),
  "plan":K("LE PLAN",["ON DÉFEND","JORMICHE LANCE LA CONTRE"],"ON ENDORT LA SIESTE","stade"),
  "vote":P("2 - 1 POUR NOUS","1 - 1","0 - 1, PAS DE BOL","TON SCORE EXACT ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "huit:- stade:wave comm_boy:- comm_steph:- feutre:- plan:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="au feutre",BANDEAU="Soixante-treize spectateurs",HOOK="IL VEUT LE 8 !",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE FEUTRE...")),
"real":("real.madrimanche",78,{"prochain":["CE SOIR · SAISON 3","fc.genou.en.vrac"],
 "comms":{"comm_noah":["noah.maury.792","A : LE REAL GAGNE","C : SARR MARQUE",""]},
 "cartes":{"lundi":K("CE SOIR",["LUNDI ?","NON : DIMANCHE"],"DÉCRET DU PRÉSIDENT","nuit"),
  "bus":K("LE PLAN",["BUS DORÉ + SARR","UN SEUL TIR"],"SIMPLE","stade"),
  "lunettes":K("LES 11",["LUNETTES DE SOLEIL","+ CHAÎNE EN OR"],"MÊME DE NUIT","nuit"),
  "genou":K("EN FACE",["LES CHAMPIONS","LEUR GARDIEN TIRE AUSSI"],"FC GENOU EN VRAC","violet"),
  "vote":P("1 - 0, BUT DE SARR","0 - 0, LE BUS TIENT","0 - 3, PAS DE DIMANCHE","TON SCORE EXACT ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "lundi:- stade:wave comm_noah:- bus:- lunettes:- genou:- recette:- vote:- prochain:- tague:-",
 dict(SHAKE="Même de nuit",BANDEAU="Soixante-dix-huit spectateurs",HOOK="LUNDI = DIMANCHE ?!",CTA="TON SCORE : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE PLAN...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep29'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='29',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
