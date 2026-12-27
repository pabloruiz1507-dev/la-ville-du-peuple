import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,{"prochain":["DEMAIN · SAISON 3","real.madrimanche"],
 "comms":{"comm_jerem":["jerem64160","A ET C","",""]},
 "cartes":{"debout":K("DEMAIN",["EUX : UN BUS DORÉ","NOUS : DEBOUT"],"DÉFENSE DEBOUT","stade"),
  "votes":K("VOS VOTES",["BENJI · OYAN · JÉREM","A · A · A"],"À L'UNANIMITÉ","violet"),
  "tir":K("D'ACCORD",["DÉFENSE DEBOUT","+ 1 TIR DE JÉREM"],"UN SEUL. PROMIS.","stade"),
  "sarr":K("AU REAL",["SARR AUSSI","TIRE DE SA CAGE"],"OH NON...","nuit"),
  "chaos":K("DEUX GARDIENS",["QUI TIRENT","CAGES VIDES"],"N'IMPORTE QUOI","violet"),
  "vote":P("LE GENOU GAGNE","MATCH NUL","LES 2 GARDIENS MARQUENT","TON PRONOSTIC ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}},
 "debout:- stade:wave votes:- comm_jerem:- tir:- sarr:- chaos:- prochain:- vote:- tague:-",
 dict(SHAKE="Ça va être",BANDEAU="Demain, premier match",HOOK="ON JOUE DEBOUT !",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LES GARDIENS...")),
"sieste":("olympique.de.la.sieste",25,{"prochain":["DEMAIN · SAISON 3","as.pas.de.bol"],
 "comms":{"comm_nat":["natgito4","YANIS, ILYAS, NZ DEVANT","ET MOI EN 10",""]},
 "cartes":{"elk":K("ELK EST RÉVEILLÉ",["ET IL VEUT","JOUER DEVANT"],"TOUT DE SUITE","nuit"),
  "vote_elk":K("ELK A VOTÉ A",["TITULAIRE","EN ATTAQUE"],"TOUT LE MONDE DORMAIT","violet"),
  "passeur":K("NAT",["MEILLEUR PASSEUR","DE LA SAISON 2"],"IL A LE DROIT","stade"),
  "trident":K("VALIDÉ",["YANIS · ILYAS · ELK","NAT EN 10"],"ATTAQUE RÉVEILLÉE","stade"),
  "dodo":K("NOUS ENDORMIR ?",["DORMIR,","ON CONNAÎT"],"CHAMPIONS DU DODO","nuit"),
  "vote":P("LA SIESTE GAGNE","MATCH NUL","ELK MARQUE PUIS DORT","TON PRONOSTIC ?"),
  "tague":T("QUI DORT","PARTOUT")}},
 "elk:- stade:wave vote_elk:- comm_nat:- passeur:- trident:- prochain:- dodo:- vote:- tague:-",
 dict(SHAKE="champions du dodo",BANDEAU="Demain, premier match",HOOK="ELK VEUT JOUER DEVANT !",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE PLAN DE NAT...")),
"pasdebol":("as.pas.de.bol",73,{"prochain":["DEMAIN · SAISON 3","olympique.de.la.sieste"],
 "comms":{"comm_boy":["boylitlleking","A. ET NUMÉRO 8 STP","",""]},
 "cartes":{"chef":K("LA CONTRE-ATTAQUE",["A UN CHEF :","JORMICHE"],"3 VOTES SUR 4","stade"),
  "votes":K("VOS VOTES",["JORMICHE · STÉPHANE · BOY","A · A · A"],"JORMICHE !","violet"),
  "studio":K("STUDIO",["A VOTÉ C","POUR LUI-MÊME"],"PAS DE BOL...","nuit"),
  "plan":K("LE PLAN",["ON DÉFEND, ON ENDORT","JORMICHE LANCE"],"CONTRE-ATTAQUE","stade"),
  "num71":K("BOY",["3E DEMANDE","TU AS LE 71"],"ON NE CHANGE PLUS","violet"),
  "vote":P("PAS DE BOL GAGNE","MATCH NUL","JORMICHE X2","TON PRONOSTIC ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}},
 "chef:- stade:wave votes:- studio:- plan:- comm_boy:- num71:- prochain:- vote:- tague:-",
 dict(SHAKE="numéro huit",BANDEAU="Demain, premier match",HOOK="LA CONTRE A UN CHEF !",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS BOY...")),
"real":("real.madrimanche",80,{"prochain":["DEMAIN · SAISON 3","fc.genou.en.vrac"],
 "comms":{"comm_noah":["noah.maury.792","C : C'EST DIMANCHE","LUNETTES + CHAÎNE DORÉE",""]},
 "cartes":{"decret":K("DÉCRET DU PRÉSIDENT",["LUNDI","= DIMANCHE"],"SIGNÉ : DON DIMANCHE","nuit"),
  "tenue":K("DEMAIN",["LUNETTES DE SOLEIL","+ CHAÎNE EN OR"],"LES 11 JOUEURS","stade"),
  "sarr":K("MÊME SARR",["DANS SA CAGE","LE SOIR"],"IL VOIT LE BALLON ?","nuit"),
  "bus":K("LE PLAN",["BUS DORÉ + SARR","1 TIR DE SA CAGE"],"ÇA NE CHANGE PAS","stade"),
  "vote":P("LE REAL GAGNE","MATCH NUL","SARR MARQUE","TON PRONOSTIC ?"),
  "tague":T("QUI NE JOUE","QUE LE DIMANCHE")}},
 "decret:- stade:wave comm_noah:- tenue:- sarr:- bus:- prochain:- vote:- tague:-",
 dict(SHAKE="Même s'il",BANDEAU="Demain, premier match",HOOK="LUNDI = DIMANCHE ?!",CTA="TON PRONO : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS SARR...")),
}
BASE={"dom":"x","ext_":"y","score":[0,0],"buts":[],"spectateurs":0,"classement":[]}
for d in sys.argv[1:]:
    h,n,extra,plan,env_=C[d]; D=f'{W}/ep/{d}/'; S=D+'scenes/'; os.makedirs(S,exist_ok=True)
    subprocess.run(['cp',FONT,S],check=True)
    cfg=dict(BASE); cfg["spectateurs"]=n; cfg.update(extra); json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); nl=len([l for l in open(D+'script.txt') if l.strip()]); assert len(pl)==nl,(d,len(pl),nl)
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep28soir'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='28',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,S,'stade','perso','ui')
    m=[x for x in names if x in('prochain','classement','recette')]
    if m: run('draw_foot_match.py',h,S,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,S,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(S+x+'.jpg')]; print(d,'manquants',miss)
