import json,re,os,time
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep20soir_foot br vq912b"
J={
'fc.genou.en.vrac':f"J20 soir veille J4 ({G}) : qui marque = tout le monde (Benji ABC, Raph C, Cherki D&E). Vote tactique dim. vs PdB A défense debout/B tous attaque(off)/C béquilles",
'as.pas.de.bol':f"J20 soir veille J4 ({G}) : prono A on gagne 3/3 (Boy+Stéphane milieu, Titouan 0 but). Vote tactique dim. chez Genou A tiki-taka(off)/B bus devant cage/C chercher chat",
'olympique.de.la.sieste':f"J20 soir veille J4 ({G}) : Natgito ABC + 3 passes D, Yanis « Nat marque ». Vote tactique dim. chez Real A attaque réveillée(off)/B dodo devant cage/C sieste du Real",
'real.madrimanche':f"J20 soir veille J4 ({G}) : vote A Noah remplace Babac (milieu), Maël buteur, président ailier. Vote tactique dim. vs Sieste A tout attaque(off)/B contre-attaques/C barbecue cages",
}
for h,txt in J.items():
    c=E['clubs'][h]; c['jour20soir']=txt; c.pop('jour19soir',None)
    if pubs.get(h): c['publications']['2026-12-19 soir']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-19 soir clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s); time.sleep(10); print('after',os.path.getsize(F), json.load(open(F))['maj'])
