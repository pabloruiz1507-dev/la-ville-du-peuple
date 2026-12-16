import json,re
P='/mnt/project-files/reseau/etat.json'
E=json.load(open(P)); R={}
for l in open('/tmp/w/pubs.done'):
    m=re.search(r'"compte": "([^"]+)".*?reel/([^/]+)/',l)
    if m: R[m.group(1)]=m.group(2)
if not any(r.get('date')=='2026-12-16' for r in E.get('resultats',[])):
    E['resultats'].extend([
     {"date":"2026-12-16","j":2,"dom":"real.madrimanche","ext":"as.pas.de.bol","score":[3,4],"buts":"16' mael_34210 (passe loris.gaba), 24' faye_7_sn, 59' milano_lh9, 71' boylitlleking (CF), 80' jormiche_theking (passe boy), 82' snow_1.o, 83' boylitlleking"},
     {"date":"2026-12-16","j":2,"dom":"fc.genou.en.vrac","ext":"olympique.de.la.sieste","score":[3,1],"buts":"13' ilyas.n81 (S, passe natgito4), 20' oyan_fp, 49' benjip648, 90' mr_raphael_6938 (entré 2e MT)"}])
    S={"real.madrimanche":(0,4,7,80,400),"as.pas.de.bol":(3,5,6,75,375),"olympique.de.la.sieste":(3,4,4,26,130),"fc.genou.en.vrac":(6,6,2,33,165)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"menait 3-0 (59'), perd 3-4 ; kebab de Maël annulé. Vote vendredi (reçoit Genou) A jouer 60 min/B double entraînement défense/C idée",
 "as.pas.de.bol":"remontada 4-3 chez Real, 4 buts en 12 min, boylitlleking doublé (promesse tenue), chat noir en tribune. Vote vendredi (reçoit Sieste) A Boy tire tous les CF/B chat noir reste en tribune/C idée",
 "olympique.de.la.sieste":"perd 1-3 chez Genou après avoir dormi dans leur infirmerie ; natgito4 doit encore une passe D à x_yanis.dz_x. Vote vendredi (chez PdB) A 4 cafés/B dodo dans le bus/C idée",
 "fc.genou.en.vrac":"bat Sieste 3-1, 2 défenseurs buteurs (oyan_fp, benjip648), mr_raphael_6938 entré et buteur 90' ; 1er seul 6 pts. Vote vendredi (chez Real) A défense debout/B genouillères en or/C idée"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour17soir']="Jour 17 soir 16/12 match S2 J2 (git reseau/ep17soir_foot branche claude/project-thread-yvfxkn) : "+v
    if h in R: c['publications']['2026-12-16 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour16soir',None)
E['maj']='2026-12-16 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':')); open(P,'w').write(s); print(len(s),R)
