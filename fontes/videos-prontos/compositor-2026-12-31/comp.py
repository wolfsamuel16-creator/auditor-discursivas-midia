import cv2,json,numpy as np,subprocess,sys,math
from PIL import Image,ImageDraw,ImageFont
v=sys.argv[1]; prev='-p' in sys.argv
W=json.load(open(v+'_w.json')); FPS=30; COV=18; OFF=COV/FPS
P={'camara':'cam','controle':'con','receita':'rec'}[v]
def at(w,n=1,after=0):
    for x in W:
        if x[0].lower().strip('.,:?!')==w.lower() and x[1]>=after:
            n-=1
            if n==0:return x[1]
    raise SystemExit('sem '+w)
if v=='camara':
    a=at('Conte');EV=[('h',-1,10.95),('1',a,at('exemplo')),('2',at('exemplo'),at('E',1,25)-.1),('31',at('comece'),at('explicar')),('32',at('explicar'),at('caso')),('33',at('caso'),35.9),('4',at('Passou'),44.1),('5',at('treine'),50.1),('c',at('corrijo')-.4,99)]
    PUSH=[(at('exemplo'),25.6),(at('Tome'),44.2),(at('corrijo'),99)]
elif v=='controle':
    EV=[('h',-1,5.6),('1',at('não'),16.8),('2',at('julga'),20.7),('3',at('dois'),27.1),('4',at('11'),at('8')),('5',at('8'),at('Com',1,32)),('6',at('7'),39.9),('c',at('manda')-.1,99)]
    PUSH=[(at('acabou')-.1,16.8),(at('dois'),27),(at('exatamente'),40),(at('corrijo'),99)]
else:
    EV=[('h',-1,10.9),('1',at('Não'),12.9),('2',at('pontuação'),20.2),('3',at('quanto'),at('porquê')),('4',at('porquê'),at('passe')),('5',at('passe'),31.5),('6',at('conclusão',2),40.1),('c',at('manda')-.1,99)]
    PUSH=[(at('Não'),13),(at('quanto'),31.5),(at('menos'),40),(at('corrijo'),99)]
def load(k):
    im=np.array(Image.open(f'cards/{P}_{k}.png').convert('RGBA')).astype(np.float32); return im[...,2::-1],im[...,3:]/255
CARD={k:load(k) for k,_,_ in EV}; FIM=load('f')[0].astype(np.uint8)
F='/home/claude/auditor-discursivas-midia/fontes/identidade/fonts/Poppins-ExtraBold.ttf'; ft=ImageFont.truetype(F,68)
wd=lambda s:ft.getlength(s)
# legendas: grupos de até 4 palavras, quebra em pontuação e pausa
G=[];g=[]
for i,x in enumerate(W):
    if g and (wd(' '.join(y[0] for y in g+[x]))>860 or len(g)>=4 or x[1]-g[-1][2]>.35 or g[-1][0][-1] in '.?!:' or (g[-1][0][-1]==',' and len(g)>=2)): G.append(g);g=[]
    g.append(x)
G.append(g)
# evita palavra curta pendurada no fim
for i in range(len(G)-1):
    while len(G[i])>1 and len(G[i][-1][0])<=3 and G[i][-1][0].isalpha() and G[i][-1][0].lower() not in('não','fgv','um') and wd(' '.join(y[0] for y in [G[i][-1]]+G[i+1]))<=900: G[i+1].insert(0,G[i].pop())
SUB={}
def sub(gi,wi):
    if (gi,wi) not in SUB:
        im=Image.new('RGBA',(1080,150)); d=ImageDraw.Draw(im); ws=[y[0] for y in G[gi]]; x=(1080-wd(' '.join(ws)))/2
        for j,w in enumerate(ws):
            d.text((x,20),w,font=ft,fill='#FF6A3D' if j==wi else 'white',stroke_width=7,stroke_fill='#10181F'); x+=wd(w+' ')
        a=np.array(im).astype(np.float32); SUB[gi,wi]=(a[...,2::-1],a[...,3:]/255)
    return SUB[gi,wi]
