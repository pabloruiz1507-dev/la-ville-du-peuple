# Voix clonées réplique par réplique (pour max/outils/anim.py, moteur MOTEUR_VOIX=clone).
# usage : /tmp/qwv/bin/python clone_lignes.py travail.json
#   travail.json = [{"moteur": "qwen"|"qwen-petit", "ref": "charon"|"max"|chemin.wav, "texte": "...", "out": "/chemin/base"}, ...]
# Écrit base.wav (mono 24 kHz) + base.json ([{t,d,w}] relatifs à la réplique). Un modèle chargé une seule fois par moteur.
# Chaque réplique est relue par Whisper et régénérée si elle s'écarte du texte (3 essais, on garde la meilleure).
import sys, os, re, json, difflib, time
import numpy as np, soundfile as sf
H = os.path.dirname(os.path.abspath(__file__))
jobs = json.load(open(sys.argv[1]))
TXT = json.load(open(f'{H}/refs/textes.json'))
norm = lambda s: re.findall(r"[a-zà-ÿ0-9]+", s.lower().replace('’', "'"))
from faster_whisper import WhisperModel
W = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')
import torch; from qwen_tts import Qwen3TTSModel
import scipy.signal as ss
t0 = time.time(); fait = 0
for mot in sorted({j['moteur'] for j in jobs}):
    name = '/root/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-0.6B-Base/snapshots/5d83992436eae1d760afd27aff78a71d676296fc' if mot == 'qwen-petit' else '/root/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-Base/snapshots/fd4b254389122332181a7c3db7f27e918eec64e3'
    M = Qwen3TTSModel.from_pretrained(name, device_map='cpu', dtype=torch.float32)
    prompts = {}
    for j in [j for j in jobs if j['moteur'] == mot]:
        ref = j['ref']
        if ref not in prompts:
            wav = f'{H}/refs/{ref}.wav' if os.path.exists(f'{H}/refs/{ref}.wav') else ref
            rt = TXT.get(ref)
            prompts[ref] = M.create_voice_clone_prompt(ref_audio=wav, ref_text=rt, x_vector_only_mode=rt is None)
        l = j['texte'].strip()
        lt = l if re.search(r'[.!?…»]$', l) else l + '.'
        best = None
        for essai in range(3):
            w, sr = M.generate_voice_clone(text=lt, language='French', voice_clone_prompt=prompts[ref], max_new_tokens=int(40+len(lt)*1.2))
            a = np.asarray(w[0], dtype=np.float32)
            idx = np.where(np.abs(a) > 0.01)[0]
            if len(idx): a = a[max(0, idx[0] - int(0.03 * sr)): min(len(a), idx[-1] + int(0.08 * sr))]
            ws = []
            for s in W.transcribe(ss.resample_poly(a, 16000, sr).astype(np.float32), language='fr', word_timestamps=True)[0]:
                ws += [(x.start, x.end, x.word) for x in s.words]
            score = difflib.SequenceMatcher(None, norm(l), norm(' '.join(x[2] for x in ws))).ratio()
            dur_ok = len(a) / sr < 0.9 + len(l) * 0.12
            if best is None or score + (0.1 if dur_ok else 0) > best[0]: best = (score + (0.1 if dur_ok else 0), a, ws, sr, score)
            if score >= 0.8 and dur_ok: break
            print(f'  {j["ref"]} relue à {score:.2f}, nouvel essai', flush=True)
        _, a, ws, sr, score = best
        # horodatage des mots du texte (alignés sur ceux entendus par Whisper)
        sw = l.split(); fw = [' '.join(norm(x)) for x in sw]; fh = [' '.join(norm(x[2])) for x in ws]
        m = {}
        for b in difflib.SequenceMatcher(None, fw, fh).get_matching_blocks():
            for k in range(b.size): m[b.a + k] = b.b + k
        L = len(a) / sr; words = []
        for k, x in enumerate(sw):
            s, e = (ws[m[k]][0], ws[m[k]][1]) if k in m else (L * k / len(sw), L * (k + 1) / len(sw))
            words.append({'t': round(s, 3), 'd': round(max(0.05, e - s), 3), 'w': x})
        for k in range(1, len(words)):
            if words[k]['t'] < words[k - 1]['t']: words[k]['t'] = words[k - 1]['t']
        sf.write(j['out'] + '.wav', a, sr)
        json.dump(words, open(j['out'] + '.json', 'w'), ensure_ascii=False)
        fait += 1
        print(f'{fait}/{len(jobs)} {j["ref"]} ({score:.2f}) {time.time() - t0:.0f}s : {l[:50]}', flush=True)
    del M
print('ok', fait, 'répliques en', round(time.time() - t0), 's')
