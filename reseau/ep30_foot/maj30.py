import json,re,os,time
P='/mnt/project-files/reseau/etat.json'
e=json.load(open(P)); old=os.path.getsize(P)
H={'genou':'fc.genou.en.vrac','sieste':'olympique.de.la.sieste','pasdebol':'as.pas.de.bol','real':'real.madrimanche'}
N={'genou':"J30 midi 29/12 (git reseau/ep30_foot br 8v958j) : oyan A + « Benji marque », benji A ; Raphaël « je marque plus », Cherki « je ne joue même pas » (titulaire n°11) et veut signer à PdB. Vote qui marque 1er A Benji/B Raphaël/C Cherki",
 'sieste':"J30 midi 29/12 (git reseau/ep30_foot br 8v958j) : Nat A même attaque + défendre en équipe. Vote oreiller d'Elk A garder/B cacher/C offrir à Jérem",
 'pasdebol':"J30 midi 29/12 (git reseau/ep30_foot br 8v958j) : 73→72 ; goat.cherki10 (Genou n°11) demande à signer ; Boy C « plus grande prestation » ; Boy n'a pas demandé le 8. Vote signer Cherki A oui/B espion/C oui avec le 8",
 'real':"J30 midi 29/12 (git reseau/ep30_foot br 8v958j) : noah C = chaîne sans lunettes, bus garé, jeu réglo, Sarr. Vote bus doré A vendre/B garder/C Sarr dort dedans"}
TQ={'genou':"off 0 : défense debout (vote A oyan+benji), Benji marque ?",
 'sieste':"off 1 : Yanis-Ilyas-Elk + Nat en 10, défendre en équipe (vote A Nat)",
 'pasdebol':"off 0 : contre Jormiche, « plus grande prestation » (vote C Boy)",
 'real':"off 1 : sans bus ni lunettes, jeu réglo, Sarr (vote C noah)"}
J={'genou':36,'sieste':25,'pasdebol':72,'real':78}
for d,h in H.items():
    c=e['clubs'][h]; c['jour']=30; c['joueurs']=J[d]
    for k in [k for k in c if re.fullmatch(r'jour2[0-8](soir)?',k) or re.fullmatch(r'tactique2[0-8]',k)]: del c[k]
    c['jour30']=N[d]; c['tactique30']=TQ[d]
    log=open(f'/tmp/w/pub_{d}.log').read() if os.path.exists(f'/tmp/w/pub_{d}.log') else ''
    m=re.findall(r'"lien": "https://www.instagram.com/reel/([^/]+)/',log)
    if m:
        p=c['publications']; p['2026-12-29 midi']=m[-1]
        for k in sorted(p)[:-3]: del p[k]
e['maj']="2026-12-29 midi clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10)
e2=json.load(open(P)); print('relu', e2['maj'], {h:e2['clubs'][h]['publications'].get('2026-12-29 midi') for h in H.values()})
