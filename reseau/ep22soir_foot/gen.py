import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",34,{"prochain":["DEMAIN · CHEZ LA SIESTE","olympique.de.la.sieste"],
 "comms":{"comm_benji":["benjip648","LES DC C'EST OYAN","ET MOI","ET BUT POUR NOUS"],
          "comm_fabio":["fabio_coppolino","D, C'EST MOI","LE DÉFENSEUR CENTRAL","D'UNE TÊTE"],
          "comm_fut":["fut_nb_ontop_","MOI SUR CORNER","JE SUIS DC",""]},
 "cartes":{"dc":K("CE MATIN",["3 JOUEURS","1 SEUL POSTE : DC"],"DÉFENSEUR CENTRAL","nuit"),
  "debout":K("3 DC POUR 2 PLACES",["DÉFENSE DEBOUT","TOUT LE MONDE DÉFEND"],"PAS GRAVE","stade"),
  "choc":K("DEMAIN · LE CHOC",["GENOU 10 PTS","SIESTE 9 PTS"],"1ER CONTRE 2E","nuit"),
  "vote":P("GENOU GAGNE","MATCH NUL","LA SIESTE GAGNE","PRONOSTIC DU CHOC ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "dc:- stade:wave comm_benji:- comm_fabio:- comm_fut:- debout:- prochain:- choc:- vote:- tague:-"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · À LA MAISON","real.madrimanche"],
 "comms":{"comm_studio":["studiotest_yt","COACH, JE VEUX","FAIRE UN ESSAI","AILIER GAUCHE, DRIBBLEUR"]},
 "cartes":{"porte":K("CE MIDI",["TOC TOC","AU VESTIAIRE"],"IL PLEUVAIT, ÉVIDEMMENT","nuit"),
  "genou":K("LE PROBLÈME",["GENOU NE LE FAIT","PLUS JOUER"],"ET IL NOUS A MARQUÉ UN BUT","violet"),
  "signe":K("CHEZ PAS DE BOL",["UN BUT CONTRE NOUS","= UN SIGNE"],"FORCÉMENT","nuit"),
  "tableau":K("VOTRE TACTIQUE",["TIKI-TAKA AU MILIEU","JORMICHE + BOY DEVANT"],"DEMAIN VS REAL","stade"),
  "real":K("LE REAL",["0 POINT"],"MAIS RIEN N'EST JAMAIS FACILE","nuit"),
  "vote":P("OUI, AILIER GAUCHE","ESSAI : PENALTY","ESPION DE GENOU","ON LE PREND ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "porte:- stade:wave comm_studio:- genou:- signe:- tableau:- real:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · À LA MAISON","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","A ET C","ET JE FAIS","2 PASSES D"],
          "comm_yanis":["x_yanis.dz_x","A ET C","",""]},
 "cartes":{"reveil":K("CADEAU POUR THÉO",["UN RÉVEIL","SOUS L'OREILLER"],"NOTRE GARDIEN","nuit"),
  "corner":K("AU CORNER",["DRING ! THÉO COURT","THÉO SAUTE... ZZZ"],"SE RENDORT DANS LA SURFACE","violet"),
  "choc":K("DEMAIN · LE CHOC",["GENOU 10 PTS","SIESTE 9 PTS"],"SI ON GAGNE : 1ERS","nuit"),
  "vote":P("SIESTE GAGNE","MATCH NUL","GENOU GAGNE","PRONOSTIC DU CHOC ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "reveil:- stade:wave comm_yanis:- corner:- comm_nat:- prochain:- choc:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · CHEZ PAS DE BOL","as.pas.de.bol"],
 "comms":{"comm_loris":["loris.gaba","FAUT QUE TU TROUVES","UNE TACTIQUE","C'EST PAS AUX JOUEURS"],
          "comm_noah":["noah.maury.792","LE BARBECUE","VA CHEZ LORIS","JE PENSE"]},
 "cartes":{"plan":K("LE PLAN DU PRÉSIDENT",["LE BUS DORÉ"],"DEMAIN CHEZ PAS DE BOL","nuit"),
  "bus":K("LE BUS DORÉ",["TOUT LE MONDE DÉFEND","LUNETTES + CHAÎNE EN OR"],"PERSONNE NE PASSE","violet"),
  "contre":K("BALLON RÉCUPÉRÉ ?",["NOAH + LORIS","CONTRE-ATTAQUE ÉCLAIR"],"ÉLÉGANCE","stade"),
  "dimanche":K("DEMAIN",["= UN DIMANCHE"],"PDB 4 PTS · REAL 0","nuit"),
  "vote":P("OUI, BUS DORÉ","TOUS À L'ATTAQUE","LE PRÉSIDENT JOUE","MON PLAN, VOUS VALIDEZ ?")}},
 "comm_loris:- stade:wave comm_loris:- comm_noah:- plan:- bus:- contre:- dimanche:- vote:- stade:happy"),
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
