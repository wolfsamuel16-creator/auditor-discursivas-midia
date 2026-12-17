# Carrosséis de anúncio da aula gratuita PE nova (15/12: mini-aula + 1 tema com correção grátis + Treino).
# Visual igual ao do anúncio TRT-4 v2. Uso: python3 gerar.py -> carrossel-pcpe.html, carrossel-pmpe.html
import pathlib, re
AQUI = pathlib.Path(__file__).parent
base = (AQUI.parent / 'aula-trt4-v2-anuncio' / 'carrossel-trt4-v2-anuncio.html').read_text(encoding='utf-8')
head = base.split('<body>')[0].replace('<style>', '<style>'+"@font-face{font-family:'Lato';font-weight:400;src:url('../divulgacao-aulas-gratuitas/fonts/Lato-Regular.ttf')}@font-face{font-family:'Lato';font-weight:700;src:url('../divulgacao-aulas-gratuitas/fonts/Lato-Bold.ttf')}@font-face{font-family:'Lato';font-weight:900;src:url('../divulgacao-aulas-gratuitas/fonts/Lato-Black.ttf')}", 1) + '<body>\n'
TOPO = '<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">{n} / 05</span></div>'
ROD = '<div class="rod"><span>aula grátis · PERNAMBUCO no direct</span><b>→</b></div>'
CTA = '<div class="cta"><div class="a">Mande <b>PERNAMBUCO</b> no direct 👇</div><div class="b">e eu te envio o PDF na hora.</div></div>'

def carrossel(c):
    s = []
    s.append(f'''<div class="slide dark" data-n="01">{TOPO.format(n="01")}
 <div class="corpo" style="top:160px">
  <div class="selo">AULA GRATUITA · PDF<small>{c["selo"]}</small></div>
  <div class="h1" style="margin-top:56px">Redação da<br><span>{c["sigla"]}</span></div>
  <div class="sub" style="margin-top:24px">{c["capa_sub"]}</div>
  <div class="temas"><div class="tema"><b>1 TEMA · CORREÇÃO GRÁTIS</b>Escreva à mão e receba a correção em até 2 horas</div></div>
 </div>{CTA}<div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div></div>''')
    cal = ''.join(f'<div class="cl{" on" if i==0 else ""}"><div class="d">{d}</div><div class="t">{t}</div></div>' for i,(d,t) in enumerate(c["raio"]))
    s.append(f'''<div class="slide" data-n="02">{TOPO.format(n="02")}
 <div class="corpo"><div class="eb">Raio-X da redação</div>
  <div class="h2" style="margin-top:18px">{c["raio_tit"]}</div>
  <div class="cal">{cal}</div>
  <div class="dica">{c["raio_dica"]}</div></div>{ROD}</div>''')
    its = ''.join(f'<div class="it"><div class="k">{i+1}</div><div class="t">{t}</div></div>' for i,t in enumerate(c["itens"]))
    s.append(f'''<div class="slide dark" data-n="03">{TOPO.format(n="03")}
 <div class="corpo"><div class="eb">O que tem no PDF</div>
  <div class="h2" style="margin-top:18px">Aula + tema <span>com correção</span></div>
  <div class="itens">{its}</div></div>{ROD}</div>''')
    trs = ''.join(f'<div class="tr"><div class="s">{a}</div><div class="t">{b}</div></div>' for a,b in c["prev"])
    s.append(f'''<div class="slide" data-n="04">{TOPO.format(n="04")}
 <div class="corpo"><div class="eb">Prévia da aula · salve</div>
  <div class="h2" style="margin-top:18px">{c["prev_tit"]}</div>
  <div class="tri pp">{trs}</div>
  <div class="dica">{c["prev_dica"]}</div></div>{ROD}</div>''')
    s.append(f'''<div class="slide dark" data-n="05">{TOPO.format(n="05")}
 <div class="corpo"><div class="eb">Receba a aula no seu direct</div>
  <div class="h2" style="margin-top:18px">Mande <span>PERNAMBUCO</span><br>no direct</div>
  <div class="autor"><div class="foto" style="background-image:url('../../docs/foto.jpg')"></div>
   <div><div class="n">Samuel Wolf</div><div class="r">Discursivas para concursos</div>
   <ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul></div></div>
  <div class="sub" style="margin-top:40px">{c["fim"]}</div>
 </div>{CTA}<div class="rod"><span>@auditor_discursivas</span><b>aula gratuita</b></div></div>''')
    return head + '\n'.join(s) + '\n</body></html>'

