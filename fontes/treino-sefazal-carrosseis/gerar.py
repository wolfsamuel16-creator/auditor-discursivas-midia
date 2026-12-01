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
.ofer{display:flex;align-items:center;gap:22px;margin-top:40px}
.of{background:var(--lar);border-radius:22px;padding:22px 30px;min-width:340px}
.of .n{font-family:'Poppins';font-weight:900;font-size:150px;line-height:.95;color:#fff}
.of .l{font-family:'Poppins';font-weight:700;font-size:34px;line-height:1.15;color:#fff}
.of.sm{min-width:0;padding:14px 26px}.of.sm .n{font-size:84px}.of.sm .l{font-size:28px}
.mais{font-family:'Poppins';font-weight:900;font-size:90px;color:var(--lar)}
.ck{margin-top:40px;display:flex;flex-direction:column;gap:20px}
.ck .c{display:flex;gap:24px;align-items:flex-start;background:#fff;border:2px solid var(--fil);border-radius:16px;padding:24px 28px;font-size:34px;line-height:1.3;color:var(--tx)}
.ck .c b{color:var(--navy);font-family:'Poppins'}
.ck .c span{min-width:52px;height:52px;border-radius:50%;background:var(--lar);color:#fff;font-weight:900;font-size:32px;display:flex;align-items:center;justify-content:center}
.ck.dk .c{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.14);color:#DCE2EA}.ck.dk .c b{color:#fff}
.preco2{display:flex;align-items:center;gap:30px;margin-top:40px;background:#fff;border-radius:20px;padding:26px 34px}
.preco2 .p{font-family:'Poppins';font-weight:900;font-size:96px;color:var(--lar);line-height:1}
.preco2 .t{font-family:'Poppins';font-weight:800;font-size:36px;color:var(--navy);line-height:1.25}.preco2 small{display:block;font-family:'Lato';font-weight:400;font-size:24px;color:#6B737C;margin-top:6px}
.preco2 ~ .autor .foto{width:170px;height:170px}
.eb2{display:inline-block;border:3px solid var(--lar);color:#fff;font-family:'Poppins';font-weight:700;font-size:26px;letter-spacing:4px;padding:10px 20px;border-radius:12px}
"""


def top(n, t=5):
    return f'<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">{n:02d} / {t:02d}</span></div>'


CTA = '<div class="cta"><div class="a">Mande <b>SEFAZ ALAGOAS</b> no direct 👇</div><div class="b">e comece pela correção grátis.</div></div>'
ROD = '<div class="rod"><span>treino de discursiva · SEFAZ ALAGOAS</span><b>→</b></div>'
AUTOR = f'''<div class="slide dark" data-n="05">{top(5)}
 <div class="corpo">
  <div class="eb">Comece pela correção grátis</div>
  <div class="h2" style="margin-top:18px">Mande <span>SEFAZ ALAGOAS</span><br>no direct</div>
  <div class="autor"><div class="foto">SW</div>
   <div><div class="n">Samuel Wolf</div><div class="r">Discursivas para concursos</div>
   <ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul></div></div>
  <div class="sub" style="margin-top:40px">Correção por IA com a minha supervisão, treinada com <b>centenas de provas e recursos</b> que eu já analisei. A nota é estimada: serve para você ver onde está perdendo ponto antes da prova.</div>
 </div>
 <div class="cta"><div class="a">Mande <b>SEFAZ ALAGOAS</b> 👇</div><div class="b">Pré-estreia: R$ 67 só até 09/12 (depois, R$ 147).</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>salve e compartilhe</b></div>
</div>'''

A = f'''
<div class="slide dark" data-n="01">{top(1)}
 <div class="corpo" style="top:150px">
  <div class="eb2">AUDITOR FISCAL · CEBRASPE · PROVA 10/01</div>
  <div class="h2" style="margin-top:34px;color:#fff;font-size:58px">Treino de Discursiva</div>
  <div class="h1" style="margin-top:4px;font-size:128px;line-height:.95"><span>SEFAZ<br>ALAGOAS</span></div>
  <div class="ofer">
   <div class="of"><div class="n">10</div><div class="l">temas inéditos</div></div>
   <div class="mais">+</div>
   <div class="of"><div class="n">10</div><div class="l">correções do<br>seu texto</div></div>
  </div>
  <div class="sub" style="margin-top:24px">Correção em até 2 horas, <b>por R$ 67</b> na semana de lançamento, até 09/12.</div>
 </div>
 <div class="cta"><div class="a">1ª correção <b>GRÁTIS</b> 👇</div><div class="b">Mande SEFAZ ALAGOAS no direct.</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div>
</div>

<div class="slide" data-n="02">{top(2)}
 <div class="corpo">
  <div class="eb">Treino de Discursiva SEFAZ Alagoas</div>
  <div class="h2" style="margin-top:18px">O que você recebe<br>por <span>R$ 67</span></div>
  <div class="ck">
   <div class="c"><span>✓</span><div><b>10 temas inéditos</b> da SEFAZ-AL, no padrão Cebraspe</div></div>
   <div class="c"><span>✓</span><div><b>10 correções</b> do seu texto, entregues em até 2 horas</div></div>
   <div class="c"><span>✓</span><div><b>Reescrita corrigida</b> de cada tema, para ver o que melhorou</div></div>
   <div class="c"><span>✓</span><div><b>Aula de método:</b> como fazer a discursiva da SEFAZ-AL</div></div>
   <div class="c"><span>✓</span><div><b>Padrão de resposta</b> e proposta de solução de cada tema</div></div>
  </div>
  <div class="dica">Pré-estreia só até 09/12. Depois, <b>R$ 147</b>.</div>
 </div>
 {ROD}
</div>

<div class="slide" data-n="03">{top(3)}
 <div class="corpo">
  <div class="eb">Como funciona</div>
  <div class="h2" style="margin-top:18px">3 passos, <span>tema por tema</span></div>
  <div class="cal">
   <div class="cl"><div class="d">01</div><div class="t"><b>Escreva à mão</b> o tema, na folha de 30 linhas</div></div>
   <div class="cl"><div class="d">02</div><div class="t"><b>Tire a foto</b> e envie pelo formulário</div></div>
   <div class="cl on"><div class="d">03</div><div class="t"><b>Receba a correção</b> no e-mail, em até 2 horas</div></div>
  </div>
  <div class="dica">Repita com os <b>10 temas</b> até a prova da SEFAZ-AL, em 10/01. Correção por IA com supervisão do Samuel.</div>
 </div>
 {ROD}
</div>

<div class="slide" data-n="04">{top(4)}
 <div class="corpo">
  <div class="eb">Em cada correção</div>
  <div class="h2" style="margin-top:18px">Sua nota por quesito,<br>como na <span>vista de prova</span></div>
  <div class="shot" style="margin-top:34px"><img src="IMG:espelho"></div>
  <div class="shot" style="margin-top:18px"><img src="IMG:nota"></div>
  <div class="cap">Exemplo de correção (texto de teste). A nota é estimada: mostra onde você está perdendo ponto.</div>
 </div>
 {ROD}
</div>

<div class="slide dark" data-n="05">{top(5)}
 <div class="corpo">
  <div class="eb">Teste antes de comprar</div>
  <div class="h2" style="margin-top:18px">A 1ª correção<br>é <span>grátis</span></div>
  <div class="preco2"><div class="p">R$ 67</div><div class="t">Treino SEFAZ Alagoas<br>10 temas + 10 correções<br><small>pré-estreia até 09/12 · depois R$ 147 · Pix ou cartão</small></div></div>
  <div class="autor" style="margin-top:44px"><div class="foto">SW</div>
   <div><div class="n">Samuel Wolf</div>
   <ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul></div></div>
 </div>
 <div class="cta"><div class="a">Mande <b>SEFAZ ALAGOAS</b> 👇</div><div class="b">no direct, e eu te explico como começar.</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>salve e compartilhe</b></div>
</div>'''

B = f'''
<div class="slide dark" data-n="01">{top(1)}
 <div class="corpo" style="top:170px">
  <div class="selo">VAI FAZER SEFAZ ALAGOAS?<small>DISCURSIVA EM 10/01 · CEBRASPE</small></div>
  <div class="h1" style="margin-top:52px;font-size:100px">Quem treina<br>sem correção,<br><span>treina o erro</span></div>
  <div class="sub" style="margin-top:30px">Você escreve 30 linhas, acha que foi bem e leva <b>o mesmo deslize</b> para as quatro questões da prova.</div>
  <div class="ofer" style="margin-top:34px"><div class="of sm"><div class="n">10</div><div class="l">temas</div></div><div class="mais">+</div><div class="of sm"><div class="n">10</div><div class="l">correções</div></div><div class="sub" style="color:#fff;font-family:Poppins;font-weight:800;font-size:34px;line-height:1.2">Treino de<br>Discursiva<br><span style="color:#F04E23">SEFAZ-AL</span></div></div>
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
  <div class="eb">Treino de Discursiva</div>
  <div class="h2" style="margin-top:18px"><span>SEFAZ Alagoas</span><br>por R$ 67</div>
  <div class="ck dk">
   <div class="c"><span>✓</span><div><b>10 temas inéditos</b> da SEFAZ-AL, padrão Cebraspe</div></div>
   <div class="c"><span>✓</span><div><b>10 correções</b> do seu texto, em até 2 horas</div></div>
   <div class="c"><span>✓</span><div><b>Reescrita corrigida</b> de cada tema</div></div>
   <div class="c"><span>✓</span><div><b>Aula de método</b>, padrão de resposta e proposta de solução</div></div>
  </div>
 </div>
 <div class="cta preco"><div class="a">1ª correção <b>grátis</b></div><div class="b">Pré-estreia até 09/12 (depois, R$ 147) · Pix ou cartão</div></div>
 {ROD}
</div>
{AUTOR}'''


def page(title, body):
    return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>' + title + '</title><style>' + css + '</style></head><body>' + body + '</body></html>'


open('carrossel-A.html', 'w', encoding='utf-8').write(page('Treino SEFAZ-AL · carrossel A (oferta)', A))
open('carrossel-B.html', 'w', encoding='utf-8').write(page('Treino SEFAZ-AL · carrossel B (dor)', B))
