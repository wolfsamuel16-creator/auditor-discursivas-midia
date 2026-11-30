import re
src = open('/home/claude/auditor-discursivas-midia/fontes/rodadas-discursiva/carrossel/controle-1.html', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
css += """
.shot{background:#fff;border-radius:16px;border:2px solid var(--fil);box-shadow:0 16px 36px rgba(42,53,68,.18);overflow:hidden}
.shot img{display:block;width:100%}
.cap{font-size:25px;line-height:1.4;color:#6B737C;margin-top:16px}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:34px}
.chip{border:3px solid var(--lar);color:#fff;font-family:'Poppins';font-weight:700;font-size:28px;padding:10px 22px;border-radius:40px}
.dark .cl{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14)}.dark .cl .t{color:#DCE2EA}.dark .cl .t b{color:#fff}
.preco .a s{opacity:.75;font-weight:600}
.eb2{display:inline-block;border:3px solid var(--lar);color:#fff;font-family:'Poppins';font-weight:700;font-size:26px;letter-spacing:4px;padding:10px 20px;border-radius:12px}
"""


def top(n, t=5):
    return f'<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">{n:02d} / {t:02d}</span></div>'


CTA = '<div class="cta"><div class="a">Mande <b>SEFAZ ALAGOAS</b> no direct 👇</div><div class="b">e comece pela correção grátis.</div></div>'
ROD = '<div class="rod"><span>treino de discursiva · SEFAZ-AL</span><b>→</b></div>'
AUTOR = f'''<div class="slide dark" data-n="05">{top(5)}
 <div class="corpo">
  <div class="eb">Comece pela correção grátis</div>
  <div class="h2" style="margin-top:18px">Mande <span>SEFAZ ALAGOAS</span><br>no direct</div>
  <div class="autor"><div class="foto">SW</div>
   <div><div class="n">Samuel Wolf</div><div class="r">Discursivas para concursos</div>
   <ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul></div></div>
  <div class="sub" style="margin-top:40px">Correção por IA com a minha supervisão, treinada com <b>centenas de provas e recursos</b> que eu já analisei. A nota é estimada: serve para você ver onde está perdendo ponto antes da prova.</div>
 </div>
 <div class="cta"><div class="a">Mande <b>SEFAZ ALAGOAS</b> 👇</div><div class="b">Pré-venda: pacote por R$ 67 até 13/12 (depois, R$ 97).</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>salve e compartilhe</b></div>
</div>'''

A = f'''
<div class="slide dark" data-n="01">{top(1)}
 <div class="corpo" style="top:160px">
  <div class="selo">1ª CORREÇÃO GRÁTIS<small>SEFAZ-AL 2026 · CEBRASPE</small></div>
  <div class="h1" style="margin-top:56px">Sua discursiva<br>corrigida em<br><span>até 2 horas</span></div>
  <div class="sub" style="margin-top:26px">Você escreve à mão, manda a foto e recebe a correção <b>no formato do Cebraspe</b>.</div>
  <div class="chips"><span class="chip">10 temas inéditos</span><span class="chip">10 correções</span><span class="chip">nota por quesito</span></div>
 </div>
 {CTA}
 <div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div>
</div>

<div class="slide" data-n="02">{top(2)}
 <div class="corpo">
  <div class="eb">Como funciona</div>
  <div class="h2" style="margin-top:18px">4 passos até a sua<br><span>correção</span></div>
  <div class="cal">
   <div class="cl"><div class="d">01</div><div class="t"><b>Escreva à mão</b>, em 60 minutos, na folha de 30 linhas</div></div>
   <div class="cl"><div class="d">02</div><div class="t"><b>Tire a foto</b> e envie pelo formulário</div></div>
   <div class="cl on"><div class="d">03</div><div class="t"><b>Receba no e-mail</b>, em até 2 horas, a devolutiva em PDF</div></div>
   <div class="cl"><div class="d">04</div><div class="t"><b>Reescreva</b> o mesmo tema e veja o que melhorou</div></div>
  </div>
  <div class="dica">Correção por IA com <b>supervisão do Samuel</b>, treinada com centenas de provas e recursos que ele já analisou.</div>
 </div>
 {ROD}
</div>

<div class="slide" data-n="03">{top(3)}
 <div class="corpo">
  <div class="eb">Exemplo real de devolutiva</div>
  <div class="h2" style="margin-top:18px">Sua nota no formato<br>da <span>vista de prova</span></div>
  <div class="shot" style="margin-top:34px"><img src="IMG:espelho"></div>
  <div class="shot" style="margin-top:18px"><img src="IMG:nota"></div>
  <div class="cap">Espelho de uma correção de teste: nota estimada por quesito, erros de língua por linha e desconto calculado como no Cebraspe.</div>
 </div>
 {ROD}
</div>

<div class="slide dark" data-n="04">{top(4)}
 <div class="corpo">
  <div class="eb">O pacote completo</div>
  <div class="h2" style="margin-top:18px">Tudo para treinar até<br>a prova de <span>10/01</span></div>
  <div class="itens">
   <div class="it"><div class="k">1</div><div class="t"><b>Aula de método:</b> roteiro em 5 passos, o parágrafo que pontua e os 7 erros que custam a vaga</div></div>
   <div class="it"><div class="k">2</div><div class="t"><b>10 temas inéditos</b> padrão Cebraspe: finanças públicas, reforma tributária, auditoria fiscal e ciência de dados</div></div>
   <div class="it"><div class="k">3</div><div class="t"><b>10 correções e 10 reescritas</b>, devolutiva em até 2 horas</div></div>
   <div class="it"><div class="k">4</div><div class="t"><b>Padrão de resposta, aula do tema</b> e proposta de solução em cada correção</div></div>
  </div>
 </div>
 <div class="cta preco"><div class="a">De <s>R$ 97</s> por <b>R$ 67</b></div><div class="b">Pré-venda até 13/12 · Pix ou cartão · 1ª correção grátis</div></div>
 {ROD}
</div>
{AUTOR}'''

B = f'''
<div class="slide dark" data-n="01">{top(1)}
 <div class="corpo" style="top:170px">
  <div class="eb2">SEFAZ-AL · DISCURSIVA EM 10/01</div>
  <div class="h1" style="margin-top:56px;font-size:104px">Quem treina<br>sem correção,<br><span>treina o erro</span></div>
  <div class="sub" style="margin-top:30px">Você escreve 30 linhas, acha que foi bem e leva <b>o mesmo deslize</b> para as quatro questões da prova.</div>
 </div>
 <div class="cta"><div class="a">Arraste e veja uma <b>correção</b> 👉</div><div class="b">Mande SEFAZ ALAGOAS no direct: a 1ª é grátis.</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div>
</div>

<div class="slide" data-n="02">{top(2)}
 <div class="corpo">
  <div class="eb">O que o corretor enxerga</div>
  <div class="h2" style="margin-top:18px">Cada trecho que <span>custou<br>ponto</span>, marcado na linha</div>
  <div class="shot" style="margin-top:34px"><img src="IMG:texto"></div>
  <div class="cap">Correção de teste. Em destaque, o trecho que custou ponto de conteúdo; o ponto vermelho na margem marca erro de língua.</div>
 </div>
 {ROD}
</div>

<div class="slide" data-n="03">{top(3)}
 <div class="corpo">
  <div class="eb">E como consertar</div>
  <div class="h2" style="margin-top:18px">Por que perdeu ponto<br>e <span>como escrever</span></div>
  <div class="shot" style="margin-top:34px"><img src="IMG:orient"></div>
  <div class="cap">Para cada trecho: o motivo do desconto, o quesito do padrão e a redação certa.</div>
 </div>
 {ROD}
</div>

<div class="slide dark" data-n="04">{top(4)}
 <div class="corpo">
  <div class="eb">Treino de Discursiva SEFAZ-AL</div>
  <div class="h2" style="margin-top:18px">Escreva, receba a<br>correção, <span>reescreva</span></div>
  <div class="cal">
   <div class="cl"><div class="d">10/01</div><div class="t"><b>Discursiva da SEFAZ-AL</b> · Auditor Fiscal, Cebraspe</div></div>
   <div class="cl"><div class="d">4 × 30</div><div class="t"><b>quatro questões</b> de até 30 linhas, 10 pontos cada</div></div>
   <div class="cl on"><div class="d">10</div><div class="t"><b>temas inéditos</b> no treino, cada um com correção e reescrita</div></div>
   <div class="cl"><div class="d">2 h</div><div class="t"><b>prazo da devolutiva</b>, com nota estimada por quesito</div></div>
  </div>
 </div>
 <div class="cta preco"><div class="a">1ª correção <b>grátis</b></div><div class="b">Pacote completo por R$ 67 até 13/12 (depois, R$ 97).</div></div>
 {ROD}
</div>
{AUTOR}'''


def page(title, body):
    return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>' + title + '</title><style>' + css + '</style></head><body>' + body + '</body></html>'


open('carrossel-A.html', 'w', encoding='utf-8').write(page('Treino SEFAZ-AL · carrossel A (oferta)', A))
open('carrossel-B.html', 'w', encoding='utf-8').write(page('Treino SEFAZ-AL · carrossel B (dor)', B))
