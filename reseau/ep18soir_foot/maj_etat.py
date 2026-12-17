import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try: m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep18soir_foot branche claude/project-thread-qd6tkr"
J={
'fc.genou.en.vrac':(33,f"Jour 18 soir (17/12 veille J3, {G}) : vote homme du match égalité A Oyan (jerem64160)/B Benji (oyan_fp vote Benji) ; studiotest_yt vote E et goat_rayan_10 vote D pour eux-mêmes ; jerem64160 veut manger ses protège-tibias (non) mais offre des chocolatines (accepté). Vote pronostic vendredi chez Real A on gagne/B nul/C on se blesse tous."),
'as.pas.de.bol':(75,f"Jour 18 soir (17/12 veille J3, {G}) : vote qui marque en 1er = B Jormiche (enroulé magique ; jormiche_theking + boylitlleking) ; Boy promet 3 passes D (2 sur CF, 1 en contre) et 0 but ; x_yanis.dz_x (capitaine Sieste) a crié « vive la Sieste » chez PdB = espion ; chat noir a un coussin en tribune présidentielle. Vote pronostic vendredi vs Sieste A gagne/B nul/C pas de bol."),
'olympique.de.la.sieste':(26,f"Jour 18 soir (17/12 veille J3, {G}) : vote A (x_yanis.dz_x, natgito4) = le gardien theo_dltt s'endort en 1er (il dort debout dans ses cages) ; 3 cafés dans sa gourde ; Yanis « espion ou supporter » chez PdB ; Nat doit toujours une passe D à Yanis. Vote pronostic vendredi chez PdB A gagne/B nul/C on dort."),
'real.madrimanche':(79,f"Jour 18 soir (17/12 veille J3, {G}) : vote A (noah.maury.792, loris.gaba ; faye_7_sn B) = DON DIMANCHE TITULAIRE dès la 1re minute vendredi vs Genou, en crampons + lunettes ; décret : vendredi = dimanche au Santiago Barbecue ; loris.gaba promet des passes au président et à Maël. Vote pronostic A gagne/B nul/C président en tribune."),
}
for h,(n,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour18soir']=txt; c.pop('jour17soir',None)
    if pubs.get(h): c['publications']['2026-12-17 soir']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-17 soir clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
if len(s.encode())<=old: open(F,'w').write(s)
else: print('PLUS GROS, non écrit')
