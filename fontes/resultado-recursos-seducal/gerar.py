# OBRIGATÓRIO A CADA RESULTADO NOVO (Samuel, 30/12/2026: "temos que ir atualizando isso"): além do carrossel, atualize a página
# https://auditordiscursivas.com.br/resultados/ → bloco novo no TOPO de docs/depoimentos.js (as regras estão no topo do arquivo), suba o ?v= de depoimentos.js
# em docs/index.html, docs/recurso/index.html e docs/resultados/index.html e envie à main. Aluno que responder depois: acrescente a fala no bloco do concurso.
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R/'fontes/identidade'))
from kit import *
import kit
s = SERIES['recurso']; T = 5
P = R/'posts/2026-12-29-resultados-recursos-seducal'
capa = kit._slide(s['fundo'], s['texto'], topo(f'1/{T}')
  + '<h1 class="a" style="left:72px;top:160px;font-size:112px;line-height:.98;letter-spacing:-5px">RECURSO<br><span style="color:#FF6A3D">SEDUC-AL</span></h1>'
  + f'<div class="a" style="left:72px;top:410px;font-size:34px;font-weight:600;color:{s["apoio"]}">Discursiva de Professor · Cebraspe</div>'
  + '<div class="a" style="left:110px;top:520px;font-size:262px;line-height:1.1;font-weight:800;letter-spacing:-12px;white-space:nowrap">8 de 8</div>' + circulo(40, 520, 960, 320)
  + '<div class="a" style="left:72px;right:72px;top:880px;font-size:58px;line-height:1.14;font-weight:800;letter-spacing:-2px">alunos que recorreram comigo ganharam pontos na discursiva</div>'
  + caixa('Compare com o concurso inteiro', '#FFFFFF', NAVY, 42) + rodape(s['apoio']))
def barra(rot, val, pct, cor, tx):
    return f'<div style="margin-top:44px"><div style="font-size:36px;font-weight:700">{rot}</div><div style="margin-top:14px;height:130px;border-radius:18px;background:#E3DCD0;position:relative"><div style="width:{pct}%;height:130px;border-radius:18px;background:{cor}"></div><div class="a" style="left:{tx[0]};top:32px;font-size:52px;line-height:66px;font-weight:800;color:{tx[1]};white-space:nowrap">{val}</div></div></div>'
# Samuel, 29/12/2026 09h26: a ressalva 'inclui quem não recorreu' NÃO vai no slide nem na legenda (09h28). Na legenda, diga a base: 'dos N com discursiva corrigida, X subiram'. O rótulo da barra ('Todos os candidatos com discursiva corrigida') permanece.
s2 = interior('recurso', 2, T, 'Quem teve a nota<br>aumentada', 
  barra('Meus alunos', '8 de 8', 100, LARANJA, ('34px', '#fff')) + barra('Todos os candidatos com discursiva corrigida', '1 em cada 4', 25.3, NAVY, ('30%', NAVY))
  + '<div class="card" style="margin-top:56px;font-size:37px"><b>793 de 3.132</b> candidatos subiram de nota entre o resultado provisório e o final.</div>'
  + '<div style="margin-top:28px;font-size:26px;line-height:1.4">Fonte: comparação das notas dos Editais nº 6 e nº 7 da SEDUC-AL (Cebraspe).</div>')
g = ['+3,4','+3,0','+1,8','+1,3','+0,6','+0,4','+0,2','+0,2']
grade = '<div style="display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:20px;margin-top:48px">' + ''.join(f'<div style="background:{NAVY if i>1 else LARANJA};color:#fff;border-radius:20px;padding:38px 0;text-align:center;font-size:66px;line-height:1.1;font-weight:800;letter-spacing:-2px">{x}</div>' for i, x in enumerate(g)) + '</div>'
s3 = interior('recurso', 3, T, 'Quanto cada um<br>ganhou', grade
  + '<div class="card" style="margin-top:44px"><b>Dois décimos podem decidir.</b> Um aluno estava abaixo do mínimo de 15 pontos. Com o recurso, passou do mínimo e saiu da eliminação.</div>'
  + '<div style="margin-top:30px;font-size:29px;line-height:1.42">Pontos a mais na discursiva, em valores arredondados. Nem todo ganho basta para a aprovação: por isso a análise de viabilidade vem antes.</div>')
s4 = interior('recurso', 4, T, 'O que eles<br>me escreveram', cartoes([
  '“O recurso foi muito bem estruturado, fui bem orientado. A análise foi minuciosamente colocada.”',
  '“Achei bem construído e estruturado. Ademais, o atendimento foi rápido e atencioso.”',
  '“Gostei bastante do seu atendimento.”'])
  + '<div style="margin-top:36px;font-size:28px;line-height:1.4">Trechos de mensagens reais de três alunos no direct, sem nome.</div>')
s5 = final('recurso', 5, T, 'Sua nota veio<br>abaixo?', 'Mande a prova e o espelho. A análise de viabilidade é gratuita, e você só contrata o recurso depois dela.', 'Mande RECURSO no direct')
render([capa, s2, s3, s4, s5], P)
render_story(capa, P/'story_01.png', 'recurso')
print("FALTA: publicar este resultado no site, em docs/depoimentos.js (ver o topo deste arquivo).")
