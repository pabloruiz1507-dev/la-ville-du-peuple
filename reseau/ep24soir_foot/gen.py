import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="TON PRONOSTIC ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["olympique.de.la.sieste",12,6],["fc.genou.en.vrac",10,5],["as.pas.de.bol",4,-4],["real.madrimanche",3,-7]]
C={
"genou":("fc.genou.en.vrac",35,{"prochain":["DEMAIN · À LA MAISON","real.madrimanche"],"classement":CL,
 "comms":{"comm_benji":["benjip648","CONTOURNER LE BUS :","RAYAN SAIT FAIRE",""],
          "comm_jerem":["jerem64160","LE GARDIEN MARQUE","DE LOIN !",""]},
 "cartes":{"bus":K("CE SOIR",["COMMENT PASSER","LE BUS DORÉ ?"],"UNE IDÉE","nuit"),
  "risque":K("UN GARDIEN QUI TIRE",["DEPUIS SON BUT"],"AVEC NOS GENOUX...","violet"),
  "finale":K("SAMEDI · FINALE",["GENOU - SIESTE"],"QUOI QU'IL ARRIVE","stade"),
  "vote":P("GENOU GAGNE","MATCH NUL","LE BUS TOMBE EN PANNE"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "bus:- stade:wave comm_benji:- comm_jerem:- risque:- prochain:- classement:- finale:- vote:- tague:- stade:happy"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · CHEZ LA SIESTE","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_jor":["jormiche_theking","A","",""],
          "comm_ste":["st_ephane7341","A","",""]},
 "cartes":{"secret":K("CE SOIR",["LE TERRAIN SECRET"],"1ER ENTRAÎNEMENT","nuit"),
  "tirs":K("JORMICHE",["TIR 1 : BUT !","TIR 2 : BUT !"],"PERSONNE N'Y CROYAIT","stade"),
  "pluie":K("TIR 3",["IL PLEUT","SUR LE TERRAIN SECRET"],"PAS DE BOL","nuit"),
  "vote":P("PAS DE BOL GAGNE","MATCH NUL","LA SIESTE DORT : 10 BUTS"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "secret:- stade:wave comm_jor:- tirs:- pluie:- prochain:- classement:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · À LA MAISON","as.pas.de.bol"],"classement":CL,
 "comms":{"comm_nat":["natgito4","A, A ET B","ET MOI LES PASSES D",""],
          "comm_yanis":["x_yanis.dz_x","MERCI ANIME POUR","TON SOUTIEN !",""]},
 "cartes":{"vote_a":K("CE SOIR",["TOUT LE MONDE","VOTE YANIS"],"ENFIN, PRESQUE","nuit"),
  "nat":K("NAT",["MEILLEUR PASSEUR ?","6 PASSES D"],"ANIME FAN EN EST SÛR","violet"),
  "finale":K("SAMEDI · FINALE",["SIESTE - GENOU"],"3 CAFÉS NE SUFFIRONT PAS","stade"),
  "vote":P("LA SIESTE GAGNE","MATCH NUL","TOUT LE MONDE DORT"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "vote_a:- stade:wave comm_nat:- comm_yanis:- prochain:- classement:- finale:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · CHEZ GENOU","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_loris":["loris.gaba","C, JE NE PEUX PAS","ENCORE CONDUIRE",""],
          "comm_noah":["noah.maury.792","C : LE PRÉSIDENT !","LORIS ET MOI EN CONTRE",""]},
 "cartes":{"bus":K("CE SOIR",["QUI CONDUIT","LE BUS DORÉ ?"],"RÉSULTAT DU VOTE","nuit"),
  "president":K("VOTE C",["LE PRÉSIDENT","AU VOLANT"],"AVEC SES LUNETTES","stade"),
  "noel":K("SI ON GAGNE",["GENOU PEUT PERDRE","LA 1RE PLACE"],"JOYEUX NOËL","violet"),
  "vote":P("LE REAL GAGNE","MATCH NUL","LE BUS TOMBE EN PANNE"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "bus:- stade:wave president:- comm_loris:- comm_noah:- stade:happy prochain:- noel:- vote:- tague:- stade:happy"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='24',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
