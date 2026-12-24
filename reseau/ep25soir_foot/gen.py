import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
G=[{"min":45,"club":"real.madrimanche","num":21,"nom":"loris.gaba","txt":"LORIS EN CONTRE !"},
   {"min":61,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"OYAN !"},
   {"min":70,"club":"fc.genou.en.vrac","num":7,"nom":"goat_rayan_10","txt":"RAYAN !"},
   {"min":75,"club":"fc.genou.en.vrac","num":6,"nom":"jerem64160","txt":"LE GARDIEN !"}]
S=[{"min":7,"club":"as.pas.de.bol","num":18,"nom":"boylitlleking","txt":"BOY CAPITAINE !"},
   {"min":52,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"JORMICHE !"},
   {"min":61,"club":"olympique.de.la.sieste","num":14,"nom":"x_yanis.dz_x","txt":"YANIS !"},
   {"min":89,"club":"as.pas.de.bol","num":18,"nom":"boylitlleking","txt":"DOUBLÉ DE BOY !"}]
CLA=[["fc.genou.en.vrac",13,7],["olympique.de.la.sieste",12,4],["as.pas.de.bol",7,-2],["real.madrimanche",3,-9]]
M1={"dom":"fc.genou.en.vrac","ext_":"real.madrimanche","score":[3,1],"journee":6,"buts":G,"classement":CLA}
M2={"dom":"olympique.de.la.sieste","ext_":"as.pas.de.bol","score":[1,3],"journee":6,"buts":S,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="nuit"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
F=lambda a,b:{"titre":"LA FINALE : ON FAIT QUOI ?","choix":[a,b,"TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"}
Q=lambda a,b:{"titre":"LA CAISSE : ON FAIT QUOI ?","choix":[a,b,"TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,M1,{"spectateurs":36,"comms":{},
 "cartes":{"bus":K("1RE MI-TEMPS",["LE PRÉSIDENT GARE","SON BUS DORÉ"],"PERSONNE NE PASSE","stade"),
  "votea":K("VOUS AVIEZ VOTÉ B",["3-0 AVEC OYAN","PRESQUE !"],"LE BUS A VOLÉ LE ZÉRO","nuit"),
  "vote":F("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE"),"tague":T("SOUHAITE UN JOYEUX","ANNIVERSAIRE À OYAN")}},
 "score:- stade:wave bus:- but1:- but2:- but3:- but4:- votea:- classement:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,M2,{"spectateurs":74,"comms":{},
 "cartes":{"pluie":K("POUR UNE FOIS",["IL PLEUT SUR","LA CAGE D'EN FACE"],"PAS SUR LA NÔTRE","nuit"),
  "fete":K("STÉPHANE L'AVAIT DIT",["ON VA LEUR","GÂCHER LA FÊTE"],"FÊTE GÂCHÉE","stade"),
  "vote":Q("UN TOIT SUR LE STADE","UN PARAPLUIE GÉANT"),"tague":T("QUI N'A JAMAIS","DE BOL")}},
 "score:- stade:wave but1:- but2:- but3:- pluie:- but4:- fete:- classement:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",25,M2,{"spectateurs":25,"comms":{},
 "cartes":{"pluie":K("ET LÀ...",["IL PLEUT","SUR NOTRE CAGE"],"MALCHANCE CONTAGIEUSE","nuit"),
  "nat":K("NAT AVAIT DIT 3-1",["C'EST BIEN 3-1","MAIS PAS DANS LE BON SENS"],"OUPS","stade"),
  "vote":F("ATTAQUE RÉVEILLÉE","PAS DE SIESTE AVANT"),"tague":T("QUI S'ENDORT","EN PLEIN MATCH")}},
 "score:- stade:wave but1:- but2:- but3:- pluie:- but4:- nat:- classement:- recette:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,M1,{"spectateurs":80,"comms":{},
 "cartes":{"bus":K("1RE MI-TEMPS",["LE PRÉSIDENT AU VOLANT","DU BUS DORÉ"],"PERSONNE NE PASSE","stade"),
  "faye":K("FAYE",["TU N'ES PAS OUBLIÉ","TITULAIRE !"],"DERRIÈRE LE BUS","nuit"),
  "argent":K("OÙ VA L'ARGENT ?",["LE PLEIN","DU BUS DORÉ"],"TRÈS CHER","nuit"),
  "vote":Q("UN DEUXIÈME BUS","UN VRAI GARDIEN"),"tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "score:- stade:wave bus:- but1:- but2:- but3:- but4:- faye:- recette:- argent:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='25',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
