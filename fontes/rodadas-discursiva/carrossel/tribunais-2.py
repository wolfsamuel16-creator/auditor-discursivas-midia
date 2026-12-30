# Rodada 8 · Tribunais 2 — carrossel e story (identidade 2027, série "aula")
import sys, pathlib
R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(R/'fontes/identidade'))
from kit import *
P = R/'posts/2027-01-04-rodadas-tribunais-2'
capa = capa_aula('Rodada 2 · Trilha Tribunais', 'Pagou errado: o servidor devolve? · Linguagem simples e acesso à Justiça', 'TRIBUNAIS', total=5,
                 nota='2 temas com o texto<br>definitivo completo')
s2 = interior('aula', 2, 5, 'Uma rodada<br>por semana', lista([
    '<b>Controle · 08/01</b><br>Tribunais de contas e controladorias',
    '<b>Fiscal · 15/01</b><br>Receita, SEFAZ e fiscos municipais',
    '<b>Policial · 22/01</b><br>PM, PC, Polícia Penal, PRF e PF']) +
    '<div style="margin-top:46px;font-size:36px;line-height:1.4;font-weight:600">Quatro trilhas em rodízio: Controle, Fiscal, Policial e Tribunais.</div>', 'As próximas rodadas')
s3 = interior('aula', 3, 5, 'O que você<br>recebe', lista([
    '<b>Mini-aula:</b> como a discursiva do TRF3 pontua',
    '<b>Questão prática</b> de Analista e <b>redação</b> de Técnico, no padrão Vunesp',
    '<b>Esqueleto e espelho</b> de correção de cada tema',
    '<b>Texto definitivo completo</b> de cada tema, linha a linha']), 'No PDF')
s4 = interior('aula', 4, 5, 'O parágrafo que<br>pontua inteiro', compara(
    '“A Administração pode rever seus atos a qualquer tempo, conforme a Súmula 473.”',
    '<span style="font-size:34px">Podia anular: a Lei 9.784 dá <b>cinco anos</b>, contados do <b>primeiro pagamento</b>. Mas não sem <b>processo com contraditório</b>.</span>',
    'aula', 'Genérico e incompleto', 'Resposta, prazo e limite'), 'Prévia do Tema 1')
s5 = final('aula', 5, 5, 'Quer a<br>Rodada 2?', 'O PDF chega no seu direct. Se não aparecer, olhe em “Solicitações de mensagem”.', 'Mande TRIBUNAIS no direct')
render([capa, s2, s3, s4, s5], P, salvar_html=str(R/'fontes/rodadas-discursiva/saida/tribunais-2-carrossel.html'))
render_story(capa, str(R/'posts/2027-01-04-story-rodadas-tribunais-2/story_01.png'), 'aula')
