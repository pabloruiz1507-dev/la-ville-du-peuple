import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G='/tmp/gen/'; W,H,FPS=1080,1920,30
lines=open(G+'script.txt',encoding='utf-8').read().strip().split('\n')
starts=[0,3.42,6.66,8.81,12.65,15.74,18.04,21.29,24.67,27.06,32.27,34.49,37.80,40.89]
scenes=['juge','juge','affaire','lea','lea','affaire','accuse','accuse','serveur','kevin','juge_parle','vote','juge_parle','juge']
DUR=45.0
pcm=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',G+'voix.m4a','-ac','1','-ar','16000','-f','s16le','-']),np.int16).astype(float)
spf=16000//FPS; rms=np.array([np.sqrt(np.mean(pcm[i*spf:(i+1)*spf]**2)+1) for i in range(int(DUR*FPS)+2)])
loud=rms>np.percentile(rms,45)
F=ImageFont.truetype(G+'LuckiestGuy.ttf',84); FH=ImageFont.truetype(G+'LuckiestGuy.ttf',96)
cache={}
def im(n):
    if n not in cache: cache[n]=Image.open(G+n+'.png').convert('RGB').resize((W,H),Image.LANCZOS)
    return cache[n]
def txt(d,xy,s,f,fill):
    d.text(xy,s,font=f,fill=fill,stroke_width=8,stroke_fill='black',anchor='mm')
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',G+'voix.m4a',
 '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-shortest',G+'apres_tribunal.mp4'],stdin=subprocess.PIPE)
for f in range(int(DUR*FPS)):
    t=f/FPS; li=max(k for k in range(14) if starts[k]<=t)
    sc=scenes[li]; t0=starts[li]; t1=starts[li+1] if li<13 else DUR; lt=t-t0
    z=1.0+(0.012 if loud[f] and (f//4)%2==0 else 0)+0.07*min(1,lt/max(1,t1-t0))+0.06*max(0,1-lt/0.2)
    dx=int(18*np.sin(li*1.7))*lt/(t1-t0)
    bw,bh=int(W*z),int(H*z); fr=im(sc).resize((bw,bh),Image.BILINEAR)
    x0=int((bw-W)/2+dx); fr=fr.crop((x0,(bh-H)//2,x0+W,(bh-H)//2+H))
    if lt<0.08: fr=Image.blend(fr,Image.new('RGB',(W,H),'white'),0.5*(1-lt/0.08))
    d=ImageDraw.Draw(fr)
    if t<3.3:
        d.rounded_rectangle((170,150,910,330),40,fill=(200,30,40),outline='white',width=8)
        txt(d,(540,205),'AFFAIRE N°1',FH,'white'); txt(d,(540,290),'LA DERNIÈRE FRITE',F,(255,220,60))
    ws=lines[li].split(); gs=[ws[i:i+3] for i in range(0,len(ws),3)]
    gi=min(len(gs)-1,int(lt/((t1-t0-0.2)/len(gs)))) if t1-t0>0.3 else 0
    s=' '.join(gs[gi]).upper(); fs=F if d.textlength(s,font=F)<1000 else ImageFont.truetype(G+'LuckiestGuy.ttf',66)
    txt(d,(540,1560),s,fs,'white' if gi%2 else (255,220,60))
    d.rectangle((0,1910,int(W*t/DUR),1920),fill=(255,220,60))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('ok')
