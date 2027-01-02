"""python3 gerar.py [nº ...] → posts/<data>-pratica-NN-<slug>/ (slides + story + legenda.txt)"""
import sys; from conteudo import P; from base import *
so=[int(x) for x in sys.argv[1:]]
for p in P:
    if so and p['num'] not in so: continue
    d=RAIZ/'posts'/f"{p['data'][:10]}-pratica-{p['num']:02d}-{p['slug']}"
    print(p['num'],end=' '); render(p['slides'],d)
    cta='Aula gratuita de discursiva para a área de controle, com uma correção grátis: mande CONTROLE no direct.' if 'Mande CONTROLE' in p['slides'][-1] else 'Aulas gratuitas de discursiva, por concurso: link na bio.'
    (d/'legenda.txt').write_text(p['legenda'].replace('&nbsp;',' ')+'\n\n💾 Salve para o próximo treino e mande para quem vai fazer discursiva.\n\n'+cta+'\n\n'+p['tags'],encoding='utf-8')
