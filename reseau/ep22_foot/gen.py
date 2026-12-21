import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",34,{"prochain":["MARDI · CHEZ LA SIESTE","olympique.de.la.sieste"],
 "comms":{"comm_oyan":["oyan_fp","A","",""],
          "comm_raph":["mr_raphael_6938","DÉSOLÉ J'AI PAS","RÉUSSI À MARQUER",""]},
 "cartes":{"penalty":K("CE MATIN",["LE GARDIEN VEUT","TIRER LES PÉNALTYS"],"ON VERRA","nuit"),
  "votes":K("VOTE D'HIER",["A : DÉFENSE DEBOUT"],"POUR MARDI","stade"),
  "teteor":K("INFIRMERIE",["JÉRÉMY","« LA TÊTE D'OR »"],"GARDIEN BUTEUR","violet"),
  "lit":K("34 JOUEURS",["+1 ABONNÉ","+1 LIT À L'INFIRMERIE"],"BIENVENUE","stade"),
  "choc":K("MARDI · LE CHOC",["GENOU 10 PTS","SIESTE 9 PTS"],"1ER CONTRE 2E","nuit"),
  "vote":P("OYAN","BENJI","ENCORE LE GARDIEN","QUI MARQUE MARDI ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "penalty:- stade:wave votes:- comm_oyan:- comm_raph:- teteor:- lit:- choc:- prochain:- vote:- tague:- stade:happy"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["MARDI · À LA MAISON","real.madrimanche"],
 "comms":{"comm_jor":["jormiche_theking","JE SUIS COMBIEN ÈME","DANS LE CLASSEMENT","DES MEILLEURS BUTEURS ?"],
          "comm_jor2":["jormiche_theking","A ET B","EN MÊME TEMPS","COACH"]},
 "cartes":{"buteurs":K("BUTEURS SAISON 2",["1. ILYAS (SIESTE) 4","2. JORMICHE 3 · YANIS 3"],"À UN BUT PRÈS","stade"),
  "passes":K("PASSES DÉCISIVES",["1. NAT (SIESTE) 4","BOY 2"],"BOY VEUT RATTRAPER","violet"),
  "tableau":K("PEP MATH",["TIKI-TAKA AU MILIEU","JORMICHE + BOY DEVANT"],"TABLEAU REDESSINÉ 3 FOIS","nuit"),
  "real":K("MARDI",["REAL · 0 POINT","+ UN BARBECUE"],"ATTENTION","nuit"),
  "vote":P("OUI, DOUBLÉ","1 BUT, ÉGALITÉ","BOY MARQUE À SA PLACE","JORMICHE MEILLEUR BUTEUR ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "comm_jor:- stade:wave buteurs:- buteurs:- passes:- comm_jor2:- tableau:- prochain:- real:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["MARDI · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_yanis":["x_yanis.dz_x","A","",""],
          "comm_fan":["anime_fan475","J'AI CHANTÉ PLUS FORT","QUE LE DERNIER MATCH","ALLER LA SIESTE !!!!"],
          "comm_nat":["natgito4","LE COLLECTIF","AVANT TOUT",""]},
 "cartes":{"dodo":K("CE MATIN",["PERSONNE","NE S'EST RÉVEILLÉ"],"ON A GAGNÉ 3-0","nuit"),
  "ilyas":K("MEILLEUR BUTEUR",["ILYAS · 4 BUTS"],"RÉVEILLÉ, LUI","stade"),
  "choc":K("MARDI · LE CHOC",["GENOU 10 PTS","SIESTE 9 PTS"],"SI ON GAGNE : 1ERS","nuit"),
  "theo":K("THÉO, NOTRE GARDIEN",["DORT SUR LA TÊTE"],"LEUR GARDIEN, LUI, MARQUE","violet"),
  "vote":P("OUI, IL MONTE","NON, IL DORT","ON ACHÈTE UN RÉVEIL","THÉO SUR LES CORNERS ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "dodo:- stade:wave comm_yanis:- comm_fan:- ilyas:- comm_nat:- prochain:- choc:- theo:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"prochain":["MARDI · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_noah":["noah.maury.792","C : ON S'ENTRAÎNE À FOND","CHAQUE MATCH = DIMANCHE","PAS BESOIN DE BARBECUE"],
          "comm_loris":["loris.gaba","UN BARBECUE GÉANT","QUI PREND TOUTE LA CAGE","OU JE LE GARDE CHEZ MOI"]},
 "cartes":{"dispute":K("CE MATIN",["DISPUTE","POUR UN BARBECUE GÉANT"],"AU REAL","nuit"),
  "paye":K("LORIS A PAYÉ",["SOIT DANS LES CAGES","SOIT CHEZ MOI"],"SON BARBECUE","nuit"),
  "decision":K("LE PRÉSIDENT DÉCIDE",["ON SUIT NOAH","BARBECUE : CHEZ LORIS"],"PAS DE DISCUSSION","violet"),
  "fete":K("INVITATION",["TOUTE L'ÉQUIPE CHEZ LORIS","1RE VICTOIRE = BARBECUE"],"PROMIS","stade"),
  "noah":K("NOAH · MILIEU OFFENSIF",["PASSES + DRIBBLES","TOUS LES JOURS"],"DÉJÀ À L'ENTRAÎNEMENT","stade"),
  "dimanche":K("MARDI",["= UN DIMANCHE"],"NOAH L'A DIT","nuit"),
  "vote":P("CHEZ LORIS","DANS LA CAGE DE PDB","VENDU : VRAI GARDIEN","LE BARBECUE GÉANT ?")}},
 "dispute:- stade:wave comm_noah:- comm_loris:- paye:- decision:- fete:- noah:- prochain:- dimanche:- vote:- stade:happy"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='22',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
