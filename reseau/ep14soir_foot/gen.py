import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
C={
"genou":("fc.genou.en.vrac",34,{"prochain":["DEMAIN · LA REVANCHE","as.pas.de.bol"],
 "comms":{"comm_cherki":["goat.cherki10","COACH JE SUIS","ENFIN ARRIVÉE","JE PÈTE LA FORME"],
          "comm_tilio":["tilio.dmg","LES CÉRÉALES","BATTENT LES TACOS","(CHEZ PAS DE BOL)"]},
 "cartes":{"cherki":K("NOUVELLE STAR",["SES GENOUX","MARCHENT !"],"À L'INFIRMERIE","stade"),
  "medical":K("VISITE MÉDICALE",["2 GENOUX","DANS LE BON SENS"],"1RE FOIS AU CLUB"),
  "titulaire":K("TITULAIRE N°11",["@GOAT.CHERKI10","+ RAYAN À CÔTÉ"],"BIENVENUE","stade"),
  "voteb":K("VOTRE VOTE",["B","DÉFENDRE DEBOUT"],"MERCI STUDIO"),
  "debout":K("DÉFENDRE DEBOUT",["CHEZ NOUS","C'EST UN EXPLOIT"],"ON VA ESSAYER","nuit"),
  "livreur":K("LE LIVREUR DE TACOS",["18H30","PAS AVANT LE MATCH"],"PROMIS","nuit"),
  "caisse":K("CAISSE DU CLUB",["724 EUROS"],"34 JOUEURS"),
  "vote":{"titre":"DEMAIN : ON FAIT QUOI ?","choix":["TOUS EN ATTAQUE","DÉFENDRE DEBOUT","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "cherki:- stade:wave comm_cherki:- medical:- titulaire:- voteb:- debout:- livreur:- prochain:- comm_tilio:- caisse:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · LA REVANCHE","fc.genou.en.vrac"],
 "comms":{"comm_boy":["boylitlleking","JE TIRE COUPS FRANCS","ET CORNERS","MAIS PAS LES PÉNALTYS"],
          "comm_jor":["jormiche_theking","A","",""]},
 "cartes":{"pluie":K("CE SOIR IL PLEUT",["SEULEMENT","SUR LE COACH"],"COMME D'HAB","nuit"),
  "titulaire_boy":K("BOY VEUT",["ÊTRE TITULAIRE","+ 2E CAPITAINE"],"ET ALORS ?","stade"),
  "accorde":K("ACCORDÉ !",["TITULAIRE + VICE-CAPITAINE","COUPS FRANCS + CORNERS"],"@BOYLITLLEKING"),
  "penaltys":K("LES PÉNALTYS ?",["PERSONNE N'EN VEUT","TOUJOURS SUR LA BARRE"],"BONG","nuit"),
  "brassard":K("BRASSARD",["JORMICHE : 1","BOY : LA MOITIÉ"],"PARTAGE","stade"),
  "caisse":K("CAISSE DU CLUB",["1250 EUROS"],"74 JOUEURS"),
  "vote":{"titre":"QUI TIRE LES PÉNALTYS ?","choix":["SNOW","JORMICHE","LE GARDIEN MAXIME"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "pluie:- stade:wave comm_jor:- comm_boy:- titulaire_boy:- accorde:- penaltys:- brassard:- prochain:- caisse:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · APRÈS LA SIESTE","real.madrimanche"],
 "comms":{"comm_nat0":["natgito4","ILYAS MÉRITE MIEUX","IL ÉTAIT LÀ","DEPUIS LE DÉBUT"],
          "comm_nat":["natgito4","DEMAIN JE FAIS LES PASSES D","POUR YANIS ET ILYAS","APRÈS LA SIESTE"],
          "comm_yanis":["x_yanis.dz_x","NAJITO MOI AUSSI","J'ÉTAIS LÀ","DEPUIS LE DÉBUT"],
          "comm_fan":["anime_fan475","QUI VEUT REJOINDRE","LES DORMEURS 26 ?","C'EST OUVERT"]},
 "cartes":{"reveilles":K("GROS PROBLÈME",["DEMAIN ON JOUE","RÉVEILLÉS"],"ZZZ ?!","nuit"),
  "trio":K("LE TRIO EST NÉ",["NAT · YANIS · ILYAS"],"RÉCONCILIÉS","stade"),
  "ultras":K("ULTRAS DORMENT 26",["CONDITION :","CHANTER LES YEUX FERMÉS"],"C'EST OUVERT"),
  "envoi":K("COUP D'ENVOI",["APRÈS LA SIESTE","15H... OU 16H"],"PEUT-ÊTRE","nuit"),
  "caisse":K("26 JOUEURS",["CAISSE :","208 EUROS"],"MERCI !"),
  "vote":{"titre":"CONTRE LE REAL : ON FAIT QUOI ?","choix":["ATTAQUE APRÈS CAFÉ","DÉFENSE ALLONGÉE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "reveilles:- stade:wave comm_nat0:- comm_nat:- comm_yanis:- trio:- comm_fan:- ultras:- prochain:- envoi:- caisse:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",81,{"prochain":["DEMAIN · UN LUNDI...","olympique.de.la.sieste"],
 "comms":{},
 "cartes":{"telephone":K("APPEL À LA LIGUE",["MATCH DIMANCHE ?","ILS ONT RACCROCHÉ"],"BIP BIP BIP","nuit"),
  "plan":K("LE PLAN",["ARRIVER PENDANT","LEUR SIESTE"],"EN CHAUSSETTES","nuit"),
  "pointe":K("BABA EN POINTE",["N°10","MAILLOT EN OR"],"BRILLE DANS LE NOIR","stade"),
  "banc":K("LES 4 MANNEQUINS",["VIENNENT AUSSI"],"ILS NE RONFLENT PAS"),
  "bus":K("LE BUS",["PLEIN D'ESSENCE","+ SAUCISSES"],"BARBECUE","stade"),
  "zero":K("VOTES DU JOUR",["0","COMMENTAIRE"],"AÏE","nuit"),
  "mannequins":K("SI PERSONNE NE VOTE",["LES MANNEQUINS","DÉCIDENT"],"ON COMPTE SUR TOI"),
  "caisse":K("CAISSE DU CLUB",["1343 EUROS"],"81 JOUEURS"),
  "vote":{"titre":"DEMAIN : ON FAIT QUOI ?","choix":["ATTAQUE PENDANT LA SIESTE","BUS + MANNEQUINS","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI DÉTESTE","LE LUNDI")}},
 "telephone:- stade:wave prochain:- plan:- pointe:- banc:- bus:- zero:- mannequins:- caisse:- vote:- tague:- stade:wave"),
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
