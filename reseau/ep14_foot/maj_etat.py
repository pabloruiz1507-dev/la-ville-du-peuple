import json,time,re
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); n0=len(open(P,'rb').read())
pubs={}
for l in open('/tmp/w/pubs.done'):
    d=l.split()[0]
    m=re.search(r'reel/([^/"]+)',l); pubs[d]=m.group(1) if m else None
U={"real.madrimanche":("real",81,1343,"Jour 14 (13/12 midi, dimanche sans match) : vote S2 = vrai attaquant (marietherique voulait une équipe entière) -> babacxr_nd n°10 + EN POINTE, maillot floqué or 150 €, 4 mannequins sur le banc ; 81 joueurs, caisse 1343. Vote S2 J1 lundi chez Sieste : A attaque pendant leur sieste (offensif=1) / B bus + mannequins (0) / C idée."),
 "as.pas.de.bol":("pasdebol",74,1250,"Jour 14 (13/12 midi) : vote A défilé en bus (boylitlleking, jormiche) -> bus 200 € arrivé à l'heure puis calé à 3 m, défilé à pied sous le nuage, coupe en plastique un peu fondue ; jormiche_theking CAPITAINE ; tilio.dmg chez Genou « céréales > tacos » ; 74 joueurs, caisse 1250. Vote revanche S2 J1 vs Genou : A équipe de la finale (offensif=1) / B défendre le titre (0) / C idée."),
 "olympique.de.la.sieste":("sieste",26,208,"Jour 14 (13/12 midi) : Yanis merci brassard + objectif finale S2 ; natgito4 -> ilyas.n81 VICE-CAPITAINE (demi-brassard + couverture) ; anime_fan475 fonde ultras « DORMENT 26 » (chants après 16h) ; 26 joueurs, caisse 208. Vote S2 J1 vs Real (coup d'envoi après la sieste) : A attaque après café (offensif=1) / B défense allongée (0) / C idée."),
 "fc.genou.en.vrac":("genou",34,724,"Jour 14 (13/12 midi) : vote B vrai gardien ; oyan_fp: livreur des tacos joue gardien -> 20 min de retard, duel penalties perdu (tacos dans chaque main) ; jerem64160 GARDIEN TITULAIRE (gants 40 €) ; livreur = fournisseur officiel 18h30 ; studiotest_yt redevient joueur (ailier), sifflet au tiroir ; goat_rayan_10 reste (Cherki attendu) ; 34 joueurs, caisse 724. Vote revanche S2 J1 vs PdB : A tous en attaque (offensif=1) / B défendre debout (0) / C idée.")}
for h,(d,n,cs,txt) in U.items():
    c=e['clubs'][h]
    if not pubs.get(d): continue
    c['jour']=14; c['joueurs']=n; c['caisse']=cs; c['jour14']=txt
    for k in ('match_j5','jour12','match_j6','achat_au_vote'): c.pop(k,None)
    p=c['publications']; p['2026-12-13 midi']=pubs[d]
    while len(p)>3: p.pop(next(iter(p)))
e['maj']="2026-12-13 midi clubs Jour 14"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(n0,len(s.encode()))
assert len(s.encode())<=n0
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print(e2['maj'], {h:e2['clubs'][h]['publications'] for h in U})
