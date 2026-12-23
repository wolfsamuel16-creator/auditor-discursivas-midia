# IDENTIDADE VISUAL 2027 · guia dos agentes

Aprovada pelo Samuel em 22/12/2026 ("Pode aplicar em tudo, em todas as nossas próximas campanhas, anúncios, posts etc. Ensine os agentes a usar essa abordagem").
**Vale sobre qualquer regra visual antiga** escrita em prompt, README, modelo ou gerador: "capa navy", "navy só na capa e creme nos demais", "wordmark laranja", Lato, fundo navy de story. As regras de CONTEÚDO dos prompts (textos, número de slides, CTA, sigilo, preço, horários) continuam iguais.

## A ideia
Azul-marinho deixou de ser a cor padrão. **Cada série tem a sua cor e o seu objeto**; quem passa pelo perfil reconhece a série antes de ler. O que une tudo é a **caneta laranja do corretor**: ela circula, sublinha e anota.

| Série | chave no kit | Capa e slide final | Slides internos | Objeto da capa |
|---|---|---|---|---|
| Aula gratuita, Rodadas de Discursiva, aula-isca | `aula` | verde-lousa #0F4A3C | #F1F6F2 | quadro-negro, "AULA GRATUITA" gigante, anotação a giz |
| Recurso comentado | `comentado` | papel #FCFBF7 | #FCFBF7 | folha de prova numerada, trecho circulado |
| Radar dos Concursos | `radar` | cinza #D5D9D8 | #EEF0EF | painel de embarque com siglas e datas |
| Treino pago | `treino` | lilás #CBC2F7 | #F4F1FE | um número gigante |
| Recurso contra a nota (D-5, D, janela, anúncio) | `recurso` | azul-marinho #2A3544 | #F6F2EC | sigla enorme e prazo circulado |
| Parágrafo da Semana | `paragrafo` | creme #F6F2EC | #F6F2EC | ¶ laranja gigante |
| Vida de auditor, capa de Reel, pós-prova, parceria | (foto) | foto real | conforme o assunto | foto do Samuel em tela cheia |

O azul-marinho é **exclusivo** da campanha de recurso (e do bloco da edição no Parágrafo da Semana). Fora dela, não usar como fundo.
Peça que não se encaixa em nenhuma série: use a cor da série mais próxima pelo OBJETIVO (ensinar = aula; vender treino = treino; informar data = radar; recorrer = recurso). Não crie cor nova.

## O que nunca muda
- Fonte Poppins em tudo; anotação à mão em Caveat Bold. Não usar Lato em peça nova.
- Laranja #F04E23: caneta, bolinha de número e caixa de CTA. Texto pequeno em laranja sobre fundo claro usa a `tinta` da série (mais escura, para dar leitura).
- "AUDITOR DISCURSIVAS" no topo esquerdo, contador no topo direito (1/5), @auditor_discursivas no rodapé.
- Um título grande por slide, alinhado à esquerda. Capa com no máximo ~15 palavras fora do objeto.
- No máximo UMA anotação à mão e UM círculo por slide, e só no que a pessoa precisa olhar primeiro.
- Sem emoji na arte, sem selo em pílula, sem degradê (exceto sobre foto), sem ícone genérico, sem preço.
- **CAMPANHA DE RECURSO (regra do Samuel, 23/12/2026):** toda peça de recurso (D-5, véspera, anúncio, anúncio permanente) deixa claro que ele é **Engenheiro de Infraestrutura Aeronáutica pelo ITA** e traz a **logo do ITA em tamanho médio/grande no último slide**. `final('recurso', ...)` já faz isso sozinho; não use outro slide final em recurso e não reduza a logo. A logo fica centralizada no retângulo branco e, embaixo dela, só "Engenharia de Infraestrutura Aeronáutica" (Samuel, 23/12/2026 14h05: sem a palavra "Formação" nem outro texto). Nunca sugerir apoio ou parceria do ITA. Na caixa laranja, a palavra-chave (ex.: RECURSO TCE-MA) sai em grafite #1B2028 e o resto em branco; o kit pinta sozinho. A última linha do título leva o sublinhado de caneta laranja (automático). Na legenda, escreva a formação por extenso. Arquivo: `logo-ita.png` (não redesenhar, não mudar cor).
- Samuel aparece no último slide (foto + credenciais). Foto sempre real, nunca gerada por IA. Fotos: docs/foto.jpg.

## Como fazer (Python + Playwright)
```python
import sys; sys.path.insert(0, '<clone do repo>/fontes/identidade')
from kit import *
render([
  capa_aula('Discursiva da<br>Receita Federal', 'FGV · prova em 21/03', 'RECEITA', total=3),
  interior('aula', 2, 3, 'O que a banca<br>desconta', lista(['<b>Primeiro ponto</b> …', '…']), 'Rótulo curto'),
  final('aula', 3, 3, 'Quer a aula?', 'O PDF chega no seu direct.', 'Mande RECEITA no direct'),
], 'posts/<pasta>')
render_story(capa_aula(...), 'posts/<pasta>/story_01.png', 'aula')
```
- Capas: `capa_aula`, `capa_comentado`, `capa_radar`, `capa_treino`, `capa_recurso`, `capa_paragrafo`, `capa_foto`. Miolo: `interior` com `lista`, `cartoes`, `compara` ou HTML livre. Fim: `final`. Caneta: `circulo`, `sublinhado`, `seta`, `mao`.
- `render(..., salvar_html='carrossel.html')` grava também o HTML (para o Drive e o Plano B; ele aponta para as fontes do clone).
- `render` imprime "CONFERÊNCIA". Se listar algo, encurte o texto e rode de novo. Depois **abra cada PNG e olhe**: a conferência não vê desenho em cima de palavra.
- Peças do Metricool usam slide_NN.png e story_01.png, como antes.
- Exemplo completo com 5 séries: `exemplo_fila_2026-12-22.py`. Referência visual de cada capa: `amostras/`.

- `capa_aula` traz por padrão a nota "você escreve à mão, eu corrijo de graça": só use quando a aula tem mesmo correção grátis; senão passe `nota='...'`.
- `capa_radar`: siglas de até 7 letras; as datas vêm do concursos.md. `capa_comentado`: as linhas são o trecho literal e anonimizado.

## Stories
Story da campanha = `render_story` com a capa. Story do post = capa inteira sobre o fundo DA SÉRIE (`SERIES[...]['fundo']`), nunca navy por padrão.

## Vídeo e Reels de teste
- Painel, abertura e fundo de tela seguem a cor da série do assunto: técnica/dica = verde-lousa; recurso = azul-marinho; treino = lilás com texto #221C4A; datas = cinza do Radar.
- Movimento: a caneta desenha o círculo ou o sublinhado (0,4 a 0,7 s), o painel do Radar vira as letras, o número do treino conta até o valor. Um movimento por cena.
- Sobre rosto ou foto, nada cobre os olhos.

## Anúncios
Mesma capa da série. Variações do mesmo anúncio mudam a frase e o número, não a cor. Não trocar arte de anúncio que já está rodando.

## Variar sem perder a unidade
Não publicar duas capas seguidas da mesma cor quando houver escolha de ordem. Dentro da série, mude o título, o trecho, o número e a posição da anotação; a cor fica.
