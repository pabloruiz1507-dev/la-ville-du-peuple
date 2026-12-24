import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep25_foot br yk38wi"
J={
'fc.genou.en.vrac':(36,f"J25 midi 24/12 ({G}) : prono A (oyan_fp ANNIVERSAIRE 24/12, promet de faire gagner). Vote score A 1-0/B 3-0 but Oyan/C nul"),
'as.pas.de.bol':(74,f"J25 midi 24/12 ({G}) : prono A ; boylitlleking CAPITAINE ce soir (cadeau Noël, Léonard après les fêtes). Vote score A 2-1 doublé Boy/B nul/C pluie"),
'olympique.de.la.sieste':(26,f"J25 midi 24/12 ({G}) : prono A, Nat dit 3-1. Vote score A 3-1/B 1-0 Yanis/C 0-0 dort"),
'real.madrimanche':(80,f"J25 midi 24/12 ({G}) : prono A (Loris+Noah) ; gag jeudi -> décret président « ce soir c'est dimanche ». Vote score A 1-0 contre/B 0-0/C 2-1 président"),
}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['jour']=25; c['joueurs']=n; c['jour25']=txt; c.pop('jour24',None)
    if pubs.get(h): c['publications']['2026-12-24 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-24 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
