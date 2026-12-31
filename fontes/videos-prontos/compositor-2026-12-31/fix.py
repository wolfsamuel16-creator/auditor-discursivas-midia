import subprocess,json
# (31/12/2026) trilha montada amostra por amostra: adelay+AAC deixava um buraco que o celular ignora
S=lambda c:subprocess.run(c,check=True)
for v in ['camara','controle','receita']:
    dur=float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',v+'_v.mp4'],capture_output=True,text=True).stdout)
    # masteriza a voz, depois monta a trilha amostra por amostra (sem depender de filtro de atraso)
    r=subprocess.run(['ffmpeg','-hide_banner','-i',v+'_a.wav','-af','highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    m=json.loads(r[r.rindex('{'):])
    S(['ffmpeg','-v','error','-y','-i',v+'_a.wav','-af',f"highpass=f=80,loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']},aresample=48000",'-ac','2','-ar','48000','-c:a','pcm_s16le',v+'_m.wav'])
    import wave,numpy as np
    def rd(f):
        w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels())
    a=rd(v+'_m.wav'); n=round(dur*48000); o=np.zeros((n,2),np.int16); k=round(.6*48000); o[k:k+len(a)]=a[:n-k]
    w=wave.open(v+'_t.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(o.tobytes()); w.close()
    S(['ffmpeg','-v','error','-y','-i',v+'_v.mp4','-i',v+'_t.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',v+'_final.mp4'])