PC = dict(sigla='PC-PE', selo='PC-PE · CEBRASPE · PROVA 07/03',
  capa_sub='Agente e Escrivão: <b>como o Cebraspe corrige</b> e uma mini-aula sobre <b>tráfico de pessoas</b>.',
  raio_tit='Até 30 linhas,<br>mínimo de <span>15 pontos</span>',
  raio=[('TEXTO','<b>Redação</b> sobre tema de segurança pública'),('30','<b>Até 30 linhas</b> na folha definitiva'),('30 · 15','<b>Vale 30 pontos</b>, mínimo 15 para não ser eliminado'),('0 a 3','<b>3 aspectos</b>, cada um com conceito de 0 a 3')],
  raio_dica='Prova em <b>07/03/2027</b> (Cebraspe). Ainda dá tempo de treinar.',
  itens=['<b>Como o Cebraspe corrige:</b> aspectos, conceitos e desconto por erro','<b>Mini-aula do tema:</b> tráfico de pessoas em seis ideias','<b>Como montar cada parágrafo</b>, do tópico frasal à conclusão','<b>Proposta inédita</b> com folha de 30 linhas','<b>Correção grátis</b> com nota estimada, em até 2 horas'],
  prev_tit='Quanto custa<br><span>um erro</span>',
  prev=[('28 linhas','Cada erro tira cerca de <b>0,2 ponto</b>'),('18 linhas','Cada erro tira cerca de <b>0,3 ponto</b>')],
  prev_dica='Nota = conteúdo − 6 × erros ÷ linhas. Escrever perto de <b>30 linhas</b> e revisar no fim vale nota.',
  fim='Mande para quem vai fazer a <b>PC-PE</b>. No mesmo PDF vem também a aula da PM-PE.')
PM = dict(sigla='PM-PE', selo='PM-PE · INSTITUTO AOCP · PROVA 21/02',
  capa_sub='Soldado e 2º Tenente: <b>como o Instituto AOCP corrige</b> e uma mini-aula sobre <b>abandono escolar</b>.',
  raio_tit='De 15 a 20 linhas,<br>e a régua é o <span>mínimo</span>',
  raio=[('TEXTO','<b>Dissertação</b> a partir de textos de apoio'),('15–20','<b>De 15 a 20 linhas</b>; o que passar não é lido'),('40 · 12','<b>Soldado:</b> 40 pontos, mínimo 12'),('30 · 9','<b>2º Tenente:</b> 30 pontos, mínimo 9')],
  raio_dica='Prova em <b>21/02/2027</b> (Instituto AOCP). Ainda dá tempo de treinar.',
  itens=['<b>Como o Instituto AOCP corrige:</b> os 4 critérios do edital','<b>Mini-aula do tema:</b> abandono escolar no ensino médio','<b>Como montar</b> introdução, desenvolvimento e proposta','<b>Proposta inédita</b> com folha de 20 linhas','<b>Correção grátis</b> com nota estimada, em até 2 horas'],
  prev_tit='Os <span>4 critérios</span><br>da nota',
  prev=[('SOLDADO','<b>Tema e argumentação</b> 10 · <b>coesão e coerência</b> 10 · <b>estrutura</b> 10 · <b>gramática</b> 10'),('2º TEN','<b>Tema e argumentação</b> 8 · <b>coesão e coerência</b> 8 · <b>estrutura</b> 7 · <b>gramática</b> 7')],
  prev_dica='A língua é só <b>um dos quatro critérios</b>. Entender o recorte do tema e montar bem os parágrafos pesa mais.',
  fim='Mande para quem vai fazer a <b>PM-PE</b>. No mesmo PDF vem também a aula da PC-PE.')
for nome, c in [('pcpe', PC), ('pmpe', PM)]:
    (AQUI / f'carrossel-{nome}.html').write_text(carrossel(c), encoding='utf-8'); print('ok', nome)
