import json,re,sys,subprocess,numpy as np
D,F=sys.argv[1],sys.argv[2]; idx=[int(x)-1 for x in sys.argv[3].split(',')]
SR=24000
def load(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32)
def lines(d): return [l.strip() for l in open(d+'/script.txt',encoding='utf-8') if l.strip()]
def segs(d):
    L=lines(d); W=json.load(open(d+'/voix_raw.json')); a=load(d+'/voix.mp3')
    n=[len([t for t in l.split() if re.search(r'\w',t)]) for l in L]; assert sum(n)==len(W),(d,sum(n),len(W))
    out=[];k=0;st=[]
    for c in n: st.append(W[k]['t']); k+=c
    st.append(len(a)/SR); k=0
    for i,c in enumerate(n):
        s0,s1=st[i],st[i+1]; out.append((a[int(s0*SR):int(s1*SR)],[dict(w,t=round(w['t']-s0,3)) for w in W[k:k+c]],L[i])); k+=c
    return out
O=segs(D); X=segs(F); assert len(X)==len(idx)
for j,i in enumerate(idx): O[i]=X[j]
A=[];Wn=[];t=0.0;L=[]
for a,w,l in O:
    A.append(a); Wn+= [dict(x,t=round(x['t']+t,3)) for x in w]; t+=len(a)/SR; L.append(l)
a=np.concatenate(A)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-q:a','2',D+'/voix.mp3'],input=a.tobytes(),check=True)
json.dump(Wn,open(D+'/voix_raw.json','w'),ensure_ascii=False)
open(D+'/script.txt','w',encoding='utf-8').write('\n'.join(L)+'\n')
print('ok',len(Wn),round(t,1))
