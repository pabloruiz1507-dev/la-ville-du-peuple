import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def V(c): return {"titre":"TON PRONOSTIC ?","choix":["ON GAGNE","MATCH NUL",c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["DEMAIN SOIR · CHEZ LE REAL","real.madrimanche"],
 "comms":{"comm_oyan":["oyan_fp","BENJIIII","",""],
          "comm_jerem":["jerem64160","JE PEUX MANGER MES","PROTÈGE-TIBIAS ?","(POUR PAS PRENDRE DE BUT)"]},
 "cartes":{"homme":K("DEMAIN",["DEUX CANDIDATS","UN SEUL TROPHÉE"],"HOMME DU MATCH","nuit"),
  "egalite":K("VOTE HOMME DU MATCH",["A OYAN : 1 VOIX","B BENJI : 1 VOIX"],"ÉGALITÉ PARFAITE","stade"),
  "lettres":K("STUDIO VOTE E · RAYAN VOTE D",["IL N'Y AVAIT","QUE 3 LETTRES"],"POUR EUX-MÊMES"),
  "choco":K("CADEAU DE JÉREM",["CHOCOLATINES","POUR TOUTE L'ÉQUIPE"],"ACCEPTÉ !","stade"),
  "genouill":K("DEMAIN",["DÉFENSE DEBOUT","+ GENOUILLÈRES EN CHOCOLAT"],"INTERDIT DE LES MANGER","nuit"),
  "recette":K("DEMAIN",["33 SPECTATEURS × 5 EUROS","= 165 EUROS"],"1 ABONNÉ = 1 SPECTATEUR","stade"),
  "vote":V("ON SE BLESSE TOUS"),"tague":T("QUI A LES GENOUX","EN VRAC")}},
 "homme:- stade:wave egalite:- comm_oyan:- lettres:- comm_jerem:- choco:- prochain:- genouill:- recette:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",75,{"prochain":["DEMAIN SOIR · À DOMICILE","olympique.de.la.sieste"],
 "comms":{"comm_jor":["jormiche_theking","B","JE VAIS UTILISER","MON ENROULÉ MAGIQUE"],
          "comm_boy":["boylitlleking","B. JE METS 3 PASSES","DÉCISIVES","ET 0 BUT. MERCI."],
          "comm_yanis":["x_yanis.dz_x","ON VA GAGNER","VIVE LA SIESTE",""]},
 "cartes":{"zero":K("DEMAIN",["OBJECTIF :","ZÉRO BUT"],"NOTRE MEILLEUR BUTEUR","nuit"),
  "plan":K("LE PLAN DE BOY",["2 PASSES SUR COUP FRANC","1 EN CONTRE-ATTAQUE"],"SAUF LA CHANCE"),
  "espion":K("ALERTE ESPION",["LE CAPITAINE","DE LA SIESTE"],"CHEZ NOUS","nuit"),
  "chat":K("LE CHAT NOIR",["TRIBUNE PRÉSIDENTIELLE","+ UN COUSSIN"],"MIAOU","stade"),
  "recette":K("DEMAIN",["75 SPECTATEURS × 5 EUROS","= 375 EUROS"],"1 ABONNÉ = 1 SPECTATEUR","stade"),
  "vote":V("PAS DE BOL"),"tague":T("QUI N'A JAMAIS","DE BOL")}},
 "zero:- stade:wave comm_jor:- comm_boy:- plan:- comm_yanis:- espion:- prochain:- chat:- recette:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN SOIR · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_yanis":["x_yanis.dz_x","ON VA GAGNER","VIVE LA SIESTE","(CHEZ PAS DE BOL)"]},
 "cartes":{"gardien":K("DEMAIN",["LE GARDIEN","S'ENDORT EN 1ER"],"VOUS L'AVEZ VOTÉ","nuit"),
  "votea":K("VOTE A · 2 VOIX",["YANIS + NAT","CHOISISSENT THÉO"],"NOTRE GARDIEN","stade"),
  "debout":K("BONNE NOUVELLE",["THÉO DORT","DEBOUT"],"DANS SES CAGES","nuit"),
  "cafe":K("SOLUTION DU COACH",["3 CAFÉS","DANS LA GOURDE"],"SUR LES 104","stade"),
  "espion":K("NOTRE CAPITAINE",["ESPION ?","OU SUPPORTER ?"],"ON NE SAIT PAS"),
  "oreiller":K("ÉCRIT SUR L'OREILLER",["NAT DOIT","1 PASSE D À YANIS"],"TOUJOURS","nuit"),
  "recette":K("DEMAIN",["26 SPECTATEURS × 5 EUROS","= 130 EUROS"],"1 ABONNÉ = 1 SPECTATEUR","stade"),
  "vote":V("ON DORT"),"tague":T("QUI S'ENDORT","EN COURS")}},
 "gardien:- stade:wave votea:- debout:- cafe:- comm_yanis:- espion:- oreiller:- prochain:- recette:- vote:- tague:-"),
"real":("real.madrimanche",79,{"prochain":["DEMAIN SOIR · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_noah":["noah.maury.792","A. TU RENTRES SUR LE","TERRAIN ET TU DONNES","TOUT POUR L'ÉQUIPE"],
          "comm_loris":["loris.gaba","RENTRE SUR LE TERRAIN","JE TE FAIS DES PASSES","À TOI ET À MAËL"]},
 "cartes":{"president":K("DEMAIN",["LE PRÉSIDENT","JOUE"],"DÈS LA 1RE MINUTE","nuit"),
  "titulaire":K("TITULAIRE",["DON DIMANCHE","EN CRAMPONS"],"+ LUNETTES DE SOLEIL","stade"),
  "vendredi":K("PROBLÈME",["DEMAIN","C'EST VENDREDI"],"IL NE JOUE QUE LE DIMANCHE","nuit"),
  "dimanche":K("DÉCRET DU PRÉSIDENT",["DEMAIN","C'EST DIMANCHE"],"EXCEPTIONNELLEMENT","stade"),
  "marie":K("COACH MARIE",["DÉFENSE","À 6 H DU MATIN"],"ON A MAL PARTOUT"),
  "recette":K("DEMAIN",["79 SPECTATEURS × 5 EUROS","= 395 EUROS"],"1 ABONNÉ = 1 SPECTATEUR","stade"),
  "vote":V("PRÉSIDENT EN TRIBUNE"),"tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "president:- stade:wave comm_noah:- titulaire:- comm_loris:- vendredi:- dimanche:- marie:- prochain:- recette:- vote:- tague:-"),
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
