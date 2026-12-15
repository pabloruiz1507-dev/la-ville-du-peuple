import json,re
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
J={
'fc.genou.en.vrac':(33,829,"Jour 16 (15/12 midi, git reseau/ep16_foot branche claude/project-thread-wjyi48) : béquilles de l'infirmerie prêtées à Jormiche (PdB) ; vote mercredi A+B (studiotest_yt) = défense debout + jumeaux Cherki/Studio ensemble ; goat_rayan_10 « les jumeaux vont faire pleurer les défenses » ; genouillères jumeaux -60 € ; mr_raphael_6938 entre en 2e mi-temps. Vote : Raphaël à quel poste A attaquant/B ailier droit/C gardien remplaçant."),
'as.pas.de.bol':(74,1570,"Jour 16 (15/12 midi) : jormiche_theking FRACTURÉ (son comm), forfait mercredi, coach adjoint en béquilles prêtées par Genou ; boylitlleking se déclare capitaine (capitaine = leonardariportmann) ; tilio.dmg promet ses dribbles ; pas de vote → B chat noir loin du stade (taxi -50 €). Vote brassard mercredi A Boy/B Léonard/C coupé en deux."),
'olympique.de.la.sieste':(26,238,"Jour 16 (15/12 midi) : premiers à égalité ; vote A (x_yanis.dz_x, natgito4) = 3 cafés chacun mercredi, machine à café -100 € ; natgito4 a commenté chez le Real (« on gagne le championnat ») → le Real l'accuse d'espionnage. Vote on dort où chez Genou A infirmerie/B bus/C pelouse."),
'real.madrimanche':(79,1523,"Jour 16 (15/12 midi) : 80→79 joueurs ; natgito4 (Sieste) commente chez le Real = ESPION, tactique de mercredi TOP SECRÈTE ; pas de vote → A crampons (11 paires × 20 € = -220 €) ; mannequins sans crampons, vexés. Vote brassard mercredi A Baba/B Sarr/C Maël l'ultra."),
}
for h,(n,caisse,txt) in J.items():
    c=E['clubs'][h]; c['jour']=16; c['joueurs']=n; c['caisse']=caisse; c['jour16']=txt
    c.pop('jour15',None)
    if pubs.get(h): c['publications']['2026-12-15 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-15 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
import os; old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
