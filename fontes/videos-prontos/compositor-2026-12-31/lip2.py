import cv2,numpy as np,subprocess,sys
from ai_edge_litert.interpreter import Interpreter
from scipy.signal import butter,sosfiltfilt
I=Interpreter('face_landmark.tflite',num_threads=2); I.allocate_tensors(); inp=I.get_input_details()[0]; outs=I.get_output_details()
lo=[o['index'] for o in outs if np.prod(o['shape'])==1404][0]
fd=cv2.FaceDetectorYN.create('yunet.onnx','',(360,640),.6)
def pcm(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','aresample=async=1:first_pts=0','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(float)
def track(f,t0,t1,save=None):
    c=cv2.VideoCapture(f); i=-1; O=[]; ctr=None
    while 1:
        ok,g=c.read(); i+=1
        if not ok or i/30>t1: break
        if i/30<t0: continue
        g=cv2.resize(g,(720,1280),interpolation=cv2.INTER_AREA)
        if i%5==0 or ctr is None:
            d=fd.detect(cv2.resize(g,(360,640)))[1]
            if d is not None: q=max(d,key=lambda r:r[2]); ctr=((q[0]+q[2]/2)*2,(q[1]+q[3]/2)*2,max(q[2],q[3])*2*1.45)
        if ctr is None: O.append(np.nan); continue
        x,y,s=ctr; p=cv2.warpAffine(g,np.float32([[192/s,0,96-x*192/s],[0,192/s,96-y*192/s]]),(192,192))
        I.set_tensor(inp['index'],(cv2.cvtColor(p,cv2.COLOR_BGR2RGB)/255.).astype(np.float32)[None]); I.invoke()
        L=I.get_tensor(lo).reshape(468,3); O.append(np.linalg.norm(L[13,:2]-L[14,:2])/np.linalg.norm(L[10,:2]-L[168,:2]))
        if save and len(O)==40:
            for k in (13,14,78,308,10,152): cv2.circle(p,(int(L[k,0]),int(L[k,1])),2,(0,0,255),-1)
            cv2.imwrite(save,cv2.resize(p,(384,384)))
    return np.array(O)
sos=butter(4,[250,3000],'band',fs=16000,output='sos')
def lag(f,t0,t1,save=None):
    M=track(f,t0,t1,save); M=np.nan_to_num(M,nan=np.nanmean(M)); a=sosfiltfilt(sos,pcm(f)); n=len(M)
    # nivel de voz a 120 Hz, centrado no meio de cada quadro
    c=(t0+(np.arange(n*4)/120)); cs=np.concatenate([[0],np.cumsum(a**2)]); lo_=np.clip(((c-.02)*16000).astype(int),0,len(a)); hi=np.clip(((c+.02)*16000).astype(int),0,len(a))
    A=np.sqrt((cs[hi]-cs[lo_])/np.maximum(hi-lo_,1)); A=np.log(A+np.percentile(A,60)*.15)
    Mu=np.interp(np.arange(n*4)/4,np.arange(n),M)
    hp=lambda q:q-np.convolve(q,np.ones(180)/180,'same'); Mu,A=hp(Mu),hp(A); N=len(A); R={}
    for L in range(-90,91):
        x=Mu[max(0,-L):N-max(0,L)]; y=A[max(0,L):N-max(0,-L)]; R[L]=np.corrcoef(x,y)[0,1]
    b=max(R,key=R.get); s=sorted(v for k,v in R.items() if abs(k-b)>30)[-1]
    return b/120*1000,R[b],s,R[0]
if __name__=='__main__':
    U='/mnt/user-data/uploads/Perfect-Selfie-Videos-20261231-'; G='/home/claude/auditor-discursivas-midia/posts/'
    J=[(U+t+'.mov',1,68) for t in ['104639','105507','105854']]+[(v+'_final.mp4',1,60) for v in ['camara','controle','receita']]+[(G+'2027-01-04-reel-cite-explique-diferencie/reel.mp4',2,60),(G+'2027-01-03-reel-camara-20-linhas/reel.mp4',1,60)]
    for i,(f,a,b) in enumerate(J):
        r=lag(f,a,b,f'lm{i}.png'); print(f[-46:],'voz %+.0f ms em relação à boca | pico %.2f | 2º pico %.2f | em zero %.2f'%r,flush=True)
