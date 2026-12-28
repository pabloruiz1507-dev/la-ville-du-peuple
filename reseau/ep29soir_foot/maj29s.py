import json,sys,time
P='/mnt/project-files/reseau/etat.json'
pubs=dict(a.split('=') for a in sys.argv[1:])  # handle=reelcode
e=json.load(open(P)); old=len(open(P,'rb').read())
C=e['clubs']
upd={'fc.genou.en.vrac':(36,3,3,0,180,"J29 soir 28/12 (git reseau/ep29soir_foot br m5orlx) : S3 J1 Genou 3-0 Real (29' Rayan contourne bus, 42' Oyan tête, 49' Jérem 1 tir depuis sa cage). Benji avait dit 3-1. Vote 30/12 chez Sieste A défense debout/B tout le monde attaque (off)/C idée"),
'real.madrimanche':(78,0,0,3,390,"J29 soir 28/12 (git reseau/ep29soir_foot br m5orlx) : S3 J1 Genou 3-0 Real, bus doré tient 29', lunettes la nuit = voit mal le ballon ; vote C 0-3 avait raison. Vote 30/12 vs PdB A enlever lunettes/B tout le monde attaque (off)/C idée"),
'as.pas.de.bol':(73,0,1,2,365,"J29 soir 28/12 (git reseau/ep29soir_foot br m5orlx) : S3 J1 PdB 1-2 Sieste (6' Elk puis dort, 20' Jormiche contre, Stéphane goat ; 85' Ilyas passe Nat). Vote 30/12 chez Real A contre Jormiche/B tiki-taka (off)/C idée"),
'olympique.de.la.sieste':(25,3,2,1,125,"J29 soir 28/12 (git reseau/ep29soir_foot br m5orlx) : S3 J1 PdB 1-2 Sieste (6' Elk marque puis dort sur l'oreiller, 85' Ilyas passe Nat). Nat avait dit 2-0. Vote 30/12 vs Genou A même attaque (off)/B défense couchée/C idée")}
for h,(ab,pts,bp,bc,rec,txt) in upd.items():
    c=C[h]; c['joueurs']=ab; c['abonnes_dernier_match']=ab; c['pts']=pts; c['bp']=bp; c['bc']=bc
    c['caisse']=c['caisse']+rec; c['jour29soir']=txt
    for k in [k for k in c if k.startswith('jour') and k[4:6].isdigit() and k not in('jour29','jour29soir')]: del c[k]
    if h in pubs:
        c['publications']['2026-12-28 soir']=pubs[h]
        c['publications']=dict(sorted(c['publications'].items())[-3:])
e['resultats']=[["2026-12-28","fc.genou.en.vrac",3,0,"real.madrimanche"],["2026-12-28","as.pas.de.bol",1,2,"olympique.de.la.sieste"]]
e['maj']="2026-12-28 soir clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10); print(json.load(open(P))['maj'], len(open(P,'rb').read()))
