import json,sys
P='/mnt/project-files/reseau/etat.json'
E=json.load(open(P)); R=json.load(open('/tmp/w/reels.json')) if len(sys.argv)>1 else {}
if not any(r.get('date')=='2026-12-14' for r in E.get('resultats',[])):
    E.setdefault('resultats',[]).extend([
     {"date":"2026-12-14","j":1,"dom":"olympique.de.la.sieste","ext":"real.madrimanche","score":[3,1],"buts":"6' babacxr_nd (R), 13' natgito4, 38' x_yanis.dz_x, 46' ilyas.n81 (passe D raphaelpoujade)"},
     {"date":"2026-12-14","j":1,"dom":"as.pas.de.bol","ext":"fc.genou.en.vrac","score":[1,3],"buts":"38' goat.cherki10, 72' studiotest_yt, 86' jormiche_theking (péno obtenu par tilio.dmg), 87' goat_rayan_10"}])
    S={"olympique.de.la.sieste":(3,3,1,26,130),"real.madrimanche":(0,1,3,80,400),"as.pas.de.bol":(0,1,3,74,370),"fc.genou.en.vrac":(3,3,1,33,165)}
    for h,(p,bp,bc,ab,rec) in S.items():
        c=E['clubs'][h]; c['pts']=p; c['bp']=bp; c['bc']=bc; c['abonnes_dernier_match']=ab; c['joueurs']=ab; c['caisse']+=rec
V={"real.madrimanche":"vote mercredi (vs PdB dom) A crampons/B mannequins titulaires/C idée","olympique.de.la.sieste":"vote mercredi (chez Genou) A 3 cafés/B défense allongée/C idée","as.pas.de.bol":"vote mercredi (chez Real) A Jormiche dribble tout/B chat noir loin/C idée","fc.genou.en.vrac":"vote mercredi (vs Sieste dom) A défense debout/B jumeaux Cherki+Studio ensemble/C idée ; mr_raphael_6938 promis 2e mi-temps"}
for h,v in V.items():
    c=E['clubs'][h]; c['jour15soir']="Jour 15 soir 14/12 match S2 J1 : "+v
    if h in R: c['publications']['2026-12-14 soir']=R[h]
    pub=c['publications']
    for k in sorted(pub)[:-3]: del pub[k]
    c.pop('jour14',None)
E['maj']='2026-12-14 soir clubs'
s=json.dumps(E,ensure_ascii=False,separators=(',',':')); open(P,'w').write(s); print(len(s))
