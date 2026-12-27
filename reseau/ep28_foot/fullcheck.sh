#!/bin/bash
d=$1; /tmp/w/check.sh $d; ffmpeg -loglevel error -y -i /tmp/w/ep/$d/voix.mp3 -ar 16000 -ac 1 /tmp/w/full_$d.wav
ffmpeg -i /tmp/w/ep/$d/$(source /tmp/w/ep/$d/build.env; echo ${OUT}_dyn.mp4) -af volumedetect -f null - 2>&1 | grep mean_volume
nice /tmp/qwv/bin/python -c "
from faster_whisper import WhisperModel;import soundfile as sf
m=WhisperModel('small',device='cpu',compute_type='int8');a,_=sf.read('/tmp/w/full_$d.wav',dtype='float32')
for s in m.transcribe(a,language='fr')[0]: print(round(s.start,1),round(s.end,1),s.text)" 2>&1 | grep -v Warn
