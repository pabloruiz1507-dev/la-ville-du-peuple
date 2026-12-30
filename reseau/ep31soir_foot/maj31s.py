import json,sys,time
P='/mnt/project-files/reseau/etat.json'
pubs=dict(a.split('=') for a in sys.argv[1:])
e=json.load(open(P)); old=len(open(P,'rb').read())
C=e['clubs']; B="(git reseau/ep31soir_foot br 95od3v)"
upd={'fc.genou.en.vrac':(36,3,3,2,180,f"J31 soir 30/12 {B} : Sieste 2-0 Genou, oreiller d'Elk dans la cage, Ibrahim s'endort (67' Yanis, 77' Ilyas). Vote 01/01 vs PdB A défense debout/B tout attaque (off)/C idée"),
'real.madrimanche':(77,3,3,5,385,f"J31 soir 30/12 {B} : Real 3-2 PdB, 1re victoire S3 (13' Milano, 37' Loris, 78' Faye), décret mercredi=dimanche, Noah avait raison. Vote 01/01 vs Sieste A jeu réglo (off)/B bus doré/C idée"),
'as.pas.de.bol':(73,0,3,5,365,f"J31 soir 30/12 {B} : Real 3-2 PdB (46' Jormiche, 90' Pep Math tête corner Boy = vote C). Vote 01/01 chez Genou A contre Jormiche/B pressing à fond (off)/C idée"),
'olympique.de.la.sieste':(25,6,4,1,125,f"J31 soir 30/12 {B} : Sieste 2-0 Genou, 1re (67' Yanis passe Nat, 77' Ilyas ; rrtt64477 avait dit Yanis). Vote 01/01 chez Real A même attaque (off)/B défense en dormant/C idée")}
for h,(ab,pts,bp,bc,rec,txt) in upd.items():
    c=C[h]; c['joueurs']=ab; c['abonnes_dernier_match']=ab; c['pts']=pts; c['bp']=bp; c['bc']=bc
    c['caisse']=c['caisse']+rec; c['jour31soir']=txt
    for k in [k for k in c if k.startswith('jour') and k[4:6].isdigit() and k not in('jour31','jour31soir')]: del c[k]
    if h in pubs:
        c['publications']['2026-12-30 soir']=pubs[h]
        c['publications']=dict(sorted(c['publications'].items())[-3:])
e['resultats']=e['resultats'][:2]+[["2026-12-30","olympique.de.la.sieste",2,0,"fc.genou.en.vrac"],["2026-12-30","real.madrimanche",3,2,"as.pas.de.bol"]]
e['maj']="2026-12-30 soir clubs"
s=json.dumps(e,separators=(',',':'),ensure_ascii=False)
print(old,len(s.encode()))
open(P,'w').write(s); time.sleep(10); print(json.load(open(P))['maj'], len(open(P,'rb').read()))
