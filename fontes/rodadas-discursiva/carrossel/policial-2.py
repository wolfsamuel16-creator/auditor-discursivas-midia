# Rodada 7 · Policial 2 — carrossel e story (identidade 2027, série "aula")
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R/'fontes/identidade'))
from kit import *
P = R/'posts/2026-12-28-rodadas-policial-2'
capa = capa_aula('Rodada 2 · Trilha Policial', 'Crime organizado e integração das forças · Saúde mental do policial', 'POLICIAL', total=5,
                 nota='2 temas com o texto<br>definitivo completo')
s2 = interior('aula', 2, 5, 'Uma rodada<br>por semana', lista([
    '<b>Tribunais · 04/01</b><br>TRT, TRE e TRF: Analista e Técnico',
    '<b>Controle · 08/01</b><br>Tribunais de contas e controladorias',
    '<b>Fiscal · 15/01</b><br>Receita, SEFAZ e fiscos municipais']) +
    '<div style="margin-top:46px;font-size:36px;line-height:1.4;font-weight:600">Quatro trilhas em rodízio: Controle, Fiscal, Policial e Tribunais.</div>', 'As próximas rodadas')
s3 = interior('aula', 3, 5, 'O que você<br>recebe', lista([
    '<b>Mini-aula:</b> como a redação policial pontua',
    '<b>2 temas inéditos</b> no padrão AOCP/Cebraspe',
    '<b>Esqueleto e espelho</b> com os conceitos de cada aspecto',
    '<b>Texto definitivo completo</b> de cada tema, linha a linha']), 'No PDF')
s4 = interior('aula', 4, 5, 'A proposta que<br>pontua inteira', compara(
    '“O governo deve combater as facções.”',
    '<span style="font-size:34px">Cabe ao <b>Ministério da Justiça</b>, com os estados, <b>criar forças-tarefa</b> com os órgãos fiscais, <b>por meio de</b> capacitação em análise financeira, <b>a fim de</b> asfixiar o financiamento das facções.</span>',
    'aula', 'Sem agente nem meio', 'Agente, ação, meio e finalidade'), 'Prévia do Tema 1')
s5 = final('aula', 5, 5, 'Quer a<br>Rodada 2?', 'O PDF chega no seu direct. Se não aparecer, olhe em “Solicitações de mensagem”.', 'Mande POLICIAL no direct')
render([capa, s2, s3, s4, s5], P, salvar_html=str(R/'fontes/rodadas-discursiva/saida/policial-2-carrossel.html'))
render_story(capa, str(R/'posts/2026-12-28-story-rodadas-policial-2/story_01.png'), 'aula')
