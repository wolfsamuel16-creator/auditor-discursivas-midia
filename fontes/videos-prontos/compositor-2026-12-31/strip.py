import cv2,numpy as np,subprocess
from lip2 import pcm,fd
from PIL import Image,ImageDraw
V=[]
for v in ['camara','controle','receita']:
    f=v+'_final.mp4'; a=pcm(f); n=len(a)//160; e=20*np.log10(np.sqrt((a[:n*160].reshape(n,160)**2).mean(1))+1); T=np.percentile(e,95)-24
    e2=np.array([e[max(0,i-3):i+4].max() for i in range(n)]); on=[];q=0
    for i in range(100,n-400):
        if e2[i]<T: q+=1
        else:
            if q>=45: on.append((q,i/100+.03))
            q=0
    on=sorted(sorted(on,reverse=True)[:4],key=lambda x:x[1]); print(v,[(o[0]/100,round(o[1],2)) for o in on])
    c=cv2.VideoCapture(f)
    for d,t in on[:4]:
        k0=round(t*30); row=[]; box=None
        for k in range(k0-14,k0+8):
            c.set(1,k); g=c.read()[1]
            if box is None:
                b=fd.detect(cv2.resize(g,(360,640)))[1]; q=max(b,key=lambda r:r[2]); mx,my=(q[10]+q[12])/2*3,(q[11]+q[13])/2*3; box=1
            r=cv2.resize(g[int(my-95):int(my+125),int(mx-150):int(mx+150)],(150,110)); 
            if k>=k0: cv2.rectangle(r,(0,0),(149,109),(0,0,255),4)
            cv2.putText(r,str(k-k0),(4,16),0,.5,(255,255,255),1); row.append(r)
        V.append(np.vstack([np.hstack(row[:11]),np.hstack(row[11:])])); V.append(np.zeros((8,1650,3),np.uint8)+255)
cv2.imwrite('strip.png',np.vstack(V))
