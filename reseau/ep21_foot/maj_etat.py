import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep21_foot br w3mh7w"
J={
'fc.genou.en.vrac':(33,f"J21 midi 20/12 match J4 ({G}) : tactique A défense debout ; fabio_coppolino arbitre de touche lucarnes ; jerem64160 gardien veut marquer. Vote score A 1-0/B 2-2/C gardien marque"),
'as.pas.de.bol':(74,f"J21 midi 20/12 match J4 ({G}) : tactique A tiki-taka (Boy+Stéphane milieu, enroulé Jormiche, Titouan 0 but). Vote score A 1-0/B 2-2/C Genou gagne"),
'olympique.de.la.sieste':(26,f"J21 midi 20/12 match J4 ({G}) : tactique A attaque réveillée ; Yanis « Nat marque », Nat 3 passes D. Vote qui marque A Nat/B Yanis/C personne"),
'real.madrimanche':(80,f"J21 midi 20/12 match J4 ({G}) : tactique C barbecue dans les cages + B contre ; Sarr pince à saucisses. Vote score A 1-0/B 2-2/C barbecue csc"),
}
OFF={'real.madrimanche':'0','as.pas.de.bol':'1','olympique.de.la.sieste':'1','fc.genou.en.vrac':'0'}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=21; c['jour21']=txt
    c['tactique20']='match 20/12 offensif='+OFF[h]
    c.pop('jour20',None)
    if pubs.get(h): c['publications']['2026-12-20 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-20 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
