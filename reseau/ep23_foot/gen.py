import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",35,{"prochain":["CE SOIR · CHEZ LA SIESTE","olympique.de.la.sieste"],
 "comms":{"comm_benji":["benjip648","AVEC OYAN ET MOI","EN DÉFENSE : C",""],
          "comm_studio":["studiotest_yt","C","",""]},
 "cartes":{"pari":K("CE MATIN",["MON DÉFENSEUR","A PARIÉ CONTRE NOUS"],"SÉRIEUSEMENT ?","nuit"),
  "votes":K("PRONO D'HIER",["A : 1 VOIX","C (LA SIESTE) : 2 VOIX"],"AÏE","stade"),
  "lettre":K("BENJI",["MAUVAISE LETTRE ?"],"ON ESPÈRE","violet"),
  "recette":K("CE SOIR",["35 ABONNÉS × 5 EUROS","= 175 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("1-0 POUR NOUS","1-1","SIESTE GAGNE, BENJI AVAIT RAISON"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "pari:- stade:wave votes:- comm_benji:- lettre:- comm_studio:- prochain:- recette:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["CE SOIR · À LA MAISON","real.madrimanche"],
 "comms":{"comm_studio":["studiotest_yt","BONJOUR COACH, JE","VEUX FAIRE DES TESTS",""]},
 "cartes":{"soleil":K("CE MIDI",["IL NE PLEUT PAS"],"C'EST LOUCHE","stade"),
  "votes":K("VOTE D'HIER",["A : 3 SUR 3","ON LE PREND"],"BIENVENUE","stade"),
  "signe":K("SIGNÉ",["STUDIO","AILIER GAUCHE"],"TITULAIRE CE SOIR","violet"),
  "bus":K("EN FACE",["LE REAL · 0 POINT","EN BUS DORÉ"],"ATTENTION AUX REFLETS","nuit"),
  "recette":K("CE SOIR",["74 ABONNÉS × 5 EUROS","= 370 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("2-0","3-3","STUDIO MARQUE"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "soleil:- stade:wave votes:- signe:- comm_studio:- prochain:- bus:- recette:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","A","ON GAGNE 2-1",""],
          "comm_benji":["benjip648 (GENOU)","AVEC OYAN ET MOI","EN DÉFENSE : C",""]},
 "cartes":{"premier":K("CE SOIR",["SI ON GAGNE","ON SE RÉVEILLE 1ERS"],"ZZZ... GO !","nuit"),
  "passes":K("NAT",["4 PASSES D","+ 2 PROMISES"],"LE COLLECTIF","violet"),
  "genou":K("EN FACE",["GENOU · 1ERS · 10 PTS","DÉFENSE DEBOUT"],"1 POINT D'ÉCART","nuit"),
  "programme":K("PROGRAMME",["14H SIESTE","19H TROIS CAFÉS","PUIS LE CHOC"],"ZZZ... GO !","violet"),
  "recette":K("CE SOIR",["26 ABONNÉS × 5 EUROS","= 130 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("2-1 POUR NOUS","MATCH NUL","THÉO DORT"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "premier:- stade:wave comm_nat:- passes:- genou:- comm_benji:- programme:- recette:- vote:- tague:-"),
"real":("real.madrimanche",80,{"prochain":["CE SOIR · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_loris":["loris.gaba","A OUI JE VALIDE","TRÈS FORTEMENT",""]},
 "cartes":{"bus":K("CE SOIR",["LE BUS DORÉ","SORT DU GARAGE"],"VOTÉ PAR VOUS","nuit"),
  "plan":K("LE PLAN",["TOUT LE MONDE DÉFEND","LUNETTES + CHAÎNE EN OR"],"PERSONNE NE PASSE","violet"),
  "contre":K("CONTRE ÉCLAIR",["NOAH","LORIS"],"AU 1ER BALLON","stade"),
  "recrue":K("ALERTE",["PAS DE BOL A RECRUTÉ","UN DRIBBLEUR"],"ON SURVEILLE LE RÉTRO","nuit"),
  "recette":K("CE SOIR",["80 ABONNÉS × 5 EUROS","= 400 EUROS"],"SANTIAGO BARBECUE","stade"),
  "vote":P("1-0 EN CONTRE","0-0","LE BUS TOMBE EN PANNE"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "bus:- stade:wave comm_loris:- plan:- contre:- recrue:- prochain:- recette:- vote:- tague:-"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='23',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
