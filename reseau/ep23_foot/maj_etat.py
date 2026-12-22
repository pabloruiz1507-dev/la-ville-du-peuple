import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep23_foot br nqvnoj"
J={
'fc.genou.en.vrac':(35,f"J23 midi 22/12 match J5 ({G}) : prono d'hier A 1/C 2 (Benji a voté C = Sieste gagne !) ; studiotest_yt part à l'essai à PdB. Vote score A 1-0/B 1-1/C Sieste gagne"),
'as.pas.de.bol':(74,f"J23 midi 22/12 match J5 ({G}) : vote A 3/3 → studiotest_yt SIGNÉ ailier G titulaire ce soir ; il ne pleut pas. Vote score A 2-0/B 3-3/C Studio marque"),
'olympique.de.la.sieste':(26,f"J23 midi 22/12 match J5 ({G}) : prono A, Nat 2-1 + 2 passes D promises ; Benji (Genou) a parié Sieste. Vote score A 2-1/B nul/C Théo dort"),
'real.madrimanche':(80,f"J23 midi 22/12 match J5 ({G}) : vote A BUS DORÉ (Loris+Maël) = défense + contre Noah/Loris, offensif=0. Vote score A 1-0 contre/B 0-0/C bus en panne"),
}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=23; c['jour23']=txt
    [c.pop(k,None) for k in ('jour21','jour22')]
    if pubs.get(h): c['publications']['2026-12-22 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-22 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
