import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN SOIR · S3 J2","olympique.de.la.sieste"],
 "comms":{"comm_oyan":["oyan_fp","AAA","ET BENJI MARQUE",""],
          "comm_raph":["mr_raphael_6938","JE MARQUE PLUS","DU TOUT MOI",""],
          "comm_cherki":["goat.cherki10","MOI JE NE JOUE","MÊME PAS",""]},
 "cartes":{"premier":K("LE GENOU",["1ER, 0 BUT ENCAISSÉ","MAIS 3 SE PLAIGNENT"],"DÉJÀ ?","nuit"),
  "benji":K("BENJI",["DÉFENSEUR","0 BUT. JAMAIS."],"IL VA MARQUER ?","violet"),
  "qui":K("DEMAIN",["CHEZ LA SIESTE","QUI MARQUE LE 1ER ?"],"DÉFENSE DEBOUT","stade"),
  "vote":P("BENJI LE DÉFENSEUR","RAPHAËL, LE RETOUR","CHERKI, POUR RESTER","QUI MARQUE LE 1ER ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "premier:- stade:wave comm_oyan:- benji:- comm_raph:- comm_cherki:- qui:- vote:- prochain:- tague:-",
 dict(SHAKE="tu es titulaire",BANDEAU="Alors demain",HOOK="3 JOUEURS EN COLÈRE !",CTA="QUI MARQUE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE VOTE...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN SOIR · S3 J2","fc.genou.en.vrac"],
 "comms":{"comm_nat":["natgito4","A ET DÉFENDRE","EN ÉQUIPE",""]},
 "cartes":{"plan":K("DEMAIN",["ON REÇOIT","LE CHAMPION"],"NAT A UN PLAN","nuit"),
  "attaque":K("ATTAQUE",["YANIS - ILYAS - ELK","+ NAT EN 10"],"LA MÊME","stade"),
  "oreiller":K("PROBLÈME",["ELK DORT","SUR L'OREILLER"],"APRÈS SON BUT","violet"),
  "prono":K("NAT AVAIT DIT",["2 - 0","ON A EU 2 - 1"],"PRESQUE","nuit"),
  "genou":K("EN FACE",["0 BUT ENCAISSÉ","LEUR GARDIEN TIRE"],"FC GENOU EN VRAC","violet"),
  "vote":P("ON LE GARDE","ON LE CACHE","ON L'OFFRE À JÉREM","L'OREILLER D'ELK ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "plan:- stade:wave attaque:- comm_nat:- oreiller:- prono:- genou:- vote:- prochain:- tague:-",
 dict(SHAKE="Problème",BANDEAU="En face, le Genou",HOOK="NAT A UN PLAN...",CTA="L'OREILLER : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS L'OREILLER...")),
"pasdebol":("as.pas.de.bol",72,{"prochain":["DEMAIN SOIR · S3 J2","real.madrimanche"],
 "comms":{"comm_cherki":["goat.cherki10","BONJOUR COACH","JE VOUDRAIS SIGNER",""],
          "comm_boy":["boylitlleking","C PLUS GRANDE","PRESTATION",""]},
 "cartes":{"chance":K("TRANSFERT ?",["UN JOUEUR","DU CHAMPION"],"VEUT SIGNER CHEZ NOUS","nuit"),
  "onze":K("CHERKI",["N°11","DU FC GENOU EN VRAC"],"LE CHAMPION","violet"),
  "plan":K("LE PLAN",["ON DÉFEND","JORMICHE EN CONTRE"],"MAIS EN PLUS GRAND","stade"),
  "huit":K("1RE FOIS",["BOY N'A PAS DEMANDÉ","LE NUMÉRO 8"],"INCROYABLE","nuit"),
  "vote":P("OUI, TOUT DE SUITE","NON, C'EST UN ESPION","OUI, MAIS AVEC LE 8","ON SIGNE CHERKI ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "chance:- stade:wave comm_cherki:- onze:- comm_boy:- plan:- huit:- vote:- prochain:- tague:-",
 dict(SHAKE="un espion",BANDEAU="Et pour la première",HOOK="IL VEUT SIGNER ICI !",CTA="ON LE SIGNE : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE VOTE...")),
"real":("real.madrimanche",78,{"prochain":["DEMAIN SOIR · S3 J2","as.pas.de.bol"],
 "comms":{"comm_noah":["noah.maury.792","C : ON ENLÈVE","LUNETTES ET BUS",""],
          "comm_noah2":["noah.maury.792","JE CROIS EN","NOTRE GARDIEN",""]},
 "cartes":{"fini":K("DEMAIN",["PLUS DE BUS DORÉ","PLUS DE LUNETTES"],"NOAH A PARLÉ","nuit"),
  "gare":K("LE PLAN",["BUS GARÉ DEHORS","ON JOUE RÉGLO"],"ET SARR DANS LA CAGE","stade"),
  "pdb":K("EN FACE",["PAS DE BOL","0 POINT AUSSI"],"ILS ONT PERDU HIER","violet"),
  "cher":K("LE BUS DORÉ",["IL A COÛTÉ CHER","ET IL EST GARÉ"],"POUR RIEN ?","nuit"),
  "vote":P("ON LE VEND","ON LE GARDE","SARR DORT DEDANS","LE BUS DORÉ ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "fini:- stade:wave comm_noah:- gare:- comm_noah2:- pdb:- cher:- vote:- prochain:- tague:-",
 dict(SHAKE="majuscules",BANDEAU="Mais le bus",HOOK="FINI LE BUS DORÉ ?!",CTA="LE BUS : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE BUS...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep30'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='30',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
