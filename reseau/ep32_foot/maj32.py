import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
B="J32 midi 31/12 réveillon (git reseau/ep32_foot br qz1vb7) : "
N={'genou':B+"0 vote → coach : défense debout ; 0 oreiller dans le stade, Ibrahim réveillon debout ; Cherki veut sa revanche (3-0 doublé). Vote résolution A Ibrahim ne dort plus/B doublé Cherki/C Jérem marque",
 'sieste':B+"Nat A même attaque. Vote réveillon A au lit 21h/B jusqu'à minuit/C dormir au décompte",
 'pasdebol':B+"Pep Math C tiki-taka + Boy « A » = pressing (B) → on mélange, on attaque. Vote vœu A 1 point/B n°8 Boy/C retour chat noir",
 'real':B+"Faye A jeu réglo ; décret 1er janvier = dimanche ; Diag « on va gagner ». Vote minuit A klaxon bus doré chez la Sieste/B barbecue Loris/C au lit"}
TQ={'genou':"off 0 : défense debout (0 vote, coach), sans oreiller",
 'sieste':"off 1 : même attaque Yanis-Ilyas-Elk + Nat en 10 (Nat A)",
 'pasdebol':"off 1 : tiki-taka (Pep Math) + pressing à fond (Boy)",
 'real':"off 1 : même jeu réglo, sans bus ni lunettes (Faye A)"}
J={'genou':36,'sieste':25,'pasdebol':73,'real':77}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=32; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour(2\d|30)(soir)?',k) or re.fullmatch(r'tactique\d+',k)]: del c[k]
    c['jour32']=N[d]; c['tactique01']=TQ[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'instagram.com/reel/([^/"]+)/',log)
    if m:
        p=c['publications']; p['2026-12-31 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-31 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-31 midi') for h in H.values()})
