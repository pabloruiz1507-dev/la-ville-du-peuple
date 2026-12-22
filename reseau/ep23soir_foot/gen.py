import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
R=[{"min":60,"club":"real.madrimanche","num":21,"nom":"loris.gaba","txt":"LORIS EN CONTRE !"}]
S=[{"min":7,"club":"olympique.de.la.sieste","num":14,"nom":"x_yanis.dz_x","txt":"YANIS !"},
   {"min":18,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS DE LA TÊTE !"},
   {"min":82,"club":"fc.genou.en.vrac","num":7,"nom":"goat_rayan_10","txt":"RAYAN !"}]
CLA=[["olympique.de.la.sieste",12,6],["fc.genou.en.vrac",10,5],["as.pas.de.bol",4,-4],["real.madrimanche",3,-7]]
M1={"dom":"as.pas.de.bol","ext_":"real.madrimanche","score":[0,1],"journee":5,"buts":R,"classement":CLA}
M2={"dom":"olympique.de.la.sieste","ext_":"fc.genou.en.vrac","score":[2,1],"journee":5,"buts":S,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="nuit"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
V=lambda a,b:{"titre":"JEUDI : ON FAIT QUOI ?","choix":[a,b,"TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"real":("real.madrimanche",80,M1,{"spectateurs":80,"comms":{},
 "cartes":{"defense":K("1RE MI-TEMPS",["TOUT LE MONDE DÉFEND","LUNETTES + CHAÎNE EN OR"],"PERSONNE NE PASSE","stade"),
  "dribble":K("LEUR NOUVEL AILIER",["DRIBBLE, DRIBBLE...","BOUM : LE BUS"],"BUS DORÉ","nuit"),
  "contre":K("60E MINUTE",["NOAH","CONTRE ÉCLAIR"],"PASSE DE FOU","stade"),
  "votea":K("VOUS AVIEZ VOTÉ A",["1-0 EN CONTRE","SCORE EXACT"],"BRAVO À VOUS","nuit"),
  "vote":V("ON GARDE LE BUS DORÉ","TOUT LE MONDE ATTAQUE"),"tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "score:- stade:wave defense:- dribble:- contre:- but1:- votea:- classement:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,M1,{"spectateurs":74,"comms":{},
 "cartes":{"soleil":K("IL NE PLEUVAIT PAS",["ET ON A","QUAND MÊME PERDU"],"PAS DE BOL 0 - REAL 1","nuit"),
  "tikitaka":K("TIKI-TAKA",["300 PASSES","0 TIR CADRÉ"],"PEP MATH PLEURE","stade"),
  "bus":K("STUDIO",["DRIBBLE 3 JOUEURS","PUIS UN BUS DORÉ"],"AÏE","nuit"),
  "jormiche":K("JORMICHE",["ATTEND SA","PASSE DÉCISIVE"],"TOUJOURS","stade"),
  "pluie":K("JUSTE APRÈS LE BUT",["IL SE MET","À PLEUVOIR"],"ÉVIDEMMENT","nuit"),
  "vote":V("LE TIKI-TAKA","STUDIO + JORMICHE DEVANT"),"tague":T("QUI N'A JAMAIS","DE BOL")}},
 "soleil:- stade:wave tikitaka:- bus:- jormiche:- but1:- pluie:- classement:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,M2,{"spectateurs":26,"comms":{},
 "cartes":{"reveil":K("CE SOIR",["ON S'EST RÉVEILLÉS","PREMIERS"],"SIESTE 2 - GENOU 1","nuit"),
  "nat":K("NAT",["2 PASSES D PROMISES","2 PASSES D FAITES"],"PROMESSE TENUE","stade"),
  "gere":K("ENSUITE",["ON GÈRE","LES YEUX MI-CLOS"],"ZZZ...","nuit"),
  "theo":K("THÉO",["A VU CE BUT","EN RÊVE"],"MAIS ON TIENT","nuit"),
  "prono":K("PRONOSTIC DE NAT",["2-1","EXACTEMENT"],"VOTE A, BRAVO","stade"),
  "vote":V("ATTAQUE RÉVEILLÉE","3 CAFÉS DE PLUS"),"tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "reveil:- stade:wave but1:- but2:- nat:- gere:- but3:- theo:- prono:- classement:- recette:- vote:- tague:-"),
"genou":("fc.genou.en.vrac",35,M2,{"spectateurs":35,"comms":{},
 "cartes":{"raison":K("CE SOIR",["MON DÉFENSEUR","AVAIT RAISON"],"SIESTE 2 - GENOU 1","nuit"),
  "benji":K("BENJI",["AVAIT VOTÉ C","LA SIESTE GAGNE"],"IL FAUT QU'ON PARLE","stade"),
  "tard":K("TROP TARD",["ON PERD","LA 1RE PLACE"],"AÏE LES GENOUX","nuit"),
  "vote":V("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE"),"tague":T("QUI A LES GENOUX","EN VRAC")}},
 "raison:- stade:wave but1:- but2:- benji:- but3:- tard:- classement:- recette:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='23',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
