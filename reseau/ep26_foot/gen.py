import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="TON PRONOSTIC ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["fc.genou.en.vrac",13,7],["olympique.de.la.sieste",12,4],["as.pas.de.bol",7,-2],["real.madrimanche",3,-9]]
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN · LA FINALE","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_benji":["benjip648","AAAAA JOYEUX NOËL","",""]},
 "cartes":{"noel":K("JOYEUX NOËL",["DEMAIN","LA GRANDE FINALE"],"GENOU - SIESTE","nuit"),
  "cadeau":K("CADEAU DU PÈRE NOËL",["UNE PAIRE DE","GENOUILLÈRES"],"POUR TOUTE L'ÉQUIPE","violet"),
  "plan":K("PLAN DE LA FINALE",["DÉFENSE DEBOUT","PERSONNE NE S'ALLONGE"],"VOTÉ PAR VOUS","stade"),
  "oyan":K("OYAN",["A MARQUÉ POUR","SON ANNIVERSAIRE"],"DEMAIN : POUR NOËL ?","nuit"),
  "jerem":K("LETTRE DE JÉREM",["CHER PÈRE NOËL","JE VEUX TIRER"],"DEPUIS MA CAGE","violet"),
  "vote":P("OYAN","RAYAN","JÉREM, DEPUIS SA CAGE","QUI MARQUE EN FINALE ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "noel:- stade:wave cadeau:- comm_benji:- plan:- oyan:- jerem:- classement:- vote:- tague:- stade:happy"),
"pasdebol":("as.pas.de.bol",74,{"classement":CL,
 "comms":{"comm_boy":["boylitlleking","C : UN STADE EN FORME","DE BOL AVEC UN TOIT",""]},
 "cartes":{"noel":K("JOYEUX NOËL",["LE PÈRE NOËL","NOUS A APPORTÉ DU BOL"],"ENFIN !","nuit"),
  "stadium":K("NOUVEAU STADE",["STADIUM PAS DE BOL","EN FORME DE BOL"],"JAUNE ET NOIR","stade"),
  "toit":K("LE TOIT",["- 1000 EUROS","RESTE 925 EUROS"],"DANS LA CAISSE","violet"),
  "pluie":K("QUAND IL PLEUT",["IL PLEUT SUR LE TOIT","PAS SUR NOUS"],"NORMALEMENT","nuit"),
  "maillot":K("LETTRE DE BOY",["MAILLOT JAUNE ET NOIR","NUMÉRO 17"],"CHER PÈRE NOËL","violet"),
  "dixsept":K("PROBLÈME",["LE 17","C'EST LÉO"],"LÉO, TU LE DONNES ?","stade"),
  "vote":P("LÉO GARDE LE 17","LÉO LE DONNE À BOY","ÉCHANGE : LÉO PREND LE 18","LE NUMÉRO 17 ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "noel:- classement:- comm_boy:- stadium:- toit:- pluie:- maillot:- dixsept:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN · LA FINALE","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_nat":["natgito4","ON VA GAGNER A ET B","EXCELLENT NOËL À TOUS",""],
          "comm_ultras":["anime_fan475","LES ULTRAS DORMEURS 26","ONT CHANTÉ COMME À G.G.",""]},
 "cartes":{"noel":K("JOYEUX NOËL",["DEMAIN LA FINALE","PERSONNE N'A DORMI"],"ZZZ... OU PAS","nuit"),
  "votes":K("VOUS AVEZ VOTÉ",["A : ATTAQUE RÉVEILLÉE","+ B : ZÉRO SIESTE"],"POUR LA FINALE","stade"),
  "plan":K("LE PLAN",["ATTAQUE RÉVEILLÉE","PAS DE SIESTE AVANT"],"DUR, DUR...","violet"),
  "reveils":K("CADEAU DE NOËL",["UN RÉVEIL CHACUN","THÉO : TROIS"],"AU CAS OÙ","nuit"),
  "vote":P("YANIS","ILYAS","NAT, CORNER DIRECT","QUI MARQUE EN FINALE ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "noel:- stade:wave votes:- plan:- reveils:- comm_nat:- comm_ultras:- prochain:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"classement":CL,
 "comms":{"comm_faye":["faye_7_sn","POURQUOI JE JOUE PAS","DEVANT LE BUS",""],
          "comm_loris":["loris.gaba","LES DÉFAITES ON FAIT","QUE ÇA QUASIMENT",""],
          "comm_noah":["noah.maury.792","DES TESTS ENCADRÉS PAR","DES COACHS PROS",""]},
 "cartes":{"noel":K("JOYEUX NOËL",["CADEAU DU PRÉSIDENT","UN VRAI GARDIEN"],"PROMIS","nuit"),
  "promesse":K("PROMESSE",["SAISON PROCHAINE","FAYE DEVANT LE BUS"],"SIGNÉ : LE PRÉSIDENT","violet"),
  "detections":K("APRÈS NOËL",["DÉTECTIONS","DE GARDIEN"],"STADE SANTIAGO BARBECUE","stade"),
  "reglement":K("LE RÈGLEMENT",["SARR DÉFEND SA PLACE","LE PERDANT GRILLE"],"LES SAUCISSES","violet"),
  "vote":P("SARR GARDE SA PLACE","UN NOUVEAU : GARDIEN","LE PRÉSIDENT EN CAGE","QUI SERA GARDIEN ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "noel:- stade:wave comm_faye:- promesse:- comm_loris:- comm_noah:- detections:- reglement:- vote:- tague:- stade:happy"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='26',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
