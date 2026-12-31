exec(open('sn.py').read().split("J={")[0])
from segs import SEG
for v,(t,L) in SEG.items():
    a=rd(v+'_16.wav'); x=0
    for i,(s,e) in enumerate(L[:-1]):
        x+=round((e-s)*30)/30
        g,_=m.transcribe(a[int((x-2)*16000):int((x+2)*16000)],language='pt',beam_size=5)
        en=env(a[int((x-.12)*16000):int((x+.12)*16000)]); print(v,f'{x:.2f}',''.join(k.text for k in g),'| dB',' '.join(f'{k:.0f}' for k in en[::3]),flush=True)
