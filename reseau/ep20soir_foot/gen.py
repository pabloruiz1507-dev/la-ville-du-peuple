import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"real":("real.madrimanche",80,{
 "comms":{"comm_mael":["mael_34210","A","",""],
          "comm_noah":["noah.maury.792","JE RENTRE EN MOC","J'ENVOIE DES PASSES","DE FOU"],
          "comm_loris":["loris.gaba","NOAH MILIEU","ÇA VA ÊTRE","LA VICTOIRE"]},
 "cartes":{"dimanche":K("ENFIN",["DIMANCHE"],"LE JOUR DU REAL","stade"),
  "compo":K("COMPO",["MAËL BUTEUR","NOAH MILIEU","PRÉSIDENT AILIER"],"AVEC LES LUNETTES","violet"),
  "sieste":K("DEMAIN 20/12",["REAL - SIESTE","SANTIAGO BARBECUE"],"0 PT CONTRE 6 PTS","nuit"),
  "bbq":K("BARBECUE",["MIDI PILE"],"SAUCISSES POUR NOUS","stade"),
  "vote":P("TOUT À L'ATTAQUE","CONTRE-ATTAQUES","BARBECUE DANS LES CAGES","TACTIQUE DE DEMAIN ?"),
  "tague":T("QUI NE VIT QUE","POUR LE DIMANCHE")}},
 "dimanche:- stade:wave comm_mael:- comm_noah:- compo:- comm_loris:- sieste:- bbq:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{
 "comms":{"comm_boy":["boylitlleking","MOI ET STÉPHANE","MILIEU","ON FAIT TOURNER LE MATCH"],
          "comm_titouan":["lefebvre.titouan","A","ET ON SE PREND","AUCUN BUT"],
          "comm_steph":["st_ephane7341","A ON GAGNE","ET ON RÉDUIT L'ÉCART","AVEC LES PREMIERS"]},
 "cartes":{"aaa":K("PRONOSTIC",["A · A · A"],"3 SUR 3 : JAMAIS VU","nuit"),
  "prono":K("VOTRE PRONO",["ON GAGNE"],"100 %","stade"),
  "genou":K("DEMAIN 20/12",["GENOU - PAS DE BOL","REVANCHE DE LA FINALE"],"9 PTS CONTRE 3 PTS","violet"),
  "chat":K("CHAT NOIR",["TOUJOURS DISPARU"],"TANT MIEUX ?","nuit"),
  "vote":P("TIKI-TAKA","BUS DEVANT LA CAGE","CHERCHER LE CHAT","TACTIQUE DE DEMAIN ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "aaa:- stade:wave prono:- comm_boy:- comm_titouan:- comm_steph:- genou:- chat:- vote:- tague:-"),
"sieste":("olympique.de.la.sieste",26,{
 "comms":{"comm_nat":["natgito4","A, B ET C","ET MOI","TROIS PASSES D"],
          "comm_yanis":["x_yanis.dz_x","NAT","IL FAUT","QUE TU MARQUES"]},
 "cartes":{"passes":K("PROMESSE",["3 PASSES D"],"PAR UN JOUEUR QUI DORT","nuit"),
  "real":K("DEMAIN 20/12",["REAL - SIESTE","SANTIAGO BARBECUE"],"6 PTS CONTRE 0","violet"),
  "lunettes":K("CHEZ EUX",["PRÉSIDENT AILIER","AVEC LUNETTES"],"DE SOLEIL","stade"),
  "bbq":K("ATTENTION",["BARBECUE","= SOMMEIL"],"PIÈGE ?","nuit"),
  "bus":K("DÉPART DU BUS",["14H00"],"ARRIVÉE : AU RÉVEIL","violet"),
  "vote":P("ATTAQUE RÉVEILLÉE","DODO DEVANT LA CAGE","SIESTE DU REAL","TACTIQUE DE DEMAIN ?"),
  "tague":T("QUI S'ENDORT","PARTOUT")}},
 "passes:- stade:wave comm_nat:- comm_yanis:- real:- lunettes:- bbq:- bus:- vote:- tague:-"),
"genou":("fc.genou.en.vrac",33,{
 "comms":{"comm_benji":["benjip648","A, B ET C","ÉVIDEMMENT",""],
          "comm_raph":["mr_raphael_6938","MOI JE DIS C","",""],
          "comm_cherki":["goat.cherki10","D & E","MOI ET MON FRÉROT",""]},
 "cartes":{"oui":K("QUI MARQUE ?",["TOUT LE MONDE"],"A + B + C","nuit"),
  "pdb":K("DEMAIN 20/12",["GENOU - PAS DE BOL","LA REVANCHE"],"ILS NOUS ONT BATTUS EN FINALE","violet"),
  "prono":K("CHEZ PAS DE BOL",["PRONO : ON GAGNE"],"3 VOTES SUR 3","nuit"),
  "infirmerie":K("RÉUNION TACTIQUE",["À L'INFIRMERIE"],"33 JOUEURS","stade"),
  "vote":P("DÉFENSE DEBOUT","TOUS À L'ATTAQUE","BÉQUILLES DE RECHANGE","TACTIQUE DE DEMAIN ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "oui:- stade:wave comm_benji:- comm_raph:- comm_cherki:- pdb:- prono:- infirmerie:- vote:- tague:-"),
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
