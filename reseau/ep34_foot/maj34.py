import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
G="J34 midi 02/01 (git reseau/ep34_foot br krwb74) : "
N={'genou':G+"0 vote tactique → défense debout (off 0) ; Studio a fait chut (ex-club). Vote qui marque 03/01 A Rayan/B Cherki/C Jérem",
 'sieste':G+"Nat A même attaque (off 1), Nat n°10 mission 2 passes D (2e hier « en rêve »). Vote passes Nat A 1/B 2/C 0 il dort",
 'pasdebol':G+"Stéphane A tiki-taka + Boy : pressing haut, marquage indiv, Boy faux 10, Jormiche faux 9 (off 1). Pari Boy 1 but CF+2 PD. Vote A tout/B CF/C glisse pigeon",
 'real':G+"Noah A jeu réglo (off 1) + couvre-feu 21 h, pas de klaxon, Sarr dans un lit ; vrai dimanche. Vote président A banc/B ailier/C barbecue géant"}
T={'genou':"off 0 : défense debout (0 vote, coach)",'sieste':"off 1 : même attaque Yanis-Ilyas-Elk + Nat 10 (Nat A)",
 'pasdebol':"off 1 : tiki-taka + pressing haut, Boy faux 10, Jormiche faux 9 (Stéphane A + Boy)",'real':"off 1 : jeu réglo + dodo tôt (Noah A)"}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=34
    for k in [k for k in c if re.fullmatch(r'jour3[0-3]|jour3[0-2]soir',k) or k=='tactique01']: del c[k]
    c['jour34']=N[d]; c['tactique03']=T[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'instagram.com/reel/([^/"]+)/',log)
    if m:
        p=c['publications']; p['2027-01-02 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2027-01-02 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2027-01-02 midi') for h in H.values()})
