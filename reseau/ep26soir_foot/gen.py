import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="TON PRONOSTIC ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["fc.genou.en.vrac",13,7],["olympique.de.la.sieste",12,4],["as.pas.de.bol",7,-2],["real.madrimanche",3,-9]]
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN · LA FINALE","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_benji":["benjip648","AAAAAAA","",""],"comm_raph":["mr_raphael_6938","MOI JE PEUX MARQUER","AUSSI OU INTERDIT ?",""]},
 "cartes":{"veille":K("VEILLE DE FINALE",["PERSONNE NE DORT","À L'INFIRMERIE"],"GENOU - SIESTE","nuit"),
  "oyan":K("QUI MARQUE ?",["OYAN A VOTÉ","POUR OYAN"],"PLUSIEURS FOIS","violet"),
  "jerem":K("JÉREM",["LE GARDIEN AUSSI","PEUT MARQUER"],"DEPUIS SA CAGE","nuit"),
  "plan":K("PLAN DE LA FINALE",["DÉFENSE DEBOUT","PERSONNE NE S'ALLONGE"],"VOTÉ PAR VOUS","stade"),
  "vote":P("GENOU GAGNE","TIRS AU BUT","JÉREM MARQUE DE SA CAGE","TON PRONO FINALE ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "veille:- stade:wave oyan:- comm_benji:- comm_raph:- jerem:- plan:- prochain:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN · LA FINALE","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_nat":["natgito4","A, B, C","",""]},
 "cartes":{"veille":K("VEILLE DE FINALE",["INTERDIT","DE DORMIR"],"ENFIN, PRESQUE","nuit"),
  "trois":K("NAT A DIT",["YANIS + ILYAS","+ NAT EN CORNER"],"TROIS BUTS. FACILE.","stade"),
  "plan":K("LE PLAN",["ATTAQUE RÉVEILLÉE","PAS DE SIESTE AVANT"],"DUR, DUR...","violet"),
  "reveils":K("CETTE NUIT",["UN RÉVEIL CHACUN","THÉO : TROIS"],"AU CAS OÙ","nuit"),
  "ultras":K("LES ULTRAS DORMEURS",["PRÉPARENT","LES CHANTS"],"LES YEUX FERMÉS","violet"),
  "vote":P("LA SIESTE GAGNE","TIRS AU BUT","TOUT LE MONDE DORT À 0-0","TON PRONO FINALE ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "veille:- stade:wave comm_nat:- trois:- plan:- reveils:- ultras:- prochain:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{"classement":CL,
 "comms":{"comm_leo":["leo10grd","JE LE GARDE SVP","",""]},
 "cartes":{"dixsept":K("LE NUMÉRO 17",["C'EST RÉGLÉ","BOY N'A PAS EU DE BOL"],"PAS DE BOL","nuit"),
  "garde":K("RÉSULTAT DU VOTE",["A : LÉO GARDE","LE 17"],"DÉSOLÉ BOY","stade"),
  "maillot":K("CADEAU DE BOY",["MAILLOT JAUNE ET NOIR","À RAYURES"],"IL MANQUE LE NUMÉRO","violet"),
  "finale":K("DEMAIN : FINALE",["GENOU","CONTRE LA SIESTE"],"PAS NOUS...","stade"),
  "toit":K("STADIUM PAS DE BOL",["ON REGARDE","SOUS LE TOIT"],"AU SEC. NORMALEMENT.","nuit"),
  "vote":P("LE 7","LE 71","LE 0, PAS DE BOL","QUEL NUMÉRO POUR BOY ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "dixsept:- stade:wave comm_leo:- garde:- maillot:- finale:- toit:- classement:- vote:- tague:-"),
"real":("real.madrimanche",80,{"classement":CL,
 "comms":{"comm_noah":["noah.maury.792","B : NOUVEAU GARDIEN","AVEC LES DÉTECTIONS",""],
          "comm_faye":["faye_7_sn","POURQUOI JE JOUE PAS","DEVANT LE BUS",""],
          "comm_loris":["loris.gaba","OÙ VA TOUT","CET ARGENT ?",""]},
 "cartes":{"officiel":K("C'EST OFFICIEL",["DÉTECTIONS","DE GARDIEN"],"LES GANTS SONT PRÊTS","nuit"),
  "detections":K("APRÈS NOËL",["TESTS AVEC","UN VRAI COACH"],"STADE SANTIAGO BARBECUE","stade"),
  "reglement":K("INSCRIPTION",["SARR DÉFEND SA PLACE","NOUVEAU ? COMMENTE"],"GARDIEN","violet"),
  "finale":K("DEMAIN : FINALE",["GENOU - SIESTE","BARBECUE DEVANT LA TÉLÉ"],"PAS DE MATCH POUR NOUS","stade"),
  "vote":P("ARRÊTER 3 PÉNALTYS","ATTRAPER UNE SAUCISSE","PLONGER DANS LA BOUE","L'ÉPREUVE ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "officiel:- stade:wave comm_noah:- detections:- reglement:- comm_faye:- comm_loris:- finale:- vote:- tague:-"),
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
