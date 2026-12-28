import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
N={'genou':"J29 midi 28/12 (git reseau/ep29_foot br bp7sc0) : prono benjip648 A (7 A). Vote score exact A 1-0/B 2-2/C 3-1. Coupe dans la cage de Jérem. Recette ce soir 36×5=180",
 'sieste':"J29 midi 28/12 (git reseau/ep29_foot br bp7sc0) : prono Nat A, Elk C → oreiller derrière le but pour Elk après son but. Vote score A 1-0/B 2-2/C 0-0. Recette 25×5=125",
 'pasdebol':"J29 midi 28/12 (git reseau/ep29_foot br bp7sc0) : Boy A + 4e demande du 8 → 71 avec un 8 au feutre ; Stéphane C Jormiche x2 GOAT. Vote score A 2-1/B 1-1/C 0-1. Recette 73×5=365",
 'real':"J29 midi 28/12 (git reseau/ep29_foot br bp7sc0) : 80→78 (2 partis « croyaient lundi ») ; noah A + C Sarr marque. Vote score A 1-0 Sarr/B 0-0/C 0-3. Recette 78×5=390"}
J={'genou':36,'sieste':25,'pasdebol':73,'real':78}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=29; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour2[0-8]',k) or re.fullmatch(r'jour2[0-7]soir',k) or re.fullmatch(r'tactique2[0-7]',k)]: del c[k]
    c['jour29']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'"lien": "https://www.instagram.com/reel/([^/]+)/',log)
    if m:
        p=c['publications']; p['2026-12-28 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-28 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-28 midi') for h in H.values()})
