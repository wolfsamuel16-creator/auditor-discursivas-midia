import sys,json,numpy as np
exec(open('tr.py').read().split("m=Whisper")[0])
m=WhisperModel('wm',device='cpu',compute_type='int8',cpu_threads=2)
def env(a): 
    n=len(a)//160; return 20*np.log10(np.sqrt((a[:n*160].reshape(n,160)**2).mean(1))+1e-7)
def sil(t,th=.25):
    a=rd(t+'.wav'); e=env(a); p95=np.percentile(e,95); T=min(-30,p95-20)
    e2=np.array([e[max(0,i-3):i+4].max() for i in range(len(e))]); q=e2<T
    out=[];s=None
    for i,x in enumerate(list(q)+[False]):
        if x and s is None:s=i
        if not x and s is not None:
            if (i-s)/100>=th: out.append((s/100,i/100))
            s=None
    return T,out
J={'104639':[(0,8.2),(52.3,58.5),(58.2,63),(62.6,67.5),(66.5,73.4)],'105507':[(0,6.3),(12.2,18.6),(18.2,24.3),(23,31),(48.6,54.5),(52,57.5),(56,63),(62,71.4)],'105854':[(0,6),(26,34),(49,54),(52.4,60),(59,70)]}
for t,l in J.items():
    T,s=sil(t); print('=====',t,'T%.0f'%T,' '.join(f'{a:.2f}-{b:.2f}' for a,b in s))
    a=rd(t+'.wav')
    for x,y in l:
        g,_=m.transcribe(a[int(x*16000):int(y*16000)],language='pt',word_timestamps=True,condition_on_previous_text=False,beam_size=5,initial_prompt='Eu corrijo a sua, é, eu corrijo a sua primeira redação.')
        print(f'[{x}-{y}]',' '.join(f'{w.word.strip()}({w.start+x:.2f}-{w.end+x:.2f})' for k in g for w in k.words),flush=True)
