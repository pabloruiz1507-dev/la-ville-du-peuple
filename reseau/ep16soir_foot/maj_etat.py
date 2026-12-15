import json,re
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
J={
'fc.genou.en.vrac':(33,939,"Jour 16 soir (15/12, veille S2 J2, git reseau/ep16soir_foot branche claude/project-thread-20cqo1) : vote B studiotest_yt → Raphaël (mr_raphael_6938) ailier droit ; la Sieste loue l'infirmerie pour dormir avant le match : 11 lits × 10 € = +110 € → 939 €. Vote tactique mercredi vs Sieste A attaque à cloche-pied (offensif)/B défense debout/C idée."),
'as.pas.de.bol':(74,1570,"Jour 16 soir (15/12 veille J2) : MIRACLE jormiche_theking guéri (médecin), garde le brassard et joue ; béquilles rendues à Genou ; boylitlleking titulaire (promet 2 buts + 1 passe) ; lefebvre.titouan voulait le brassard (non) ; studiotest_yt (Genou) vote Léonard = « encore un espion ». Vote tactique mercredi chez Real A Jormiche dribble tout (offensif)/B Boy en pointe/C idée."),
'olympique.de.la.sieste':(26,128,"Jour 16 soir (15/12 veille J2) : vote A (x_yanis.dz_x) = dormir dans l'infirmerie de Genou, 11 lits × 10 € = -110 € → 128 € ; natgito4 s'explique : le Real lui avait piqué ses chaussettes pendant le match, il est allé les récupérer (pas espion) ; programme sieste + 3 cafés + attaque. Vote tactique mercredi chez Genou A attaque après le café (offensif)/B défense allongée/C idée."),
'real.madrimanche':(79,1523,"Jour 16 soir (15/12 veille J2) : vote C (mael_34210, teddya_8, loris.gaba, noah.maury.792) → MAËL L'ULTRA CAPITAINE mercredi vs PdB ; babacxr_nd « moi » 3 likes refusé ; loris.gaba milieu défensif ; noah.maury.792 rejoint les ultras (2) ; espion Sieste venait chercher ses chaussettes, on les garde. Vote tactique mercredi A attaque totale (offensif)/B on gare le bus/C idée."),
}
for h,(n,caisse,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['caisse']=caisse; c['jour16soir']=txt
    c.pop('jour15soir',None)
    if pubs.get(h): c['publications']['2026-12-15 soir']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-15 soir clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
import os; old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
