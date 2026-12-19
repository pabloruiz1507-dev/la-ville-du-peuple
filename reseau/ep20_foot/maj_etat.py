import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep20_foot br 8oopdi"
J={
'fc.genou.en.vrac':(33,f"J20 midi 19/12 ({G}) : vote A défense debout gardée (Benji/Oyan AAAA) ; Oyan accuse Benji sauce algérienne crampons. Vote qui marque dim. A Oyan/B Benji/C Raphaël"),
'as.pas.de.bol':(74,f"J20 midi 19/12 ({G}) : vote B Boy arrête les pronos + C plan st_ephane7341 (Snow pointe, Jormiche/Tilio ailes, Stéphane milieu, sa chance). Vote prono A gagne/B nul/C 6 poteaux"),
'olympique.de.la.sieste':(26,f"J20 midi 19/12 ({G}) : pas de lettre -> coach A dodo dans le bus (14h) ; anime_fan475 a perdu sa voix ; « on va chercher la coupe ». Vote qui marque A Ilyas/B Yanis/C Théo"),
'real.madrimanche':(80,f"J20 midi 19/12 ({G}) : babacxr_nd quitte le club ; décision barbecue avant match + président AILIER (lunettes, idée Noah). Vote qui remplace Babac A Noah/B Maël/C président"),
}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=20; c['jour20']=txt
    c.pop('jour19',None)
    if pubs.get(h): c['publications']['2026-12-19 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-19 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
