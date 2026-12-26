import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="TON PRONOSTIC ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["fc.genou.en.vrac",13,7],["olympique.de.la.sieste",12,4],["as.pas.de.bol",7,-2],["real.madrimanche",3,-9]]
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["CE SOIR · LA FINALE","olympique.de.la.sieste"],"classement":CL,
 "cartes":{"finale":K("JOUR DE FINALE",["L'INFIRMERIE","EST VIDE"],"MIRACLE DE NOËL","stade"),
  "pronos":K("VOS PRONOSTICS",["RAPHAËL : A","RAYAN : A"],"GENOU GAGNE","violet"),
  "genouilleres":K("LA REVANCHE",["DOUCEMENT","AVEC LES GENOUILLÈRES"],"SIESTE 2-1 IL Y A 4 JOURS","nuit"),
  "plan":K("PLAN DE LA FINALE",["DÉFENSE DEBOUT","JÉREM TIRE DE SA CAGE"],"VOTÉ PAR VOUS","stade"),
  "abonnes":K("36 ABONNÉS",["NOUVEL ABONNÉ","= AVANTAGE CE SOIR"],"ABONNE-TOI","violet"),
  "vote":P("1 - 0","2 - 1","TIRS AU BUT","TON SCORE POUR LA FINALE ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "finale:- stade:wave pronos:- prochain:- genouilleres:- plan:- abonnes:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",25,{"prochain":["CE SOIR · LA FINALE","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_nat":["natgito4","B, 3-3 (4-1","",""]},
 "cartes":{"reveils":K("JOUR DE FINALE",["THÉO : 3 RÉVEILS","EN MÊME TEMPS"],"DRIIIIING","nuit"),
  "dodo":K("TIRS AU BUT ?",["ON VA TOUS","S'ENDORMIR"],"MAIS ON GAGNE","violet"),
  "souvenir":K("IL Y A 4 JOURS",["SIESTE 2 - 1 GENOU","YANIS + ILYAS"],"CORNER DE NAT","stade"),
  "plan":K("LE PLAN",["ATTAQUE RÉVEILLÉE","PERSONNE NE DORT"],"AVANT LE SIFFLET","nuit"),
  "vote":P("SIESTE 1 - 0","TIRS AU BUT","GENOU GAGNE","TON SCORE POUR LA FINALE ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "reveils:- stade:wave comm_nat:- dodo:- souvenir:- plan:- prochain:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{"classement":CL,
 "comms":{"comm_boy":["boylitlleking","D - NUMÉRO 16","",""],
          "comm_jor":["jormiche_theking","COACH JE SUIS","DÉJÀ LE 7. DONC B",""],
          "comm_studio":["studiotest_yt","MOI JE SUIS","N° COMBIEN SVP",""]},
 "cartes":{"numero":K("LE NUMÉRO DE BOY",["C'EST CHOISI","MAIS..."],"PAS CELUI QU'IL VOULAIT","nuit"),
  "septante":K("BOY = 71",["JAUNE ET NOIR","À RAYURES"],"BEAU QUAND MÊME","stade"),
  "toit":K("CE SOIR : FINALE",["GENOU - SIESTE","SOUS LE TOIT"],"STADIUM PAS DE BOL","nuit"),
  "vote":P("LE 22","LE 99","LE 0,5","QUEL NUMÉRO POUR STUDIO ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "numero:- stade:wave comm_boy:- comm_jor:- septante:- comm_studio:- toit:- classement:- vote:- tague:-"),
"real":("real.madrimanche",80,{"classement":CL,
 "cartes":{"detections":K("DÉTECTIONS",["UN SEUL","CANDIDAT"],"CE MATIN","nuit"),
  "personne":K("0 COMMENTAIRE",["SARR TOUT SEUL","CONTRE LE PRÉSIDENT"],"GARDIEN ?","violet"),
  "trois":K("L'ÉPREUVE ?",["PERSONNE N'A VOTÉ","SARR FAIT LES 3"],"ALLEZ SARR","stade"),
  "penaltys":K("ÉPREUVE 1",["3 PÉNALTYS ARRÊTÉS","TIRÉS EN TONGS"],"PAR LE PRÉSIDENT","stade"),
  "saucisse":K("ÉPREUVE 2",["SAUCISSE ATTRAPÉE","EN PLEIN VOL"],"ET MANGÉE","violet"),
  "boue":K("ÉPREUVE 3",["PLONGEON","DANS LA BOUE"],"SARR GARDE SA PLACE","nuit"),
  "finale":K("CE SOIR : FINALE",["GENOU - SIESTE","BARBECUE DEVANT LA TÉLÉ"],"PAS DE MATCH POUR NOUS","stade"),
  "vote":P("GENOU","LA SIESTE","LE BARBECUE","TU ES POUR QUI CE SOIR ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "detections:- stade:wave personne:- trois:- penaltys:- saucisse:- boue:- finale:- vote:- tague:-"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='27',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
