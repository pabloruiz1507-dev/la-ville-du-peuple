import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(t,a,b,c): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["DEMAIN · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_oyan":["oyan_fp","J'AVAIS OUBLIÉ","D'ENLEVER LA SAUCE","ALGÉRIENNE DU TACOS"],
          "comm_raph":["mr_raphael_6938","INCROYABLE","MON PREMIER BUT","SANS ME BLESSER"]},
 "cartes":{"premiers":K("CE MATIN",["1ERS DU CLASSEMENT","6 POINTS"],"LES GENOUX TIENNENT","stade"),
  "votea":K("VOTE A",["DÉFENSE DEBOUT","VENDREDI AUSSI"],"JÉREM · STUDIO","stade"),
  "genouilleres":K("VOTE B (BONUS)",["GENOUILLÈRES EN OR ?","EN CHOCOLAT DORÉ"],"BUDGET OBLIGE","violet"),
  "prix":K("2 EUROS × 11 JOUEURS",["= 22 EUROS"],"NE PAS LES MANGER","nuit"),
  "glace":K("CÉLÉBRATION",["UNE POCHE DE GLACE"],"PAR HABITUDE","nuit"),
  "vote":P("HOMME DU MATCH ?","OYAN","BENJI","RAPHAËL"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "premiers:- stade:wave votea:- genouilleres:- prix:- comm_oyan:- comm_raph:- glace:- prochain:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",75,{"prochain":["DEMAIN · À DOMICILE","olympique.de.la.sieste"],
 "comms":{"comm_tilio":["tilio.dmg","UNE DES MEILLEURES","PERFS DE L'HISTOIRE","DU CLUB"],
          "comm_luca":["lucarismatrique","TILIO C'EST","L'HOMME DE L'OMBRE",""],
          "comm_jor":["jormiche_theking","ATTAQUER PLUS","ET JOUER EN","CONTRE-ATTAQUE"]},
 "cartes":{"choc":K("CE MATIN",["ENCORE SOUS LE CHOC","DE LA REMONTADA"],"4-3 CHEZ LE REAL","nuit"),
  "valide":K("IDÉE VALIDÉE",["ON ATTAQUE","EN CONTRE"],"LE COACH SIGNE","stade"),
  "boy":K("COUPS FRANCS",["C'EST BOY"],"2 BUTS MERCREDI","stade"),
  "chat":K("LE CHAT NOIR",["VEUT LA TRIBUNE","PRÉSIDENTIELLE"],"NÉGOCIATIONS EN COURS","nuit"),
  "vote":P("QUI MARQUE EN 1ER ?","BOY","JORMICHE","SNOW"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "choc:- stade:wave comm_tilio:- comm_luca:- comm_jor:- valide:- boy:- chat:- prochain:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_yanis":["x_yanis.dz_x","IL FAUT SE RÉVEILLER","ON VA CHERCHER","LE TITRE"],
          "comm_nat":["natgito4","PROCHAIN MATCH","FACE À PAS DE BOL","ON GAGNE ET A"],
          "comm_fan":["anime_fan475","J'AI CHANTÉ AUSSI FORT","QUE LES STÉPHANOIS","À GEOFFROY-GUICHARD"]},
 "cartes":{"maj":K("CE MATIN",["UN MESSAGE","EN MAJUSCULES"],"TOUT LE MONDE DEBOUT","nuit"),
  "titre":K("LE TITRE ?!",["LE COACH S'ASSOIT","PUIS S'ALLONGE"],"ZZZ","nuit"),
  "cafes":K("4 CAFÉS × 26 JOUEURS",["= 104 CAFÉS","= 104 EUROS"],"LA CAISSE PLEURE","violet"),
  "oreiller":K("RAPPEL",["NAT DOIT UNE PASSE D","À YANIS"],"ÉCRIT SUR L'OREILLER","nuit"),
  "vote":P("QUI S'ENDORT EN 1ER ?","LE GARDIEN","NAT","LE COACH"),
  "tague":T("QUI S'ENDORT","PARTOUT")}},
 "maj:- stade:wave comm_yanis:- titre:- comm_nat:- cafes:- oreiller:- comm_fan:- prochain:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_faye":["faye_7_sn","B","",""],
          "comm_loris":["loris.gaba","PRÉSIDENT DON DIMANCHE","VIENS JOUER","SUR LE TERRAIN"],
          "comm_mael":["mael_34210","LES DÉFAITES SONT","UNE LEÇON. J'OUVRIRAI","QUAND MÊME MON KEBAB"],
          "comm_teddy":["teddya_8","JE VEUX ÊTRE","UN HATER DU CLUB","STP"]},
 "cartes":{"crampons":K("CE MATIN",["LE PRÉSIDENT","ACHÈTE DES CRAMPONS"],"HISTORIQUE","nuit"),
  "defense":K("6H DU MATIN",["DOUBLE ENTRAÎNEMENT","DÉFENSE"],"COACH MARIE · UN JEUDI","stade"),
  "banc":K("DEMAIN",["DON DIMANCHE","SUR LE BANC"],"CRAMPONS + CHAÎNE EN OR","violet"),
  "vote":P("LE PRÉSIDENT ENTRE ?","OUI, DÈS LE DÉBUT","SI ON MÈNE","JAMAIS, KEBAB"),
  "tague":T("QUI LÂCHE TOUT","À LA FIN")}},
 "crampons:- stade:wave comm_faye:- defense:- comm_loris:- banc:- comm_mael:- comm_teddy:- prochain:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='18',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
