# Montage image par image : python3 render.py EPDIR SCENEDIR out.mp4
import sys, json, re, subprocess
from PIL import Image, ImageDraw, ImageFont
D, SC, OUTF = sys.argv[1].rstrip('/') + '/', sys.argv[2].rstrip('/') + '/', sys.argv[3]
W, H, FPS = 1080, 1920, 30
FT = ImageFont.truetype('/tmp/trib/LuckiestGuy.ttf', 92); FT2 = ImageFont.truetype('/tmp/trib/LuckiestGuy.ttf', 112)
words = json.load(open(D + 'voix_raw.json'))
lines = [l for l in open(D + 'script.txt', encoding='utf-8').read().split('\n') if l.strip()]
plan = [l.strip().split(':') for l in open(D + 'plan.txt').read().split('\n') if l.strip()]
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', D + 'voix.mp3']))
tok = lambda l: [t for t in l.split() if re.search(r'\w', t)]
starts = []; i = 0; lw = []
for l in lines:
    n = len(tok(l)); starts.append(words[i]['t']); lw.append((i, i + n)); i += n
assert i == len(words), (i, len(words))
# groupes de sous-titres (3 mots max, sans couper une ligne)
groups = []
for a, b in lw:
    for k in range(a, b, 3): groups.append(list(range(k, min(k + 3, b))))
cache = {}
def img(n, mode='RGB'):
    if n not in cache: cache[n] = Image.open(SC + n).convert(mode)
    return cache[n]
J = {m: img(f'juge_{m}.png', 'RGBA') for m in ('open', 'closed')}
Jbig = {m: J[m].resize((1100, 1100), Image.LANCZOS) for m in J}
bureau = img('bureau.png', 'RGBA')
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', D + 'voix.mp3',
                      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', OUTF], stdin=subprocess.PIPE)
N = int((dur + 0.3) * FPS)
for f in range(N):
    t = f / FPS
    li = max([k for k in range(len(lines)) if starts[k] - 0.12 <= t] or [0])
    sc, who = plan[li]
    seg0 = 0 if li == 0 else starts[li] - 0.12
    if li > 0 and plan[li - 1][0] == sc:  # même scène : continuer le zoom
        k = li
        while k > 0 and plan[k - 1][0] == sc: k -= 1
        seg0 = 0 if k == 0 else starts[k] - 0.12
    lt = t - seg0
    z = 1.0 + 0.012 * lt + (0.08 * max(0, 1 - lt / 0.25))
    bg = img(sc + '.jpg')
    bw, bh = int(W * z), int(H * z)
    fr = bg.resize((bw, bh), Image.BILINEAR).crop(((bw - W) // 2, (bh - H) // 2, (bw - W) // 2 + W, (bh - H) // 2 + H))
    talking = any(w['t'] <= t <= w['t'] + w['d'] for w in words) and int(t * 8) % 2 == 0
    m = 'open' if talking else 'closed'
    if who == 'juge':
        if sc == 'salle':
            fr.paste(J[m], (90, 400), J[m]); fr.paste(bureau, (0, 0), bureau)
        else:
            bob = int(6 * ((f // 4) % 2))
            fr.paste(Jbig[m], (-10, 330 + bob), Jbig[m])
    if lt < 0.1:  # flash blanc de transition
        fr = Image.blend(fr, Image.new('RGB', (W, H), 'white'), 0.6 * (1 - lt / 0.1))
    # sous-titres
    cur = None
    for g in groups:
        if words[g[0]]['t'] - 0.05 <= t <= words[g[-1]]['t'] + words[g[-1]]['d'] + 0.35: cur = g
    VS = float(__import__('os').environ.get('VIT', '1.067'))
    if (dur * 0.45 - 0.1 <= t <= dur * 0.45 + 2.4 * VS) or t >= dur - 4.6 * VS: cur = None
    if cur:
        d = ImageDraw.Draw(fr)
        parts = [(k, words[k]['w'].strip('.,;:…«»" ').upper()) for k in cur]
        fonts = [FT2 if words[k]['t'] <= t <= words[k]['t'] + words[k]['d'] + 0.05 else FT for k, _ in parts]
        ws = [d.textlength(s, font=fo) for (_, s), fo in zip(parts, fonts)]
        tot = sum(ws) + 30 * (len(ws) - 1)
        if tot > 1000:  # trop large : 2 lignes
            rows = [list(zip(parts[:2], fonts[:2], ws[:2])), list(zip(parts[2:], fonts[2:], ws[2:]))]
        else: rows = [list(zip(parts, fonts, ws))]
        y = 1540 - 60 * (len(rows) - 1)
        for row in rows:
            if not row: continue
            x = W / 2 - (sum(r[2] for r in row) + 30 * (len(row) - 1)) / 2
            for (k, s), fo, wd in row:
                col = (255, 220, 0) if fo is FT2 else (255, 255, 255)
                d.text((x, y), s, font=fo, fill=col, anchor='lm', stroke_width=11, stroke_fill=(20, 12, 8)); x += wd + 30
            y += 125
    try: p.stdin.write(fr.tobytes())
    except BrokenPipeError: break
try: p.stdin.close()
except BrokenPipeError: pass
p.wait(); print('ok', OUTF, round(dur, 1), 's')
