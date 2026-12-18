import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep19_foot br wue574"
J={
'fc.genou.en.vrac':(33,f"J19 midi 18/12 jour de match J3 ({G}) : prono A 2 (benji, studio)/B 1 chsevan62 ; Raphaël veut offrir la victoire. Vote score A 1-0/B 2-2/C président marque"),
'as.pas.de.bol':(75,f"J19 midi 18/12 jour de match J3 ({G}) : prono A unanime (léonard, jormiche) ; espion Yanis « VIVE LA SIEST » ; chat noir dort sur coussin tribune. Vote score A 2-0/B 3-3/C Sieste"),
'olympique.de.la.sieste':(26,f"J19 midi 18/12 jour de match J3 ({G}) : Yanis 3 msgs « il est où Ilyas / parti faire les 2 / Nat j'attends » ; gourde scotchée au poteau de Théo. Vote score A 1-0/B 2-2/C 0-0"),
'real.madrimanche':(79,f"J19 midi 18/12 jour de match J3 ({G}) : loris.gaba promet IMMENSE barbecue payé de sa poche si victoire ; noah « on va les écraser ». Vote qui marque A Maël/B Loris/C président"),
}
OFF={'real.madrimanche':'0','as.pas.de.bol':'1','olympique.de.la.sieste':'1','fc.genou.en.vrac':'0'}
SO={'real.madrimanche':'Don Dimanche titulaire','as.pas.de.bol':'Jormiche doit marquer 1er','olympique.de.la.sieste':'gardien theo_dltt dort debout','fc.genou.en.vrac':'homme du match égalité Oyan/Benji'}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=19; c['jour19']=txt
    c['jour18']='tactique match 18/12 : offensif='+OFF[h]+' ; '+SO[h]
    c.pop('jour18soir',None)
    if pubs.get(h): c['publications']['2026-12-18 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-18 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
