import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
CL=[["olympique.de.la.sieste",9,4],["as.pas.de.bol",3,0],["fc.genou.en.vrac",3,-1],["real.madrimanche",3,-3]]
C={
"genou":("fc.genou.en.vrac",38,{"prochain":["DEMAIN · S3 J4","real.madrimanche"],"classement":CL,
 "comms":{"comm_studio":["studiotest_yt","CHUT CHUT CHUT","CHUT CHUT CHUT",""],
          "comm_studio2":["studiotest_yt","VOUS ALLEZ REGRETTER","DE NE PAS M'AVOIR",""]},
 "cartes":{"chut":K("HIER SOIR",["GENOU 1 - 3 PAS DE BOL","UN EX NOUS FAIT CHUT"],"AÏE LES GENOUX","nuit"),
  "regret":K("RÉSULTAT",["ON A REGRETTÉ","PENDANT 90 MINUTES"],"SNIF","violet"),
  "defense":K("TACTIQUE",["0 VOTE","LE COACH DÉCIDE"],"DÉFENSE DEBOUT","stade"),
  "vote":P("RAYAN","CHERKI","JÉREM (GARDIEN)","QUI MARQUE DEMAIN ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "chut:- stade:wave comm_studio:- comm_studio2:- regret:- prochain:- defense:- vote:- classement:- tague:-",
 dict(SHAKE="regretté",BANDEAU="Aucun vote",HOOK="UN EX NOUS A FAIT CHUT !",CTA="QUI MARQUE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ET DEMAIN ?")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN · S3 J4","as.pas.de.bol"],"classement":CL,
 "comms":{"comm_nat":["natgito4","2 PASSES D POUR MOI","AUJOURD'HUI",""],
          "comm_nat2":["natgito4","ON CONTINUE COMME","ÇA L'ÉQUIPE, A",""]},
 "cartes":{"dodo":K("3 SUR 3",["TROIS VICTOIRES","LES YEUX FERMÉS"],"ZZZ","nuit"),
  "but":K("HIER SOIR",["REAL 0 - 1 SIESTE","BUT ILYAS, PASSE NAT"],"43E MINUTE","stade"),
  "reve":K("LA 2E PASSE",["FAITE EN RÊVE"],"NE COMPTE PAS","nuit"),
  "attaque":K("MISSION NAT",["N°10","2 PASSES POUR DE VRAI"],"YANIS - ILYAS - ELK","violet"),
  "vote":P("UNE","DEUX","ZÉRO, IL DORT","PASSES DE NAT DEMAIN ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "dodo:- stade:wave but:- comm_nat:- reve:- comm_nat2:- attaque:- vote:- classement:- tague:-",
 dict(SHAKE="rêve",BANDEAU="Nat reste",HOOK="3 SUR 3 EN DORMANT !",CTA="COMBIEN DE PASSES : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="LA MISSION DE NAT...")),
"pasdebol":("as.pas.de.bol",74,{"prochain":["DEMAIN · S3 J4","olympique.de.la.sieste"],"classement":CL,
 "comms":{"comm_studio":["studiotest_yt","CHUT CHUT CHUT","CHUT CHUT CHUT",""],
          "comm_steph":["st_ephane7341","A ON GARDE","NOTRE TIKI TAKA",""],
          "comm_boy":["boylitlleking","MOI FAUX 10","JORMICHE FAUX 9",""]},
 "cartes":{"victoire":K("ENFIN",["GENOU 1 - 3 PAS DE BOL","1RE VICTOIRE S3"],"ET BOY A UN PLAN","stade"),
  "pari":K("LE PARI DE BOY",["1 BUT COUP FRANC","+ 2 PASSES D"],"+ 329 PASSES","nuit"),
  "tactique":K("LE COACH DIT OUI",["TIKI-TAKA + PRESSING","BOY EN FAUX 10"],"CHEZ LES PREMIERS","violet"),
  "vote":P("OUI, TOUT","JUSTE LE COUP FRANC","IL GLISSE SUR LE PIGEON","BOY TIENDRA SON PARI ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "victoire:- stade:wave comm_studio:- comm_steph:- comm_boy:- pari:- tactique:- vote:- prochain:- tague:-",
 dict(SHAKE="pigeon",BANDEAU="Le coach dit oui",HOOK="ON A ENFIN GAGNÉ !",CTA="BOY TIENDRA SON PARI ? A, B OU C",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="LE PARI DE BOY...")),
"real":("real.madrimanche",77,{"prochain":["DEMAIN · S3 J4","fc.genou.en.vrac"],"classement":CL,
 "comms":{"comm_noah":["noah.maury.792","B : JE VOIS BIEN","LE NUL",""],
          "comm_noah2":["noah.maury.792","A : JEU RÉGLO MAIS","ON DORT BIEN AVANT",""]},
 "cartes":{"dimanche":K("DEMAIN",["UN VRAI","DIMANCHE !"],"LE PRÉSIDENT EST PRÊT","stade"),
  "sarr":K("HIER SOIR",["REAL 0 - 1 SIESTE","SARR DORMAIT DANS LE BUS"],"TROP DE KLAXON","nuit"),
  "couvre":K("CE SOIR",["COUVRE-FEU 21 H","PAS DE KLAXON"],"SARR DORT DANS UN LIT","nuit"),
  "jour":K("LE DIMANCHE",["C'EST NOTRE JOUR","SURVÊTEMENT DORÉ"],"REPASSÉ","violet"),
  "vote":P("RESTE SUR LE BANC","JOUE AILIER","BARBECUE GÉANT","DEMAIN, LE PRÉSIDENT :"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "dimanche:- stade:wave sarr:- comm_noah:- comm_noah2:- couvre:- jour:- vote:- prochain:- tague:-",
 dict(SHAKE="klaxon",BANDEAU="Donc ce soir",HOOK="ENFIN UN VRAI DIMANCHE !",CTA="LE PRÉSIDENT : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="LE PRÉSIDENT VA...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep34'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='34',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
