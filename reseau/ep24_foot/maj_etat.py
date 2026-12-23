import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep24_foot br l8efdc"
J={
'fc.genou.en.vrac':(35,f"J24 midi 23/12 ({G}) : vote A défense debout vs Real (Fabio voulait 5 déf.) ; Genou EN FINALE sûr. Vote passer bus A gardien/B tir loin/C pneus"),
'as.pas.de.bol':(74,f"J24 midi 23/12 ({G}) : vote C Jormiche = terrain d'entraînement SECRET 1500 € (caisse 1555) ; Boy milieu off. Vote terrain A tirer/B klaxon/C pluie"),
'olympique.de.la.sieste':(26,f"J24 midi 23/12 ({G}) : vote A+B (attaque réveillée + 3 cafés) ; EN FINALE sûr. Buteurs Ilyas 5 Yanis 4, Nat 6 passes. Vote qui marque A Yanis/B Ilyas/C Nat"),
'real.madrimanche':(80,f"J24 midi 23/12 ({G}) : 70 kg saucisses de Maël + barbecue chez Loris (1re victoire) ; vote A bus doré gardé. Vote qui conduit le bus A Loris/B Noah/C président"),
}
OFF={'real.madrimanche':'0','as.pas.de.bol':'1','olympique.de.la.sieste':'1','fc.genou.en.vrac':'0'}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=24; c['jour24']=txt
    c['tactique24']='match 24/12 offensif='+OFF[h]
    [c.pop(k,None) for k in ('jour22','jour22soir','jour23','tactique22')]
    if h=='as.pas.de.bol' and c['caisse']==3055: c['caisse']=1555; c['terrain_secret']='terrain entraînement secret 1500 € (23/12)'
    if pubs.get(h): c['publications']['2026-12-23 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-23 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
