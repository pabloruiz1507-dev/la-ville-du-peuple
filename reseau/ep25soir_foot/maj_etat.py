import json,re,os,sys
P='/mnt/project-files/reseau/etat.json'
raw=open(P).read(); E=json.loads(raw); R={}
H={'real':'real.madrimanche','sieste':'olympique.de.la.sieste','genou':'fc.genou.en.vrac','pasdebol':'as.pas.de.bol'}
for l in (open('/tmp/w/pubs.done') if os.path.exists('/tmp/w/pubs.done') else []):
    m=re.search(r'^(\w+) .*?reel/([^/]+)/',l)
    if m: R[H[m.group(1)]]=m.group(2)
if not any(r.get('date')=='2026-12-24' for r in E.get('resultats',[])):
    E['resultats'].extend([
     {"date":"2026-12-24","j":6,"dom":"fc.genou.en.vrac","ext":"real.madrimanche","score":[3,1],"buts":"45' loris.gaba (R, contre passe noah.maury.792), 61' oyan_fp (anniv), 70' goat_rayan_10, 75' jerem64160 (gardien)"},
     {"date":"2026-12-24","j":6,"dom":"olympique.de.la.sieste","ext":"as.pas.de.bol","score":[1,3],"buts":"7' boylitlleking (CF), 52' jormiche_theking (passe boy), 61' x_yanis.dz_x (S, passe natgito4), 89' boylitlleking"}])
    S={"real.madrimanche":(3,8,17,80,400),"as.pas.de.bol":(7,9,11,74,370),"olympique.de.la.sieste":(12,12,8,25,125),"fc.genou.en.vrac":(13,15,8,36,180)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"J25 soir J6 perd 3-1 chez Genou (Loris 45' contre ; décret dimanche). Vote caisse A 2e bus/B vrai gardien/C idée",
 "as.pas.de.bol":"J25 soir J6 GAGNE 1-3 chez Sieste (Boy capitaine doublé 7' CF+89', Jormiche 52' passe Boy, pluie sur cage Sieste). Vote caisse A toit stade/B parapluie géant Boy/C idée",
 "olympique.de.la.sieste":"J25 soir J6 perd 1-3 vs PdB (Yanis 61'), 2e 12 pts. Vote FINALE 26/12 vs Genou A attaque réveillée(off)/B pas de sieste avant/C idée",
 "fc.genou.en.vrac":"J25 soir J6 gagne 3-1 vs Real = 1ers 13 pts (Oyan 61' anniv, Rayan 70', gardien Jérem 75'). Vote FINALE 26/12 vs Sieste A défense debout/B tous attaque(off)/C idée"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour25soir']=v+" (git br t2last)"
    if h in R: c['publications']['2026-12-24 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour24soir',None); c.pop('tactique24',None)
E['calendrier']['2026-12-26']="FINALE S2 fc.genou.en.vrac (1er, 13) vs olympique.de.la.sieste (2e, 12)"
E['maj']='2026-12-24 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':'))
print(len(raw.encode()),len(s.encode()),R)
if len(sys.argv)>1: open(P,'w').write(s)
