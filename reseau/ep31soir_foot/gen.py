import json,os,subprocess,sys
W='/tmp/w'; FONT=W+'/LuckiestGuy.ttf'; J='31'
S1=[{"min":67,"club":"olympique.de.la.sieste","num":7,"nom":"x_yanis.dz_x","txt":"YANIS !"},
    {"min":77,"club":"olympique.de.la.sieste","num":9,"nom":"ilyas.n81","txt":"ILYAS !"}]
S2=[{"min":13,"club":"real.madrimanche","num":9,"nom":"milano_lh9","txt":"MILANO !"},
    {"min":37,"club":"real.madrimanche","num":14,"nom":"loris.gaba","txt":"LORIS !"},
    {"min":46,"club":"as.pas.de.bol","num":7,"nom":"jormiche_theking","txt":"JORMICHE !"},
    {"min":78,"club":"real.madrimanche","num":10,"nom":"faye_7_sn","txt":"FAYE !"},
    {"min":90,"club":"as.pas.de.bol","num":5,"nom":"m.tsalazi","txt":"PEP MATH !"}]
CLA=[["olympique.de.la.sieste",6,3],["fc.genou.en.vrac",3,1],["real.madrimanche",3,-2],["as.pas.de.bol",0,-2]]
JN="SAISON 3 · JOURNÉE 2"
M1={"dom":"olympique.de.la.sieste","ext_":"fc.genou.en.vrac","score":[2,0],"journee":JN,"buts":S1,"classement":CLA}
M2={"dom":"real.madrimanche","ext_":"as.pas.de.bol","score":[3,2],"journee":JN,"buts":S2,"classement":CLA}
def T(l1,l2): return {"titre":"TAGUE UN POTE","lignes":[l1,l2],"bas":"EN COMMENTAIRE","fond":"stade"}
def K(t,l,b,f="violet"): return {"titre":t,"lignes":l,"bas":b,"fond":f}
def P(a,b,c,t): return {"titre":t,"choix":[a,b,c],"bas":"UNE LETTRE EN COMMENTAIRE"}
C={
"genou":("fc.genou.en.vrac",36,dict(M1,spectateurs=36,cartes={
  "debout":K("DÉFENSE DEBOUT",["UNE HEURE","PERSONNE NE PASSE"],"0 - 0","stade"),
  "oreiller":K("L'OREILLER D'ELK",["TOUJOURS DANS","NOTRE CAGE..."],"JUSTE UNE SECONDE","nuit"),
  "benji":K("BENJI AVAIT DIT 2-0",["IL AVAIT RAISON","PAS DANS LE BON SENS"],"AÏE LES GENOUX","violet"),
  "vote":P("DÉFENSE DEBOUT","TOUT LE MONDE ATTAQUE","TA PROPRE IDÉE","1ER JANVIER : PAS DE BOL"),
  "tague":T("QUI A LES GENOUX","EN VRAC")}),
 "score:- stade:wave debout:- oreiller:- but1:- but2:- benji:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Deux à zéro.",BANDEAU="Benji avait dit",HOOK="BATTUS PAR UN OREILLER",CTA="1ER JANVIER : A, B OU C ?",CTA2="TAGUE UN POTE QUI A LES GENOUX EN VRAC",TEASER="ATTENDS L'OREILLER...")),
"sieste":("olympique.de.la.sieste",25,dict(M1,spectateurs=25,cartes={
  "oreiller":K("NOTRE OREILLER",["DANS LEUR CAGE","LEUR GARDIEN..."],"N'A PAS RÉSISTÉ","nuit"),
  "yanis":K("QUELQU'UN AVAIT DIT",["YANIS","VA MARQUER"],"BIEN VU !","violet"),
  "nat":K("NAT AVAIT DIT 3-2",["RATÉ...","MAIS 1 PASSE DÉ"],"MERCI NAT","violet"),
  "vote":P("LA MÊME ATTAQUE","DÉFENSE EN DORMANT","TA PROPRE IDÉE","1ER JANVIER CHEZ LE REAL"),
  "tague":T("QUI DORT","PARTOUT")}),
 "score:- stade:wave oreiller:- but1:- but2:- yanis:- nat:- recette:- classement:- vote:- tague:-",
 dict(SHAKE="Deux à zéro !",BANDEAU="Nat avait dit",HOOK="ON A BATTU LE CHAMPION",CTA="1ER JANVIER : A, B OU C ?",CTA2="TAGUE UN POTE QUI DORT PARTOUT",TEASER="ATTENDS LE CLASSEMENT...")),
"real":("real.madrimanche",77,dict(M2,spectateurs=77,cartes={
  "noah":K("NOAH AVAIT DIT",["ON LE GAGNE","CE MATCH"],"ET SARR N'A PAS DORMI","violet"),
  "vote":P("LE MÊME JEU RÉGLO","LE BUS DORÉ REVIENT","TA PROPRE IDÉE","1ER JANVIER : LA SIESTE"),
  "tague":T("QUI NE JOUE QUE","LE DIMANCHE")}),
 "score:- stade:wave but1:- but2:- but3:- but4:- but5:- noah:- recette:- vote:- tague:-",
 dict(SHAKE="Trois à deux",BANDEAU="Noah avait dit",HOOK="1RE VICTOIRE... UN MERCREDI",CTA="1ER JANVIER : A, B OU C ?",CTA2="TAGUE UN POTE QUI NE JOUE QUE LE DIMANCHE",TEASER="ATTENDS LA DERNIÈRE MINUTE...")),
"pasdebol":("as.pas.de.bol",73,dict(M2,spectateurs=73,cartes={
  "pep":K("LE VOTE C AVAIT RAISON",["PEP MATH","DE LA TÊTE"],"MAIS C'ÉTAIT LA FIN","violet"),
  "coeur":K("PRESSING + CŒUR",["ON A EU LES DEUX","PAS LES POINTS"],"PAS DE BOL","nuit"),
  "vote":P("CONTRE JORMICHE","PRESSING À FOND","TA PROPRE IDÉE","1ER JANVIER CHEZ LE GENOU"),
  "tague":T("QUI N'A JAMAIS","DE BOL")}),
 "score:- stade:wave but2:- but3:- but4:- but5:- pep:- coeur:- recette:- vote:- tague:-",
 dict(SHAKE="Trois à deux !",BANDEAU="Stéphane voulait",HOOK="REVENUS 2 FOIS... PERDU",CTA="1ER JANVIER : A, B OU C ?",CTA2="TAGUE UN POTE QUI N'A JAMAIS DE BOL",TEASER="ATTENDS LA DERNIÈRE MINUTE...")),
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
