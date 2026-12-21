import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep22soir_foot br 8deom7"
J={
'fc.genou.en.vrac':f"J22 soir veille J5 ({G}) : 3 DC pour 2 places (Benji/Oyan, fabio_coppolino tête, fut_nb_ontop_ corner). Vote prono choc A Genou/B nul/C Sieste",
'as.pas.de.bol':f"J22 soir veille J5 ({G}) : studiotest_yt (ailier G, Genou le fait plus jouer) veut un essai. Vote A on le prend/B essai penalty vs Maxime/C espion",
'olympique.de.la.sieste':f"J22 soir veille J5 ({G}) : vote A+C, Théo monte aux corners avec réveil (se rendort) ; Nat promet 2 passes D. Vote prono A Sieste/B nul/C Genou",
'real.madrimanche':f"J22 soir veille J5 ({G}) : Loris veut une tactique du président → plan BUS DORÉ (défense + contre Noah/Loris), barbecue chez Loris. Vote A bus doré/B tous attaque(off)/C président joue",
}
for h,txt in J.items():
    c=E['clubs'][h]; c['jour22soir']=txt; c.pop('jour21soir',None)
    if pubs.get(h): c['publications']['2026-12-21 soir']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-21 soir clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