def blend(f,o,op=1,dy=0,y0=0):
    c,a=o; h=c.shape[0]; ys=y0+dy
    s0=max(0,-ys); e=min(h,f.shape[0]-ys); r=f[ys+s0:ys+e]; al=a[s0:e]*op; r[:]=(r*(1-al)+c[s0:e]*al).astype(np.uint8)
for k in CARD:
    c,a=CARD[k]; CARD[k]=(c[200:640],a[200:640])
ez=lambda p:1-(1-min(1,max(0,p)))**3
def zoom(t):
    z=1.0+.035*(.5-.5*math.cos(2*math.pi*t/13))
    for s,e in PUSH: z+=.055*ez((t-s)/.7)*(1-ez((t-e)/.8) if t>e else 1)
    return z
cap=cv2.VideoCapture(v+'_b.mp4'); N=int(cap.get(7)); T=N/FPS
CY={'camara':.47,'controle':.42,'receita':.42}[v]
def draw(fr,t,subs=True):
    z=zoom(t); w=1296/z; h=2304/z; x=(1296-w)/2; y=(2304-h)*CY
    f=cv2.resize(fr[int(y):int(y+h),int(x):int(x+w)],(1080,1920),interpolation=cv2.INTER_AREA)
    for i,(k,s,e) in enumerate(EV):
        cont=i and abs(EV[i-1][2]-s)<.05; nxt=i+1<len(EV) and abs(EV[i+1][1]-e)<.05
        if s<=t<e+(0 if nxt else .27):
            p=ez((t-s)/.4) if s>=0 else 1
            if cont: blend(f,CARD[EV[i-1][0]],1-p,0,200); blend(f,CARD[k],p,0,200)
            else:
                op=p if t<e else 1-(t-e)/.27
                blend(f,CARD[k],op,int(-34*(1-p)),200)
    if subs:
        for gi,g in enumerate(G):
            end=min(g[-1][2]+.25,G[gi+1][0][1] if gi+1<len(G) else 1e9)
            if g[0][1]-.04<=t<end:
                wi=max([j for j,y in enumerate(g) if y[1]-.04<=t]); blend(f,sub(gi,wi),1,0,1430 if v=='camara' else 1395)
    return f
if prev:
    ims=[]
    ts=sorted(set([1.]+[min(s+.9,e-.05) for k,s,e in EV if s>=0]+[T-.5]))
    for t in ts:
        cap.set(1,int(t*FPS)); ims.append(cv2.resize(draw(cap.read()[1],t),(360,640)))
    ims.append(cv2.resize(FIM,(360,640)))
    while len(ims)%6: ims.append(ims[0]*0)
    cv2.imwrite(v+'_p.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]))
    print(' | '.join(' '.join(y[0] for y in g) for g in G)); sys.exit()
CF={'camara':0,'controle':0,'receita':0}; CF.update(json.load(open('cf.json')))
cap.set(1,int(CF[v]*FPS)); c0=draw(cap.read()[1],0.5,False); cv2.imwrite(v+'_capa.jpg',c0,[1,93]); cap.set(1,0)
END=int(2.8*FPS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','18','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',v+'_v.mp4'],stdin=subprocess.PIPE)
for _ in range(COV): p.stdin.write(c0.tobytes())
last=None
for i in range(N):
    ok,fr=cap.read()
    if not ok: break
    last=draw(fr,i/FPS); p.stdin.write(last.tobytes())
for i in range(END):
    q=ez(i/10); p.stdin.write((last*(1-q)+FIM*q).astype(np.uint8).tobytes())
p.stdin.close();p.wait()
tot=OFF+N/FPS+END/FPS
fl='highpass=f=80'
r=subprocess.run(['ffmpeg','-hide_banner','-i',v+'_a.wav','-af',fl+',loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(r[r.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i',v+'_v.mp4','-i',v+'_a.wav','-af',f"{fl},loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000,adelay={int(OFF*1000)}:all=1,apad",'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{tot:.3f}','-movflags','+faststart',v+'_final.mp4'],check=True)
print(v,'ok',tot,m['input_i'],m['input_tp'])
