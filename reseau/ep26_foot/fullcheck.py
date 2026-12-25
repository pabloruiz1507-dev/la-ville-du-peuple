import sys
from faster_whisper import WhisperModel;import soundfile as sf,subprocess
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',sys.argv[1],'-ar','16000','-ac','1','/tmp/w/full.wav'])
m=WhisperModel('small',device='cpu',compute_type='int8');a,_=sf.read('/tmp/w/full.wav',dtype='float32')
for s in m.transcribe(a,language='fr')[0]: print(f"{s.start:5.1f}-{s.end:5.1f} {s.text}")
