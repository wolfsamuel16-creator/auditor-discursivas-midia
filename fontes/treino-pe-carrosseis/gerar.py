# Carrosséis de lançamento do Treino de Redação PC-PE e PM-PE (lançamento 10/12/2026).
# Mesmo visual dos carrosséis do Treino SEFAZ-AL (fontes/treino-sefazal-carrosseis).
# Uso: python3 gerar.py  ->  carrossel-pcpe.html, carrossel-pmpe.html (imagens embutidas)
import re, base64, pathlib
AQUI = pathlib.Path(__file__).parent
src = (AQUI.parent / 'rodadas-discursiva/carrossel/controle-1.html').read_text(encoding='utf-8')
css = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
css += (AQUI.parent / 'treino-sefazal-carrosseis/gerar.py').read_text(encoding='utf-8').split('css += """', 1)[1].split('"""', 1)[0]
css += """
.shot.alto img{max-height:760px;object-fit:cover;object-position:top}
.preco2 .p{white-space:nowrap}
.bonus{margin-top:30px;border:3px dashed var(--lar);border-radius:16px;padding:18px 26px;font-size:30px;line-height:1.35;color:var(--tx)}
.bonus b{color:var(--navy);font-family:'Poppins'}
"""
T = 6


def img(nome):
    return 'data:image/jpeg;base64,' + base64.b64encode((AQUI / 'img' / (nome + '.jpg')).read_bytes()).decode()


def top(n):
    return f'<div class="topo"><span class="marca">AUDITOR DISCURSIVAS</span><span class="cont">{n:02d} / {T:02d}</span></div>'


AUTOR_UL = '<ul><li>🎓 Engenheiro pelo ITA</li><li>🏛️ Auditor de Controle Externo do TCE-RJ</li><li>💼 Nomeado Auditor Fiscal da SEFAZ-RS e da SEFIN Manaus</li></ul>'


def carrossel(c):
    rod = f'<div class="rod"><span>treino de redação · {c["sigla"]}</span><b>→</b></div>'
    return f'''
<div class="slide dark" data-n="01">{top(1)}
 <div class="corpo" style="top:150px">
  <div class="eb2">{c["eyebrow"]}</div>
  <div class="h2" style="margin-top:34px;color:#fff;font-size:58px">Treino de Redação</div>
  <div class="h1" style="margin-top:4px;font-size:150px;line-height:.95"><span>{c["sigla"]}</span></div>
  <div class="ofer">
   <div class="of"><div class="n">10</div><div class="l">temas inéditos</div></div>
   <div class="mais">+</div>
   <div class="of"><div class="n">10</div><div class="l">correções do<br>seu texto</div></div>
  </div>
  <div class="sub" style="margin-top:24px">Devolutiva em até 2 horas. Pré-estreia: <b>R$ 67 de 10 a 16/12</b>.</div>
 </div>
 <div class="cta"><div class="a">1ª correção <b>GRÁTIS</b> 👇</div><div class="b">Comente {c["palavra"]} que eu te mando no direct.</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>arraste →</b></div>
</div>

<div class="slide" data-n="02">{top(2)}
 <div class="corpo">
  <div class="eb">Treino de Redação {c["sigla"]}</div>
  <div class="h2" style="margin-top:18px">O que você recebe<br>por <span>R$ 67</span></div>
  <div class="ck">
   <div class="c"><span>✓</span><div><b>Aula de método:</b> {c["metodo"]}</div></div>
   <div class="c"><span>✓</span><div><b>10 temas inéditos</b>{c["temas"]}</div></div>
   <div class="c"><span>✓</span><div><b>10 correções</b> do seu texto, em até 2 horas</div></div>
   <div class="c"><span>✓</span><div><b>Reescrita corrigida</b> de cada tema, para ver a nota subir</div></div>
  </div>
  <div class="bonus">🎁 <b>Bônus:</b> R$ 50 de desconto no recurso da redação da {c["sigla"]}, se a nota vier baixa.</div>
  <div class="dica">Pré-estreia de 10 a 16/12. Depois, <b>R$ 147</b>.</div>
 </div>
 {rod}
</div>

<div class="slide" data-n="03">{top(3)}
 <div class="corpo">
  <div class="eb">Como funciona</div>
  <div class="h2" style="margin-top:18px">3 passos, <span>tema por tema</span></div>
  <div class="cal">
   <div class="cl"><div class="d">01</div><div class="t"><b>Escreva à mão</b> a redação, {c["folha"]}</div></div>
   <div class="cl"><div class="d">02</div><div class="t"><b>Tire a foto</b> e envie pela sua área do aluno</div></div>
   <div class="cl on"><div class="d">03</div><div class="t"><b>Receba a devolutiva</b> no e-mail, em até 2 horas</div></div>
  </div>
  <div class="dica">{c["prova"]} Correção por IA com supervisão do Samuel.</div>
 </div>
 {rod}
</div>

<div class="slide" data-n="04">{top(4)}
 <div class="corpo">
  <div class="eb">Em cada correção</div>
  <div class="h2" style="margin-top:18px">{c["nota_titulo"]}</div>
  {c["nota_imgs"]}
  <div class="cap">Exemplo de correção (texto de teste). A nota é estimada: mostra onde você está perdendo ponto.</div>
 </div>
 {rod}
</div>

<div class="slide" data-n="05">{top(5)}
 <div class="corpo">
  <div class="eb">O que o corretor enxerga</div>
  <div class="h2" style="margin-top:18px">Cada trecho que <span>custou<br>ponto</span>, marcado na linha</div>
  <div class="shot alto" style="margin-top:34px"><img src="{img(c["texto_img"])}"></div>
  <div class="cap">Correção de teste. Em destaque, o trecho que custou ponto; o ponto vermelho na margem marca erro de língua.</div>
 </div>
 {rod}
</div>

<div class="slide dark" data-n="06">{top(6)}
 <div class="corpo">
  <div class="eb">Teste antes de comprar</div>
  <div class="h2" style="margin-top:18px">A 1ª correção<br>é <span>grátis</span></div>
  <div class="preco2"><div class="p">R$ 67</div><div class="t">Treino {c["sigla"]}<br>10 temas + 10 correções<br><small>pré-estreia de 10 a 16/12 · depois R$ 147 · Pix ou cartão</small></div></div>
  <div class="autor" style="margin-top:44px"><div class="foto">SW</div>
   <div><div class="n">Samuel Wolf</div>{AUTOR_UL}</div></div>
 </div>
 <div class="cta"><div class="a">Comente <b>{c["palavra"]}</b> 👇</div><div class="b">e eu te mando a correção grátis no direct.</div></div>
 <div class="rod"><span>@auditor_discursivas</span><b>salve e compartilhe</b></div>
</div>'''


