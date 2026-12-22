import json,re,os,sys
P='/mnt/project-files/reseau/etat.json'
raw=open(P).read(); E=json.loads(raw); R={}
H={'real':'real.madrimanche','sieste':'olympique.de.la.sieste','genou':'fc.genou.en.vrac','pasdebol':'as.pas.de.bol'}
for l in (open('/tmp/w/pubs.done') if os.path.exists('/tmp/w/pubs.done') else []):
    m=re.search(r'^(\w+) .*?reel/([^/]+)/',l)
    if m: R[H[m.group(1)]]=m.group(2)
if not any(r.get('date')=='2026-12-22' for r in E.get('resultats',[])):
    E['resultats'].extend([
     {"date":"2026-12-22","j":5,"dom":"as.pas.de.bol","ext":"real.madrimanche","score":[0,1],"buts":"60' loris.gaba (contre, passe noah.maury.792)"},
     {"date":"2026-12-22","j":5,"dom":"olympique.de.la.sieste","ext":"fc.genou.en.vrac","score":[2,1],"buts":"7' x_yanis.dz_x (passe natgito4), 18' ilyas.n81 (tête, corner natgito4), 82' goat_rayan_10 (G)"}])
    S={"real.madrimanche":(3,7,14,80,400),"as.pas.de.bol":(4,6,10,74,370),"olympique.de.la.sieste":(12,11,5,26,130),"fc.genou.en.vrac":(10,12,7,35,175)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"J23 soir J5 GAGNE 0-1 chez PdB (bus doré, Loris 60' contre passe Noah, vote A score exact ; Maël doit 70 kg saucisses). Vote jeu. chez Genou A bus doré/B tous attaque(off)/C idée",
 "as.pas.de.bol":"J23 soir J5 perd 0-1 vs Real (300 passes 0 tir, Studio bloqué par le bus, pluie après le but). Vote jeu. chez Sieste A tiki-taka(off)/B Studio+Jormiche devant(off)/C idée",
 "olympique.de.la.sieste":"J23 soir J5 gagne 2-1 vs Genou = 1ers (Yanis 7', Ilyas 18' tête, 2 passes D Nat, prono 2-1 exact). Vote jeu. vs PdB A attaque réveillée(off)/B 3 cafés/C idée",
 "fc.genou.en.vrac":"J23 soir J5 perd 2-1 chez Sieste (Rayan 82'), Benji avait raison, 2e. Vote jeu. vs Real A défense debout/B tous attaque(off)/C idée"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour23soir']=v+" (git br y84mpx)"
    if h in R: c['publications']['2026-12-22 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour22soir',None); c.pop('tactique22',None)
E['maj']='2026-12-22 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':'))
print(len(raw.encode()),len(s.encode()),R)
if len(sys.argv)>1: open(P,'w').write(s)
