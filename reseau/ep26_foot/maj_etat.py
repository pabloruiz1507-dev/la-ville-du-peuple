import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep26_foot br o086oh"
J={
'fc.genou.en.vrac':(36,None,f"J26 midi 25/12 Noël ({G}) : finale = A défense debout (off 0). Vote qui marque en finale A Oyan/B Rayan/C Jérem depuis sa cage"),
'as.pas.de.bol':(74,925,f"J26 midi 25/12 ({G}) : vote A+C → toit 1000 € = STADIUM PAS DE BOL en forme de bol jaune-noir (caisse 925). Boy veut maillot rayé jaune-noir + n°17 (= leo10grd). Vote A Léo garde/B donne à Boy/C échange Léo 18"),
'olympique.de.la.sieste':(25,None,f"J26 midi 25/12 ({G}) : finale = A attaque réveillée (off 1) + B pas de sieste avant ; 1 réveil chacun, Théo 3. Vote qui marque A Yanis/B Ilyas/C Nat corner direct"),
'real.madrimanche':(80,None,f"J26 midi 25/12 ({G}) : vote B vrai gardien + idée Noah = DÉTECTIONS de gardien après Noël (Sarr défend sa place, perdant grille). Faye promis devant le bus S3. Vote A Sarr/B nouveau (commente GARDIEN)/C président"),
}
for h,(n,caisse,txt) in J.items():
    c=E['clubs'][h]; c['jour']=26; c['joueurs']=n; c['jour26']=txt; c.pop('jour25',None)
    if caisse is not None: c['caisse']=caisse
    if h=='as.pas.de.bol': c['terrain_secret']="terrain secret 1500 € (23/12) ; toit 1000 € = Stadium Pas de Bol (25/12)"
    if pubs.get(h): c['publications']['2026-12-25 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['clubs']['olympique.de.la.sieste']['tactique26']='finale off 1 (attaque réveillée + pas de sieste)'
E['clubs']['fc.genou.en.vrac']['tactique26']='finale off 0 (défense debout)'
E['maj']='2026-12-25 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
