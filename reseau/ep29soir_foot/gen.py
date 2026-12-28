import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'; J='29'
G=[{"min":29,"club":"fc.genou.en.vrac","num":7,"nom":"goat_rayan_10","txt":"RAYAN !"},
   {"min":42,"club":"fc.genou.en.vrac","num":5,"nom":"oyan_fp","txt":"OYAN !"},
   {"min":49,"club":"fc.genou.en.vrac","num":6,"nom":"jerem64160","txt":"LE GARDIEN !"}]
S=[{"min":6,"club":"olympique.de.la.sieste","num":11,"nom":"nz.elk","txt":"ELK !"},
   {"min":20,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"JORMICHE !"},
   {"min":85,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"}]
CLA=[["fc.genou.en.vrac",3,3],["olympique.de.la.sieste",3,1],["as.pas.de.bol",0,-1],["real.madrimanche",0,-3]]
JN="SAISON 3 · JOURNÉE 1"
M1={"dom":"fc.genou.en.vrac","ext_":"real.madrimanche","score":[3,0],"journee":JN,"buts":G,"classement":CLA}
M2={"dom":"as.pas.de.bol","ext_":"olympique.de.la.sieste","score":[1,2],"journee":JN,"buts":S,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,dict(M1,spectateurs=36,cartes={
  "benji":K("BENJI AVAIT DIT 3-1",["C'EST 3-0","LE REAL N'A PAS TIRÉ"],"PRESQUE !","violet"),
  "vote":P("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE","TA PROPRE IDÉE","MERCREDI CHEZ LA SIESTE"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}),
 "score:- stade:wave but1:- but2:- but3:- benji:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Trois à zéro !",BANDEAU="Benji avait dit",HOOK="3-0 POUR COMMENCER !",CTA="MERCREDI : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS LE CLASSEMENT...")),
"real":("real.madrimanche",78,dict(M1,spectateurs=78,cartes={
  "lunettes":K("SARR A TOUT ESSAYÉ",["LUNETTES DE SOLEIL","LA NUIT..."],"ON VOIT MAL LE BALLON","nuit"),
  "votec":K("LE VOTE C AVAIT RAISON",["0 - 3","PAS DE DIMANCHE"],"DÉSOLÉ NOAH","violet"),
  "vote":P("ON ENLÈVE LES LUNETTES","TOUT LE MONDE ATTAQUE","TA PROPRE IDÉE","MERCREDI CONTRE PAS DE BOL"),
  "tague":T("QUI NE JOUE QUE","LE DIMANCHE")}),
 "score:- stade:wave but1:- but2:- but3:- lunettes:- votec:- recette:- vote:- tague:-",
 dict(SHAKE="Zéro à trois.",BANDEAU="Le vote C",HOOK="LE BUS DORÉ A CRAQUÉ",CTA="MERCREDI : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LE VOTE C...")),
"pasdebol":("as.pas.de.bol",73,dict(M2,spectateurs=73,cartes={
  "steph":K("STÉPHANE AVAIT DIT",["JORMICHE","C'EST LE GOAT"],"IL AVAIT RAISON","violet"),
  "toit":K("ON TIENT",["SOUS NOTRE TOIT","IL NE PLEUT PAS"],"POUR UNE FOIS","nuit"),
  "vote":P("CONTRE JORMICHE","TIKI-TAKA","TA PROPRE IDÉE","MERCREDI CHEZ LE REAL"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}),
 "score:- stade:wave but1:- but2:- steph:- toit:- but3:- recette:- vote:- tague:-",
 dict(SHAKE="Un partout",BANDEAU="Ensuite, on tient",HOOK="ON MENAIT... PAS DE BOL",CTA="MERCREDI : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LA 85E...")),
"sieste":("olympique.de.la.sieste",25,dict(M2,spectateurs=25,cartes={
  "nat":K("NAT AVAIT DIT 2-0",["C'EST 2-1","PRESQUE !"],"UN BUT DE TROP","violet"),
  "vote":P("LA MÊME ATTAQUE","DÉFENSE COUCHÉE","TA PROPRE IDÉE","MERCREDI CONTRE LE GENOU"),
  "tague":T("QUI DORT","PARTOUT")}),
 "score:- stade:wave but1:- but2:- but3:- nat:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Deux à un !",BANDEAU="Nat avait dit",HOOK="VICTOIRE... ET SIESTE",CTA="MERCREDI : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE CLASSEMENT...")),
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
