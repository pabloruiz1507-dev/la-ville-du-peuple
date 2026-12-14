import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
G=[{"min":38,"club":"fc.genou.en.vrac","num":11,"nom":"goat.cherki10","txt":"CHERKI !"},
   {"min":72,"club":"fc.genou.en.vrac","num":12,"nom":"studiotest_yt","txt":"STUDIO !"},
   {"min":86,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"PÉNALTY !"},
   {"min":87,"club":"fc.genou.en.vrac","num":7,"nom":"goat_rayan_10","txt":"RAYAN !"}]
S=[{"min":6,"club":"real.madrimanche","num":10,"nom":"babacxr_nd","txt":"BABA !"},
   {"min":13,"club":"olympique.de.la.sieste","num":3,"nom":"natgito4","txt":"NAT !"},
   {"min":38,"club":"olympique.de.la.sieste","num":5,"nom":"x_yanis.dz_x","txt":"LE CAPITAINE !"},
   {"min":46,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"}]
CLA=[["olympique.de.la.sieste",3,2],["fc.genou.en.vrac",3,2],["real.madrimanche",0,-2],["as.pas.de.bol",0,-2]]
M1={"dom":"as.pas.de.bol","ext_":"fc.genou.en.vrac","score":[1,3],"journee":1,"buts":G,"classement":CLA}
M2={"dom":"olympique.de.la.sieste","ext_":"real.madrimanche","score":[3,1],"journee":1,"buts":S,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
C={
"genou":("fc.genou.en.vrac",33,M1,{"spectateurs":33,"mitemps":"MI-TEMPS\nCHERKI SORT\nSTUDIO ENTRE","prochain":["MERCREDI","olympique.de.la.sieste"],
 "comms":{"comm_rayan":["goat_rayan_10","LES JUMEAUX VONT","FAIRE PLEURER","LES DÉFENSES"],
          "comm_raphael":["mr_raphael_6938","JE PEUX REJOUER","QUAND DU COUP ?","MERCREDI, 2E MI-TEMPS"]},
 "cartes":{"revanche":{"titre":"LA REVANCHE","lignes":["PAS DE BOL 1","GENOU 3"],"bas":"DEBOUT. SANS BÉQUILLES.","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE B","lignes":["DÉFENDRE DEBOUT","TOUT LE MATCH"],"bas":"MERCI JÉRÉMY + STUDIO","fond":"stade"},
  "vote":{"titre":"MERCREDI : ON FAIT QUOI ?","choix":["DÉFENSE DEBOUT","LES JUMEAUX ENSEMBLE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "revanche:- stade:wave tactique:- but1:- mitemps:- but2:- comm_rayan:- but3:- but4:- score:- classement:- recette:- comm_raphael:- vote:- tague:- stade:wave"),
"sieste":("olympique.de.la.sieste",26,M2,{"spectateurs":26,"mitemps":"MI-TEMPS\nSIESTE DE 5 MIN\nUN ŒIL OUVERT","prochain":["MERCREDI","fc.genou.en.vrac"],
 "comms":{},
 "cartes":{"reveil":{"titre":"RÉVEILLÉS À TEMPS","lignes":["SIESTE 3","REAL 1"],"bas":"ZZZ... BUT !","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE A","lignes":["ATTAQUE APRÈS","3 CAFÉS CHACUN"],"bas":"MERCI NAT + RAPHAËL","fond":"stade"},
  "vote":{"titre":"MERCREDI : ON FAIT QUOI ?","choix":["ENCORE 3 CAFÉS","DÉFENSE ALLONGÉE","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI S'ENDORT","EN COURS")}},
 "reveil:- stade:wave tactique:- but1:- but2:- but3:- mitemps:- but4:- score:- classement:- recette:- prochain:- vote:- tague:- stade:wave"),
"pasdebol":("as.pas.de.bol",74,M1,{"spectateurs":74,"mitemps":"MI-TEMPS\nLE CHAT NOIR\nA TRAVERSÉ 2 FOIS","prochain":["MERCREDI","real.madrimanche"],
 "comms":{},
 "cartes":{"orage":{"titre":"PAS DE PLUIE...","lignes":["ET POURTANT","ON PERD"],"bas":"LE BOL EST REPARTI","fond":"nuit"},
  "tilio":{"titre":"86E MINUTE","lignes":["TILIO DRIBBLE","IL EST FAUCHÉ"],"bas":"PÉNALTY !","fond":"stade"},
  "vote":{"titre":"MERCREDI : ON FAIT QUOI ?","choix":["JORMICHE DRIBBLE TOUT","CHAT NOIR LOIN","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "orage:- stade:wave but1:- mitemps:- but2:- tilio:- but3:- but4:- score:- recette:- prochain:- vote:- tague:- stade:wave"),
"real":("real.madrimanche",80,M2,{"spectateurs":80,"mitemps":"MI-TEMPS\nLES MANNEQUINS\nVEULENT ENTRER","prochain":["MERCREDI","as.pas.de.bol"],
 "comms":{"comm_mael":["mael_34210","JE SUPPORTERAI","CE CLUB À JAMAIS","HALA MADRIMANCHE"]},
 "cartes":{"lundi":{"titre":"UN MATCH UN LUNDI","lignes":["MAUVAISE","IDÉE"],"bas":"JE L'AVAIS DIT","fond":"nuit"},
  "tactique":{"titre":"TACTIQUE A","lignes":["ATTAQUER PENDANT","LEUR SIESTE"],"bas":"EN CHAUSSETTES","fond":"stade"},
  "dodo":{"titre":"6E MINUTE","lignes":["ÇA MARCHAIT","ILS DORMAIENT"],"bas":"ZZZ...","fond":"nuit"},
  "vote":{"titre":"MERCREDI : ON FAIT QUOI ?","choix":["CRAMPONS","MANNEQUINS TITULAIRES","TA PROPRE IDÉE"],"bas":"UNE LETTRE EN COMMENTAIRE"},
  "tague":T("QUI DÉTESTE","LE LUNDI")}},
 "lundi:- stade:wave tactique:- but1:- dodo:- but2:- but3:- mitemps:- but4:- comm_mael:- recette:- prochain:- vote:- tague:- stade:wave"),
}
for d in sys.argv[1:]:
    h,n,base,extra,plan=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    cfg=dict(base); cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='15',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
