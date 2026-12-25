#!/bin/bash
d=$1; source /tmp/w/ep2/$d/build.env; V=/tmp/w/ep2/$d/${OUT}_dyn.mp4
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V); echo dur $dur
i=0; for t in 0.5 12 $(python3 -c "print(round($dur*0.45,1), round($dur*0.7,1), round($dur-2,1))"); do ffmpeg -loglevel error -y -ss $t -i $V -frames:v 1 -vf scale=270:480 /tmp/w/c_$i.jpg; i=$((i+1)); done
ffmpeg -loglevel error -y -i /tmp/w/c_0.jpg -i /tmp/w/c_1.jpg -i /tmp/w/c_2.jpg -i /tmp/w/c_3.jpg -i /tmp/w/c_4.jpg -filter_complex hstack=5 /tmp/w/sheet2_$d.jpg
ffmpeg -loglevel error -y -t 5 -i $V -ar 16000 -ac 1 /tmp/w/c5.wav
nice /tmp/qwv/bin/python -c "
from faster_whisper import WhisperModel;import soundfile as sf
m=WhisperModel('small',device='cpu',compute_type='int8');a,_=sf.read('/tmp/w/c5.wav',dtype='float32')
print('5s:',' '.join(s.text for s in m.transcribe(a,language='fr')[0]))" 2>&1 | tail -1
