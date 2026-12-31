from faster_whisper import WhisperModel
import json,wave,numpy as np
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('wm',device='cpu',compute_type='int8',cpu_threads=2)
for t in '104639 104804 105250 105507 105730 105854'.split():
    s,_=m.transcribe(rd(t+'.wav'),language='pt',word_timestamps=True,condition_on_previous_text=False,vad_filter=False,beam_size=3)
    W=[]
    print('=====',t,flush=True)
    for g in s:
        print(f'{g.start:.1f}-{g.end:.1f}{g.text}',flush=True)
        W+=[(w.word.strip(),round(w.start,2),round(w.end,2)) for w in g.words]
    json.dump(W,open(t+'.json','w'),ensure_ascii=False)
    print('LONG',[w for w in W if w[2]-w[1]>.95])