PC = dict(sigla='PC-PE', palavra='PCPE', eyebrow='AGENTE E ESCRIVÃO · CEBRASPE · PROVA 07/03',
          metodo='como o Cebraspe corrige a redação (até 30 linhas, 30 pontos)',
          temas=' de segurança pública, no padrão Cebraspe',
          folha='na folha de 30 linhas',
          prova='Repita com os <b>10 temas</b> até a prova da PC-PE, em 07/03.',
          nota_titulo='Sua nota por aspecto,<br>como na <span>vista de prova</span>',
          nota_imgs=f'<div class="shot" style="margin-top:34px"><img src="{img("pc_espelho")}"></div><div class="shot" style="margin-top:18px"><img src="{img("pc_nota")}"></div>',
          texto_img='pc_texto')
PM = dict(sigla='PM-PE', palavra='PMPE', eyebrow='SOLDADO E 2º TENENTE · AOCP · PROVA 21/02',
          metodo='como o Instituto AOCP corrige a redação (15 a 20 linhas, 4 critérios)',
          temas=', sociais e de segurança, no padrão AOCP',
          folha='na folha de 20 linhas',
          prova='Repita com os <b>10 temas</b> até a prova da PM-PE, em 21/02.',
          nota_titulo='Sua nota critério<br>por critério, como no <span>resultado</span>',
          nota_imgs=f'<div class="shot" style="margin-top:34px"><img src="{img("pm_nota")}"></div>',
          texto_img='pm_texto')


def page(title, body):
    return '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>' + title + '</title><style>' + css + '</style></head><body>' + body + '</body></html>'


(AQUI / 'carrossel-pcpe.html').write_text(page('Treino PC-PE · carrossel de lançamento', carrossel(PC)), encoding='utf-8')
(AQUI / 'carrossel-pmpe.html').write_text(page('Treino PM-PE · carrossel de lançamento', carrossel(PM)), encoding='utf-8')
print('ok')
