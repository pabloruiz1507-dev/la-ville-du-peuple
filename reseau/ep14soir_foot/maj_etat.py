import json,time,re
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); n0=len(open(P,'rb').read())
pubs={}
for l in open('/tmp/w/pubs.done'):
    d=l.split()[0]; m=re.search(r'reel/([^/"\s]+)',l); pubs[d]=m.group(1) if m else None
U={"real.madrimanche":("real","Soir 13/12 (veille S2 J1) : Don Dimanche a appelé la Ligue pour jouer dimanche, raccroché ; plan arriver pendant la sieste en chaussettes, Baba en pointe maillot or, 4 mannequins + bus saucisses ; 0 comm -> si personne ne vote les mannequins décident (= B bus, offensif 0). Vote A attaque pendant sieste (1) / B bus + mannequins (0) / C idée."),
 "as.pas.de.bol":("pasdebol","Soir 13/12 (veille revanche) : vote A équipe de la finale (jormiche) = offensif 1 ; boylitlleking TITULAIRE + VICE-CAPITAINE (moitié de brassard) + tireur coups francs/corners (pas pénaltys) ; pénaltys toujours sur la barre. Vote tireur pénaltys : A snow_1.o / B jormiche_theking / C gardien maximedebelder."),
 "olympique.de.la.sieste":("sieste","Soir 13/12 (veille vs Real) : natgito4 fera les passes D pour Yanis et Ilyas, Yanis « moi aussi depuis le début » -> réconciliation, TRIO NAT-YANIS-ILYAS ; ultras Dorment 26 recrutent (anime_fan475), condition chanter les yeux fermés ; coup d'envoi après la sieste. Aucun vote encore : A attaque après café (1) / B défense allongée (0) / C idée."),
 "fc.genou.en.vrac":("genou","Soir 13/12 (veille revanche) : goat.cherki10 (« la » Cherki attendue) arrivée, visite médicale 2 genoux dans le bon sens -> TITULAIRE n°11 (a4ron.ptrs au banc), goat_rayan_10 à côté ; vote B défendre debout (studiotest_yt) = offensif 0 ; livreur tacos 18h30. Dernier appel vote A tous en attaque / B défendre debout / C idée.")}
for h,(d,txt) in U.items():
    c=e['clubs'][h]
    if not pubs.get(d): continue
    c.pop('soir_12_12',None); c['soir_13_12']=txt
    p=c['publications']; p['2026-12-13 soir']=pubs[d]
    while len(p)>3: p.pop(next(iter(p)))
    if d=='genou':
        c['titulaires']=[x for x in c['titulaires'] if x[0]!=11]+[[11,"goat.cherki10 (arrivée 13/12, genoux OK)"]]
        c['remplacants'].append([18,"a4ron.ptrs"])
    if d=='pasdebol':
        c['titulaires']=[x for x in c['titulaires'] if x[0]!=8]+[[18,"boylitlleking (vice-capitaine, coups francs + corners)"]]
        c['remplacants']=[x for x in c['remplacants'] if 'boylitlleking' not in x[1]]+[[8,"lil_douxs_09"]]
e['resultats_S1']='archivé git reseau/ep14soir_foot/etat_resultats_S1.json (branche claude/project-thread-2cb3qk)'; e.pop('classement_apres_J6',None); e['resultats']={}
e['maj']="2026-12-13 soir clubs (veille S2 J1)"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(n0,len(s.encode()))
assert len(s.encode())<=n0, 'grossit'
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print(e2['maj'], {h:e2['clubs'][h]['publications'] for h in U}, len(open(P,'rb').read()))
