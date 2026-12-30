# -*- coding: utf-8 -*-
# Rodada 8 · Tribunais 2 — foco TRF3 (Vunesp, prova 31/01/2027). Criada em 30/12/2026.
AREA = 'tribunais'
VARIANTE = 'trf3'   # mini-aula e espelho no padrão Vunesp (areas/tribunais.py, VARIANTES)
N_AREA = 2          # rodada da trilha
N_GERAL = 8         # rodada da série
DATA = '4 de janeiro de 2027'
PROXIMA = ('Controle', '08/01/2027')

TEMAS = [
dict(
curto='Pagou errado: o servidor devolve?',
titulo='Anulação de vantagem paga por erro e reposição ao erário pelo servidor público federal',
eixo='Direito Administrativo (Lei n.º 9.784/1999, arts. 2.º, 53 e 54; Lei n.º 8.112/1990, art. 46; STF, Tema 138; STJ, Temas 531 e 1.009) · Analista Judiciário – Área Judiciária',
linhas=30, minutos=60,
motivadores=[
("<p>Marcos é técnico administrativo de uma universidade federal. Em março de 2022, a área de pessoal passou a lhe pagar uma gratificação mensal, por entender que a lei que a criou alcançava o seu cargo. Em outubro de 2026, um parecer jurídico da própria universidade concluiu que essa interpretação estava errada e que a gratificação nunca lhe fora devida.</p>"
 "<p>Além disso, em julho de 2026, uma falha no sistema da folha de pagamento lançou duas vezes o adicional de férias de Marcos. O contracheque daquele mês mostrou duas linhas idênticas de “adicional de férias”, cada uma com o mesmo valor.</p>"
 "<p>Em 10 de novembro de 2026, sem abrir prazo para manifestação, a universidade enviou ofício a Marcos comunicando que: a gratificação estava cancelada a partir da folha de novembro; e todos os valores recebidos a título de gratificação desde 2022, somados ao adicional de férias pago em duplicidade, seriam descontados de uma só vez na folha de dezembro.</p>"
 "<p>Marcos ajuizou ação na Justiça Federal. Sustenta que a Administração não pode mais rever o ato, que recebeu tudo de boa-fé e que o desconto em parcela única é ilegal.</p>",
 "Caso hipotético, elaborado para treino."),
],
comando='Considerando a situação hipotética apresentada, na condição de Analista Judiciário incumbido de minutar a sentença, responda, fundamentadamente, aos seguintes questionamentos:',
aspectos=[
('A universidade ainda podia anular a gratificação? O cancelamento foi feito de forma válida?', '3,50'),
('Marcos deve devolver os valores da gratificação? E o adicional de férias pago em duplicidade?', '3,50'),
('O desconto em parcela única na folha de dezembro é válido? Como deve ser feita a reposição?', '3,00'),
],
esqueleto=[
('1.º parágrafo · 10 linhas', 'Resposta: podia anular, mas não daquele modo · Lei 9.784, art. 53 (dever de anular) e art. 54 + § 1.º: 5 anos do 1.º pagamento (mar./2022 → mar./2027), não consumado · STF, Tema 138: desfazimento que atinge o servidor exige processo com contraditório e ampla defesa (CF, art. 5.º, LV; Lei 9.784, art. 2.º) · cancelamento nulo; pode reabrir antes de mar./2027 (art. 54, § 2.º).'),
('2.º parágrafo · 10 linhas', 'Gratificação: não devolve · erro de interpretação da lei + boa-fé = STJ, Tema 531 · adicional em dobro: devolve · erro operacional = STJ, Tema 1.009, salvo boa-fé objetiva (não podia perceber) · duas linhas idênticas no contracheque → era perceptível.'),
('3.º parágrafo · 8 linhas', 'Não é válido · Lei 8.112, art. 46: comunicação prévia, 30 dias para pagar, parcelamento a pedido, parcela ≥ 10% da remuneração · parcela única só se o pagamento indevido foi no mês anterior ao da folha (§ 2.º) — julho ≠ · pedido procede em parte.'),
],
padrao=[
('1. Anulação da gratificação', [
 'Dever de anular: a Administração deve anular os próprios atos quando eivados de vício de legalidade (Lei n.º 9.784/1999, art. 53; no mesmo sentido, Súmula 473 do STF).',
 'Limite temporal: o direito de anular atos de que decorram efeitos favoráveis decai em cinco anos, salvo comprovada má-fé (art. 54, caput). Com efeitos patrimoniais contínuos, o prazo conta-se do primeiro pagamento (§ 1.º). Primeiro pagamento em março de 2022 → prazo até março de 2027: em novembro de 2026, não havia decadência. Rejeita-se a tese de Marcos.',
 'Forma: o STF, no Tema 138 da repercussão geral, fixou que o desfazimento de ato que já repercutiu na esfera de interesses do servidor deve ser precedido de regular processo administrativo, com contraditório e ampla defesa (CF, art. 5.º, LV; Lei n.º 9.784/1999, art. 2.º). O ofício cancelou a vantagem sem prazo de manifestação: o cancelamento é nulo.',
 'Plus: a universidade pode instaurar o processo regular. Qualquer medida da autoridade que importe impugnação à validade do ato conta como exercício do direito de anular (art. 54, § 2.º), o que exige agir antes de março de 2027.']),
('2. Devolução dos valores', [
 'Gratificação: o pagamento decorreu de interpretação errônea da lei pela Administração. Segundo o STJ (Tema 531 dos recursos repetitivos), é incabível a restituição de valores recebidos de boa-fé pelo servidor nessa hipótese. Marcos não devolve o que recebeu.',
 'Adicional de férias em dobro: é erro operacional, e não de interpretação. Segundo o STJ (Tema 1.009), pagamentos indevidos por erro operacional ou de cálculo estão sujeitos à devolução, salvo se o servidor comprovar boa-fé objetiva, sobretudo que não lhe era possível constatar o pagamento indevido.',
 'Aplicação: o contracheque exibia duas linhas idênticas do mesmo adicional, o que tornava o erro perceptível. Marcos deve devolver o valor pago a mais.']),
('3. Forma da reposição', [
 'Lei n.º 8.112/1990, art. 46: as reposições ao erário são previamente comunicadas ao servidor para pagamento em até trinta dias, podendo ser parceladas a pedido; cada parcela não pode ser inferior a dez por cento da remuneração (§ 1.º).',
 'A reposição imediata, em parcela única, só cabe quando o pagamento indevido ocorreu no mês anterior ao do processamento da folha (§ 2.º). O pagamento em dobro foi em julho, e o desconto, em dezembro: a exceção não se aplica.',
 'Conclusão: pedido procedente em parte; o adicional em dobro é reposto após comunicação prévia, com direito ao parcelamento.']),
],
apresentacao=None,
espelho=[
('Anulação e decadência', [
 'Resposta: podia anular, mas o cancelamento foi inválido (0,50).',
 'Prazo de cinco anos contado do primeiro pagamento, não consumado em novembro de 2026 (1,50).',
 'Exigência de processo com contraditório e ampla defesa (STF, Tema 138, ou CF, art. 5.º, LV) (1,50).'], '3,50'),
('Devolução', [
 'Gratificação: não devolve — erro de interpretação da lei e boa-fé (STJ, Tema 531) (1,50).',
 'Adicional em dobro: devolve — erro operacional (STJ, Tema 1.009) (1,25).',
 'Aplicação: o erro era perceptível no contracheque, sem boa-fé objetiva (0,75).'], '3,50'),
('Forma da reposição', [
 'Desconto em parcela única inválido (0,50).',
 'Comunicação prévia, prazo, parcelamento e parcela mínima de 10% (Lei n.º 8.112/1990, art. 46) (1,75).',
 'Exceção do § 2.º afastada, com a conclusão de procedência parcial (0,75).'], '3,00'),
],
total='10,00',
texto=[
'A universidade ainda podia anular a gratificação, mas não da forma como o fez. A Administração deve anular os próprios atos ilegais, e a Lei n.º 9.784/1999 lhe dá cinco anos para isso; nos efeitos patrimoniais contínuos, o prazo conta-se do primeiro pagamento. Como este ocorreu em março de 2022, não havia decadência em novembro de 2026. Contudo, o STF, em repercussão geral, exige processo com contraditório e ampla defesa para desfazer ato que já beneficiou o servidor. Assim, o cancelamento sem prazo de manifestação é nulo, embora a universidade possa instaurar o processo regular antes de março de 2027.',
'Quanto à devolução, as duas parcelas têm soluções diferentes. A gratificação foi paga por interpretação errônea da lei pela própria Administração, e o STJ, em recurso repetitivo, afasta a restituição de valores recebidos de boa-fé nessa hipótese. Já o adicional de férias em dobro decorreu de erro operacional, que, segundo o STJ, impõe a devolução, salvo prova de boa-fé objetiva. Como o contracheque exibia duas linhas idênticas, o erro era perceptível, e Marcos deve devolver o valor pago a mais, sem que isso alcance a gratificação.',
'Por fim, o desconto em parcela única é ilegal. A Lei n.º 8.112/1990 exige comunicação prévia ao servidor, prazo de trinta dias para o pagamento e parcelamento a pedido, com parcelas de ao menos dez por cento da remuneração. A parcela única só cabe se o pagamento indevido ocorreu no mês anterior ao da folha, o que não é o caso, pois o erro ocorreu em julho e o desconto foi marcado para dezembro. Portanto, o pedido procede em parte: anulam-se o cancelamento e o desconto da gratificação, e o adicional pago em duplicidade deverá ser reposto após comunicação prévia, com direito ao parcelamento.',
],
tri=(
 ['A tese de Marcos (“não pode mais rever”) é a armadilha: conte os cinco anos a partir do primeiro pagamento, em março de 2022.', 'As duas parcelas parecem iguais, mas têm causas diferentes: interpretação da lei (Tema 531) × falha do sistema (Tema 1.009).'],
 ['Dizer que tudo deve ser devolvido porque “ninguém pode enriquecer sem causa”: ignora a boa-fé no erro de interpretação.', 'Citar a Súmula 473 do STF e parar: ela diz que a Administração pode anular, não como nem até quando.'],
 ['O contracheque com duas linhas idênticas está no caso para afastar a boa-fé objetiva: use esse fato.', 'Feche com o dispositivo da sentença (procedência parcial): é a consequência que o corretor procura.'],
),
),
dict(
curto='Linguagem simples e acesso à Justiça',
titulo='Linguagem simples no Judiciário: como aproximar a Justiça do cidadão?',
eixo='redação dissertativo-argumentativa de interesse geral (comunicação pública, cidadania e acesso à Justiça) · Técnico Judiciário',
linhas=30, minutos=60,
motivadores=[
("<p><b>Texto I.</b> A Lei n.º 15.263, de 14 de novembro de 2025, instituiu a Política Nacional de Linguagem Simples, a ser observada pelos órgãos e entidades de todos os Poderes da União, dos Estados, do Distrito Federal e dos Municípios na comunicação com a população. A lei define linguagem simples como o conjunto de técnicas que permitem ao cidadão encontrar a informação, compreendê-la e usá-la, e lista, entre elas, frases curtas e em ordem direta, uma ideia por parágrafo, palavras comuns e a explicação dos termos técnicos no próprio texto.</p>",
 "Elaborado com base na Lei n.º 15.263/2025, arts. 1.º, 4.º e 5.º."),
("<p><b>Texto II.</b> Uma senhora sai do fórum com a sentença na mão e pergunta ao filho se ganhou ou perdeu a causa. Ninguém sabe responder. Para muitos juristas, porém, o vocabulário técnico do Direito existe por uma razão: cada termo tem um sentido preciso, e trocá-lo por uma palavra do dia a dia pode gerar ambiguidade e insegurança. Simplificar, dizem, não pode significar empobrecer.</p>",
 "Texto elaborado para este treino."),
],
comando='Com base nos textos de apoio e em seus conhecimentos, redija um texto dissertativo-argumentativo, em prosa e em norma-padrão da língua portuguesa, sobre o tema: <b>Linguagem simples no Judiciário: como aproximar a Justiça do cidadão?</b>',
aspectos=[],
extra='<p class="comando" style="font-size:9.4pt">Não copie trechos dos textos de apoio. Critérios (padrão Vunesp): A · tema; B · estrutura (tipo de texto e coerência); C · expressão (norma-padrão); D · coesão. Não se exige proposta de intervenção.</p>',
esqueleto=[
('Introdução · 6 linhas', 'Cena da sentença sem resposta (Texto II) · decisão que não se entende não serve a quem a recebe · TESE: a linguagem simples aproxima a Justiça do cidadão sem sacrificar a precisão.'),
('Desenvolvimento 1 · 8 linhas', 'Compreender é parte do acesso à Justiça · quem não entende a decisão não sabe cumpri-la nem recorrer · Lei 15.263/2025: dever de todos os Poderes, técnicas concretas (Texto I).'),
('Desenvolvimento 2 · 8 linhas', 'Objeção (Texto II): o termo técnico é preciso · resposta: simplificar é organizar e explicar, não trocar conceitos · resultado no início, frase direta, termo técnico explicado no próprio texto.'),
('Conclusão · 6 linhas', 'Retoma a tese · clareza também é rigor · fecho ligado à abertura: a senhora sabe se ganhou e o que fazer depois.'),
],
padrao=[
('A · Tema', [
 'Responder à pergunta do tema: como a linguagem simples aproxima a Justiça do cidadão. Falar só de “comunicação no mundo atual” ou só de leis em geral tangencia.',
 'Tese clara na introdução, mantida até o fim.']),
('B · Estrutura', [
 'Texto dissertativo-argumentativo: tese, argumentos e conclusão. Narrar a cena do Texto II sem argumentar foge ao tipo.',
 'Dialogar com os dois textos: o Texto I traz a regra (dever de todos os Poderes, técnicas); o Texto II, a tensão (compreensão × precisão).',
 'Repertório pertinente: acesso à Justiça (CF, art. 5.º, XXXV), dever de fundamentar as decisões (CF, art. 93, IX), Lei n.º 15.263/2025.']),
('C · Expressão', [
 'Norma-padrão: concordância, regência, crase, pontuação, ortografia e acentuação.',
 'Registro formal, sem gírias nem marcas de oralidade.']),
('D · Coesão', [
 'Conectivos entre frases e parágrafos, sem repetição.',
 'Pronomes com referente claro e retomadas por sinônimos.']),
],
apresentacao=None,
espelho=[
('A · Tema', [
 'Responde à pergunta do tema com posição clara (nota máxima).',
 'Tangencia: trata de linguagem em geral, sem o Judiciário ou sem o cidadão (nota parcial). Fuga total: nota zero.'], '2,50'),
('B · Estrutura', [
 'Dissertação com tese, argumentos encadeados e conclusão coerente, em diálogo com os textos, sem cópia (nota máxima).',
 'Texto narrativo ou só expositivo, ou com contradição entre parágrafos (nota parcial).'], '2,50'),
('C · Expressão', [
 'Norma-padrão e registro formal. Com 20 linhas ou menos, não alcança a nota máxima (9.54.4).'], '2,50'),
('D · Coesão', [
 'Conectivos variados e retomadas corretas. Com 20 linhas ou menos, não alcança a nota máxima (9.54.4).'], '2,50'),
],
total='10,00',
texto=[
'Uma senhora sai do fórum com a sentença na mão e não sabe se ganhou ou perdeu a causa. A cena revela um problema antigo: uma decisão que não se entende não cumpre por inteiro a sua função. Por isso, a linguagem simples é um caminho necessário para aproximar a Justiça do cidadão, desde que preserve a precisão do Direito.',
'Em primeiro lugar, compreender a decisão é parte do próprio acesso à Justiça, que a Constituição garante a todos. Quem não entende o que foi decidido não sabe o que deve cumprir, nem se ainda pode recorrer, e acaba dependendo de intermediários até para saber o próprio resultado. Não por acaso, a Lei n.º 15.263/2025 passou a exigir de todos os Poderes, inclusive do Judiciário, uma comunicação clara com a população, com frases curtas, ordem direta e termos técnicos explicados no próprio texto.',
'Por outro lado, há quem tema que a simplificação empobreça a linguagem jurídica, já que cada termo técnico tem um sentido preciso. Essa preocupação é legítima, mas não se opõe à clareza. Simplificar não é trocar conceitos por palavras vagas, e sim organizar o texto: anunciar o resultado logo no início, escrever em frases diretas e explicar o termo técnico, em vez de suprimi-lo. Assim, a decisão continua exata e passa a ser compreendida.',
'Portanto, clareza também é uma forma de rigor. Quando a Justiça escreve para ser entendida, a senhora da porta do fórum sabe se ganhou e o que fazer depois, e o Judiciário se torna, de fato, mais próximo de quem dele precisa. Afinal, uma Justiça que se faz entender é também uma Justiça em que o cidadão confia, porque sabe o que foi decidido e por quê.',
],
tri=(
 ['O tema pergunta “como”: só elogiar a linguagem simples, sem dizer de que modo ela aproxima a Justiça, tangencia.', 'O Texto II traz a objeção (precisão técnica): enfrentá-la é o que dá força ao desenvolvimento 2.'],
 ['Narrar a história da senhora do começo ao fim: a Vunesp avalia o tipo dissertativo-argumentativo.', 'Escrever 18 ou 20 linhas: com 20 ou menos, a nota máxima em expressão e coesão fica fora de alcance.'],
 ['Não é preciso proposta de intervenção: feche retomando a tese e a imagem da abertura.', 'Escreva com a técnica que você defende: frases curtas e ordem direta também pontuam em coesão e expressão.'],
),
),
]

