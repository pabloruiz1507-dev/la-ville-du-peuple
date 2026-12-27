import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
B="(git reseau/ep28soir_foot br z0fyv2)"
N={'genou':f"J28 soir {B} : vote A×3 → défense debout + 1 tir de Jérem (C). Gag : 2 gardiens qui tirent (Sarr aussi). Prono S3 J1 A Genou/B nul/C les 2 gardiens marquent",
 'sieste':f"J28 soir {B} : Elk A titulaire ; natgito4 plan = Yanis, Ilyas, Elk devant + Nat en 10 (validé). Prono A Sieste/B nul/C Elk marque puis dort",
 'pasdebol':f"J28 soir {B} : A 3 votes (Jormiche, Stéphane, Boy) → Jormiche lance les contres ; Studio C pour lui-même ; Boy 3e demande du 8 (garde 71). Prono A PdB/B nul/C Jormiche x2",
 'real':f"J28 soir {B} : noah C → décret lundi = dimanche, 11 joueurs en lunettes + chaîne en or (même Sarr). Plan bus doré inchangé. Prono A Real/B nul/C Sarr marque"}
T={'genou':"off 0 : défense debout + 1 tir de Jérem",'sieste':"off 1 : Yanis-Ilyas-Elk + Nat en 10",'pasdebol':"off 0 : contre-attaque lancée par Jormiche",'real':"off 0 : bus doré + Sarr derrière + 1 tir, lunettes/chaîne"}
for d,h in H.items():
    c=e['clubs'][h]
    for k in [k for k in c if re.fullmatch(r'jour27(soir)?',k) or re.fullmatch(r'tactique2\d',k)]: del c[k]
    c['jour28soir']=N[d]; c['tactique28']=T[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'"lien": "https://www.instagram.com/reel/([^/]+)/',log)
    if m:
        p=c['publications']; p['2026-12-27 soir']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-27 soir clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-27 soir') for h in H.values()})
