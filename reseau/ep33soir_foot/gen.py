import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'; J='33'
S1=[{"min":15,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"JORMICHE !"},
    {"min":47,"club":"as.pas.de.bol","num":"0,5","nom":"studiotest_yt","txt":"STUDIO !"},
    {"min":68,"club":"fc.genou.en.vrac","num":15,"nom":"fabio_coppolino","txt":"FABIO !"},
    {"min":79,"club":"as.pas.de.bol","num":71,"nom":"boylitlleking","txt":"BOY !"}]
S2=[{"min":43,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"}]
CLA=[["olympique.de.la.sieste",9,4],["as.pas.de.bol",3,0],["fc.genou.en.vrac",3,-1],["real.madrimanche",3,-3]]
JN="SAISON 3 · JOURNÉE 3"
M1={"dom":"fc.genou.en.vrac","ext_":"as.pas.de.bol","score":[1,3],"journee":JN,"buts":S1,"classement":CLA}
M2={"dom":"real.madrimanche","ext_":"olympique.de.la.sieste","score":[0,1],"journee":JN,"buts":S2,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",38,dict(M1,spectateurs=38,cartes={
  "studio":K("STUDIO AVAIT ÉCRIT",["VOUS ALLEZ","REGRETTER..."],"ON REGRETTE","nuit"),
  "vote":P("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE","TA PROPRE IDÉE","APRÈS-DEMAIN : LE REAL"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}),
 "score:- stade:wave but1:- but2:- but3:- but4:- studio:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="un à trois",BANDEAU="Studio nous avait",HOOK="IL AVAIT PRÉVENU...",CTA="APRÈS-DEMAIN : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE CLASSEMENT...")),
"pasdebol":("as.pas.de.bol",74,dict(M1,spectateurs=74,cartes={
  "pep":K("PEP MATH",["S'OCCUPE","DE CHERKI"],"ZÉRO BALLON","violet"),
  "boy":K("BOY AVAIT DIT",["10 SUR 10","EN 2E MI-TEMPS"],"PROMESSE TENUE","violet"),
  "vote":P("TIKI-TAKA","CONTRE JORMICHE","TA PROPRE IDÉE","APRÈS-DEMAIN : LA SIESTE"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}),
 "score:- stade:wave but1:- pep:- but2:- but3:- but4:- boy:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Trois à un",BANDEAU="Boy avait promis",HOOK="POUR UNE FOIS : DU BOL !",CTA="APRÈS-DEMAIN : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE 3E BUT...")),
"sieste":("olympique.de.la.sieste",25,dict(M2,spectateurs=25,cartes={
  "klaxon":K("LE REAL A KLAXONNÉ",["TOUTE LA NUIT","ILS BÂILLENT"],"NOUS : 12 H DE SOMMEIL","nuit"),
  "defense":K("2E MI-TEMPS",["ON DÉFEND","TOUS ENSEMBLE"],"ZÉRO BUT ENCAISSÉ","stade"),
  "nat":K("NAT AVAIT DIT",["2 PASSES DÉ","IL EN FAIT 1"],"PAS MAL !","violet"),
  "vote":P("LA MÊME ATTAQUE","DÉFENSE EN DORMANT","TA PROPRE IDÉE","APRÈS-DEMAIN : PAS DE BOL"),
  "tague":T("QUI DORT","PARTOUT")}),
 "score:- stade:wave klaxon:- but1:- defense:- nat:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Un à zéro.",BANDEAU="Nat avait dit",HOOK="GAGNÉ SANS SE RÉVEILLER",CTA="APRÈS-DEMAIN : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE CLASSEMENT...")),
"real":("real.madrimanche",77,dict(M2,spectateurs=77,cartes={
  "baille":K("ON BÂILLE",["ET SARR DORT","DANS LE BUS"],"LA FAUTE AU KLAXON","nuit"),
  "noah":K("NOAH AVAIT DIT",["MATCH NUL","PRESQUE..."],"À UN BUT PRÈS","violet"),
  "dimanche":K("UN VRAI DIMANCHE",["APRÈS-DEMAIN","PAS DE DÉCRET"],"ENFIN !","stade"),
  "vote":P("JEU RÉGLO","LE BUS DORÉ REVIENT","TA PROPRE IDÉE","DIMANCHE : LE GENOU"),
  "tague":T("QUI NE JOUE QUE","LE DIMANCHE")}),
 "score:- stade:wave baille:- but1:- noah:- recette:- classement:- dimanche:- vote:- tague:-",
 dict(SHAKE="Zéro à un.",BANDEAU="Après-demain, on reçoit",HOOK="TROP KLAXONNÉ...",CTA="DIMANCHE : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LA BONNE NOUVELLE...")),
}
for d in sys.argv[1:]:
    h,n,cfg,plan,env_=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep{J}soir'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR=J,JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    if m: run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
