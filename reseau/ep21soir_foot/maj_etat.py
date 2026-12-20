import json,re
P='/mnt/project-files/reseau/etat.json'
raw=open(P).read(); E=json.loads(raw); R={}
for l in (open('/tmp/w/pubs.done') if __import__('os').path.exists('/tmp/w/pubs.done') else []):
    m=re.search(r'"compte": "([^"]+)".*?reel/([^/]+)/',l)
    if m: R[m.group(1)]=m.group(2)
if not any(r.get('date')=='2026-12-20' for r in E.get('resultats',[])):
    E['resultats'].extend([
     {"date":"2026-12-20","j":4,"dom":"real.madrimanche","ext":"olympique.de.la.sieste","score":[0,3],"buts":"41' x_yanis.dz_x (passe natgito4), 53' natgito4, 72' ilyas.n81 (passe natgito4)"},
     {"date":"2026-12-20","j":4,"dom":"fc.genou.en.vrac","ext":"as.pas.de.bol","score":[1,1],"buts":"33' jormiche_theking (passe boylitlleking), 78' jerem64160 (gardien, tête sur corner)"}])
    S={"real.madrimanche":(0,6,14,80,400),"as.pas.de.bol":(4,6,9,74,370),"olympique.de.la.sieste":(9,9,4,26,130),"fc.genou.en.vrac":(10,11,5,34,170)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"J21 soir J4 perd 0-3 vs Sieste (barbecue cages, Sarr 40 saucisses 0 arrêt). Vote mar. chez PdB A sans barbecue/B tout attaque(off)/C idée",
 "as.pas.de.bol":"J21 soir J4 nul 1-1 chez Genou (enroulé Jormiche passe Boy, but du gardien adverse). Vote mar. vs Real A tiki-taka(off)/B Jormiche+Boy devant(off)/C idée",
 "olympique.de.la.sieste":"J21 soir J4 gagne 3-0 chez Real (Yanis, Nat enfin, Ilyas). Vote mar. vs Genou A attaque réveillée(off)/B 3 cafés/C idée",
 "fc.genou.en.vrac":"J21 soir J4 nul 1-1 vs PdB, gardien jerem64160 marque 78' (vote C). Vote mar. chez Sieste A défense debout/B Jérémy attaquant(off)/C idée"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour21soir']=v+" (git br 54zvru)"
    if h in R: c['publications']['2026-12-20 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour20soir',None); c.pop('tactique20',None); c.pop('jour21',None)
E['maj']='2026-12-20 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':'))
print(len(raw.encode()),len(s.encode()),R)
assert len(s.encode())<=len(raw.encode()),'plus gros'
import sys
if len(sys.argv)>1: open(P,'w').write(s)
