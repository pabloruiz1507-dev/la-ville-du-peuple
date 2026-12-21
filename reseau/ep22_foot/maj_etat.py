import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep22_foot br ilq6m2"
J={
'fc.genou.en.vrac':(34,f"J22 midi 21/12 ({G}) : vote A défense debout mardi ; Jérémy « la tête d'or ». Vote qui marque A Oyan/B Benji/C gardien"),
'as.pas.de.bol':(74,f"J22 midi 21/12 ({G}) : buteurs Ilyas 4, Jormiche+Yanis 3 ; vote A+B (tiki-taka + Jormiche/Boy devant). Vote Jormiche A doublé/B 1 but/C Boy"),
'olympique.de.la.sieste':(26,f"J22 midi 21/12 ({G}) : vote A attaque réveillée ; anime_fan475 chante. Vote Théo corners A oui/B dort/C réveil"),
'real.madrimanche':(80,f"J22 midi 21/12 ({G}) : vote C Noah (pas de barbecue, entraînement) ; barbecue géant de Loris chez lui, fête 1re victoire. Vote barbecue A Loris/B cage PdB/C vendu"),
}
OFF={'real.madrimanche':'0','as.pas.de.bol':'1','olympique.de.la.sieste':'1','fc.genou.en.vrac':'0'}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=22; c['jour22']=txt
    c['tactique22']='match 22/12 offensif='+OFF[h]
    c.pop('jour20',None); c.pop('jour21',None); c.pop('tactique20',None)
    if pubs.get(h): c['publications']['2026-12-21 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-21 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
