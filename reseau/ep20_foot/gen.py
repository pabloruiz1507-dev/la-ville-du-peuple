import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"real":("real.madrimanche",80,{
 "comms":{"comm_babac":["babacxr_nd","C'EST BON","JE QUITTE LE CLUB","🥲"],
          "comm_noah":["noah.maury.792","LE PRÉSIDENT EN AILIER","SES LUNETTES VONT","LE FAIRE COURIR VITE"],
          "comm_mael":["mael_34210","IL NOUS FAUT","LE BARBECUE","HALA MADRIMANCHE"],
          "comm_loris":["loris.gaba","UN BARBECUE GÉANT","DANS LES CAGES","PLUS RIEN NE PASSE"],
          "comm_oyan":["oyan_fp","RETOURNEZ","AU BARBECUE",""]},
 "cartes":{"depart":K("MERCATO",["UN JOUEUR","QUITTE LE CLUB"],"CŒUR BRISÉ","nuit"),
  "lunettes":K("LUNETTES DE SOLEIL",["+ 20 KM/H"],"SELON NOAH","violet"),
  "invite":K("IDÉE N°2",["ARBITRES + ADVERSAIRES","INVITÉS AU BARBECUE"],"POUR COMPRENDRE","stade"),
  "decision":K("DÉCISION DU PRÉSIDENT",["BARBECUE AVANT LE MATCH","PRÉSIDENT AILIER"],"AVEC LES LUNETTES","nuit"),
  "vote":P("NOAH","MAËL","LE PRÉSIDENT","QUI REMPLACE BABAC ?"),
  "tague":T("QUI PART","SANS PRÉVENIR")}},
 "depart:- stade:wave comm_babac:- comm_noah:- lunettes:- comm_mael:- comm_loris:- invite:- decision:- comm_oyan:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{
 "comms":{"comm_boy":["boylitlleking","B","",""],
          "comm_steph":["st_ephane7341","FAUT QU'ON","SE RÉVEILLE",""],
          "comm_plan":["st_ephane7341","TOUT POUR SNOW","JORMICHE ET TILIO AILES","MOI JE DISTRIBUE"]},
 "cartes":{"retraite":K("BREAKING",["LE PRONOSTIQUEUR","PREND SA RETRAITE"],"À SA DEMANDE","nuit"),
  "juste":K("PRONO DE BOY",["2-0 ✔"],"MAIS POUR LA SIESTE","nuit"),
  "champions":K("SAISON 1",["CHAMPIONS"],"ON GARDE LE PLAN","stade"),
  "chat":K("CHAT NOIR",["TOUJOURS DISPARU"],"0 VOTE POUR LUI","nuit"),
  "genou":K("DEMAIN",["CHEZ GENOU EN VRAC","1ER · 9 POINTS"],"DIMANCHE","violet"),
  "vote":P("ON GAGNE","MATCH NUL","6 POTEAUX DE PLUS","TON PRONOSTIC ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "retraite:- stade:wave comm_boy:- juste:- comm_steph:- comm_plan:- comm_plan:- champions:- chat:- genou:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{
 "comms":{"comm_anime":["anime_fan475","J'AI ENCORE CHANTÉ","MAIS J'AI PLUS","DE VOIX"],
          "comm_coupe":["x_yanis.dz_x","ON VA CHERCHER","LA COUPE","+ NATGITO4"]},
 "cartes":{"voix":K("SUPPORTER",["A PERDU SA VOIX"],"À FORCE DE CHANTER","nuit"),
  "coupe":K("LA COUPE ?",["ON VA LA CHERCHER"],"APRÈS LA SIESTE","violet"),
  "bus":K("PAS DE VOTE",["DONC A :","ON DORT DANS LE BUS"],"DÉCISION DU COACH","nuit"),
  "depart":K("DÉPART DU BUS",["14H00"],"ARRIVÉE : AU RÉVEIL","violet"),
  "real":K("DEMAIN",["CHEZ LE REAL","PRÉSIDENT AILIER ?"],"AVEC SES LUNETTES","stade"),
  "places":K("2 PLACES DE TITULAIRE",["N°5 · N°7"],"RÉVEILLE-TOI","nuit"),
  "vote":P("ILYAS","YANIS","THÉO EN DORMANT","QUI MARQUE DEMAIN ?"),
  "tague":T("QUI S'ENDORT","PARTOUT")}},
 "voix:- stade:wave comm_anime:- comm_coupe:- coupe:- bus:- depart:- real:- places:- vote:- tague:-"),
"genou":("fc.genou.en.vrac",33,{
 "comms":{"comm_oyan":["oyan_fp","C'EST BENJI","QUI A LAISSÉ LA SAUCE","SUR SES CRAMPONS"],
          "comm_benji":["benjip648","AAAAAAAAAA","",""],
          "comm_oyan2":["oyan_fp","AAAAAAA","",""],
          "comm_raph":["mr_raphael_6938","ON VA GAGNER","ET FINIR 1ER","+ GOAT.CHERKI10 👏"]},
 "cartes":{"sauce":K("ENQUÊTE",["SAUCE SUR","LES CRAMPONS"],"ON A UN SUSPECT","nuit"),
  "entrainement":K("ENTRAÎNEMENT",["DÉFENSE DEBOUT","LAVAGE DE CRAMPONS"],"INTERDIT DE LÉCHER","stade"),
  "pdb":K("DEMAIN",["ON REÇOIT","PAS DE BOL"],"PRONOSTIQUEUR À LA RETRAITE","violet"),
  "infirmerie":K("33 JOUEURS",["INFIRMERIE","> STADE"],"TOUJOURS","nuit"),
  "vote":P("OYAN","BENJI","RAPHAËL À LA FIN","QUI MARQUE DEMAIN ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "sauce:- stade:wave comm_oyan:- comm_benji:- comm_oyan2:- comm_raph:- entrainement:- pdb:- infirmerie:- vote:- tague:-"),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='20',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
