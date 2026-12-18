import json,re
P='/mnt/project-files/reseau/etat.json'
raw=open(P).read(); E=json.loads(raw); R={}
for l in open('/tmp/w/pubs.done'):
    m=re.search(r'"compte": "([^"]+)".*?reel/([^/]+)/',l)
    if m: R[m.group(1)]=m.group(2)
if not any(r.get('date')=='2026-12-18' for r in E.get('resultats',[])):
    E['resultats'].extend([
     {"date":"2026-12-18","j":3,"dom":"real.madrimanche","ext":"fc.genou.en.vrac","score":[2,4],"buts":"15' mael_34210, 20' oyan_fp, 22' benjip648, 23' Don Dimanche, 24' goat_rayan_10, 83' mr_raphael_6938"},
     {"date":"2026-12-18","j":3,"dom":"as.pas.de.bol","ext":"olympique.de.la.sieste","score":[0,2],"buts":"12' ilyas.n81, 34' x_yanis.dz_x (passe natgito4)"}])
    S={"real.madrimanche":(0,6,11,80,400),"as.pas.de.bol":(3,5,8,74,370),"olympique.de.la.sieste":(6,6,4,26,130),"fc.genou.en.vrac":(9,10,4,33,165)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"J19 soir J3 perd 2-4 vs Genou, Don Dimanche buteur (fête trop longue), pari Noah juste sauf victoire. Vote dim. vs Sieste A président titulaire/B barbecue avant/C idée",
 "as.pas.de.bol":"J19 soir J3 perd 0-2 vs Sieste, prono 2-0 de Boy bon score mais pas pour eux, 6 poteaux. Vote dim. chez Genou A rappeler chat noir/B Boy plus de pronos/C idée",
 "olympique.de.la.sieste":"J19 soir J3 gagne 2-0 chez PdB (Ilyas, Yanis passe Nat, Nat score exact), 2e. Vote dim. chez Real A dodo dans le bus/B 4 cafés/C idée",
 "fc.genou.en.vrac":"J19 soir J3 gagne 4-2 chez Real (3 buts en 5 min, Oyan+Benji 1 but 1 passe chacun, Raphaël 83'), 1er 9 pts. Vote dim. vs PdB A défense debout/B genouillères en or/C idée"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour19soir']=v+" (git br lnltji)"
    if h in R: c['publications']['2026-12-18 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour17soir',None); c.pop('jour18',None); c.pop('jour19',None)
E['maj']='2026-12-18 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':'))
print(len(raw.encode()),len(s.encode()),R)
assert len(s.encode())<=len(raw.encode()),'plus gros'
open(P,'w').write(s)
