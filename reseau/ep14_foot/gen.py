import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
C={
"real":("real.madrimanche",81,{"prochain":["DEMAIN · SAISON 2 · J1","olympique.de.la.sieste"],
 "comms":{"comm_marie":["marietherique","ON ACHÈTE","UNE VRAIE ÉQUIPE","VOTE : VRAI ATTAQUANT"],
          "comm_baba":["babacxr_nd","METTEZ-MOI EN POINTE","+ LE NUMÉRO 10","ET ON GAGNE"]},
 "cartes":{"dimanche":{"titre":"DIMANCHE","lignes":["LE SEUL JOUR","OÙ LE REAL JOUE"],"bas":"ET PAS DE MATCH","fond":"stade"},
  "lundi":{"titre":"SAISON 2 · J1","lignes":["DEMAIN","UN LUNDI..."],"bas":"LE PRÉSIDENT EST EN DEUIL","fond":"nuit"},
  "equipe":{"titre":"UNE VRAIE ÉQUIPE ?","lignes":["TROP CHER","MAIS L'ATTAQUANT..."],"bas":"ON L'A DÉJÀ","fond":"violet"},
  "pointe":{"titre":"BABA","lignes":["N°10","+ EN POINTE"],"bas":"NOTRE VRAI ATTAQUANT","fond":"stade"},
  "maillot":{"titre":"MAILLOT N°10","lignes":["FLOQUÉ EN OR","150 EUROS"],"bas":"POUR BABA","fond":"violet"},
  "banc":{"titre":"LES 4 MANNEQUINS","lignes":["SUR LE BANC"],"bas":"0 PROTESTATION","fond":"stade"},
  "abonnes":{"titre":"+1 ABONNÉ","lignes":["81 JOUEURS"],"bas":"BIENVENUE !","fond":"violet"},
  "caisse":{"titre":"CAISSE DU CLUB","lignes":["1493 - 150","= 1343 EUROS"],"bas":"TOUJOURS LES PLUS RICHES","fond":"violet"},
  "sieste":{"titre":"LEUR SIESTE","lignes":["PEUT DURER","JUSQU'À MARDI"],"bas":"ZZZ...","fond":"nuit"},
  "vote":{"titre":"DEMAIN : ON FAIT QUOI ?","choix":["ATTAQUE PENDANT LA SIESTE","BUS + MANNEQUINS","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI NE SE RÉVEILLE","QUE LE DIMANCHE")}},
 "dimanche:- stade:wave lundi:- comm_marie:- equipe:- comm_baba:- pointe:- maillot:- banc:- abonnes:- caisse:- prochain:- sieste:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · LA REVANCHE","fc.genou.en.vrac"],
 "comms":{"comm_vote":["boylitlleking","A","+ JORMICHE : A","DÉFILÉ EN BUS"],
          "comm_jormiche":["jormiche_theking","A ET JE DEVIENS","OFFICIELLEMENT","CAPITAINE"],
          "comm_tilio":["tilio.dmg","LES CÉRÉALES","BATTENT LES TACOS","CHEZ GENOU"]},
 "cartes":{"bus":{"titre":"DÉFILÉ EN BUS","lignes":["DEVINEZ","LA SUITE..."],"bas":"CHAMPIONS !","fond":"stade"},
  "location":{"titre":"BUS : 200 EUROS","lignes":["ARRIVÉ À L'HEURE","1RE FOIS !"],"bas":"DANS L'HISTOIRE DU CLUB","fond":"violet"},
  "panne":{"titre":"EN PANNE","lignes":["AU BOUT DE","3 MÈTRES"],"bas":"CLASSIQUE","fond":"nuit"},
  "pied":{"titre":"DÉFILÉ À PIED","lignes":["AVEC LA COUPE","SOUS MON NUAGE"],"bas":"ALLEZ PAS DE BOL","fond":"stade"},
  "coupe":{"titre":"LA COUPE","lignes":["A UN PEU FONDU"],"bas":"ELLE BRILLE ENCORE","fond":"violet"},
  "brassard":{"titre":"CAPITAINE","lignes":["@JORMICHE_THEKING"],"bas":"NE LE PERDS PAS SOUS LA PLUIE","fond":"stade"},
  "caisse":{"titre":"CAISSE DU CLUB","lignes":["1450 - 200","= 1250 EUROS"],"bas":"74 JOUEURS","fond":"violet"},
  "zero":{"titre":"SAISON 2","lignes":["TOUT LE MONDE","À 0 POINT"],"bas":"MÊME LES CHAMPIONS","fond":"nuit"},
  "vote":{"titre":"LA REVANCHE : ON FAIT QUOI ?","choix":["ÉQUIPE DE LA FINALE","DÉFENDRE LE TITRE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "bus:- stade:wave comm_vote:- location:- panne:- pied:- coupe:- comm_jormiche:- brassard:- comm_tilio:- prochain:- caisse:- zero:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · APRÈS LA SIESTE","real.madrimanche"],
 "comms":{"comm_yanis":["x_yanis.dz_x","MERCI POUR LE BRASSARD","JE VAIS PAS","VOUS DÉCEVOIR"],
          "comm_yanis2":["x_yanis.dz_x","ON VA CHERCHER","LA FINALE","DE LA SAISON 2"],
          "comm_nat":["natgito4","ILYAS MÉRITE MIEUX","IL ÉTAIT LÀ","DEPUIS LE DÉBUT"],
          "comm_fan":["anime_fan475","JOUEUR OU","1ER ULTRA","GROUPE DORMENT 26"]},
 "cartes":{"protest":{"titre":"LE BRASSARD","lignes":["QUELQU'UN","PROTESTE..."],"bas":"PENDANT LA SIESTE","fond":"nuit"},
  "vice":{"titre":"VICE-CAPITAINE","lignes":["@ILYAS.N81","1/2 BRASSARD + COUVERTURE"],"bas":"MÉRITÉ","fond":"violet"},
  "ultras":{"titre":"ULTRAS DORMENT 26","lignes":["ADOPTÉ !","CHANTS APRÈS 16H"],"bas":"PAS AVANT","fond":"stade"},
  "caisse":{"titre":"26 JOUEURS","lignes":["CAISSE :","208 EUROS"],"bas":"MERCI !","fond":"violet"},
  "dimanche":{"titre":"LE DIMANCHE","lignes":["ON DORT","TOUTE LA JOURNÉE"],"bas":"DONC MATCH LUNDI","fond":"nuit"},
  "envoi":{"titre":"COUP D'ENVOI","lignes":["APRÈS LA SIESTE","15H... OU 16H"],"bas":"PEUT-ÊTRE","fond":"stade"},
  "vote":{"titre":"CONTRE LE REAL : ON FAIT QUOI ?","choix":["ATTAQUE APRÈS CAFÉ","DÉFENSE ALLONGÉE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "protest:- stade:wave comm_yanis:- comm_yanis2:- comm_nat:- vice:- comm_fan:- ultras:- ultras:- caisse:- prochain:- dimanche:- envoi:- vote:- tague:- stade:wave"),
"genou":("fc.genou.en.vrac",34,{"prochain":["DEMAIN · LA REVANCHE","as.pas.de.bol"],
 "comms":{"comm_oyan":["oyan_fp","BBBBBBBB","LE LIVREUR DES TACOS","JOUE GARDIEN"],
          "comm_jerem":["jerem64160","METS-MOI GARDIEN","RIEN NE RENTRERA","DANS MA CAGE"],
          "comm_studio":["studiotest_yt","MAIS JE SUIS","JOUEUR PAS COACH","MESSAGE REÇU"],
          "comm_rayan":["goat_rayan_10","J'AI PEUR QU'ON QUITTE","LE CLUB MOI ET CHERKI","RAYAN, TU RESTES"],
          "comm_tilio":["tilio.dmg","LES CÉRÉALES","BATTENT LES TACOS","DEMAIN ON VERRA"]},
 "cartes":{"livreur":{"titre":"NOUVEAU GARDIEN ?","lignes":["LE LIVREUR","DE TACOS"],"bas":"ENFIN, PRESQUE","fond":"stade"},
  "voteb":{"titre":"VOTE D'HIER","lignes":["B","UN VRAI GARDIEN"],"bas":"MERCI !","fond":"violet"},
  "retard":{"titre":"LE LIVREUR","lignes":["20 MIN","DE RETARD"],"bas":"COMME LES TACOS","fond":"nuit"},
  "penalties":{"titre":"DUEL DE PENALTIES","lignes":["LIVREUR : 0 ARRÊT","UN TACOS PAR MAIN"],"bas":"AÏE","fond":"stade"},
  "gardien":{"titre":"GARDIEN TITULAIRE","lignes":["@JEREM64160","TOUT ARRÊTÉ"],"bas":"BIENVENUE","fond":"violet"},
  "fournisseur":{"titre":"FOURNISSEUR OFFICIEL","lignes":["LE LIVREUR","18H30 PILE"],"bas":"PROMIS","fond":"nuit"},
  "sifflet":{"titre":"LE SIFFLET","lignes":["RETOURNE","DANS LE TIROIR"],"bas":"STUDIO = AILIER","fond":"stade"},
  "caisse":{"titre":"CAISSE DU CLUB","lignes":["764 - 40 (GANTS)","= 724 EUROS"],"bas":"34 JOUEURS","fond":"violet"},
  "vote":{"titre":"LA REVANCHE : ON FAIT QUOI ?","choix":["TOUS EN ATTAQUE","DÉFENDRE DEBOUT","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI MANGE","AVANT LE SPORT")}},
 "livreur:- stade:wave voteb:- comm_oyan:- retard:- comm_jerem:- penalties:- gardien:- fournisseur:- comm_studio:- sifflet:- comm_rayan:- caisse:- comm_tilio:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='14',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
