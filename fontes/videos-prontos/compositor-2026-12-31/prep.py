# corta audio+video base (1296x2304) e gera palavras alinhadas ao texto correto
import subprocess,json,re,difflib,sys
exec(open('sn.py').read().split("J={")[0])
from segs import SEG
TXT={
'camara':"""Na prova discursiva do concurso da Câmara dos Deputados, você terá 20 linhas para responder a cada questão. Como fazer a resposta caber dentro dessas 20 linhas? E a resposta é: você tem que fazer uma conta básica antes de escrever. Conte quantos itens a questão pede e divida as linhas. Então, por exemplo, se forem 3 itens, dá mais ou menos 6 a 7 linhas para cada um. E em cada item, meus amigos, já comece diretamente pela resposta, e depois é que você vai explicar essa resposta com a regra e com o caso aplicado. Passou muito da conta no primeiro item? Tome cuidado, porque pode ser que faltem linhas para você escrever os próximos itens. Por isso é essencial que você treine essa conta antes da prova, e não no dia dela. Quer saber qual seria a sua nota em uma redação hoje para a Câmara dos Deputados? Eu corrijo a sua primeira redação de graça. Então, envia aqui CÂMARA no direct que eu te explico como.""",
'controle':"""Vai fazer concurso para tribunal de contas? Então me responde essa daqui rapidinho. Imagina que o tribunal de contas de um estado deu parecer contrário à aprovação de contas de um prefeito. A pergunta que eu te faço é: acabou? A resposta é não. Nas contas de governo, quem julga é a Câmara Municipal. Mas, para derrubar o parecer prévio do tribunal de contas, ela precisa de dois terços dos vereadores. Então, se são 11 vereadores, é necessário 8 votos contrários ao parecer. Com 7, o parecer continua valendo. É exatamente esse número que o examinador quer ver na sua resposta. Você quer saber quanto seria a sua nota em uma discursiva real, hoje? Então manda aqui CONTROLE no meu direct, porque eu corrijo a sua primeira redação de forma totalmente gratuita e forneço uma devolutiva completa, que mostra onde você acertou, onde você errou e qual seria a sua nota de acordo com os critérios das bancas.""",
'receita':"""Vai fazer o concurso da Receita Federal? Então, me responde aqui rapidinho. Na prova discursiva, é necessário escrever introdução e conclusão? Não precisa. A FGV vai te dar um caso e vai fazer algumas perguntas. E a sua pontuação está na resposta de cada pergunta. Então, comece o seu parágrafo, por exemplo, dessa forma: quanto ao item A, sim, a empresa responde pela dívida. E depois diga o porquê e já passe para o item B. Quem gasta 5 linhas com introdução, mais 5 linhas com conclusão, fica com menos espaço para o que de fato pontua na prova discursiva. Quer saber quanto seria a sua nota em uma redação discursiva real hoje? Então me manda RECEITA no direct, porque eu corrijo a sua primeira redação de forma totalmente gratuita, forneço ainda uma devolutiva completa, que mostra onde você errou, onde você acertou e qual seria a sua nota de acordo com os critérios da FGV."""}
import unicodedata
nz=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
for v in (sys.argv[1:] or SEG):
    t,L=SEG[v]; L=[(round(a*30)/30,round(b*30)/30) for a,b in L]
    src=f'/mnt/user-data/uploads/Perfect-Selfie-Videos-20261231-{t}.mov'
    vf='';af='';n=len(L)
    f=f'[0:v]fps=30,split={n}'+''.join(f'[i{i}]' for i in range(n))+f';[0:a]aresample=48000:async=1:first_pts=0,asplit={n}'+''.join(f'[j{i}]' for i in range(n))+';'
    for i,(a,b) in enumerate(L):
        f+=f'[i{i}]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS[v{i}];[j{i}]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={b-a-0.012:.4f}:d=0.012[a{i}];'
    f+=''.join(f'[v{i}][a{i}]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][a];[v]scale=1296:2304:flags=lanczos,format=yuv420p[vo]'
    if not __import__('os').path.exists(v+'_b.mp4') or '-f' in sys.argv:
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',f,'-map','[vo]','-c:v','libx264','-preset','veryfast','-crf','12','-g','15',v+'_b.mp4','-map','[a]','-c:a','pcm_s16le',v+'_a.wav'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',v+'_a.wav','-ac','1','-ar','16000',v+'_16.wav'],check=True)
    g,_=m.transcribe(rd(v+'_16.wav'),language='pt',word_timestamps=True,condition_on_previous_text=False,beam_size=5)
    W=[(w.word.strip(),float(w.start),float(w.end)) for k in g for w in k.words]
    print('==',v,'dur',sum(b-a for a,b in L)); print(' '.join(w[0] for w in W),flush=True)
    T=TXT[v].split(); A=[nz(w[0]) for w in W]; B=[nz(x) for x in T]; O=[None]*len(T)
    for op,a1,a2,b1,b2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op=='delete': print('  SOBRA',W[a1:a2]); continue
        if op=='insert':
            p=W[a1-1][2]; q=W[a1][1] if a1<len(W) else p+.3
            for k in range(b1,b2): O[k]=[T[k],p+(q-p)*(k-b1)/(b2-b1),p+(q-p)*(k-b1+1)/(b2-b1)]
            print('  FALTA',T[b1:b2],p,q); continue
        if op=='replace': print('  TROCA',[w[0] for w in W[a1:a2]],'->',T[b1:b2])
        s,e=W[a1][1],W[a2-1][2]
        for k in range(b1,b2):
            if a2-a1==b2-b1: O[k]=[T[k],W[a1+k-b1][1],W[a1+k-b1][2]]
            else: O[k]=[T[k],s+(e-s)*(k-b1)/(b2-b1),s+(e-s)*(k-b1+1)/(b2-b1)]
    json.dump(O,open(v+'_w.json','w'),ensure_ascii=False)
    print(' '.join(f'{x[0]}@{x[1]:.1f}' for x in O),flush=True)
