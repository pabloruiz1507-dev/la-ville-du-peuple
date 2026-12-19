#!/bin/bash
d=$1; source /tmp/w/ep/$d/build.env; ffmpeg -loglevel error -y -i /tmp/w/ep/$d/${OUT}_dyn.mp4 -ar 16000 -ac 1 /tmp/w/full_$d.wav
nice /tmp/qwv/bin/python -c "
from faster_whisper import WhisperModel;import soundfile as sf
m=WhisperModel('small',device='cpu',compute_type='int8');a,_=sf.read('/tmp/w/full_$d.wav',dtype='float32')
for s in m.transcribe(a,language='fr')[0]: print(round(s.start,1),s.text)" 2>&1 | grep -v Warn
