import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
R=[{"min":15,"club":"real.madrimanche","num":14,"nom":"mael_34210","txt":"MAËL !"},
   {"min":20,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"OYAN !"},
   {"min":22,"club":"fc.genou.en.vrac","num":4,"nom":"benjip648","txt":"BENJI !"},
   {"min":23,"club":"real.madrimanche","num":99,"nom":"don dimanche","txt":"LE PRÉSIDENT !"},
   {"min":24,"club":"fc.genou.en.vrac","num":7,"nom":"goat_rayan_10","txt":"RAYAN !"},
   {"min":83,"club":"fc.genou.en.vrac","num":15,"nom":"mr_raphael_6938","txt":"RAPHAËL !"}]
S=[{"min":12,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"},
   {"min":34,"club":"olympique.de.la.sieste","num":14,"nom":"x_yanis.dz_x","txt":"YANIS !"}]
CLA=[["fc.genou.en.vrac",9,6],["olympique.de.la.sieste",6,2],["as.pas.de.bol",3,-3],["real.madrimanche",0,-5]]
M1={"dom":"real.madrimanche","ext_":"fc.genou.en.vrac","score":[2,4],"journee":3,"buts":R,"classement":CLA}
M2={"dom":"as.pas.de.bol","ext_":"olympique.de.la.sieste","score":[0,2],"journee":3,"buts":S,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
V=lambda a,b:{"titre":"DIMANCHE : ON FAIT QUOI ?","choix":[a,b,"TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",33,M1,{"spectateurs":33,"comms":{},
 "cartes":{"victoire":{"titre":"3 SUR 3","lignes":["REAL 2","GENOU 4"],"bas":"3 BUTS EN 5 MINUTES","fond":"nuit"},
  "vote":V("DÉFENSE DEBOUT","GENOUILLÈRES EN OR"),"tague":T("QUI A LES GENOUX","EN VRAC")}},
 "victoire:- stade:wave but1:- but2:- but3:- but4:- but5:- but6:- classement:- recette:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,M1,{"spectateurs":80,"comms":{},
 "cartes":{"marque":{"titre":"J'AI MARQUÉ","lignes":["ET ON A","PERDU"],"bas":"LE PRÉSIDENT","fond":"nuit"},
  "fete":{"titre":"LA FÊTE","lignes":["UN PEU","TROP LONGUE"],"bas":"1 MINUTE = 1 BUT","fond":"stade"},
  "pari":{"titre":"LE PARI DE NOAH","lignes":["TOUT JUSTE","SAUF LA VICTOIRE"],"bas":"2 PASSES LORIS · MAËL · PRÉSIDENT","fond":"nuit"},
  "vote":V("PRÉSIDENT TITULAIRE","BARBECUE AVANT"),"tague":T("QUI FÊTE","TROP TÔT")}},
 "marque:- stade:wave but1:- but2:- but3:- but4:- fete:- but5:- but6:- pari:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,M2,{"spectateurs":74,"comms":{},
 "cartes":{"prono":{"titre":"PRONO DE BOY : 2-0","lignes":["BON SCORE","PAS POUR NOUS"],"bas":"PAS DE BOL","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE A","lignes":["ON ATTAQUE","JORMICHE 1ER"],"bas":"VOTÉE PAR LÉONARD ET JORMICHE","fond":"stade"},
  "ronfle":{"titre":"ILS DORMAIENT","lignes":["LEUR GARDIEN","RONFLAIT"],"bas":"ZZZ...","fond":"nuit"},
  "poteaux":{"titre":"2E MI-TEMPS","lignes":["6 ATTAQUES","6 POTEAUX"],"bas":"PAS DE BOL","fond":"stade"},
  "vote":V("RAPPELER LE CHAT NOIR","BOY : PLUS DE PRONOS"),"tague":T("QUI N'A JAMAIS","DE BOL")}},
 "prono:- stade:wave tactique:- but1:- ronfle:- but2:- poteaux:- classement:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,M2,{"spectateurs":26,"mitemps":"MI-TEMPS\nSIESTE DE\n45 MINUTES","comms":{},
 "cartes":{"victoire":{"titre":"GAGNÉ EN DORMANT","lignes":["PAS DE BOL 0","SIESTE 2"],"bas":"ZZZ...","fond":"nuit"},
  "theo":{"titre":"THÉO DORT DEBOUT","lignes":["GOURDE SCOTCHÉE","AU POTEAU"],"bas":"0 BUT ENCAISSÉ","fond":"stade"},
  "prono":{"titre":"NATGITO AVAIT DIT","lignes":["ON GAGNE","2-0"],"bas":"SCORE EXACT","fond":"nuit"},
  "vote":V("DODO DANS LE BUS","4 CAFÉS"),"tague":T("QUI S'ENDORT","PARTOUT")}},
 "victoire:- stade:wave but1:- theo:- but2:- prono:- mitemps:- classement:- recette:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='19',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
