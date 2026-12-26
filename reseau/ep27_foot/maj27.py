import json,re,os
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
N={'genou':"J27 midi 26/12 finale (git reseau/ep27_foot br tsim64) : infirmerie vide ; pronos Raphaël+Rayan A (Genou gagne). Vote score finale A 1-0/B 2-1/C tab",
 'sieste':"J27 midi 26/12 finale (git reseau/ep27_foot br tsim64) : Théo 3 réveils en même temps ; Nat prono B tab 3-3 puis 4-1. Vote score A Sieste 1-0/B tab/C Genou gagne",
 'pasdebol':"J27 midi 26/12 (git reseau/ep27_foot br tsim64) : vote B (Jormiche déjà 7, studio) → Boy = n°71 (voulait 16 = Emlin). Studio demande son n° : vote A 22/B 99/C 0,5",
 'real':"J27 midi 26/12 (git reseau/ep27_foot br tsim64) : 0 inscrit aux détections, Sarr seul fait les 3 épreuves → garde sa place. Vote A Genou/B Sieste/C barbecue (finale)"}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=27
    for k in [k for k in c if re.fullmatch(r'jour2[0-5](soir)?',k)]: del c[k]
    c['jour27']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'"lien": "https://www.instagram.com/reel/([^/]+)/',log)
    if m:
        p=c['publications']; p['2026-12-26 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-26 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s)
