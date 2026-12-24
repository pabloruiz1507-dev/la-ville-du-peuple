import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="TON PRONOSTIC ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["olympique.de.la.sieste",12,6],["fc.genou.en.vrac",10,5],["as.pas.de.bol",4,-4],["real.madrimanche",3,-7]]
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["CE SOIR · À LA MAISON","real.madrimanche"],"classement":CL,
 "comms":{"comm_oyan":["oyan_fp","DEMAIN C'EST MON ANNIV","OBLIGÉ DE GAGNER. AAAAA",""],
          "comm_benji":["benjip648","À C'EST SÛR !","",""]},
 "cartes":{"anniv":K("JOYEUX ANNIVERSAIRE",["OYAN","ATTAQUANT"],"IL A PROMIS UN CADEAU","violet"),
  "plan":K("LE PLAN",["RAYAN CONTOURNE LE BUS","JÉREM TIRE DE SA CAGE"],"VOTÉ PAR VOUS","nuit"),
  "premiers":K("SI ON GAGNE",["ET SI LA SIESTE","NE GAGNE PAS"],"ON PEUT FINIR 1ERS","stade"),
  "vote":P("1-0 POUR NOUS","3-0, BUT D'OYAN","NUL, LE BUS TIENT","LE SCORE EXACT ?"),
  "anniv2":K("EN COMMENTAIRE",["UNE LETTRE","+ JOYEUX ANNIV OYAN"],"ON COMPTE SUR TOI","stade")}},
 "anniv:- stade:wave comm_oyan:- comm_benji:- prochain:- plan:- recette:- premiers:- vote:- anniv2:- stade:happy"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["CE SOIR · CHEZ LA SIESTE","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_boy":["boylitlleking","JE PEUX DEVENIR CAPITAINE","PLUS GRANDE PERF DU MONDE",""],
          "comm_studio":["studiotest_yt","A","",""]},
 "cartes":{"brassard":K("CE MIDI",["UN JOUEUR VEUT","LE BRASSARD"],"POUR LA PLUS GRANDE PERF","violet"),
  "noel":K("CADEAU DE NOËL",["BOY CAPITAINE","CE SOIR"],"LÉONARD : APRÈS LES FÊTES","nuit"),
  "secret":K("ARME SECRÈTE",["LES TIRS AU BUT","DU TERRAIN SECRET"],"S'IL NE PLEUT PAS","stade"),
  "vote":P("2-1, DOUBLÉ DE BOY","MATCH NUL","IL PLEUT SUR NOTRE CAGE","LE SCORE EXACT ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "brassard:- stade:wave comm_studio:- comm_boy:- noel:- prochain:- secret:- recette:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · À LA MAISON","as.pas.de.bol"],"classement":CL,
 "comms":{"comm_nat":["natgito4","ON VA GAGNER POUR LE","CADEAU DES ÉQUIPES 3-1, A",""]},
 "cartes":{"prevu":K("CE MIDI",["LE SCORE DE CE SOIR","EST DÉJÀ PRÉVU"],"PAR NAT","nuit"),
  "programme":K("PROGRAMME",["14H SIESTE","19H TROIS CAFÉS","PUIS LE MATCH"],"ZZZ... GO !","violet"),
  "ultras":K("CE SOIR",["YANIS MARQUE","NAT PASSE","LES ULTRAS CHANTENT"],"SANS SE RÉVEILLER","stade"),
  "finale":K("SAMEDI",["LA FINALE","CONTRE GENOU"],"MAIS D'ABORD LE RÉVEILLON","nuit"),
  "vote":P("3-1 COMME NAT","1-0, BUT DE YANIS","0-0, TOUT LE MONDE DORT","LE SCORE EXACT ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "prevu:- stade:wave comm_nat:- prochain:- programme:- ultras:- recette:- finale:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"prochain":["CE SOIR · CHEZ GENOU","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_loris":["loris.gaba","A ON VA LE GAGNER","CE MATCH",""],
          "comm_noah":["noah.maury.792","A : ON GAGNE CE MATCH","",""]},
 "cartes":{"bus":K("CE SOIR",["LE BUS DORÉ","SORT DU GARAGE"],"LE PRÉSIDENT CONDUIT","nuit"),
  "jeudi":K("PROBLÈME",["ON EST JEUDI","ON JOUE LE DIMANCHE"],"AÏE","violet"),
  "dimanche":K("DÉCRET DU PRÉSIDENT",["CE SOIR","C'EST DIMANCHE"],"C'EST MOI QUI DÉCIDE","stade"),
  "plan":K("LE PLAN",["PRÉSIDENT + BUS DANS LA CAGE","NOAH + LORIS EN CONTRE"],"MAËL SUIT","nuit"),
  "vote":P("1-0 EN CONTRE","0-0, LE BUS TIENT","2-1, LE PRÉSIDENT MARQUE","LE SCORE EXACT ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "bus:- stade:wave comm_loris:- jeudi:- dimanche:- plan:- recette:- prochain:- vote:- tague:- stade:happy"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='25',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
