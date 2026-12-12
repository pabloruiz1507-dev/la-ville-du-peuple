import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
BUTS=[{"min":20,"club":"as.pas.de.bol","num":20,"nom":"snow_1.o","txt":"SNOW !"},
      {"min":44,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"DE LA TÊTE !"},
      {"min":68,"club":"as.pas.de.bol","num":12,"nom":"boylitlleking","txt":"1ER BALLON !"}]
CLA=[["fc.genou.en.vrac",13,4],["as.pas.de.bol",10,4],["olympique.de.la.sieste",9,0],["real.madrimanche",3,-8]]
BASE={"dom":"fc.genou.en.vrac","ext_":"as.pas.de.bol","score":[1,2],"journee":"GRANDE FINALE · LIGUE DU PEUPLE","buts":BUTS,"classement":CLA}
def T(n,l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
C={
"pasdebol":("as.pas.de.bol",74,{"spectateurs":74,"mitemps":"MI-TEMPS\nLE CHAT NOIR\nSUR NOTRE BANC","prochain":["LUNDI · SAISON 2","fc.genou.en.vrac"],
 "comms":{"comm_boy":["boylitlleking","JE SORS MA PLUS","GRANDE PRESTATION","ENTRÉE À LA 68E"]},
 "cartes":{"coupe":{"titre":"CHAMPIONS !","lignes":["AS PAS DE BOL","CHAMPIONNE"],"bas":"OUI. VRAIMENT.","fond":"violet"},
  "tactique":{"titre":"TACTIQUE A + B","lignes":["ÉQUIPE TYPE À FOND","TOUT POUR SNOW"],"bas":"MERCI @LEFEBVRE.TITOUAN","fond":"stade"},
  "real":{"titre":"MERCI LE REAL","lignes":["EN TRIBUNE","POUR NOUS"],"bas":"DEMANDÉ PAR JORMICHE","fond":"nuit"},
  "caisse":{"titre":"CAISSE DU CLUB","lignes":["1080 + 370","= 1450 EUROS"],"bas":"+ 1 COUPE (PLASTIQUE DORÉ)","fond":"violet"},
  "vote":{"titre":"ON FÊTE LE TITRE COMMENT ?","choix":["DÉFILÉ EN BUS","CHAT NOIR MASCOTTE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T(0,"QUI N'A JAMAIS","DE BOL")}},
 "coupe:- stade:wave tactique:- but1:- but2:- mitemps:- comm_boy:- but3:- score:- real:- recette:- caisse:- prochain:- vote:- tague:- stade:wave"),
"genou":("fc.genou.en.vrac",34,{"spectateurs":34,"mitemps":"MI-TEMPS\n3 GENOUX\n2 ESTOMACS","prochain":["LUNDI · LA REVANCHE","as.pas.de.bol"],
 "comms":{"comm_oyan":["oyan_fp","ON DÉFEND DEBOUT","+ TACOS À 18H30","VOTE A"]},
 "cartes":{"tacos":{"titre":"FINALE PERDUE","lignes":["À CAUSE","D'UN TACOS"],"bas":"JE VOUS EXPLIQUE","fond":"nuit"},
  "livreur":{"titre":"LIVREUR EN RETARD","lignes":["TACOS PENDANT","L'ÉCHAUFFEMENT"],"bas":"MAUVAISE IDÉE","fond":"stade"},
  "chat":{"titre":"LEUR CHAT NOIR","lignes":["A TRAVERSÉ...","ET ON PERD"],"bas":"OÙ EST LA LOGIQUE ?","fond":"nuit"},
  "caisse":{"titre":"CAISSE DU CLUB","lignes":["594 + 170","= 764 EUROS"],"bas":"VICE-CHAMPIONS","fond":"violet"},
  "vote":{"titre":"LA REVANCHE : ON FAIT QUOI ?","choix":["TOUS EN ATTAQUE","UN VRAI GARDIEN","ZÉRO TACOS"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T(0,"QUI MANGE","AVANT LE SPORT")}},
 "tacos:- stade:wave comm_oyan:- livreur:- but1:- but2:- mitemps:- but3:- chat:- score:- recette:- caisse:- prochain:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"spectateurs":26,"prochain":["LUNDI · SAISON 2","real.madrimanche"],
 "comms":{"comm_yanis":["baystikars","#YANIS CAPITAINE","+ 9 AUTRES PAREILS","10 FOIS LE MÊME COMM"]},
 "cartes":{"dodo":{"titre":"LA GRANDE FINALE","lignes":["ON L'A REGARDÉE","EN DORMANT"],"bas":"ZZZ...","fond":"nuit"},
  "capitaine":{"titre":"CAPITAINE OFFICIEL","lignes":["@X_YANIS.DZ_X","BRASSARD + OREILLER"],"bas":"VOTRE VOTE","fond":"violet"},
  "finale":{"titre":"GENOU - PAS DE BOL","lignes":["VUE DEPUIS","LE LIT DE CAMP"],"bas":"ZZZ...","fond":"nuit"},
  "abonnes":{"titre":"PENDANT LA SIESTE","lignes":["+3 ABONNÉS","26 JOUEURS"],"bas":"MERCI !","fond":"violet"},
  "dimanche":{"titre":"LE REAL VOULAIT","lignes":["JOUER DIMANCHE"],"bas":"APRÈS LA SIESTE = LUNDI","fond":"stade"},
  "vote":{"titre":"LE CAPITAINE FAIT QUOI ?","choix":["ATTAQUE APRÈS CAFÉ","DÉFENSE ALLONGÉE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T(0,"QUI DORT","EN COURS")}},
 "dodo:- stade:wave comm_yanis:- capitaine:- finale:- but1:- but2:- but3:- score:- abonnes:- prochain:- dimanche:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,{"spectateurs":80,"prochain":["LUNDI · SAISON 2","olympique.de.la.sieste"],
 "comms":{"comm_jormiche":["jormiche_theking","VENEZ SOUTENIR","PAS DE BOL EN FINALE","ON EST VENUS"],
          "comm_cesaire":["cesaire_flo","UNE 2E SAISON ?","J'AURAI MA CHANCE ?","OUI : TU JOUES LUNDI"]},
 "cartes":{"tribune":{"titre":"PAS JOUÉ CE SOIR","lignes":["MAIS EN TRIBUNE","POUR LA FINALE"],"bas":"AVEC LE BARBECUE","fond":"nuit"},
  "supporters":{"titre":"EN TRIBUNE","lignes":["80 SUPPORTERS","2 SAUCISSES","4 MANNEQUINS"],"bas":"ALLEZ PAS DE BOL","fond":"stade"},
  "palmares":{"titre":"CLASSEMENT FINAL","lignes":["1. PAS DE BOL","2. GENOU","3. SIESTE · 4. REAL"],"bas":"1ERS AU BARBECUE","fond":"violet"},
  "saison2":{"titre":"SAISON 2 · LUNDI","lignes":["TOUT LE MONDE","À 0 POINT"],"bas":"MÊME NOUS","fond":"violet"},
  "vote":{"titre":"SAISON 2 : ON FAIT QUOI ?","choix":["UN VRAI ATTAQUANT","GARDER MANNEQUINS","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T(0,"QUI NE JOUE","QUE LE DIMANCHE")}},
 "tribune:- stade:wave comm_jormiche:- supporters:- but1:- but2:- but3:- score:- palmares:- saison2:- comm_cesaire:- prochain:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='13',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('score','but1','but2','but3','recette','classement','prochain','mitemps')]
    run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
