# Rend une vidéo finale plus dynamique (rétention + interactions), à lancer sur la vidéo FINALE juste avant publication.
# Usage : python3 dynamiser.py IN.mp4 OUT.mp4 --hook "QUI EST DANS LA CHAMBRE 7 ?" --cta "COMMENTE A, B OU C" [--cta2 "TAGUE UN POTE"] [--teaser "ATTENDS LA FIN..."] [--vitesse 1.08] [--min 60]
# Ajoute : accélération légère (voix + image, synchro conservée), zooms « punch » rythmés (effet jump-cut),
# grosse accroche dans la 1re seconde, barre de progression, relance au milieu, appel à commenter/taguer à la fin.
# Polices : LuckiestGuy (pas de glyphe euro ni emoji : écrire EUROS, pas d'emoji).
import argparse, subprocess, os, tempfile
p = argparse.ArgumentParser()
p.add_argument('inp'); p.add_argument('out')
p.add_argument('--hook', required=True)
p.add_argument('--cta', default='DIS-LE EN COMMENTAIRE')
p.add_argument('--cta2', default='TAGUE UN POTE QUI DOIT VOIR CA')
p.add_argument('--teaser', default='ATTENDS LA FIN...')
p.add_argument('--vitesse', type=float, default=1.08)
p.add_argument('--min', type=float, default=60.0, help='durée minimale visée (s) : la vitesse est réduite si besoin')
p.add_argument('--pas_zoom', action='store_true')
a = p.parse_args()
FONTS = '/mnt/project-files/episodes/ep01_v2/scenes/'
dur0 = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', a.inp]))
v = max(1.0, min(a.vitesse, dur0 / a.min)) if dur0 > a.min else 1.0
dur = dur0 / v
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
def esc(s): return s.upper().replace('\n', '\\N')
ev = []
# accroche : 0 -> 2.6 s, grosse pastille rouge qui pop puis tremble
ev.append(f"Dialogue: 1,{ts(0)},{ts(2.6)},Hook,,0,0,0,,{{\\pos(540,470)\\fscx40\\fscy40\\t(0,180,\\fscx112\\fscy112)\\t(180,280,\\fscx100\\fscy100)\\t(2300,2600,\\alpha&HFF&)}}{esc(a.hook)}")
# relance à ~45 %
if a.teaser:
    t = dur * 0.45
    ev.append(f"Dialogue: 1,{ts(t)},{ts(t+2.2)},Teaser,,0,0,0,,{{\\pos(540,1520)\\fscx30\\fscy30\\t(0,160,\\fscx105\\fscy105)\\t(160,260,\\fscx100\\fscy100)}}{esc(a.teaser)}")
# appel à l'action final : 4.5 dernières secondes
t = max(0, dur - 4.5)
ev.append(f"Dialogue: 2,{ts(t)},{ts(dur+1)},Cta,,0,0,0,,{{\\pos(540,1430)\\fscx30\\fscy30\\t(0,180,\\fscx110\\fscy110)\\t(180,280,\\fscx100\\fscy100)}}{esc(a.cta)}")
if a.cta2:
    ev.append(f"Dialogue: 2,{ts(t+0.6)},{ts(dur+1)},Cta2,,0,0,0,,{{\\pos(540,1640)\\fscx30\\fscy30\\t(0,180,\\fscx108\\fscy108)\\t(180,280,\\fscx100\\fscy100)}}{esc(a.cta2)}")
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Luckiest Guy,104,&H00FFFFFF,&H00FFFFFF,&H002A1FE0,&H00000000,0,0,0,0,100,100,2,0,3,26,0,5,40,40,0,1
Style: Teaser,Luckiest Guy,76,&H0000E1FF,&H00FFFFFF,&H00181818,&H00000000,0,0,0,0,100,100,2,0,3,20,0,5,40,40,0,1
Style: Cta,Luckiest Guy,92,&H00FFFFFF,&H00FFFFFF,&H002A1FE0,&H00000000,0,0,0,0,100,100,2,0,3,24,0,5,40,40,0,1
Style: Cta2,Luckiest Guy,70,&H00181818,&H00FFFFFF,&H0000E1FF,&H00000000,0,0,0,0,100,100,2,0,3,20,0,5,40,40,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + '\n'.join(ev) + '\n'
tmp = tempfile.mkdtemp()
open(tmp + '/dyn.ass', 'w').write(ass)
# zoom « punch » : un palier toutes les 2.4 s (1.00 / 1.06) + impulsion de 0.25 s à chaque palier
P = 2.4
z = f"(1+0.06*mod(floor(t/{P}),2)+0.05*max(0,1-mod(t,{P})/0.25))"
zoom = '' if a.pas_zoom else f"scale=w='2*trunc(540*{z})':h='2*trunc(960*{z})':eval=frame,crop=1080:1920,"
vf = (f"[0:v]setpts=PTS/{v},{zoom}setsar=1,"
      f"drawbox=x=0:y=0:w=1080:h=14:color=black@0.45:t=fill[vb];"
      f"color=c=0xFFE100:s=1080x14:r=30[pb];"
      f"[vb][pb]overlay=x='-1080+1080*t/{dur:.3f}':y=0:shortest=1,"
      f"subtitles={tmp}/dyn.ass:fontsdir={FONTS},format=yuv420p[v]")
af = f"[0:a]atempo={v}[a]" if v != 1.0 else "[0:a]anull[a]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.inp, '-filter_complex', vf + ';' + af, '-map', '[v]', '-map', '[a]',
                '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', a.out], check=True)
print('ok', a.out, f'vitesse {v:.3f}', f'{dur0:.1f}s -> {dur:.1f}s')
