import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
S=[{"min":41,"club":"olympique.de.la.sieste","num":14,"nom":"x_yanis.dz_x","txt":"YANIS !"},
   {"min":53,"club":"olympique.de.la.sieste","num":3,"nom":"natgito4","txt":"NAT, ENFIN !"},
   {"min":72,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"}]
G=[{"min":33,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"L'ENROULÉ !"},
   {"min":78,"club":"fc.genou.en.vrac","num":6,"nom":"jerem64160","txt":"LE GARDIEN !"}]
CLA=[["fc.genou.en.vrac",10,6],["olympique.de.la.sieste",9,5],["as.pas.de.bol",4,-3],["real.madrimanche",0,-8]]
M1={"dom":"real.madrimanche","ext_":"olympique.de.la.sieste","score":[0,3],"journee":4,"buts":S,"classement":CLA}
M2={"dom":"fc.genou.en.vrac","ext_":"as.pas.de.bol","score":[1,1],"journee":4,"buts":G,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
V=lambda a,b:{"titre":"MARDI : ON FAIT QUOI ?","choix":[a,b,"TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",34,M2,{"spectateurs":34,"comms":{},
 "cartes":{"gardien":{"titre":"LE GARDIEN A MARQUÉ","lignes":["GENOU 1","PAS DE BOL 1"],"bas":"VOUS L'AVIEZ VOTÉ","fond":"nuit"},
  "tremble":{"titre":"0-1 À LA 33E","lignes":["LES GENOUX","TREMBLENT"],"bas":"DÉFENSE DEBOUT","fond":"stade"},
  "corner":{"titre":"78E MINUTE","lignes":["JÉRÉMY","MONTE"],"bas":"LA CAGE EST VIDE","fond":"nuit"},
  "votec":{"titre":"VOTE C","lignes":["LE GARDIEN","MARQUE"],"bas":"BENJI L'AVAIT SENTI","fond":"stade"},
  "vote":V("DÉFENSE DEBOUT","JÉRÉMY ATTAQUANT"),"tague":T("QUI A LES GENOUX","EN VRAC")}},
 "gardien:- stade:wave but1:- tremble:- corner:- but2:- votec:- classement:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,M2,{"spectateurs":74,"comms":{},
 "cartes":{"enroule":{"titre":"L'ENROULÉ MAGIQUE","lignes":["ENFIN","LUCARNE"],"bas":"JORMICHE 33E","fond":"nuit"},
  "boy":{"titre":"PROMESSE TENUE","lignes":["BOY","1 PASSE DÉCISIVE"],"bas":"TRIO MAGIQUE","fond":"stade"},
  "tableau":{"titre":"TIKI-TAKA","lignes":["PEP MATH","PLEURE DE JOIE"],"bas":"300 PASSES","fond":"nuit"},
  "corner":{"titre":"78E MINUTE","lignes":["LEUR GARDIEN","MONTE"],"bas":"OH NON","fond":"stade"},
  "titouan":{"titre":"TITOUAN","lignes":["LES GARDIENS","ÇA COMPTE PAS"],"bas":"PAS DE BOL","fond":"nuit"},
  "vote":V("TIKI-TAKA","JORMICHE + BOY DEVANT"),"tague":T("QUI N'A JAMAIS","DE BOL")}},
 "enroule:- stade:wave but1:- boy:- tableau:- corner:- but2:- titouan:- classement:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,M1,{"spectateurs":26,"comms":{},
 "cartes":{"victoire":{"titre":"3-0 CHEZ LE REAL","lignes":["REAL 0","SIESTE 3"],"bas":"SANS DORMIR","fond":"nuit"},
  "barbecue":{"titre":"BARBECUE DANS LES CAGES","lignes":["ODEUR DE","SAUCISSE"],"bas":"ON A TENU BON","fond":"stade"},
  "prono":{"titre":"NAT AVAIT DIT","lignes":["YANIS, ILYAS","+ PASSES D"],"bas":"PRESQUE TOUT JUSTE","fond":"nuit"},
  "vote":V("ATTAQUE RÉVEILLÉE","3 CAFÉS DE PLUS"),"tague":T("QUI S'ENDORT","PARTOUT")}},
 "victoire:- stade:wave barbecue:- but1:- but2:- but3:- prono:- classement:- recette:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,M1,{"spectateurs":80,"comms":{},
 "cartes":{"barbecue":{"titre":"BARBECUE DANS LES CAGES","lignes":["MAUVAISE","IDÉE"],"bas":"REAL 0 - SIESTE 3","fond":"nuit"},
  "sarr":{"titre":"SARR","lignes":["40 SAUCISSES","0 ARRÊT"],"bas":"PINCE À SAUCISSES","fond":"stade"},
  "lits":{"titre":"L'IDÉE DE MAËL","lignes":["DES LITS","AUTOUR DU STADE"],"bas":"ILS ADORENT LES LITS","fond":"nuit"},
  "loris":{"titre":"LORIS AVAIT DIT","lignes":["ILS SE DORMENT","DESSUS"],"bas":"C'EST NOUS QUI AVONS DORMI","fond":"stade"},
  "vote":V("SANS BARBECUE","TOUT LE MONDE ATTAQUE"),"tague":T("QUI PRÉFÈRE","LE BARBECUE")}},
 "barbecue:- stade:wave sarr:- but1:- but2:- but3:- lits:- loris:- classement:- recette:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='21',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
