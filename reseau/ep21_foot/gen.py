import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["CE SOIR · À LA MAISON","as.pas.de.bol"],
 "comms":{"comm_benji":["benjip648","A OYAN ET MOI","ON EST PRÊTS",""],
          "comm_fabio":["fabio_coppolino","JE SUIS L'ARBITRE","DE TOUCHE MAIS JE","METS QUE DES LUCARNES"],
          "comm_jerem":["jerem64160","F MOI LE GARDIEN","JE MARQUE",""]},
 "cartes":{"gardien":K("CE SOIR",["DÉFENSE DEBOUT","LE GARDIEN ATTAQUE ?"],"NORMAL","nuit"),
  "neuf":K("CLASSEMENT",["9 POINTS SUR 9","INFIRMERIE VIDE"],"POUR UNE FOIS","stade"),
  "champion":K("EN FACE",["PAS DE BOL","CHAMPION SAISON 1"],"+ TIKI-TAKA","nuit"),
  "recette":K("CE SOIR",["33 ABONNÉS × 5 EUROS","= 165 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("1-0 POUR NOUS","2-2","LE GARDIEN MARQUE"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "gardien:- stade:wave comm_benji:- comm_fabio:- comm_jerem:- neuf:- champion:- recette:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_yanis":["x_yanis.dz_x","NAT IL FAUT","QUE TU MARQUES",""],
          "comm_nat":["natgito4","A B ET C","ET MOI TROIS","PASSES D"]},
 "cartes":{"reveil":K("CE SOIR",["ON ATTAQUE","RÉVEILLÉS"],"ENFIN, PRESQUE","nuit"),
  "votes":K("VOTE D'HIER",["A : ATTAQUE RÉVEILLÉE"],"YANIS · NAT","stade"),
  "programme":K("PROGRAMME",["14H SIESTE","19H TROIS CAFÉS","21H ON ATTAQUE"],"ZZZ... GO !","violet"),
  "bbq":K("ATTENTION",["BARBECUE","DANS LES CAGES DU REAL"],"RISQUE DE SIESTE DIGESTIVE","nuit"),
  "classement":K("CLASSEMENT",["2E · 6 POINTS","GENOU 1ER · 9 POINTS"],"ON RESTE COLLÉS ?","stade"),
  "recette":K("CE SOIR",["26 ABONNÉS × 5 EUROS","= 130 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("NAT, ENFIN","YANIS","PERSONNE, ON DORT","QUI MARQUE CE SOIR ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "reveil:- stade:wave votes:- comm_yanis:- comm_nat:- programme:- bbq:- classement:- recette:- vote:- tague:-"),
"real":("real.madrimanche",80,{"prochain":["CE SOIR · À LA MAISON","olympique.de.la.sieste"],
 "comms":{"comm_loris":["loris.gaba","ON VA POSER LE","BARBECUE AUX CAGES","ET ON VA GAGNER"],
          "comm_noah":["noah.maury.792","LE BARBECUE","DANS LES CAGES","ON JOUE EN CONTRE"],
          "comm_mael":["mael_34210","AVEC CETTE ÉQUIPE","ON EST CAPABLE","DE FAIRE LE B ET C"]},
 "cartes":{"bbq":K("CE SOIR",["UN BARBECUE","DANS NOS CAGES"],"VOTÉ PAR VOUS","nuit"),
  "votes":K("VOTE D'HIER",["C : BARBECUE CAGES","B : CONTRE-ATTAQUES"],"LORIS · NOAH · MAËL","stade"),
  "sarr":K("GARDIEN : SARR",["NOUVEL ÉQUIPEMENT","PINCE À SAUCISSES"],"POUR LES ARRÊTS DIFFICILES","violet"),
  "sieste":K("EN FACE",["LA SIESTE · 2E","VENUE EN DORMANT"],"DANS LE BUS","nuit"),
  "zero":K("CLASSEMENT",["0 POINT EN 3 MATCHS"],"CE SOIR ON GAGNE","nuit"),
  "recette":K("CE SOIR",["80 ABONNÉS × 5 EUROS","= 400 EUROS"],"SANTIAGO BARBECUE","stade"),
  "vote":P("1-0 POUR NOUS","2-2","BUT CONTRE SON CAMP"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "bbq:- stade:wave votes:- comm_loris:- comm_noah:- comm_mael:- sarr:- sieste:- zero:- recette:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["CE SOIR · CHEZ GENOU","fc.genou.en.vrac"],
 "comms":{"comm_boy":["boylitlleking","A STÉPHANE ET MOI","MILIEU","1 PASSE D CHACUN"],
          "comm_jor":["jormiche_theking","A ET CETTE FOIS","MON ENROULÉ","MAGIQUE"],
          "comm_titouan":["lefebvre.titouan","A ET ON SE PREND","AUCUN BUT",""]},
 "cartes":{"plan":K("CE SOIR",["CHEZ LE 1ER","AVEC UN PLAN"],"POUR UNE FOIS","nuit"),
  "votes":K("VOTE D'HIER",["A : TIKI-TAKA"],"BOY · JORMICHE","stade"),
  "tableau":K("PEP MATH",["300 PASSES","AVANT DE TIRER"],"MINIMUM","violet"),
  "genou":K("EN FACE",["GENOU · 9 POINTS","DÉFENSE DEBOUT"],"DÉJÀ BATTUS 3-1","nuit"),
  "chat":K("LE CHAT NOIR",["ASSIS DANS","LA TRIBUNE ADVERSE"],"BON SIGNE. NORMALEMENT.","nuit"),
  "recette":K("CE SOIR",["74 ABONNÉS × 5 EUROS","= 370 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("1-0 POUR NOUS","2-2","GENOU GAGNE DEBOUT"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "plan:- stade:wave votes:- comm_boy:- comm_jor:- comm_titouan:- tableau:- genou:- chat:- recette:- vote:- tague:-"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='21',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
