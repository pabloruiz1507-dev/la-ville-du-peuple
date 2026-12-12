import subprocess, json, time, datetime, zoneinfo
SHA="a4d7de34300074f92d13d0a03953c660d26b2fac"
B=f"https://raw.githubusercontent.com/pabloruiz1507-dev/la-ville-du-peuple/{SHA}/stories/2026-12-12/"
CPT=["la_france_a_repeupler","30_jours_pour_max"]
tz=zoneinfo.ZoneInfo("Europe/Paris")
cible=datetime.datetime(2026,12,12,16,0,tzinfo=tz)
while datetime.datetime.now(tz)<cible: time.sleep(10)
res={}
for i,c in enumerate(CPT):
    for essai in range(2):
        p=subprocess.run(["python3","/mnt/project-files/outils/instagram_publier.py","story",c,B+c+".jpg"],capture_output=True,text=True)
        lignes=[l for l in p.stdout.splitlines() if l.startswith("{")]
        if p.returncode==0 and lignes:
            res[c]=json.loads(lignes[-1]); res[c]["heure"]=datetime.datetime.now(tz).strftime("%H:%M"); break
        res[c]={"erreur":(p.stdout+p.stderr)[-400:]}
        time.sleep(30)
    json.dump(res,open("publie.json","w"),ensure_ascii=False,indent=1)
    print(c,res[c],flush=True)
    if i<len(CPT)-1: time.sleep(60)
res["la.ville.du.peuple"]="à poster à la main par l'utilisateur"
json.dump(res,open("publie.json","w"),ensure_ascii=False,indent=1)
print("FIN")
