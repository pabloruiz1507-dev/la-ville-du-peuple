import json,os,subprocess,sys
W='/tmp/w'; FONT='/mnt/project-files/episodes/ep01_v2/scenes/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t="LE SCORE EXACT ?"): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",35,{"prochain":["DEMAIN · À LA MAISON","real.madrimanche"],
 "comms":{"comm_benji":["benjip648","AAAAAA","",""],
          "comm_fabio":["fabio_coppolino","C, IL FAUT METTRE","5 DÉFENSEURS",""]},
 "cartes":{"defaite":K("CE MATIN",["TOUT LE MONDE","VOTE A"],"APRÈS LA DÉFAITE","nuit"),
  "genoux":K("DÉFENSE",["5 DÉFENSEURS ?","3 GENOUX VALIDES"],"DÉSOLÉ FABIO","violet"),
  "pari":K("BENJI AVAIT PARIÉ",["SUR LA SIESTE"],"IL AVAIT RAISON","nuit"),
  "finale":K("SAMEDI · FINALE",["GENOU EN FINALE","C'EST SÛR"],"QUOI QU'IL ARRIVE","stade"),
  "bus":K("BUS DORÉ",["CONTRE","DÉFENSE DEBOUT"],"PERSONNE N'ATTAQUE","nuit"),
  "vote":P("LE GARDIEN MONTE","TIR DE TRÈS LOIN","DÉGONFLER LES PNEUS","COMMENT PASSER LE BUS ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "defaite:- stade:wave comm_benji:- comm_fabio:- pari:- finale:- prochain:- bus:- vote:- tague:- stade:happy"),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · CHEZ LA SIESTE","olympique.de.la.sieste"],
 "comms":{"comm_jor":["jormiche_theking","ON INSTALLE AVEC 1500","EUROS UN TERRAIN","SPÉCIAL SECRET"],
          "comm_boy":["boylitlleking","JE VEUX FAIRE","MILIEU OFFENSIF",""]},
 "cartes":{"secret":K("CE MATIN",["MON ATTAQUANT VEUT","UN TERRAIN SECRET"],"PAS DE BOL","nuit"),
  "passes":K("HIER",["300 PASSES","0 TIR"],"PUIS LA PLUIE","violet"),
  "caisse":K("CAISSE",["3055 EUROS - 1500","= 1555 EUROS"],"VALIDÉ","stade"),
  "ou":K("OÙ EST LE TERRAIN ?",["C'EST UN SECRET"],"MÊME LE COACH NE SAIT PAS","nuit"),
  "fete":K("FINALE",["C'EST FINI POUR NOUS"],"ON PEUT GÂCHER LA FÊTE","violet"),
  "vote":P("TIRER AU BUT","RÉVEILLER AU KLAXON","ÉVITER LA PLUIE","LE TERRAIN SECRET ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "secret:- stade:wave passes:- comm_jor:- caisse:- ou:- comm_boy:- prochain:- fete:- vote:- tague:- stade:happy"),
"sieste":("olympique.de.la.sieste",26,{"prochain":["DEMAIN · À LA MAISON","as.pas.de.bol"],
 "comms":{"comm_nat":["natgito4","JE VEUX FINIR LE","MEILLEUR PASSEUR","A ET B"],
          "comm_yanis":["x_yanis.dz_x","JE VEUX FINIR","MEILLEUR BUTEUR",""],
          "comm_fan":["anime_fan475","LES ULTRA DORMEURS","ONT CHANTÉ AUSSI FORT","ALLER LA SIESTE !!!"]},
 "cartes":{"premiers":K("CE MATIN",["PREMIERS !","PERSONNE RÉVEILLÉ"],"POUR FÊTER ÇA","nuit"),
  "finale":K("C'EST OFFICIEL",["SIESTE EN FINALE","SAMEDI"],"MÊME SI ON PERD DEMAIN","stade"),
  "buteurs":K("BUTEURS",["ILYAS 5 · YANIS 4","NAT : 6 PASSES D"],"ÇA SE JOUE ENTRE NOUS","violet"),
  "vote":P("YANIS","ILYAS","NAT, ENFIN","QUI MARQUE DEMAIN ?"),
  "tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "premiers:- stade:wave finale:- comm_nat:- comm_yanis:- buteurs:- comm_fan:- prochain:- vote:- tague:- stade:happy"),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · CHEZ GENOU","fc.genou.en.vrac"],
 "comms":{"comm_mael":["mael_34210","SI ON GAGNE, J'OFFRE","70 KG DE SAUCISSES",""],
          "comm_loris":["loris.gaba","PREMIÈRE VICTOIRE","ET PAS LA DERNIÈRE",""],
          "comm_noah":["noah.maury.792","PREMIÈRE VICTOIRE !","ON GARDE LA TACTIQUE",""]},
 "cartes":{"saucisses":K("CE MATIN",["70 KG DE SAUCISSES","AU STADE"],"LIVRAISON","nuit"),
  "victoire":K("PDB 0-1 REAL",["PREMIÈRE VICTOIRE !"],"DE LA SAISON","stade"),
  "fete":K("CE SOIR",["BARBECUE GÉANT","CHEZ LORIS"],"TOUTE L'ÉQUIPE","violet"),
  "bus":K("BUS DORÉ",["CONTRE","DÉFENSE DEBOUT"],"PERSONNE N'ATTAQUE","nuit"),
  "vote":P("LORIS","NOAH","LE PRÉSIDENT","QUI CONDUIT LE BUS ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "saucisses:- stade:wave comm_mael:- fete:- comm_loris:- comm_noah:- prochain:- bus:- vote:- tague:- stade:happy"),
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
    m=[x for x in names if x in('prochain',)]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
