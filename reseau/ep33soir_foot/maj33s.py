import json,sys,time
P='/mnt/project-files/reseau/etat.json'
pubs=dict(a.split('=') for a in sys.argv[1:])
e=json.load(open(P)); old=len(open(P,'rb').read())
C=e['clubs']; B="(git reseau/ep33soir_foot br 9j6ixv)"
upd={'fc.genou.en.vrac':(38,3,4,5,190,f"J33 soir 01/01 {B} : Genou 1-3 PdB (15' Jormiche solo, 47' Studio vs ancien club, 68' Fabio tête corner promis, 79' Boy entré 2e MT). Vote 03/01 chez Real A défense debout/B tout attaque (off)/C idée"),
'as.pas.de.bol':(74,3,6,6,370,f"J33 soir 01/01 {B} : Genou 1-3 PdB, 1re victoire S3 (Jormiche 15', Studio 47', Boy 79' promesse 10/10 ; Pep Math efface Cherki). Vote 03/01 chez Sieste A tiki-taka (off)/B contre Jormiche/C idée"),
'olympique.de.la.sieste':(25,9,5,1,125,f"J33 soir 01/01 {B} : Real 0-1 Sieste (43' Ilyas passe Nat ; Nat avait dit 2 passes D), 1re 9 pts. Vote 03/01 vs PdB A même attaque (off)/B défense en dormant/C idée"),
'real.madrimanche':(77,3,3,6,385,f"J33 soir 01/01 {B} : Real 0-1 Sieste, trop klaxonné, Sarr dort dans le bus ; Noah prono nul. 03/01 = VRAI dimanche vs Genou. Vote A jeu réglo (off)/B bus doré/C idée")}
for h,(ab,pts,bp,bc,rec,txt) in upd.items():
    c=C[h]; c['joueurs']=ab; c['abonnes_dernier_match']=ab; c['pts']=pts; c['bp']=bp; c['bc']=bc
    c['caisse']=c['caisse']+rec; c['jour33soir']=txt
    for k in [k for k in c if k.startswith('jour') and k[4:6].isdigit() and k not in('jour33','jour33soir')]: del c[k]
    if h in pubs:
        c['publications']['2027-01-01 soir']=pubs[h]
        c['publications']=dict(sorted(c['publications'].items())[-3:])
if not any(r[0]=='2027-01-01' for r in e['resultats']):
    e['resultats']+= [["2027-01-01","fc.genou.en.vrac",1,3,"as.pas.de.bol"],["2027-01-01","real.madrimanche",0,1,"olympique.de.la.sieste"]]
e['maj']="2027-01-01 soir clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10); print(json.load(open(P))['maj'], len(open(P,'rb').read()))
