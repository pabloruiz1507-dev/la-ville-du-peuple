import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
N={'genou':"J31 midi 30/12 (git reseau/ep31_foot br ibs5i8) : prono A Cherki+Raphaël+Benji, Jérem A et C ; Cherki vote Genou = ne répond pas à PdB. Vote score A 1-0/B 2-2/C 3-2 Sieste",
 'sieste':"J31 midi 30/12 (git reseau/ep31_foot br ibs5i8) : Nat « sûr, A et C », oreiller livré dans la cage du Genou, prono 3-2. Vote score A 3-2/B 1-1/C 0-2",
 'pasdebol':"J31 midi 30/12 (git reseau/ep31_foot br ibs5i8) : m.tsalazi (Pep Math) joue DC à côté de Titouan ce soir ; Boy n° égalité A Studio/B Boy → 71 devant + 24 dans le dos ; Studio veut le 12 (= Kylnss) ; Cherki pas de réponse. Vote score A 0-1/B 0-0/C Pep Math de la tête",
 'real':"J31 midi 30/12 (git reseau/ep31_foot br ibs5i8) : 78→77 (parti, croyait dimanche) ; décret mercredi = dimanche ; noah A, Sarr a dormi dans le bus. Vote score A 1-0/B 0-0/C 2-1 PdB"}
J={'genou':36,'sieste':25,'pasdebol':72,'real':77}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=31; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour(2\d|30)(soir)?',k) and k!='jour30soir' or re.fullmatch(r'tactique2\d',k)]: del c[k]
    c['jour31']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'instagram.com/reel/([^/"]+)/',log)
    if m:
        p=c['publications']; p['2026-12-30 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-30 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-30 midi') for h in H.values()})
