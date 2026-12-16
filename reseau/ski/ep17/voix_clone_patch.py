# usage: python voix_clone.py DOSSIER_EPISODE MOTEUR REF [VITESSE=1.0]
#   MOTEUR : qwen (Qwen3-TTS 1.7B, voix 12), qwen-petit (0.6B, voix 17), chatterbox (voix 2)
#   REF    : nom d'une voix de voix_clone/refs (charon, iapetus) ou chemin d'un .wav
# Lit DOSSIER/script.txt (une phrase par ligne), écrit DOSSIER/voix.mp3 + DOSSIER/voix_raw.json
# ([{t,d,w}] comme make_voice_edge.py). Chaque ligne est générée à part puis relue par Whisper :
# si la relecture s'écarte trop du texte, la ligne est régénérée (3 essais max).
# À lancer avec le python du bon venv : /tmp/qwv (qwen) ou /tmp/cbv (chatterbox). Voir INSTALL.sh.
import sys,os,re,json,subprocess,difflib,time
import numpy as np, soundfile as sf
D=sys.argv[1].rstrip('/')+'/'; MOT=sys.argv[2]; REF=sys.argv[3]; VIT=float(sys.argv[4]) if len(sys.argv)>4 else 1.0
H=os.path.dirname(os.path.abspath(__file__))
if os.path.exists(f'{H}/refs/{REF}.wav'):
    ref_wav=f'{H}/refs/{REF}.wav'; ref_txt=json.load(open(f'{H}/refs/textes.json'))[REF]
else:
    ref_wav=REF; ref_txt=None
lines=[l.strip() for l in open(D+'script.txt',encoding='utf-8').read().split('\n') if l.strip()]
lines=[l if re.search(r'[.!?…»]$',l) else l+'.' for l in lines]
norm=lambda s:re.findall(r"[a-zà-ÿ0-9]+",s.lower().replace('’',"'"))
from faster_whisper import WhisperModel
W=WhisperModel(os.environ.get('WHISPER','small'),device='cpu',compute_type='int8')
if MOT.startswith('qwen'):
    import torch; from qwen_tts import Qwen3TTSModel
    name='Qwen/Qwen3-TTS-12Hz-0.6B-Base' if MOT=='qwen-petit' else 'Qwen/Qwen3-TTS-12Hz-1.7B-Base'
    M=Qwen3TTSModel.from_pretrained('/root/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-Base/snapshots/fd4b254389122332181a7c3db7f27e918eec64e3' if MOT=='qwen' else name,device_map='cpu',dtype=torch.float32)
    P=M.create_voice_clone_prompt(ref_audio=ref_wav,ref_text=ref_txt,x_vector_only_mode=ref_txt is None)
    def gen(t):
        w,sr=M.generate_voice_clone(text=t,language='French',voice_clone_prompt=P,max_new_tokens=int(40+len(t)*1.2)); return np.asarray(w[0],dtype=np.float32),sr
elif MOT=='chatterbox':
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    M=ChatterboxMultilingualTTS.from_pretrained(device='cpu')
    M.prepare_conditionals(ref_wav,exaggeration=0.6)
    def gen(t):
        w=M.generate(t,language_id='fr',exaggeration=0.6,cfg_weight=0.5); return w.squeeze(0).numpy().astype(np.float32),M.sr
else: sys.exit('moteur inconnu '+MOT)
def to16k(a,sr):
    import scipy.signal as ss
    return ss.resample_poly(a,16000,sr).astype(np.float32)
def trim(a,sr,thr=0.01):
    idx=np.where(np.abs(a)>thr)[0]
    if len(idx)==0: return a
    s=max(0,idx[0]-int(0.03*sr)); e=min(len(a),idx[-1]+int(0.08*sr)); return a[s:e]
segs=[];SR=None;t0=time.time()
for i,l in enumerate(lines):
    best=None
    for essai in range(3):
        a,sr=gen(l); SR=sr; a=trim(a,sr)
        ws=[]; 
        for s in W.transcribe(to16k(a,sr),language='fr',word_timestamps=True)[0]:
            ws+= [(w.start,w.end,w.word) for w in s.words]
        heard=norm(' '.join(w[2] for w in ws)); want=norm(l)
        score=difflib.SequenceMatcher(None,want,heard).ratio()
        dur_ok=len(a)/sr < 0.9+len(l)*0.12
        if best is None or score>best[0]: best=(score,a,ws)
        if score>=0.8 and dur_ok: break
        print(f'  ligne {i+1} relue à {score:.2f}, nouvel essai',flush=True)
    segs.append(best); print(f'ligne {i+1}/{len(lines)} ok ({best[0]:.2f}) {time.time()-t0:.0f}s',flush=True)
# assemblage + minutage des mots du script
pause=0.28; out=[]; words=[]; t=0.0
for (score,a,ws),l in zip(segs,lines):
    sw=re.findall(r"[\wÀ-ÿ'’-]+",l); want=[norm(x) for x in sw]; heard=[norm(w[2]) for w in ws]
    fw=[' '.join(x) for x in want]; fh=[' '.join(x) for x in heard]
    sm=difflib.SequenceMatcher(None,fw,fh); m={}
    for b in sm.get_matching_blocks():
        for k in range(b.size): m[b.a+k]=b.b+k
    L=len(a)/SR
    for k,w in enumerate(sw):
        if k in m: s,e=ws[m[k]][0],ws[m[k]][1]
        else: s=L*k/len(sw); e=L*(k+1)/len(sw)
        words.append({'t':round((t+s)/VIT,3),'d':round(max(0.05,e-s)/VIT,3),'w':w})
    out.append(a); out.append(np.zeros(int(pause*SR),np.float32)); t+=L+pause
# temps croissants
for k in range(1,len(words)):
    if words[k]['t']<words[k-1]['t']: words[k]['t']=words[k-1]['t']
sf.write(D+'voix_clone_raw.wav',np.concatenate(out),SR)
json.dump(words,open(D+'voix_raw.json','w'),ensure_ascii=False)
af=(f'atempo={VIT},' if VIT!=1.0 else '')+'highpass=f=70,acompressor=threshold=-22dB:ratio=3:attack=10:release=120:makeup=2,loudnorm=I=-14:TP=-1.5,apad=pad_dur=0.6'
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'voix_clone_raw.wav','-af',af,'-ar','44100','-b:a','192k',D+'voix.mp3'],check=True)
os.remove(D+'voix_clone_raw.wav')
print('ok',len(words),'mots,',round(t/VIT,1),'s, moteur',MOT,'voix',REF,'en',round(time.time()-t0),'s')
