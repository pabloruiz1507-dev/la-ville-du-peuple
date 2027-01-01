import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
G="J33 midi 01/01 (git reseau/ep33_foot br uxukjw) : "
N={'genou':G+"Cherki RESTE (« mon frère m'a dit de ne pas partir », Rayan prêt à lui parler) ; benjip648 menace de partir car Fabio veut son poste de DC → les deux DC ce soir. Vote score A 1-0/B 1-1/C 2-1 PdB",
 'sieste':G+"0 vote ; n'a rien entendu du klaxon du Real, 12 h de sommeil (record) ; même attaque. Vote score A 2-0/B 1-1/C 1-0 Real",
 'pasdebol':G+"Cherki refuse (reste au Genou) ; Boy vote D duo avec Cherki ; Studio veut être titulaire vs ancien club (Real, pas ce soir) ; pigeon mange les croquettes. Vote score A 1-0/B 1-1/C 2-0 Genou",
 'real':G+"0 vote ; 1 h de klaxon, Sieste pas réveillée ; Sarr endormi dans le bus à 6 h ; décret 1er janvier = dimanche. Vote score A 1-0/B 1-1/C 2-0 Sieste"}
J={'genou':38,'sieste':25,'pasdebol':74,'real':77}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=33; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour(2\d|3[01])(soir)?',k) or k=='jour32']: del c[k]
    c['jour33']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'instagram.com/reel/([^/"]+)/',log)
    if m:
        p=c['publications']; p['2027-01-01 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2027-01-01 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2027-01-01 midi') for h in H.values()})
