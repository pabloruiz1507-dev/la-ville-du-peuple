import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["CE SOIR · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_benji":["benjip648","A JE PENSE","GROS MATCH D'OYAN",""],
          "comm_raph":["mr_raphael_6938","J'ESPÈRE OFFRIR","LA VICTOIRE","À L'ÉQUIPE"]},
 "cartes":{"president":K("CE SOIR",["CONTRE UN PRÉSIDENT","EN CRAMPONS"],"ET EN LUNETTES","nuit"),
  "pronos":K("PRONOSTICS",["A : 2 VOIX","B : 1 VOIX"],"BENJI · STUDIO / EVAN","stade"),
  "evan":K("VOTE B : EVAN",["MATCH NUL"],"MANQUE DE CONFIANCE NOTÉ","nuit"),
  "dimanche":K("AU REAL",["VENDREDI","= DIMANCHE"],"DÉCRET PRÉSIDENTIEL","violet"),
  "debout":K("CE SOIR",["DÉFENSE DEBOUT","GENOUILLÈRES EN CHOCOLAT"],"INTERDIT DE LES MANGER","stade"),
  "recette":K("CE SOIR",["33 ABONNÉS × 5 EUROS","= 165 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("1-0 POUR NOUS","2-2","LE PRÉSIDENT MARQUE"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "president:- stade:wave pronos:- evan:- comm_benji:- comm_raph:- dimanche:- debout:- recette:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["CE SOIR · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_y0":["x_yanis.dz_x","3 MESSAGES","EN MAJUSCULES","TRÈS TARD"],
          "comm_y1":["x_yanis.dz_x","IL EST OU ILYAS","",""],
          "comm_y2":["x_yanis.dz_x","JE SUIS PARTI","FAIRE LES 2",""],
          "comm_y3":["x_yanis.dz_x","NAT J'ATTENDS","",""]},
 "cartes":{"passe":K("CE SOIR",["LE CAPITAINE","ATTEND UNE PASSE"],"DEPUIS 3 JOURS","nuit"),
  "programme":K("PROGRAMME",["14H SIESTE","19H TROIS CAFÉS","21H ON ATTAQUE"],"ZZZ... GO !","violet"),
  "gourde":K("GARDIEN : THÉO",["DORT DEBOUT","GOURDE SCOTCHÉE AU POTEAU"],"CAFÉ INCLUS","nuit"),
  "recette":K("CE SOIR",["26 ABONNÉS × 5 EUROS","= 130 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("1-0 POUR NOUS","2-2","0-0 ON DORT"),
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "passe:- stade:wave comm_y0:- comm_y1:- comm_y2:- comm_y3:- programme:- gourde:- recette:- vote:- tague:-"),
"real":("real.madrimanche",79,{"prochain":["CE SOIR · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_loris":["loris.gaba","SI ON GAGNE","JE CONSTRUIS UN","IMMENSE BARBECUE"],
          "comm_noah":["noah.maury.792","ON VA LE GAGNER","CE MATCH","ON VA LES ÉCRASER"]},
 "cartes":{"bbq":K("CE SOIR",["LE PRÉSIDENT JOUE","+ UN BARBECUE GÉANT ?"],"SI ON GAGNE","nuit"),
  "santiago":K("SANTIAGO BARBECUE",["UN BARBECUE DE PLUS"],"TOUJOURS OUI","violet"),
  "debout":K("EN FACE",["GENOU · 1ER","ILS JOUENT DEBOUT"],"TOUT LE MATCH","nuit"),
  "defense":K("CE SOIR",["ON DÉFEND","LE PRÉSIDENT DEVANT"],"EN CRAMPONS","stade"),
  "zero":K("CLASSEMENT",["0 POINT EN 2 MATCHS"],"IL EST TEMPS","nuit"),
  "recette":K("CE SOIR",["79 ABONNÉS × 5 EUROS","= 395 EUROS"],"SANTIAGO BARBECUE","stade"),
  "vote":P("MAËL","LORIS","LE PRÉSIDENT","QUI MARQUE CE SOIR ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "bbq:- stade:wave comm_loris:- santiago:- comm_noah:- debout:- defense:- zero:- recette:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",75,{"prochain":["CE SOIR · À LA MAISON","olympique.de.la.sieste"],
 "comms":{"comm_jor":["jormiche_theking","A ON DOIT GAGNER","",""],
          "comm_boy":["boylitlleking","3 PASSES DÉCISIVES","ET 0 BUT","MERCI"],
          "comm_yanis":["x_yanis.dz_x","ON VA GAGNER","VIVE LA SIEST",""]},
 "cartes":{"peur":K("CE SOIR",["ILS DORMENT","ET C'EST NOUS","QUI AVONS PEUR"],"NORMAL","nuit"),
  "pronos":K("PRONOSTICS",["A : 2 VOIX"],"LÉONARD · JORMICHE","stade"),
  "plan":K("LE PLAN",["CONTRE-ATTAQUE","ENROULÉ MAGIQUE"],"1ER BUT : JORMICHE","stade"),
  "chat":K("TRIBUNE PRÉSIDENTIELLE",["LE CHAT NOIR","A DORMI SUR LE COUSSIN"],"BON OU MAUVAIS SIGNE ?","nuit"),
  "recette":K("CE SOIR",["75 ABONNÉS × 5 EUROS","= 375 EUROS"],"ABONNE-TOI AVANT LE MATCH","stade"),
  "vote":P("2-0 POUR NOUS","3-3","LA SIESTE GAGNE"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "peur:- stade:wave pronos:- comm_jor:- comm_boy:- comm_yanis:- plan:- chat:- recette:- vote:- tague:-"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='19',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
