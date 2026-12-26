import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'
G=[{"min":53,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"OYAN !"},
   {"min":81,"club":"fc.genou.en.vrac","num":6,"nom":"jerem64160","txt":"LE GARDIEN !"}]
M={"dom":"fc.genou.en.vrac","ext_":"olympique.de.la.sieste","score":[2,0],"journee":"FINALE · SAISON 2","buts":G}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,dict(M,spectateurs=36,cartes={
  "mt":K("1RE MI-TEMPS",["0 - 0","DÉFENSE DEBOUT"],"PERSONNE NE S'ASSOIT","stade"),
  "pronos":K("VOS PRONOSTICS",["BENJI : 1-0 OYAN","RAPHAËL : 2-1"],"PRESQUE !","violet"),
  "coupe":K("CHAMPIONS !",["FC GENOU EN VRAC","SAISON 2"],"AVEC LES GENOUILLÈRES","nuit"),
  "vote":P("À L'INFIRMERIE","SUR LE GENOU DU COACH","TA PROPRE IDÉE","LA COUPE, ON LA MET OÙ ?"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}),
 "score:- stade:wave mt:- but1:- but2:- pronos:- coupe:- recette:- vote:- tague:-",
 dict(SHAKE="Deux à zéro !",BANDEAU="Recette :",HOOK="CHAMPIONS !",CTA="LA COUPE : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE GARDIEN...")),
"sieste":("olympique.de.la.sieste",25,dict(M,spectateurs=25,cartes={
  "reveils":K("1RE MI-TEMPS",["THÉO ARRÊTE TOUT","3 RÉVEILS"],"0 - 0","nuit"),
  "ultras":K("MERCI LES ULTRAS",["LES ULTRAS","DORMEURS"],"ILS ONT CHANTÉ TRÈS FORT","stade"),
  "argent":K("DEUXIÈMES",["12 POINTS","MÉDAILLE D'ARGENT"],"EN FORME D'OREILLER","violet"),
  "vote":P("ATTAQUE RÉVEILLÉE","DORMIR JUSQU'AU MATCH","TA PROPRE IDÉE","SAISON 3 : ON FAIT QUOI ?"),
  "tague":T("QUI DORT","PARTOUT")}),
 "score:- stade:wave reveils:- but1:- but2:- ultras:- argent:- recette:- vote:- tague:-",
 dict(SHAKE="Zéro à deux.",BANDEAU="Recette :",HOOK="FINALE PERDUE...",CTA="SAISON 3 : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LEUR GARDIEN...")),
"pasdebol":("as.pas.de.bol",74,dict(M,prochain=["LUNDI · SAISON 3","olympique.de.la.sieste"],cartes={
  "numero":K("LE NUMÉRO DE STUDIO",["TIRÉ AU SORT","DANS UN BOL"],"PAS DE BOL...","violet"),
  "toit":K("LA FINALE",["REGARDÉE SOUS","NOTRE TOIT"],"STADIUM PAS DE BOL","nuit"),
  "tirage":K("STUDIO",["NUMÉRO","0,5"],"PAS DE BOL","stade"),
  "boy":K("BOY VEUT LE 8",["TU AS LE 71","DEPUIS CE MATIN"],"JAUNE ET NOIR","violet"),
  "steph":K("ET STÉPHANE ?",["TOI C'EST","LE 15"],"DEPUIS LE DÉBUT","nuit"),
  "vote":P("TIKI-TAKA","TOUS SOUS LE TOIT","TA PROPRE IDÉE","SAISON 3 : ON JOUE COMMENT ?"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}),
 "numero:- stade:wave score:- toit:- tirage:- boy:- steph:- prochain:- vote:- tague:-",
 dict(SHAKE="deux à zéro",BANDEAU="Dans deux jours",HOOK="STUDIO A SON NUMÉRO !",CTA="SAISON 3 : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LE TIRAGE...")),
"real":("real.madrimanche",80,dict(M,prochain=["LUNDI · SAISON 3","fc.genou.en.vrac"],comms={"comm_noah":["noah.maury.792","C : JE SUIS POUR","LE BARBECUE","SEUL VOTE = SAUCISSES"]},cartes={
  "bbq":K("CE SOIR",["BARBECUE","DEVANT LA FINALE"],"NOAH AVAIT RAISON","nuit"),
  "saucisse":K("LEUR GARDIEN MARQUE",["SARR FAIT TOMBER","SA SAUCISSE"],"DRAME","violet"),
  "sarr":K("SARR",["MOI AUSSI JE MARQUE","DEPUIS MA CAGE"],"ON VERRA...","stade"),
  "zero":K("SAISON 3",["TOUT LE MONDE","À 0 POINT"],"MÊME NOUS","violet"),
  "vote":P("LE BUS DORÉ","TOUT LE MONDE ATTAQUE","SARR TIRE DE SA CAGE","SAISON 3 : ON JOUE COMMENT ?"),
  "tague":T("QUI PRÉFÈRE","LE BARBECUE")}),
 "bbq:- stade:wave comm_noah:- score:- saucisse:- sarr:- zero:- prochain:- vote:- tague:-",
 dict(SHAKE="deux à zéro",BANDEAU="Bonne nouvelle",HOOK="BARBECUE DEVANT LA FINALE",CTA="SAISON 3 : A, B OU C ?",CTA2="TAGUE UN POTE QUI PRÉFÈRE LE BARBECUE",TEASER="ATTENDS SARR...")),
}
for d in sys.argv[1:]:
    h,n,cfg,plan,env_=C[d]; D=f'{W}/ep/{d}/'; Sd=D+'scenes/'; os.makedirs(Sd,exist_ok=True)
    subprocess.run(['cp',FONT,Sd],check=True)
    json.dump(cfg,open(D+'cfg.json','w'),ensure_ascii=False)
    pl=plan.split(); assert len(pl)==len([l for l in open(D+'script.txt') if l.strip()]),(d,len(pl))
    open(D+'plan.txt','w').write('\n'.join(pl)+'\n')
    env_['OUT']=f'{h}_ep27soir'
    open(D+'build.env','w').write(''.join(f'{k}="{v}"\n' for k,v in env_.items()))
    names={p.split(':')[0] for p in pl}
    env=dict(os.environ,JOUR='27',JOUEURS=str(n),PYTHONPATH=W)
    run=lambda *a: subprocess.run(['nice','-n','10','python3',*a],env=env,check=True,cwd=W)
    run('draw_foot.py',h,Sd,'stade','perso','ui')
    m=[x for x in names if x in('score','recette','classement','prochain','mitemps') or (x.startswith('but') and x[3:].isdigit())]
    if m: run('draw_foot_match.py',h,Sd,D+'cfg.json',*m)
    s=[x for x in names if x in cfg.get('comms',{}) or x in cfg.get('cartes',{})]
    run('draw_foot_soir.py',h,Sd,D+'cfg.json',*s)
    miss=[x for x in names if not os.path.exists(Sd+x+'.jpg')]; print(d,'manquants',miss)
