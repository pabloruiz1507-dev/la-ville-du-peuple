import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c): return {"titre":"TON PRONOSTIC ?","choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["CE SOIR · À DOMICILE","olympique.de.la.sieste"],
 "comms":{},
 "cartes":{"debout":K("CE SOIR",["ON JOUE DEBOUT","TOUT LE MATCH"],"MÊME LE GARDIEN","nuit"),
  "voteb":K("VOTE B · 3 VOIX",["DÉFENSE DEBOUT"],"BENJI · OYAN · STUDIO","stade"),
  "genoux":K("PROBLÈME",["90 MINUTES DEBOUT","AVEC NOS GENOUX"],"ÇA VA CRAQUER","nuit"),
  "infirm":K("INFIRMERIE PLEINE",["LA SIESTE EST ARRIVÉE","AVEC SES OREILLERS"],"À MIDI","nuit"),
  "lits":K("11 LITS QUI RONFLENT",["+ 110 EUROS"],"AUCUN REGRET"),
  "recette":K("CE SOIR",["33 ABONNÉS × 5 EUROS","= 165 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("GENOU GAGNE","MATCH NUL","LA SIESTE GAGNE"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "debout:- stade:wave voteb:- genoux:- infirm:- lits:- prochain:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · CHEZ GENOU","fc.genou.en.vrac"],
 "comms":{"comm_yanis":["x_yanis.dz_x","ON VA ALLER CHERCHER","LES 3 POINTS",""],
          "comm_nat":["natgito4","JE FAIS DEUX PASSES","UNE À ILYAS","ET UNE À YANIS"]},
 "cartes":{"dodo":K("CET APRÈS-MIDI",["ON DORT","CHEZ L'ENNEMI"],"CE SOIR ON LE RÉVEILLE","nuit"),
  "personne":K("VOTE TACTIQUE",["0 VOTE"],"TOUT LE MONDE DORMAIT","nuit"),
  "votea":K("DÉCISION DU COACH",["A : ON ATTAQUE","APRÈS LE CAFÉ"],"EN MAJUSCULES","stade"),
  "programme":K("PROGRAMME",["15H SIESTE CHEZ GENOU","19H TROIS CAFÉS","21H ON ATTAQUE"],"ZZZ... GO !","violet"),
  "caisse":K("26 JOUEURS",["26 × 5 EUROS","= 130 EUROS"],"LES LITS SONT PAYÉS","stade"),
  "vote":P("LA SIESTE GAGNE","MATCH NUL","GENOU GAGNE"),
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "dodo:- stade:wave personne:- comm_yanis:- votea:- comm_nat:- programme:- prochain:- caisse:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,{"prochain":["CE SOIR · À LA MAISON","as.pas.de.bol"],
 "comms":{"comm_noah":["noah.maury.792","C : PRESSING","ÉTOUFFANT","PRESSING INTENSIF"],
          "comm_mael":["mael_34210","J'EMMÈNE 15 EUROS","ET JE PAYE LE TACOS","À TOUT LE MONDE"],
          "comm_loris":["loris.gaba","MAËL CAPITAINE","JE VAIS METTRE","DES CAVIARS À MAËL"],
          "comm_teddy":["teddya_8","JE VEUX FAIRE PARTIE","DES HATERS DU CLUB",""]},
 "cartes":{"pressing":K("CE SOIR",["ON ÉTOUFFE","PAS DE BOL"],"LITTÉRALEMENT","nuit"),
  "tacos":K("15 EUROS / 80 JOUEURS",["= 19 CENTIMES","LE TACOS"],"ON PARTAGE"),
  "recette":K("CE SOIR",["80 ABONNÉS × 5 EUROS","= 400 EUROS"],"SANTIAGO BARBECUE","stade"),
  "vote":P("LE REAL GAGNE","MATCH NUL","PAS DE BOL GAGNE"),
  "tague":T("QUI NE COURT","JAMAIS")}},
 "pressing:- stade:wave comm_noah:- prochain:- comm_mael:- tacos:- comm_loris:- comm_teddy:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",75,{"prochain":["CE SOIR · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_leo":["leonardariportmann","C'EST MOI LE CAPITAINE","DÉSO FRÉROT",""],
          "comm_boy":["boylitlleking","B JE SUIS EN POINTE","ET UNE PASSE DÉCISIVE","POUR JORMICHE"]},
 "cartes":{"deux":K("CE SOIR",["2 CAPITAINES","1 SEUL BRASSARD"],"AÏE","nuit"),
  "brassard":K("DÉCISION DU COACH",["1RE MI-TEMPS : JORMICHE","2E MI-TEMPS : LÉONARD"],"PARTAGE ÉQUITABLE","stade"),
  "votea":K("VOTE A",["JORMICHE DRIBBLE","TOUT LE MONDE"],"2 VOIX","stade"),
  "chat":K("ALERTE",["UN CHAT NOIR","PRÈS DU STADE"],"PAS LE NÔTRE... ?","nuit"),
  "recette":K("CE SOIR",["75 ABONNÉS × 5 EUROS","= 375 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("PAS DE BOL GAGNE","MATCH NUL","LE REAL GAGNE"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "deux:- stade:wave comm_leo:- brassard:- votea:- comm_boy:- prochain:- chat:- recette:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='17',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
