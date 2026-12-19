# Carrossel do anúncio Aula Câmara v2 (19/12/2026): aula curta nova (9 p., 1 questão com correção grátis). Uso: python3 gerar.py
# Fatos: docs/aulas/camara.pdf (Edital n.º 1, de 2/10/2026). Base visual: fontes/aula-tjpb/carrossel-tjpb-anuncio.html
import pathlib, base64
from playwright.sync_api import sync_playwright
A=pathlib.Path(__file__).resolve().parent; R=A.parents[1]
h=(R/'fontes/aula-tjpb/carrossel-tjpb-anuncio.html').read_text(encoding='utf-8')
css=h[h.find('<style>')+7:h.find('</style>')]
src=(R/'fontes/treino-camara-carrosseis/carrossel-camara-anuncio-147-render.html').read_text(encoding='utf-8')
import re
ff=''.join(re.findall(r'@font-face\s*\{[^}]*\}',src)).replace('file:///home/claude/carrossel/fonts/',(R/'fontes/rodadas-discursiva/fonts').as_uri()+'/')
foto=base64.b64encode((R/'docs/foto.jpg').read_bytes()).decode()
top=lambda n:f'<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">0{n} / 05</span></div>'
rod='<div class="rod"><span>aula grátis · CAMARA no direct</span><b>→</b></div>'
cta='<div class="cta"><div class="a">Mande <b>CAMARA</b> no direct 👇</div><div class="b">e eu te envio o PDF na hora.</div></div>'
it=lambda n,t:f'<div class="it"><div class="k">{n}</div><div class="t">{t}</div></div>'
cl=lambda d,t,o='':f'<div class="cl {o}"><div class="d" style="min-width:170px">{d}</div><div class="t">{t}</div></div>'
S=[f'''<div class="slide dark">{top(1)}<div class="corpo" style="top:160px"><div class="selo">AULA GRATUITA · PDF<small>CÂMARA · CEBRASPE · PROVA 17/01</small></div>
<div class="h1" style="margin-top:56px">Discursiva da<br><span>Câmara</span></div>
<div class="sub" style="margin-top:24px">Analista Legislativo: <b>como o Cebraspe corrige a P3</b> e uma questão inédita para você resolver.</div>
<div class="temas"><div class="tema"><b>1 QUESTÃO · CORREÇÃO GRÁTIS</b>Escreva à mão e receba a correção em até 2 horas</div></div></div>{cta}
<div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div></div>''',
f'''<div class="slide">{top(2)}<div class="corpo"><div class="eb">Raio-X da P3</div><div class="h2" style="margin-top:18px">60 pontos,<br>e a régua é <span>nota 30</span></div>
<div class="cal">{cl('2 × 20','<b>Questões de 20 linhas</b>, 15 pontos cada (cargos 1 a 5, 10 e 11)','on')}{cl('1 × 50','<b>Peça técnica de 50 linhas</b>, 30 pontos (mesmos cargos)')}{cl('3 × 30','<b>Engenharias</b> (cargos 6 a 9): três questões de 30 linhas')}</div>
<div class="dica">Os erros de língua descontam pelas linhas escritas: <b>texto curto paga mais caro</b>.</div>
<div class="dica" style="font-size:23px;color:#6B737C">Fonte: Edital n.º 1 da Câmara dos Deputados – Analista Legislativo, de 2/10/2026.</div></div>{rod}</div>''',
f'''<div class="slide dark">{top(3)}<div class="corpo"><div class="eb">O que tem no PDF</div><div class="h2" style="margin-top:18px">Aula + questão <span>com correção</span></div><div class="itens">
{it(1,'<b>A prova em resumo:</b> formato, pontos e nota mínima')}{it(2,'<b>O método</b> do parágrafo, em uma página')}{it(3,'<b>O tema:</b> iniciativa popular de leis')}{it(4,'<b>Questão inédita</b> no formato do Cebraspe, com folha de 20 linhas')}{it(5,'<b>Correção grátis</b> com nota estimada, em até 2 horas')}</div>
<div class="sub" style="margin-top:44px;font-size:27px;color:#AEB7C2">Correção por IA, com a supervisão do Samuel.</div></div>{rod}</div>''',
f'''<div class="slide">{top(4)}<div class="corpo"><div class="eb">Prévia da aula · salve</div><div class="h2" style="margin-top:18px">A primeira frase<br><span>já responde</span></div>
<div class="cmp bad"><span class="l">NÃO PONTUA</span>“A participação popular é um dos pilares da democracia.”<br>Gasta linha e não responde.</div>
<div class="cmp good"><span class="l">PONTUA</span>“O projeto de lei complementar não foi aprovado: exige maioria absoluta, 257 votos, e teve 200.”<br>Resposta, regra e conta.</div>
<div class="dica">Um parágrafo por item, na ordem do comando. Em 20 linhas, <b>não cabe introdução</b>.</div></div>{rod}</div>''',
f'''<div class="slide dark">{top(5)}<div class="corpo"><div class="eb">Receba a aula no seu direct</div><div class="h2" style="margin-top:18px">Mande <span>CAMARA</span><br>no direct</div>
<div class="autor"><div class="foto" style="background-image:url(data:image/jpeg;base64,{foto})"></div><div><div class="n">Samuel Wolf</div><div class="r">Discursivas para concursos</div><ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul></div></div>
<div class="sub" style="margin-top:40px">Escreva uma questão e veja <b>onde você perde ponto</b> antes da prova de 17/01.</div></div>{cta}
<div class="rod"><span>@auditor_discursivas</span><b>aula gratuita</b></div></div>''']
d=R/'posts/2026-12-19-anuncio-aula-camara-v2'; d.mkdir(parents=True,exist_ok=True); tmp=A/'_tmp.html'
tmp.write_text(f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{ff}{css}</style></head><body>{"".join(S)}</body></html>',encoding='utf-8')
with sync_playwright() as p:
    b=p.chromium.launch(); q=b.new_page(viewport={'width':1200,'height':2000}); q.goto(tmp.as_uri()); q.evaluate('document.fonts.ready'); q.wait_for_timeout(500)
    for i,e in enumerate(q.query_selector_all('.slide'),1): e.screenshot(path=str(d/f'slide_0{i}.png'))
    b.close()
tmp.unlink()
