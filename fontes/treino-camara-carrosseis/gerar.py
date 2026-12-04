# Carrossel e story de lançamento do Treino de Discursiva Câmara dos Deputados (04/12/2026).
# Reaproveita o gerador do Treino PC-PE/PM-PE (mesmo visual) e troca os textos.
# Uso: python3 gerar.py  ->  carrossel-camara.html, story-camara.html
import re, pathlib, base64
AQUI = pathlib.Path(__file__).parent
PE = (AQUI.parent / 'treino-pe-carrosseis')
src = (PE / 'gerar.py').read_text(encoding='utf-8')
src = src.split("PC = dict(")[0].replace("AQUI = pathlib.Path(__file__).parent", "AQUI = pathlib.Path(%r)" % str(PE))
ns = {}; exec(src, ns)
img = lambda n: 'data:image/jpeg;base64,' + base64.b64encode((AQUI / 'img' / (n + '.jpg')).read_bytes()).decode()
C = dict(sigla='CÂMARA', palavra='CAMARA', eyebrow='ANALISTA LEGISLATIVO · CEBRASPE · PROVA 17/01',
         metodo='como o Cebraspe corrige a P3 (questão de 20 linhas e parecer de 50)',
         temas=' de Processo Legislativo e Regimentos: 7 questões e 3 pareceres',
         folha='na folha de 20 ou de 50 linhas',
         prova='Repita com os <b>10 temas</b> até a P3 da Câmara, em 17/01.',
         nota_titulo='Sua nota por quesito,<br>como na <span>vista de prova</span>',
         nota_imgs=f'<div class="shot" style="margin-top:34px"><img src="{img("cam_espelho")}"></div><div class="shot" style="margin-top:18px"><img src="{img("cam_nota")}"></div>',
         texto_img='cam_texto')
ns['img'] = img
h = ns['carrossel'](C)
for a, b in [('Treino de Redação</div>', 'Treino de Discursiva</div>'),
             ('font-size:150px;line-height:.95"><span>CÂMARA</span>', 'font-size:128px;line-height:.95"><span>CÂMARA</span>'),
             ('Pré-estreia: <b>R$ 67 de 10 a 16/12</b>.', 'Pré-estreia: <b>R$ 67 até 11/12</b>.'),
             ('Treino de Redação CÂMARA', 'Treino de Discursiva da Câmara'),
             ('R$ 50 de desconto no recurso da redação da CÂMARA, se a nota vier baixa.', 'R$ 50 de desconto no recurso da discursiva da Câmara, se a nota vier baixa.'),
             ('Pré-estreia de 10 a 16/12. Depois, <b>R$ 147</b>.', 'Pré-estreia até 11/12. Depois, <b>R$ 147</b>.'),
             ('<b>Escreva à mão</b> a redação,', '<b>Escreva à mão</b> a questão ou o parecer,'),
             ('Treino CÂMARA<br>', 'Treino Câmara<br>'),
             ('pré-estreia de 10 a 16/12 · depois R$ 147', 'pré-estreia até 11/12 · depois R$ 147'),
             ('treino de redação · CÂMARA', 'treino de discursiva · câmara')]:
    n = h.count(a); assert n >= 1, a; h = h.replace(a, b)
assert '10 a 16' not in h and 'redação' not in h.lower().replace('registro e redação', ''), 'sobra'
page = lambda t, b: '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>' + t + '</title><style>' + ns['css'] + '</style></head><body>' + b + '</body></html>'
(AQUI / 'carrossel-camara.html').write_text(page('Treino Câmara · carrossel de lançamento', h), encoding='utf-8')
print('ok carrossel')
