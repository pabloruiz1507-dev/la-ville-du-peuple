import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
N={'genou':"J28 midi 27/12 (git reseau/ep28_foot br dnccim) : coupe la nuit chez Oyan (bouillotte), en match dans la cage de Jérem (2 C). Vote S3 J1 vs Real A défense debout/B tous attaquent(off)/C Jérem tire de sa cage",
 'sieste':"J28 midi 27/12 (git reseau/ep28_foot br dnccim) : 0 vote → S3 = A attaque réveillée (off 1) ; nz.elk revient de blessure « je vais marquer ». Vote Elk A titulaire attaque/B joker mi-temps/C sieste",
 'pasdebol':"J28 midi 27/12 (git reseau/ep28_foot br dnccim) : 74→73 ; tilio.dmg idée C contre-attaque (off 0) ; Boy redemande le 8. Vote qui lance la contre A Jormiche/B Snow/C Studio",
 'real':"J28 midi 27/12 (git reseau/ep28_foot br dnccim) : noah A+C → bus doré + Sarr derrière + 1 tir de Sarr (off 0) ; match un LUNDI. Vote A décret dimanche/B pyjama du dimanche/C idée"}
J={'genou':36,'sieste':25,'pasdebol':73,'real':80}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=28; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour2[0-6](soir)?',k) or re.fullmatch(r'tactique2\d',k)]: del c[k]
    c['jour28']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'"lien": "https://www.instagram.com/reel/([^/]+)/',log)
    if m:
        p=c['publications']; p['2026-12-27 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-27 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-27 midi') for h in H.values()})
