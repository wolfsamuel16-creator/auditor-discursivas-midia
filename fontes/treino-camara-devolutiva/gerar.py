# ARTE ANTIGA (navy). Desde 22/12/2026 use fontes/identidade (GUIA.md, série "treino"); a versão nova deste carrossel está em fontes/identidade/exemplo_fila_2026-12-22.py. NÃO rode este arquivo: ele sobrescreve os posts.
# Carrossel e story "Veja como é a correção" · Treino Câmara (19/12/2026). Uso: python3 gerar.py (grava em posts/)
# Conteúdo: devolutiva de exemplo do site (docs/camara/amostra), aluno fictício. Serve para feed e anúncio (CTA "Mande").
import re, pathlib, base64
from playwright.sync_api import sync_playwright
A=pathlib.Path(__file__).resolve().parent; R=A.parents[1]
src=(R/'fontes/treino-camara-carrosseis/carrossel-camara-anuncio-147-render.html').read_text(encoding='utf-8')
css=src[src.find('<style>')+7:src.find('</style>')]
css=css.replace('file:///home/claude/carrossel/fonts/',(R/'fontes/rodadas-discursiva/fonts').as_uri()+'/')
foto=base64.b64encode((R/'docs/foto.jpg').read_bytes()).decode()
css+="""
.nota{display:flex;align-items:baseline;margin-top:34px;font-family:Poppins;font-weight:900;color:var(--lar)}
.nota .g{font-size:290px;line-height:.95;letter-spacing:-10px}.nota .p{font-size:84px;margin-left:24px;color:#fff}
.folha{background:#fff;border:2px solid var(--fil);border-radius:16px;margin-top:40px;padding:14px 0}
.px{font-size:42px;line-height:1.6;padding:26px 38px 10px;color:var(--tx)}.px mark{background:#FBDDD4;color:inherit;padding:4px 0}
.tag{font:700 22px Poppins;letter-spacing:2px;color:var(--lar);padding:14px 38px 24px}
.vs{margin-top:26px;border-radius:16px;padding:32px 38px;font-size:39px;line-height:1.45}
.vs .l{font:800 22px Poppins;letter-spacing:4px;display:block;margin-bottom:10px;color:var(--lar)}
.vs.a{background:#fff;border:2px solid var(--fil);color:var(--tx)}.vs.b{background:var(--navy);color:#DCE2EA}.vs.b b{color:#fff;background:rgba(240,78,35,.55);padding:0 6px;border-radius:5px}
.story .marca{font-size:28px}
"""
top=lambda n:f'<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">0{n} / 05</span></div>'
rod='<div class="rod"><span>treino de discursiva · câmara</span><b>→</b></div>'
S=[f'''<div class="slide dark">{top(1)}<div class="corpo"><div class="eb2">CÂMARA DOS DEPUTADOS · CEBRASPE · PROVA 17/01</div>
<div class="nota"><span class="g">7,31</span><span class="p">de 15</span></div>
<div class="h1" style="font-size:84px;margin-top:40px">O que derrubou<br><span>esta nota?</span></div>
<div class="sub" style="margin-top:34px;font-size:40px">Abri uma correção do <b>Treino de Discursiva</b> para você ver por dentro.</div></div>
<div class="cta" style="background:none;padding:0"><div class="b" style="color:#AEB7C2">Exemplo de demonstração, com aluno fictício e nota estimada.</div></div>
<div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div></div>''',
f'''<div class="slide">{top(2)}<div class="corpo"><div class="eb">O texto do aluno</div><div class="h2" style="margin-top:18px">Parece certo.<br><span>Mas custou ponto.</span></div>
<div class="folha"><div class="px">Os deputados são invioláveis civil e penalmente por suas opiniões, <mark>palavras e votos, conforme a Constituição. Essa imunidade protege o parlamentar em qualquer lugar, inclusive em entrevistas. Assim, o deputado não pode ser responsabilizado pela ofensa ao empresário.</mark></div><div class="tag">LINHAS 2 A 4 · TRECHO QUE CUSTOU PONTO</div></div>
<div class="dica" style="font-size:36px">A correção marca <b>o trecho exato</b> em que o ponto foi embora. Aqui, faltou o nexo entre a fala e o mandato, e isso inverteu a conclusão do caso.</div></div>{rod}</div>''',
f'''<div class="slide">{top(3)}<div class="corpo"><div class="eb">O mesmo parágrafo, reescrito</div><div class="h2" style="margin-top:18px">Você vê <span>como<br>deveria ficar</span></div>
<div class="vs a" style="margin-top:36px"><span class="l" style="color:#6B737C">COMO ELE ESCREVEU</span>“Essa imunidade protege o parlamentar em qualquer lugar, inclusive em entrevistas.”</div>
<div class="vs b"><span class="l">COMO FICA</span>Os Deputados são invioláveis, civil e penalmente, por quaisquer de suas opiniões, palavras e votos <b>(CF, art. 53, caput)</b>. Fora do recinto parlamentar, porém, o STF exige <b>nexo entre a manifestação e o exercício do mandato</b>. No caso, a ofensa ao empresário, sem relação com a atividade parlamentar, <b>não está coberta</b> pela imunidade.</div></div>{rod}</div>''',
f'''<div class="slide">{top(4)}<div class="corpo"><div class="eb">Em cada tema do treino</div><div class="h2" style="margin-top:18px">O que você recebe<br><span>em até 2 horas</span></div>
<div class="ck"><div class="c"><span>✓</span><div><b>Nota estimada</b> em cada quesito, no formato do espelho</div></div>
<div class="c"><span>✓</span><div><b>Seu texto marcado</b>, linha por linha, com os erros de língua</div></div>
<div class="c"><span>✓</span><div><b>Parágrafo reescrito</b>, a partir das suas ideias</div></div>
<div class="c"><span>✓</span><div><b>Correção da reescrita</b>, comparada com a 1ª versão</div></div></div>
<div class="bonus"><b>São 10 temas:</b> 7 questões de 20 linhas e 3 pareceres de 50. Você escreve à mão e manda a foto.</div>
<div class="dica" style="font-size:27px;color:#6B737C">Correção por IA, com a supervisão do Samuel.</div></div>{rod}</div>''',
f'''<div class="slide dark">{top(5)}<div class="corpo"><div class="eb">Teste com o seu texto</div><div class="h1" style="margin-top:22px;font-size:100px">A 1ª correção<br>é <span>grátis</span></div>
<div class="sub" style="margin-top:34px;font-size:38px">Escreva uma questão de 20 linhas e veja <b>onde você perde ponto</b> antes da prova de 17/01.</div>
<div class="autor" style="margin-top:64px"><div class="foto" style="background-image:url(data:image/jpeg;base64,{foto})"></div><div><div class="n">Samuel Wolf</div><ul style="font-size:28px"><li>Engenheiro pelo ITA</li><li>Auditor de Controle Externo do TCE-RJ</li><li>Nomeado Auditor Fiscal da SEFAZ-RS<br>e da SEFIN Manaus</li></ul></div></div></div>
<div class="cta"><div class="a">Mande <b>CAMARA</b> no direct</div><div class="b">e eu te envio a aula e o link da correção grátis.</div></div>
<div class="rod"><span>@auditor_discursivas</span><b>salve e compartilhe</b></div></div>''']
ST='''<div class="story"><div class="st-in" style="gap:0"><div class="marca">AUDITOR DISCURSIVAS</div><div style="margin-top:50px"><div class="eb2">CÂMARA DOS DEPUTADOS · PROVA 17/01</div></div>
<div class="nota"><span class="g">7,31</span><span class="p">de 15</span></div><div class="h1" style="margin-top:36px">O que derrubou<br><span>esta nota?</span></div>
<div class="sub" style="margin-top:40px;font-size:42px;color:#DCE2EA">Abri uma correção do Treino de Discursiva no post novo: a linha que custou ponto e o parágrafo reescrito.</div>
<div style="margin-top:60px;background:var(--lar);border-radius:20px;padding:36px 40px;color:#fff;font:800 46px/1.3 Poppins">1ª correção grátis<div style="font:400 36px/1.4 Lato;margin-top:8px">Mande <b>CAMARA</b> no direct</div></div>
<div style="font-size:28px;color:#AEB7C2;margin-top:34px">Exemplo com aluno fictício e nota estimada.</div></div></div>'''
pg=lambda b:f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{css}</style></head><body>{b}</body></html>'
c=R/'posts/2026-12-23-carrossel-treino-camara-devolutiva'; s=R/'posts/2026-12-23-story-carrossel-treino-camara-devolutiva'
for d in(c,s): d.mkdir(parents=True,exist_ok=True)
tmp=A/'_tmp.html'
with sync_playwright() as p:
    b=p.chromium.launch(); q=b.new_page(viewport={'width':1200,'height':2000})
    for body,sel,d in((''.join(S),'.slide',c),(ST,'.story',s)):
        tmp.write_text(pg(body),encoding='utf-8'); q.goto(tmp.as_uri()); q.evaluate('document.fonts.ready'); q.wait_for_timeout(400)
        for i,e in enumerate(q.query_selector_all(sel),1): e.screenshot(path=str(d/f'slide_0{i}.png'))
        print(q.evaluate('''()=>[...document.querySelectorAll('.slide')].map(s=>{const c=s.querySelector('.corpo').getBoundingClientRect(),r=s.getBoundingClientRect(),t=s.querySelector('.cta');return [c.bottom-r.top, t?t.getBoundingClientRect().top-r.top:1260]})'''))
    b.close()
tmp.unlink()
