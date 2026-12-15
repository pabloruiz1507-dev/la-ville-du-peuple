import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
C={
"genou":("fc.genou.en.vrac",33,{"prochain":["MERCREDI · À DOMICILE","olympique.de.la.sieste"],
 "comms":{"comm_studio":["studiotest_yt","A ET B","",""],
          "comm_rayan":["goat_rayan_10","LES JUMEAUX VONT FAIRE","PLEURER LES DÉFENSES","ADVERSES"],
          "comm_raph":["mr_raphael_6938","INCROYABLE JE VAIS","POUVOIR REMARQUER","DES BUTS"]},
 "cartes":{"beq":K("ALERTE INFIRMERIE",["UNE PAIRE DE BÉQUILLES","A DISPARU"],"CE MATIN","nuit"),
  "score":K("HIER SOIR",["PAS DE BOL 1 - 3 GENOU"],"PREMIERS !","stade"),
  "pret":K("BÉQUILLES PRÊTÉES",["À JORMICHE","DE PAS DE BOL"],"ON EST GENTILS"),
  "plan":K("VOTE A + B",["DÉFENSE DEBOUT","+ LES JUMEAUX ENSEMBLE"],"LES DEUX !","stade"),
  "genouilleres":K("ACHAT",["GENOUILLÈRES NEUVES","POUR LES JUMEAUX"],"60 EUROS"),
  "caisse":K("CAISSE DU CLUB",["829 EUROS"],"33 JOUEURS"),
  "vote":{"titre":"RAPHAËL À QUEL POSTE ?","choix":["ATTAQUANT","AILIER DROIT","GARDIEN REMPLAÇANT"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "beq:- stade:wave score:- pret:- comm_studio:- plan:- comm_rayan:- comm_raph:- genouilleres:- caisse:- prochain:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["MERCREDI · SANS JORMICHE","real.madrimanche"],
 "comms":{"comm_jor":["jormiche_theking","COACH JE PENSE","G UNE FRACTURE","JE COACHERAI EN BÉQUILLE"],
          "comm_boy":["boylitlleking","JE CHANGE JORMICHE","JE SUIS MNT CAPITAINE","ET JE PORTE L'ÉQUIPE"],
          "comm_tilio":["tilio.dmg","JE PROMET DE RÉUSSIR","MES DRIBBLES",""]},
 "cartes":{"fracture":K("MAUVAISE NOUVELLE",["NOTRE TIREUR","DE PÉNALTYS"],"FRACTURÉ","nuit"),
  "coachbeq":K("COACH ADJOINT",["JORMICHE","EN BÉQUILLES"],"MERCREDI","stade"),
  "honte":K("BÉQUILLES PRÊTÉES",["PAR L'INFIRMERIE","DU FC GENOU"],"QUELLE HONTE","nuit"),
  "capitaine":K("LE CAPITAINE",["C'EST LÉONARD"],"IL NE LE SAIT PAS"),
  "chat":K("VOTE B",["LE CHAT NOIR","LOIN DU STADE"],"TRÈS LOIN","nuit"),
  "caisse":K("TAXI POUR LE CHAT",["- 50 EUROS","CAISSE : 1570 EUROS"],"74 JOUEURS"),
  "vote":{"titre":"QUI PORTE LE BRASSARD ?","choix":["BOY","LÉONARD","ON LE COUPE EN DEUX"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "fracture:- stade:wave comm_jor:- coachbeq:- honte:- comm_boy:- capitaine:- comm_tilio:- chat:- caisse:- prochain:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["MERCREDI · CHEZ GENOU","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","ALLER LA SIESTE","ON GAGNE LE CHAMPIONNAT","CETTE SAISON"]},
 "cartes":{"reveil":K("RÉVEIL 14H05",["PREMIERS","DU CLASSEMENT"],"ZZZ ?!","nuit"),
  "classement":K("CLASSEMENT",["SIESTE 3 · GENOU 3","REAL 0 · PAS DE BOL 0"],"ON DORT EN TÊTE","stade"),
  "votea":K("VOTE A",["3 CAFÉS CHACUN"],"YANIS + NAT","stade"),
  "machine":K("ACHAT",["MACHINE À CAFÉ","100 EUROS"],"33 CAFÉS"),
  "caisse":K("26 JOUEURS",["CAISSE :","238 EUROS"],"PRESQUE RÉVEILLÉS"),
  "espion":K("LE REAL DIT",["NAT = ESPION"],"ZZZ ?!","nuit"),
  "vote":{"titre":"ON DORT OÙ ?","choix":["DANS LEUR INFIRMERIE","DANS LE BUS","SUR LA PELOUSE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "reveil:- stade:wave classement:- votea:- machine:- caisse:- comm_nat:- espion:- prochain:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",79,{"prochain":["MERCREDI · À LA MAISON","as.pas.de.bol"],
 "comms":{"comm_nat":["natgito4","ALLER LA SIESTE","ON GAGNE LE CHAMPIONNAT","CETTE SAISON"]},
 "cartes":{"espion":K("ALERTE",["1 JOUEUR PARTI","1 ESPION ENTRÉ"],"CETTE NUIT","nuit"),
  "defaite":K("HIER SOIR",["SIESTE 3 - 1 REAL"],"79 JOUEURS","nuit"),
  "signe":K("C'EST UN JOUEUR",["DE LA SIESTE !"],"IL NOUS ESPIONNE","nuit"),
  "secret":K("TACTIQUE DE MERCREDI",["TOP SECRET"],"MÊME LE PRÉSIDENT"),
  "crampons":K("VOTE A",["FINI LES CHAUSSETTES","PLACE AUX CRAMPONS"],"DÉCISION DU PRÉSIDENT","stade"),
  "achat":K("ACHAT",["11 PAIRES","20 EUROS LA PAIRE"],"= 220 EUROS"),
  "caisse":K("CAISSE DU CLUB",["1523 EUROS"],"MANNEQUINS VEXÉS"),
  "vote":{"titre":"QUI PORTE LE BRASSARD ?","choix":["BABA","SARR LE GARDIEN","MAËL L'ULTRA"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI ESPIONNE","TOUT LE MONDE")}},
 "espion:- stade:wave defaite:- comm_nat:- signe:- secret:- crampons:- achat:- caisse:- prochain:- vote:- tague:- stade:wave"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='16',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
