import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
B="J32 soir 31/12 (git reseau/ep32soir_foot br 1n8x56) : "
N={'genou':B+"goat.cherki10 demande chez PdB le n°19 + titulaire (veut partir) ; résolution A Ibrahim ne dort plus (2 A/1 B) ; Fabio DC promet tête sur corner ; 37 j. Vote prono 01/01 vs PdB A gagne/B nul/C Cherki marque contre nous",
 'sieste':B+"0 vote → coach : on dort au décompte ; Nat A même attaque. Vote prono 01/01 chez Real A gagne/B nul/C en pyjama",
 'pasdebol':B+"Cherki répond : veut n°19 + titulaire ; vœu C chat noir (Studio, Stéphane) → croquettes, 1 pigeon ; 74 j. Vote A Cherki titulaire n°19/B remplaçant/C espion du Genou",
 'real':B+"Noah A : klaxon toutes voitures + bus doré sous les fenêtres de la Sieste à minuit ; décret 1er janvier = dimanche. Vote prono 01/01 vs Sieste A gagne/B nul/C Sieste dort"}
J={'genou':37,'sieste':25,'pasdebol':74,'real':77}
for d,h in H.items():
    c=e['clubs'][h]; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour31(soir)?',k)]: del c[k]
    c['jour32soir']=N[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'instagram.com/reel/([^/"]+)/',log)
    if m:
        p=c['publications']; p['2026-12-31 soir']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-31 soir clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-31 soir') for h in H.values()})
