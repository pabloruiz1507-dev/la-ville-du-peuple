import json,subprocess as sp
D='/tmp/w/ep/pasdebol/'; F='/tmp/w/fix7/'
R=json.load(open(D+'voix_raw.json')); N=json.load(open(F+'voix_raw.json'))
i=[k for k,x in enumerate(R) if x['w']=='plan'][0]-1   # 'Le'
j=[k for k,x in enumerate(R) if x['w']=='chat'][0]-1   # 'Le' (chat)
a=R[i]['t']; b=R[j]['t']
dur=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',F+'voix.mp3']))
gap=0.35; nd=dur+gap; delta=nd-(b-a)
out=R[:i]+[dict(x,t=round(x['t']+a,3)) for x in N]+[dict(x,t=round(x['t']+delta,3)) for x in R[j:]]
sp.run(['cp',D+'voix.mp3',D+'voix_old.mp3'])
sp.run(['ffmpeg','-v','error','-y','-i',D+'voix_old.mp3','-i',F+'voix.mp3','-filter_complex',
 f"[0]atrim=0:{a},asetpts=PTS-STARTPTS[x];[1]apad=pad_dur={gap},aresample=44100[y];[0]atrim={b},asetpts=PTS-STARTPTS[z];[x][y][z]concat=n=3:v=0:a=1",
 '-ar','44100','-b:a','192k',D+'voix.mp3'],check=True)
json.dump(out,open(D+'voix_raw.json','w'),ensure_ascii=False)
print('ok',a,b,dur,delta)
