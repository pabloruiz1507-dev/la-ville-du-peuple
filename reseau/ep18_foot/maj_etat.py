import json,re,os
F='/mnt/project-files/reseau/etat.json'
E=json.load(open(F))
pubs={}
for d,h in [('genou','fc.genou.en.vrac'),('pasdebol','as.pas.de.bol'),('sieste','olympique.de.la.sieste'),('real','real.madrimanche')]:
    try:
        m=re.findall(r'reel/([^/"]+)/',open(f'/tmp/w/pub_{d}.log').read()); pubs[h]=m[-1] if m else None
    except FileNotFoundError: pubs[h]=None
G="git reseau/ep18_foot branche claude/project-thread-1gxmtw"
J={
'fc.genou.en.vrac':(33,-22,f"Jour 18 (17/12 midi, {G}) : vote A (jerem64160, studiotest_yt) = défense debout gardée vendredi chez Real ; vote B bonus = genouillères en CHOCOLAT DORÉ 2 €×11 = −22 € (interdit de les manger) ; oyan_fp a marqué grâce à la sauce algérienne du tacos ; mr_raphael_6938 1er but sans blessure, fêté avec poche de glace. Vote homme du match vendredi A Oyan/B Benji/C Raphaël."),
'as.pas.de.bol':(75,0,f"Jour 18 (17/12 midi, {G}) : sous le choc de la remontada ; tilio.dmg « meilleure perf de l'histoire », lucarismatrique : Tilio = homme de l'ombre ; idée C de jormiche_theking validée = attaquer plus en CONTRE-ATTAQUE (offensif=1 vendredi) ; Boy garde les CF ; chat noir veut la tribune présidentielle. Vote qui marque en 1er A Boy/B Jormiche/C Snow."),
'olympique.de.la.sieste':(26,-104,f"Jour 18 (17/12 midi, {G}) : x_yanis.dz_x « il faut se réveiller, on va chercher le titre » ; vote A natgito4 = 4 CAFÉS (26 joueurs = 104 cafés = −104 €) pour vendredi chez PdB (offensif=1) ; Nat doit toujours une passe D à Yanis (écrit sur l'oreiller) ; anime_fan475 chante comme à Geoffroy-Guichard. Vote qui s'endort en 1er A gardien/B Nat/C coach."),
'real.madrimanche':(80,0,f"Jour 18 (17/12 midi, {G}) : vote B faye_7_sn (le + liké) = double entraînement défense (coach Marie = marietherique, 6h) → tactique défensive vendredi (offensif=0) ; idée C loris.gaba : Don Dimanche sur le banc EN CRAMPONS ; mael_34210 ouvre quand même son kebab à l'entrée du stade ; teddya_8 hater + babacxr_nd « plus drôle ». Vote le président entre ? A dès le début/B si on mène/C jamais (kebab)."),
}
for h,(n,dc,txt) in J.items():
    c=E['clubs'][h]; c['joueurs']=n; c['jour']=18; c['jour18']=txt; c['caisse']=c['caisse']+dc
    c.pop('jour17',None)
    if pubs.get(h): c['publications']['2026-12-17 midi']=pubs[h]
    p=c['publications']
    for k in sorted(p)[:-3]: del p[k]
E['maj']='2026-12-17 midi clubs'
s=json.dumps(E,separators=(',',':'),ensure_ascii=False)
old=os.path.getsize(F); print('old',old,'new',len(s.encode()),pubs)
open(F,'w').write(s)
