import json,re,os,sys
P='/mnt/project-files/reseau/etat.json'
raw=open(P).read(); E=json.loads(raw); R={}
H={'real':'real.madrimanche','sieste':'olympique.de.la.sieste','genou':'fc.genou.en.vrac','pasdebol':'as.pas.de.bol'}
for l in (open('/tmp/w/pubs.done') if os.path.exists('/tmp/w/pubs.done') else []):
    m=re.search(r'^(\w+) .*?reel/([^/]+)/',l)
    if m: R[H[m.group(1)]]=m.group(2)
if not any(r.get('date')=='2026-12-26' for r in E['resultats']):
    E['resultats'].append({"date":"2026-12-26","j":"FINALE","dom":"fc.genou.en.vrac","ext":"olympique.de.la.sieste","score":[2,0],"buts":"53' oyan_fp, 81' jerem64160 (gardien, depuis sa cage)"})
    E['clubs']['fc.genou.en.vrac']['caisse']+=180; E['clubs']['olympique.de.la.sieste']['caisse']+=125
E['resultats_S2']='archivé git reseau/ep27soir_foot/etat_resultats_S2.json (branche claude/project-thread-3f5t3i)'
E['resultats']=[]
E['classement_final_S2']=[["fc.genou.en.vrac","CHAMPION S2 (13 pts saison)"],["olympique.de.la.sieste","finaliste, 12"],["as.pas.de.bol",7],["real.madrimanche",3]]
E['calendrier']={"saison":3,"regle":"saison 3 aller-retour, 1 match tous les 2 jours ; remettre pts/bp/bc à 0 avant le 1er match S3 (28/12) ; résultats S2 dans resultats (archiver en git au 1er match S3) ; finale S3 = 1er vs 2e le 09/01",
 "2026-12-28":[["fc.genou.en.vrac","real.madrimanche"],["as.pas.de.bol","olympique.de.la.sieste"]],
 "2026-12-30":[["olympique.de.la.sieste","fc.genou.en.vrac"],["real.madrimanche","as.pas.de.bol"]],
 "2027-01-01":[["fc.genou.en.vrac","as.pas.de.bol"],["real.madrimanche","olympique.de.la.sieste"]],
 "2027-01-03":[["real.madrimanche","fc.genou.en.vrac"],["olympique.de.la.sieste","as.pas.de.bol"]],
 "2027-01-05":[["olympique.de.la.sieste","fc.genou.en.vrac"],["as.pas.de.bol","real.madrimanche"]],
 "2027-01-07":[["as.pas.de.bol","fc.genou.en.vrac"],["olympique.de.la.sieste","real.madrimanche"]],
 "2027-01-09":"FINALE S3 1er vs 2e"}
V={"fc.genou.en.vrac":"J27 soir FINALE : Genou 2-0 Sieste = CHAMPION S2 (Oyan 53', gardien Jérem 81' depuis sa cage). Vote coupe A infirmerie/B genou du coach/C idée. Tactique S3 J1 vs Real : off 0 par défaut",
 "olympique.de.la.sieste":"J27 soir finale perdue 0-2 (Théo 3 réveils, ultras dormeurs de anime_fan475), médaille argent oreiller. Vote S3 J1 vs PdB A attaque réveillée(off)/B dormir jusqu'au match/C idée",
 "as.pas.de.bol":"J27 soir : personne n'a voté → Studio n° 0,5 (tiré dans un bol) ; Boy veut le 8 (garde 71) ; Stéphane = 15. Vote S3 J1 vs Sieste A tiki-taka(off)/B tous sous le toit/C idée",
 "real.madrimanche":"J27 soir : vote C noah → barbecue devant finale, Sarr fait tomber sa saucisse, veut marquer de sa cage. Vote S3 J1 chez Genou A bus doré/B tous attaquent(off)/C Sarr tire de sa cage"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour27soir']=v+" (git reseau/ep27soir_foot br 3f5t3i)"
    if h in R: c['publications']['2026-12-26 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    for k in ('jour25soir','jour26','tactique24','tactique22'): c.pop(k,None)
E['maj']='2026-12-26 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':'))
json.dump(json.loads(raw)['resultats']+[{'date':'2026-12-26','j':'FINALE','dom':'fc.genou.en.vrac','ext':'olympique.de.la.sieste','score':[2,0],'buts':"53' oyan_fp, 81' jerem64160 (gardien)"}],open('/tmp/host/reseau/ep27soir_foot/etat_resultats_S2.json','w'),ensure_ascii=False,indent=0)
print(len(raw.encode()),len(s.encode()),R)
if len(sys.argv)>1: open(P,'w').write(s)
