import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep24soir_foot br l9fiof"
J={
'fc.genou.en.vrac':f"J24 soir ({G}) : vote benji = Rayan contourne le bus, gardien Jérem tire de loin. Vote prono 24/12 A Genou gagne/B nul/C bus en panne",
'as.pas.de.bol':f"J24 soir ({G}) : vote A terrain secret = tirs au but, Jormiche 2/2 puis pluie au tir 3. Vote prono 24/12 A PdB gagne/B nul/C Sieste dort 10 buts",
'olympique.de.la.sieste':f"J24 soir ({G}) : vote A Yanis marque (Nat passes D, merci anime_fan475). Vote prono 24/12 A Sieste gagne/B nul/C tout le monde dort",
'real.madrimanche':f"J24 soir ({G}) : vote C président conduit le bus doré (Loris pas de permis, Noah+Loris en contre, Maël suit). Vote prono 24/12 A Real gagne/B nul/C bus en panne",
}
for h,txt in J.items():
    c=E['clubs'][h]; c['jour23soir']=txt; c.pop('jour23soir',None); c['jour24soir']=txt
    [c.pop(k,None) for k in ('jour23',)]
    if pubs.get(h): c['publications']['2026-12-23 soir']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-23 soir clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
