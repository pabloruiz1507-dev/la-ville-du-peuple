import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["DEMAIN SOIR · À DOMICILE","olympique.de.la.sieste"],
 "comms":{"comm_studio":["studiotest_yt","B","",""]},
 "cartes":{"choc":K("DEMAIN SOIR",["GENOU CONTRE SIESTE","LES DEUX PREMIERS"],"L'UN DES DEUX VA DORMIR","nuit"),
  "infirm":K("LA SIESTE VEUT DORMIR",["DANS NOTRE","INFIRMERIE"],"AVANT LE MATCH","nuit"),
  "tresor":K("NOTRE TRÉSOR",["L'INFIRMERIE","PLUS GRANDE QUE LE STADE"],"10 LITS... ET PLUS","stade"),
  "lits":K("LOCATION",["11 LITS × 10 EUROS","= 110 EUROS"],"LES AFFAIRES SONT LES AFFAIRES"),
  "caisse":K("CAISSE DU CLUB",["939 EUROS"],"33 JOUEURS"),
  "recette":K("DEMAIN",["1 ABONNÉ = 1 SPECTATEUR","= 5 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":{"titre":"TACTIQUE DE DEMAIN ?","choix":["ATTAQUE À CLOCHE-PIED","DÉFENSE DEBOUT","TON IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "choc:- stade:wave prochain:- comm_studio:- infirm:- tresor:- lits:- caisse:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN SOIR · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_jor":["jormiche_theking","COACH C UN MIRACLE","LE MÉDECIN M'A GUÉRI","JE GARDE LE BRASSARD"],
          "comm_boy":["boylitlleking","JE PEUX ÊTRE CAPITAINE","JE METS 2 BUTS","ET 1 PASSE DÉCISIVE"],
          "comm_tit":["lefebvre.titouan","MOI JE VEUX BIEN","PORTER LE BRASSARD","POUR HONORER LE CLUB"]},
 "cartes":{"miracle":K("MIRACLE",["JORMICHE","GUÉRI"],"EN UNE NUIT","stade"),
  "medecin":K("UN MÉDECIN",["CHEZ PAS DE BOL"],"PREMIÈRE FOIS QU'ON A DE LA CHANCE"),
  "beq":K("BÉQUILLES",["RENDUES","AU FC GENOU"],"MERCI !","stade"),
  "espion":K("STUDIO VOTE LÉONARD",["MAIS IL JOUE","À GENOU"],"ENCORE UN ESPION","nuit"),
  "vote":{"titre":"TACTIQUE DE DEMAIN ?","choix":["JORMICHE DRIBBLE TOUT","BOY EN POINTE","TON IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "miracle:- stade:wave comm_jor:- medecin:- beq:- comm_boy:- comm_tit:- espion:- prochain:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN SOIR · CHEZ GENOU","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","IL M'AVAIT PIQUÉ MES","CHAUSSETTES PENDANT LE","MATCH, J'SUIS ALLÉ LES RÉCUP"]},
 "cartes":{"dodo":K("DEMAIN SOIR",["ON DORT","CHEZ L'ENNEMI"],"ET ON A PAYÉ","nuit"),
  "votea":K("VOTE A",["DORMIR DANS","L'INFIRMERIE DE GENOU"],"AVANT LE MATCH","stade"),
  "lits":K("11 LITS × 10 EUROS",["- 110 EUROS","CAISSE : 128 EUROS"],"ZZZ"),
  "nat":K("L'ESPION",["NAT","S'EXPLIQUE"],"ENFIN","nuit"),
  "chaussettes":K("LE REAL",["JOUAIT EN","CHAUSSETTES"],"VOLEURS !","nuit"),
  "cafe":K("PROGRAMME DE DEMAIN",["1. SIESTE","2. TROIS CAFÉS","3. ON ATTAQUE"],"26 JOUEURS","stade"),
  "vote":{"titre":"TACTIQUE DE DEMAIN ?","choix":["ATTAQUE APRÈS LE CAFÉ","DÉFENSE ALLONGÉE","TON IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "dodo:- stade:wave votea:- lits:- nat:- comm_nat:- chaussettes:- cafe:- prochain:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",79,{"prochain":["DEMAIN SOIR · À LA MAISON","as.pas.de.bol"],
 "comms":{"comm_mael":["mael_34210","JE M'ENGAGE À TOUT FAIRE","POUR GAGNER LE MATCH","ET LA SAISON"],
          "comm_baba":["babacxr_nd","MOI","",""],
          "comm_loris":["loris.gaba","METS MOI MDC","LES MILIEUX SE","BAVENT DESSUS"]},
 "cartes":{"brassard":K("DEMAIN",["UN ULTRA","CAPITAINE"],"VOUS L'AVEZ VOULU","nuit"),
  "votec":K("VOTE C · 4 VOIX",["MAËL L'ULTRA","CAPITAINE"],"CONTRE PAS DE BOL","stade"),
  "ultras":K("LES ULTRAS",["MAËL + NOAH"],"ILS SONT DEUX !","stade"),
  "chaussettes":K("L'ESPION DIT",["IL VENAIT CHERCHER","SES CHAUSSETTES"],"ON LES GARDE","nuit"),
  "vote":{"titre":"TACTIQUE DE DEMAIN ?","choix":["ATTAQUE TOTALE","ON GARE LE BUS","TON IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI MÉRITE","LE BRASSARD")}},
 "brassard:- stade:wave votec:- comm_mael:- comm_baba:- comm_loris:- ultras:- chaussettes:- prochain:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='16',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
