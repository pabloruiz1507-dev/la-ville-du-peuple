import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["CE SOIR · LA REVANCHE","as.pas.de.bol"],
 "comms":{"comm_studio":["studiotest_yt","UN NOUVEAU JOUEUR INCONNU","VIENT ME REMPLACER ?!","C'EST MOI L'AILIER GAUCHE"],
          "comm_raph":["mr_raphael_6938","JE SUIS PASSÉ OÙ","COACH ??",""]},
 "cartes":{"genoux":K("JOUR DE MATCH",["LA REVANCHE","DE LA FINALE"],"AÏE MES GENOUX","nuit"),
  "voteb":K("VOTRE VOTE",["B","DÉFENDRE DEBOUT"],"TOUT LE MATCH","stade"),
  "cherki":K("MÊME POSTE",["CHERKI : 2 GENOUX NEUFS","STUDIO : PAS CONTENT"],"AILIER GAUCHE","nuit"),
  "solution":K("SOLUTION DU COACH",["1RE MI-TEMPS : CHERKI","2E MI-TEMPS : STUDIO"],"À GAUCHE","stade"),
  "supporter":K("RAPHAËL",["SUPPORTER","AU PREMIER RANG"],"DEBOUT AUSSI"),
  "gardien":K("DANS LES BUTS",["@JEREM64160","GANTS 40 EUROS"],"RIEN NE RENTRE","stade"),
  "caisse":K("CAISSE DU CLUB",["724 EUROS"],"33 JOUEURS"),
  "vote":{"titre":"TON PRONOSTIC ?","choix":["GENOU GAGNE","MATCH NUL","PAS DE BOL GAGNE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC"),
  "manque":K("33 JOUEURS",["IL EN MANQUE UN","DEPUIS HIER"],"ABONNE-TOI","nuit")}},
 "genoux:- stade:wave voteb:- comm_studio:- cherki:- solution:- comm_raph:- supporter:- gardien:- caisse:- prochain:- vote:- tague:- manque:-"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["CE SOIR · LA REVANCHE","fc.genou.en.vrac"],
 "comms":{"comm_leo":["leonardariportmann","JPREND LES PENALTYS","COACH",""],
          "comm_anniv":["jormiche_theking","AUJOURD'HUI C'EST","L'ANNIVERSAIRE","DE TILIO"],
          "comm_tilio":["tilio.dmg","IL VA FALLOIR","QUE JE REVIENNE","AU HAUT NIVEAU"]},
 "cartes":{"soleil":K("JOUR DE REVANCHE",["IL NE PLEUT PAS"],"PAS ENCORE...","nuit"),
  "penaltys":K("VOTE B : PÉNALTYS",["@JORMICHE_THEKING"],"TIREUR OFFICIEL","stade"),
  "equipe":K("L'ÉQUIPE DE LA FINALE",["BOY : COUPS FRANCS","SNOW : DEVANT"],"TILIO TITULAIRE","stade"),
  "caisse":K("CAISSE DU CLUB",["1250 EUROS"],"74 JOUEURS"),
  "vote":{"titre":"TON PRONOSTIC ?","choix":["PAS DE BOL GAGNE","MATCH NUL","GENOU GAGNE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "soleil:- stade:wave penaltys:- comm_leo:- comm_anniv:- comm_tilio:- equipe:- caisse:- prochain:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · APRÈS LA SIESTE","real.madrimanche"],
 "comms":{"comm_raph":["raphaelpoujade","LA TACTIQUE A","ET JE VAIS FAIRE","UNE PASSE DÉCISIVE"]},
 "cartes":{"reveil":K("RÉVEIL 14H05",["AUJOURD'HUI","ON JOUE"],"ZZZ ?!","nuit"),
  "votea":K("VOTRE VOTE",["A","ATTAQUE APRÈS CAFÉ"],"3 CAFÉS CHACUN","stade"),
  "trio":K("LE TRIO",["NAT · YANIS · ILYAS"],"2 SUR 3 RÉVEILLÉS","stade"),
  "ultras":K("ULTRAS DORMENT 26",["ILS CHANTENT","LES YEUX FERMÉS"],"ZZZ ALLEZ ZZZ"),
  "alerte":K("ALERTE",["LE REAL VEUT VENIR","PENDANT NOTRE SIESTE"],"EN CHAUSSETTES","nuit"),
  "oeil":K("CONSIGNE DU COACH",["SIESTE AVEC","UN ŒIL OUVERT"],"OBLIGATOIRE","nuit"),
  "caisse":K("26 JOUEURS",["CAISSE :","208 EUROS"],"MERCI !"),
  "vote":{"titre":"TON PRONOSTIC ?","choix":["LA SIESTE GAGNE","MATCH NUL","LE REAL GAGNE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "reveil:- stade:wave votea:- comm_raph:- trio:- ultras:- alerte:- oeil:- caisse:- prochain:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",81,{"prochain":["CE SOIR · UN LUNDI","olympique.de.la.sieste"],
 "comms":{"comm_baba":["babacxr_nd","MERCI COACH","LA A",""],
          "comm_mael":["mael_34210","EN TANT QU'ULTRA","JE SUPPORTERAI CE CLUB","HALA MADRIMANCHE"]},
 "cartes":{"lundi":K("C'EST LUNDI",["ET ON JOUE","QUAND MÊME"],"LE PRÉSIDENT PLEURE","nuit"),
  "plan":K("VOTE A",["ATTAQUE PENDANT","LEUR SIESTE"],"EN CHAUSSETTES","nuit"),
  "pointe":K("BABA EN POINTE",["N°10","MAILLOT EN OR"],"IL BRILLE DÉJÀ","stade"),
  "ultra":K("1ER ULTRA DU CLUB",["@MAEL_34210","+ SON ÉCHARPE"],"POUR TOUJOURS","stade"),
  "banc":K("LES 4 MANNEQUINS",["RESTENT SUR LE BANC"],"VEXÉS"),
  "caisse":K("CAISSE DU CLUB",["1343 EUROS"],"81 JOUEURS"),
  "vote":{"titre":"TON PRONOSTIC ?","choix":["LE REAL GAGNE","MATCH NUL","LA SIESTE GAGNE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI DÉTESTE","LE LUNDI")}},
 "lundi:- stade:wave comm_baba:- plan:- pointe:- comm_mael:- ultra:- banc:- caisse:- prochain:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='15',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
