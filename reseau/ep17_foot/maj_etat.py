import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep17_foot branche claude/project-thread-bxheyj"
J={
'fc.genou.en.vrac':(33,f"Jour 17 (16/12 midi, jour de match J2, {G}) : vote B à 3 voix (benjip648, oyan_fp, studiotest_yt) = DÉFENSE DEBOUT (tactique défensive, offensif=0) ; la Sieste ronfle dans l'infirmerie depuis midi (11 lits, +110 € déjà compté) ; recette annoncée 33×5. Vote pronostic A Genou/B nul/C Sieste."),
'as.pas.de.bol':(75,f"Jour 17 (16/12 midi, jour de match J2) : conflit capitaine jormiche_theking « je reste capitaine » vs leonardariportmann « c'est moi déso frérot » → coach : Jormiche 1re mi-temps, Léonard 2e ; vote A (jormiche x2) = Jormiche dribble tout (offensif=1) ; boylitlleking (B) promet une passe décisive pour Jormiche ; chat noir vu près du Santiago Barbecue (pas le nôtre ?). Recette annoncée 75×5. Vote pronostic A PdB/B nul/C Real."),
'olympique.de.la.sieste':(26,f"Jour 17 (16/12 midi, jour de match J2) : aucun vote, x_yanis.dz_x en majuscules « ON VA ALLER CHERCHER LES 3 POINTS » → coach décide A attaque après le café (offensif=1) ; natgito4 promet 2 passes décisives (Ilyas + Yanis) ; programme 15h sieste chez Genou, 19h 3 cafés. Recette annoncée 26×5. Vote pronostic A Sieste/B nul/C Genou."),
'real.madrimanche':(80,f"Jour 17 (16/12 midi, jour de match J2) : vote C noah.maury.792 = PRESSING INTENSIF (offensif=1) ; capitaine mael_34210 paie les tacos (15 € pour 80 = 19 centimes chacun) ; loris.gaba promet des caviars à Maël ; teddya_8 rejoint les « haters du club ». Recette annoncée 80×5. Vote pronostic A Real/B nul/C PdB."),
}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=17; c['jour17']=txt
    c.pop('jour16',None)
    if pubs.get(h): c['publications']['2026-12-16 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-16 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