FONTES = [
 'Lei n.º 9.784/1999, arts. 2.º, 53 e 54, caput e §§ 1.º e 2.º (Planalto). Lei n.º 8.112/1990, art. 46, caput e §§ 1.º e 2.º, na redação da MP n.º 2.225-45/2001 (Planalto, texto compilado). CF/1988, art. 5.º, LV. Súmula 473 do STF.',
 'STF, Tema 138 da repercussão geral (RE 594.296, julgado em 21/9/2011): desfazimento de ato que repercute na esfera de interesses do administrado deve ser precedido de processo administrativo.',
 'STJ, recursos repetitivos: Tema 531 (REsp 1.244.182/PB, julgado em 10/10/2012) e Tema 1.009 (REsp 1.769.306/AL, julgado em 10/3/2021), conforme Dizer o Direito e o banco de temas do Damásio.',
 'Lei n.º 15.263, de 14/11/2025 (Política Nacional de Linguagem Simples), arts. 1.º, 4.º e 5.º (Planalto). CF/1988, arts. 5.º, XXXV, e 93, IX.',
 'Edital NI n.º 1/2026 do TRF da 3.ª Região (Vunesp), itens 9.26 a 9.57, 11, 12 e 15: formato da questão prática e da redação, critérios, notas mínimas e recurso.',
]
