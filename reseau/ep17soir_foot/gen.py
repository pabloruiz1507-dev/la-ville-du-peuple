import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
R=[{"min":16,"club":"real.madrimanche","num":14,"nom":"mael_34210","txt":"MAËL !"},
   {"min":24,"club":"real.madrimanche","num":10,"nom":"faye_7_sn","txt":"FAYE !"},
   {"min":59,"club":"real.madrimanche","num":9,"nom":"milano_lh9","txt":"MILANO !"},
   {"min":71,"club":"as.pas.de.bol","num":18,"nom":"boylitlleking","txt":"COUP FRANC !"},
   {"min":80,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"JORMICHE !"},
   {"min":82,"club":"as.pas.de.bol","num":20,"nom":"snow_1.o","txt":"SNOW !"},
   {"min":83,"club":"as.pas.de.bol","num":18,"nom":"boylitlleking","txt":"ENCORE BOY !"}]
G=[{"min":13,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"},
   {"min":20,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"OYAN DEBOUT !"},
   {"min":49,"club":"fc.genou.en.vrac","num":4,"nom":"benjip648","txt":"BENJI !"},
   {"min":90,"club":"fc.genou.en.vrac","num":15,"nom":"mr_raphael_6938","txt":"RAPHAËL !"}]
CLA=[["fc.genou.en.vrac",6,4],["olympique.de.la.sieste",3,0],["as.pas.de.bol",3,-1],["real.madrimanche",0,-3]]
M1={"dom":"real.madrimanche","ext_":"as.pas.de.bol","score":[3,4],"journee":2,"buts":R,"classement":CLA}
M2={"dom":"fc.genou.en.vrac","ext_":"olympique.de.la.sieste","score":[3,1],"journee":2,"buts":G,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
C={
"genou":("fc.genou.en.vrac",33,M2,{"spectateurs":33,"mitemps":"MI-TEMPS\nLA SIESTE VEUT\nSES LITS (10 €)".replace('€','EUROS'),"prochain":["VENDREDI","real.madrimanche"],
 "comms":{},
 "cartes":{"victoire":{"titre":"2 SUR 2","lignes":["GENOU 3","SIESTE 1"],"bas":"DEBOUT. TOUT LE MATCH.","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE B","lignes":["DÉFENSE DEBOUT","TOUT LE MATCH"],"bas":"MERCI BENJI, OYAN, STUDIO","fond":"stade"},
  "debout":{"titre":"2 DÉFENSEURS","lignes":["2 BUTS","DEBOUT"],"bas":"LA TACTIQUE B MARCHE","fond":"stade"},
  "vote":{"titre":"VENDREDI : ON FAIT QUOI ?","choix":["DÉFENSE DEBOUT","GENOUILLÈRES EN OR","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "victoire:- stade:wave tactique:- but1:- but2:- mitemps:- but3:- debout:- but4:- classement:- recette:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,M2,{"spectateurs":26,"mitemps":"MI-TEMPS\nLES CAFÉS\nNE MARCHENT PLUS","prochain":["VENDREDI","as.pas.de.bol"],
 "comms":{"comm_nat":["natgito4","JE FAIS DEUX PASSES D","UNE À ILYAS","LA 2E À YANIS"]},
 "cartes":{"dodo":{"titre":"DORMI CHEZ EUX","lignes":["PERDU","CHEZ EUX"],"bas":"ZZZ...","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE A","lignes":["ATTAQUE APRÈS","3 CAFÉS"],"bas":"MERCI YANIS","fond":"stade"},
  "vote":{"titre":"VENDREDI : ON FAIT QUOI ?","choix":["4 CAFÉS","DODO DANS LE BUS","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","PARTOUT")}},
 "dodo:- stade:wave tactique:- but1:- comm_nat:- but2:- mitemps:- but3:- but4:- classement:- recette:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",75,M1,{"spectateurs":75,"mitemps":"MI-TEMPS\nLÉONARD PREND\nLE BRASSARD","prochain":["VENDREDI","olympique.de.la.sieste"],
 "comms":{},
 "cartes":{"chance":{"titre":"PREMIÈRE FOIS","lignes":["ON A EU","DE LA CHANCE"],"bas":"4 BUTS EN 12 MINUTES","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE A","lignes":["JORMICHE","DRIBBLE TOUT"],"bas":"CAPITAINE 1RE MI-TEMPS","fond":"stade"},
  "vote":{"titre":"VENDREDI : ON FAIT QUOI ?","choix":["BOY TIRE TOUT","CHAT NOIR EN TRIBUNE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "chance:- stade:wave tactique:- but1:- but2:- mitemps:- but3:- but4:- but5:- but6:- but7:- score:- recette:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,M1,{"spectateurs":80,"mitemps":"MI-TEMPS\nTACOS POUR TOUS\n19 CENTIMES","prochain":["VENDREDI","fc.genou.en.vrac"],
 "comms":{},
 "cartes":{"menait":{"titre":"3 - 0 À LA 59E","lignes":["ET ON A","PERDU"],"bas":"JE NE VEUX PAS EN PARLER","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE C","lignes":["PRESSING","INTENSIF"],"bas":"MERCI NOAH · MAËL CAPITAINE","fond":"stade"},
  "mercredi":{"titre":"UN MERCREDI","lignes":["JAMAIS","PLUS JAMAIS"],"bas":"QUE LE DIMANCHE","fond":"nuit"},
  "vote":{"titre":"VENDREDI : ON FAIT QUOI ?","choix":["JOUER 60 MINUTES","DOUBLE ENTRAÎNEMENT","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI LÂCHE TOUT","À LA FIN")}},
 "menait:- stade:wave tactique:- but1:- but2:- mitemps:- but3:- but4:- but5:- but6:- but7:- mercredi:- recette:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='17',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
