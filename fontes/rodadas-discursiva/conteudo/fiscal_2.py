# -*- coding: utf-8 -*-
AREA = 'fiscal'
N_AREA = 2          # rodada da trilha
N_GERAL = 6         # rodada da série
DATA = '18 de dezembro de 2026'
PROXIMA = ('Policial', '28/12/2026')

TEMAS = [
dict(
curto='Transação tributária',
titulo='Transação tributária: limites, compromissos e efeitos (Lei n.º 13.988/2020)',
eixo='transação tributária (CTN, arts. 156, III, e 171; Lei n.º 13.988/2020)',
linhas=30, minutos=55,
motivadores=[
("<p>A empresa Ômega Ltda., indústria de médio porte, tem R$ 40 milhões de créditos tributários federais inscritos em dívida ativa da União: R$ 12 milhões de principal e R$ 28 milhões de multas, juros e encargos legais. Pelos critérios da Procuradoria-Geral da Fazenda Nacional (PGFN), os créditos foram classificados como de difícil recuperação. A empresa discute parte deles em ação anulatória ainda sem decisão definitiva e acumula prejuízo fiscal de anos anteriores.</p>"
 "<p>Em proposta de transação individual, a Ômega pediu: (i) desconto de 80% do valor total da dívida; (ii) pagamento do saldo em 150 parcelas mensais; e (iii) manutenção da ação anulatória, “para não perder a tese”.</p>",
 "Situação hipotética. Empresa e números são fictícios."),
],
comando='Considerando a situação hipotética apresentada, redija um texto dissertativo acerca da transação tributária, respondendo, necessariamente, aos seguintes questionamentos:',
aspectos=[
('O que é a transação tributária, qual o seu fundamento no CTN e em que modalidades a Lei n.º 13.988/2020 a admite?', '9,00'),
('Os pedidos (i) e (ii) podem ser aceitos? Qual seria o desconto máximo e quanto do saldo poderia ser quitado com prejuízo fiscal?', '10,00'),
('O pedido (iii) é compatível com a transação? Que efeitos a transação produz sobre os créditos e o que acontece se a Ômega descumprir o acordo?', '9,00'),
],
esqueleto=[
('§1 · item 1 · 8 linhas', 'TF: acordo por concessões mútuas · CTN, art. 171: depende de lei de cada ente, encerra litígio, extingue o crédito (art. 156, III) · Lei 13.988: individual ou por adesão (dívida ativa e contencioso administrativo), adesão no contencioso de relevante e disseminada controvérsia, adesão no pequeno valor · princípios: isonomia, capacidade contributiva, transparência.'),
('§2 · item 2 · 11 linhas', 'TF: não, nos dois pontos · desconto só em multas, juros e encargos de crédito irrecuperável ou de difícil recuperação (art. 11, I) · vedado reduzir o principal e passar de 65% do total (§ 2.º, I e II) · 65% × 40 = 26 mi, abaixo dos 28 mi de acréscimos → saldo 14 mi · prazo máximo 120 meses (§ 2.º, III; 145 só para PF, ME e EPP) · prejuízo fiscal: até 70% do saldo = 9,8 mi (art. 11, IV).'),
('§3 · item 3 · 9 linhas', 'TF: não · compromisso de desistir e renunciar (art. 3.º, IV e V) · confissão irrevogável e irretratável (§ 1.º) · parcelamento suspende a exigibilidade (§ 2.º; CTN, art. 151, I e VI) · extinção só com o cumprimento integral (§ 3.º) · descumprimento: rescisão, cobrança do total menos o pago, 2 anos sem nova transação (art. 4.º).'),
('Fecho · 1 linha', 'Acordo com limites, e não perdão.'),
],
padrao=[
('1. Conceito, fundamento e modalidades', [
 'A transação é o acordo em que fisco e contribuinte, mediante concessões mútuas, põem fim ao litígio e extinguem o crédito tributário; depende de lei do ente, que fixa as condições (CTN, art. 171), e é modalidade de extinção do crédito (art. 156, III).',
 'Na União, a Lei n.º 13.988/2020 admite a transação (art. 2.º): por proposta individual ou por adesão, na cobrança da dívida ativa e no contencioso administrativo fiscal; por adesão, nos demais casos de contencioso judicial ou administrativo tributário, como o de relevante e disseminada controvérsia jurídica; e por adesão, no contencioso de pequeno valor.',
 'Plus: a lei manda observar, entre outros, a isonomia, a capacidade contributiva, a transparência, a moralidade e a eficiência (art. 1.º, § 2.º), e os termos firmados são divulgados (§ 3.º).']),
('2. Pedidos (i) e (ii): limites do art. 11', [
 'Os descontos alcançam multas, juros e encargos legais de créditos classificados como irrecuperáveis ou de difícil recuperação (art. 11, I) — requisito atendido no caso.',
 'É vedada a transação que reduza o montante principal ou que implique redução superior a 65% do valor total dos créditos (art. 11, § 2.º, I e II). Pedido (i): 80% de R$ 40 milhões (R$ 32 milhões) superaria o teto e alcançaria o principal — não pode ser aceito.',
 'Desconto máximo: 65% × R$ 40 milhões = R$ 26 milhões, valor inferior aos R$ 28 milhões de acréscimos, de modo que o principal fica preservado. Saldo: R$ 14 milhões.',
 'Pedido (ii): o prazo máximo é de 120 meses (§ 2.º, III); os limites de 70% e 145 meses valem só para pessoa natural, microempresa, empresa de pequeno porte e as entidades do § 4.º (§ 3.º). A Ômega, de médio porte, não se enquadra.',
 'Prejuízo fiscal e base negativa da CSLL podem quitar até 70% do saldo remanescente após os descontos (art. 11, IV): 70% × R$ 14 milhões = R$ 9,8 milhões.']),
('3. Pedido (iii), efeitos e descumprimento', [
 'Incompatível: a proposta exige o compromisso de desistir das impugnações e dos recursos administrativos e de renunciar às alegações de direito nas ações judiciais sobre os créditos transacionados (art. 3.º, IV e V).',
 'Efeitos: a transação deferida importa aceitação plena e irretratável das condições e confissão irrevogável e irretratável dos créditos (art. 3.º, § 1.º); havendo parcelamento ou moratória, a exigibilidade fica suspensa (§ 2.º; CTN, art. 151, I e VI); os créditos só se extinguem quando integralmente cumpridas as condições (§ 3.º).',
 'Descumprimento: rescisão da transação (art. 4.º, I), com afastamento dos benefícios e cobrança integral, deduzidos os valores pagos (§ 3.º), e proibição de nova transação por dois anos (§ 4.º).']),
],
apresentacao='2,00',
espelho=[
('Conceito, fundamento e modalidades', [
 'Conceito 0 — não abordou ou confundiu transação com anistia ou remissão.',
 'Conceito 1 (3,00) — conceituou a transação (concessões mútuas), sem fundamento nem modalidades.',
 'Conceito 2 (6,00) — conceituou e indicou o fundamento no CTN (lei autorizativa e extinção do crédito), sem as modalidades.',
 'Conceito 3 (9,00) — conceituou, fundamentou e indicou ao menos duas modalidades da Lei n.º 13.988/2020.'], '9,00'),
('Pedidos (i) e (ii) e cálculos', [
 'Conceito 0 — não abordou ou aceitou os pedidos.',
 'Conceito 1 (2,50) — recusou o pedido (i) ou o (ii), com fundamento.',
 'Conceito 2 (5,00) — recusou os dois pedidos, com os limites de 65% e 120 meses e a vedação de reduzir o principal.',
 'Conceito 3 (7,50) — fez isso e calculou o desconto máximo (R$ 26 milhões) e o saldo (R$ 14 milhões).',
 'Conceito 4 (10,00) — fez tudo isso e calculou o limite de uso do prejuízo fiscal (R$ 9,8 milhões).'], '10,00'),
('Pedido (iii), efeitos e descumprimento', [
 'Conceito 0 — não abordou o aspecto ou admitiu a manutenção da ação.',
 'Conceito 1 (3,00) — afirmou a incompatibilidade, com o compromisso de desistência e renúncia.',
 'Conceito 2 (6,00) — fez isso e indicou a confissão e a extinção só com o cumprimento integral.',
 'Conceito 3 (9,00) — fez tudo isso e indicou as consequências da rescisão.'], '9,00'),
],
total='30,00',
texto=[
'A transação tributária é o acordo pelo qual fisco e contribuinte, mediante concessões mútuas, encerram o litígio e extinguem o crédito. Seu fundamento é o art. 171 do CTN, que a condiciona a lei de cada ente, e o art. 156, III, que a inclui entre as causas de extinção do crédito. Na União, a Lei n.º 13.988/2020 a admite por proposta individual ou por adesão, na cobrança da dívida ativa e no contencioso administrativo, e por adesão no contencioso de relevante e disseminada controvérsia jurídica e no de pequeno valor.',
'No caso, os pedidos (i) e (ii) não podem ser aceitos. Embora a dívida seja de difícil recuperação, o desconto só alcança multas, juros e encargos, e a lei veda reduzir o principal ou ultrapassar 65% do total (art. 11). Assim, o desconto máximo é de R$ 26 milhões, abaixo dos R$ 28 milhões de acréscimos, e o saldo é de R$ 14 milhões, dos quais até 70%, ou seja, R$ 9,8 milhões, podem ser quitados com prejuízo fiscal. Além disso, o prazo máximo é de 120 meses, pois as 145 parcelas valem só para pessoas naturais, microempresas e empresas de pequeno porte.',
'Da mesma forma, o pedido (iii) é incompatível, pois a transação exige desistir das ações e renunciar ao direito em que se fundam. Ademais, a adesão implica confissão irrevogável dos créditos e, havendo parcelamento, suspende sua exigibilidade, mas eles só se extinguem com o cumprimento integral do acordo. Se a Ômega descumpri-lo, a transação será rescindida, os descontos serão afastados, a dívida será cobrada pelo total, deduzido o que foi pago, e ela não poderá transacionar por dois anos.',
'Portanto, a transação é acordo com limites legais, e não perdão.',
],
tri=(
 ['O teto de 65% incide sobre o valor TOTAL, mas o desconto não pode tocar o principal: confira as duas travas, nessa ordem.', 'Os 70% do prejuízo fiscal incidem sobre o SALDO após os descontos (R$ 14 milhões), e não sobre a dívida inteira.'],
 ['Aplicar à empresa de médio porte os limites de 70% e 145 meses, que são de pessoa natural, ME e EPP.', 'Dizer que a adesão já extingue o crédito: a extinção só vem com o cumprimento integral.'],
 ['Escreva as contas no texto (65% × 40 = 26; 70% × 14 = 9,8): o corretor vê a aplicação da regra ao caso.', 'Se sobrar linha, cite os princípios do art. 1.º, § 2.º, e a divulgação dos termos (transparência) no item 1.'],
),
),
dict(
curto='Conformidade cooperativa',
titulo='Conformidade cooperativa e o novo perfil da fiscalização',
eixo='conformidade cooperativa (CF, art. 145, § 3.º; Lei Complementar n.º 225/2026)',
linhas=30, minutos=55,
motivadores=[
("<p>São princípios do Programa de Conformidade Cooperativa Fiscal (Confia): “I – a voluntariedade de ingresso e de saída; II – a boa-fé e a construção de uma relação de confiança mútua; III – o diálogo e a cooperação; IV – a transparência, a previsibilidade e a segurança jurídica; V – a busca da conformidade (...); VI – a prevenção de litígios e de imposição de penalidades; VII – a proporcionalidade e a imparcialidade.”</p>",
 "Lei Complementar n.º 225/2026, art. 20 (com adaptações)."),
("<p>Em 2026, a Receita Federal abriu a primeira edição do Confia, com 40 vagas, voltada a grandes contribuintes que comprovem governança tributária. Ao mesmo tempo, a mesma lei complementar definiu o devedor contumaz e impôs a ele restrições severas.</p>",
 "Elaborado com base em informações da Receita Federal e da Lei Complementar n.º 225/2026."),
],
comando='Considerando que os textos apresentados têm caráter unicamente motivador, redija um texto dissertativo acerca da conformidade cooperativa na relação entre fisco e contribuinte. Ao elaborar seu texto, aborde, necessariamente, os seguintes aspectos:',
aspectos=[
('conceito de conformidade cooperativa, em contraste com o modelo tradicional de fiscalização, e seus fundamentos na Constituição Federal e no Código de Defesa do Contribuinte (Lei Complementar n.º 225/2026);', '10,00'),
('requisitos de adesão e instrumentos do Confia que concretizam a cooperação, inclusive quanto às penalidades;', '10,00'),
('novo perfil da fiscalização e limites da cooperação, considerando a figura do devedor contumaz.', '8,00'),
],
esqueleto=[
('§1 · aspecto 1 · 10 linhas', 'TF: confiança e diálogo no lugar do confronto · tradicional: fiscalizar depois, autuar, litigar · cooperativa: transparência do contribuinte + previsibilidade do fisco, antes do problema · CF, art. 145, § 3.º: cooperação (EC 132/2023) · LC 225: normas gerais para todos os entes, boa-fé presumida (art. 3.º, VII), autorregularização antes do auto (art. 3.º, XX).'),
('§2 · aspecto 2 · 10 linhas', 'TF: adesão voluntária, com governança · requisitos: governança tributária, política fiscal, controles internos testados (art. 19) · canal personalizado, CND colaborativa, interlocução prévia (art. 22) · revelação voluntária: confissão em 60 dias sem multa de mora nem de ofício (art. 24).'),
('§3 · aspecto 3 · 8 linhas', 'TF: fiscalização por risco · energia no alto risco, monitoramento e orientação para quem coopera · limites: boa-fé sem prejuízo de auditorias; exclusão por má-fé, fraude ou simulação (art. 28) · contumaz: substancial, reiterada, injustificada (art. 11) → sem benefícios, inaptidão.'),
('Fecho · 1 linha', 'Cooperação para quem cumpre, rigor para quem frauda.'),
],
padrao=[
('1. Conceito e fundamentos', [
 'Conformidade cooperativa: modelo de relação entre fisco e contribuinte baseado em confiança mútua, transparência e diálogo, em que o contribuinte revela seus riscos fiscais e mantém controles internos, e o fisco oferece previsibilidade e orientação prévia, prevenindo litígios. Contrasta com o modelo tradicional, reativo, de fiscalização posterior, autuação e litígio.',
 'Fundamento constitucional: o sistema tributário nacional deve observar o princípio da cooperação, ao lado da simplicidade, da transparência, da justiça tributária e da defesa do meio ambiente (CF, art. 145, § 3.º, incluído pela EC n.º 132/2023).',
 'Lei Complementar n.º 225/2026 (Código de Defesa do Contribuinte): normas gerais de observância obrigatória em todo o território nacional (art. 1.º), aplicáveis às administrações tributárias de todos os entes (art. 2.º); entre os deveres do fisco, presumir a boa-fé do contribuinte, sem prejuízo de diligências e auditorias (art. 3.º, VII), e possibilitar a autorregularização antes da lavratura do auto de infração (art. 3.º, XX).']),
('2. Confia: requisitos e instrumentos', [
 'Programa de adesão voluntária, instituído no âmbito da Receita Federal (arts. 18, I, e 19). Pode aderir a pessoa jurídica com estrutura de governança corporativa tributária e sistema de gestão de conformidade com política fiscal aprovada, procedimentos documentados e testes de eficácia dos controles internos, além dos critérios do art. 27 (art. 19, parágrafo único).',
 'Serviços diferenciados: canal de atendimento personalizado, renovação colaborativa da certidão de regularidade fiscal e interlocução prévia ao despacho decisório de compensação, restituição ou ressarcimento (art. 22).',
 'Penalidades: na revelação voluntária, antes de procedimento fiscal, o contribuinte pode confessar o débito em até 60 dias, sem multa de mora nem multa de ofício (art. 24, § 2.º); o programa tem como princípio a prevenção de litígios e de imposição de penalidades (art. 20, VI).',
 'Plus: a lei também prevê o Sintonia e o Operador Econômico Autorizado (art. 18, II e III), e os estados, o DF e os municípios podem regulamentar os programas, no que couber (art. 18, § 2.º).']),
('3. Novo perfil da fiscalização e limites', [
 'Fiscalização orientada por risco: o fisco segmenta contribuintes e concentra a auditoria nos de maior risco, enquanto acompanha os cooperativos por monitoramento, orientação e autorregularização.',
 'Limites: a boa-fé presumida não impede diligências e auditorias (art. 3.º, VII), e o participante que agir com má-fé ou praticar fraude ou simulação é excluído do programa (art. 28, III).',
 'Devedor contumaz: sujeito passivo cuja inadimplência é substancial, reiterada e injustificada (art. 11). Sofre restrições como a vedação de benefícios fiscais e a declaração de inaptidão no cadastro (art. 13). A cooperação, portanto, é para quem cumpre.']),
],
apresentacao='2,00',
espelho=[
('Conceito e fundamentos', [
 'Conceito 0 — não abordou o aspecto.',
 'Conceito 1 (2,50) — conceituou a conformidade cooperativa, sem contraste nem fundamentos.',
 'Conceito 2 (5,00) — conceituou e contrastou com o modelo tradicional, sem fundamentos.',
 'Conceito 3 (7,50) — fez isso e indicou um dos fundamentos (princípio da cooperação OU Código de Defesa do Contribuinte).',
 'Conceito 4 (10,00) — fez tudo isso e indicou os dois fundamentos, com ao menos um direito ou dever da LC n.º 225/2026 (boa-fé, autorregularização).'], '10,00'),
('Requisitos e instrumentos do Confia', [
 'Conceito 0 — não abordou o aspecto.',
 'Conceito 1 (2,50) — indicou só que a adesão é voluntária.',
 'Conceito 2 (5,00) — indicou requisitos de governança OU instrumentos do programa.',
 'Conceito 3 (7,50) — indicou requisitos e ao menos um instrumento.',
 'Conceito 4 (10,00) — fez tudo isso e explicou o tratamento das penalidades na revelação voluntária.'], '10,00'),
('Perfil da fiscalização e limites', [
 'Conceito 0 — não abordou ou tratou a cooperação como renúncia à fiscalização.',
 'Conceito 1 (3,00) — descreveu a fiscalização por risco, sem limites.',
 'Conceito 2 (6,00) — fez isso e indicou um limite (auditoria mantida OU exclusão por fraude).',
 'Conceito 3 (8,00) — fez tudo isso e relacionou o modelo ao tratamento do devedor contumaz.'], '8,00'),
],
total='30,00',
texto=[
'A conformidade cooperativa substitui a lógica do confronto pela confiança e pelo diálogo entre fisco e contribuinte. No modelo tradicional, o fisco fiscaliza depois do fato, autua e litiga; no cooperativo, o contribuinte é transparente sobre seus riscos e mantém controles internos, e o fisco oferece previsibilidade e orientação antes que o problema surja. Esse modelo tem fundamento no princípio da cooperação, incluído no art. 145, § 3.º, da Constituição pela Emenda Constitucional n.º 132/2023, e no Código de Defesa do Contribuinte (Lei Complementar n.º 225/2026), que, como norma geral para todos os entes, manda presumir a boa-fé e permitir a autorregularização antes do auto de infração.',
'Nesse contexto, a mesma lei instituiu o Confia, programa voluntário da Receita Federal. Para aderir, a empresa deve ter governança tributária e sistema de gestão de conformidade, com política fiscal aprovada e controles internos testados. Em troca, recebe canal de atendimento personalizado, renovação colaborativa da certidão de regularidade e diálogo prévio às decisões sobre seus créditos. Quanto às penalidades, quem revela voluntariamente um débito, antes de qualquer procedimento fiscal, pode confessá-lo em até sessenta dias sem multa de mora nem de ofício.',
'Com isso, a fiscalização passa a ser orientada por risco: monitora e orienta quem coopera e concentra a auditoria em quem oferece maior risco. A cooperação, contudo, tem limites, pois a boa-fé presumida não impede auditorias, e quem age com fraude ou simulação é excluído do programa. No outro extremo, o devedor contumaz, de inadimplência substancial, reiterada e injustificada, perde benefícios fiscais e pode ter o cadastro declarado inapto.',
'Assim, a cooperação vale para quem cumpre, e o rigor, para quem frauda.',
],
tri=(
 ['O aspecto 1 tem três partes: conceito, contraste com o modelo tradicional e fundamentos. O contraste é o que mostra que você entendeu o conceito.', 'No aspecto 3, o devedor contumaz não é “outro assunto”: é o outro lado do mesmo modelo, que trata de forma diferente quem é diferente.'],
 ['Tratar a conformidade cooperativa como anistia ou como fim da fiscalização.', 'Dizer que o Confia vale para todos os contribuintes: a adesão é voluntária e exige governança tributária comprovada.'],
 ['Use as palavras do motivador no tópico frasal (“confiança mútua”, “prevenção de litígios”): elas são as chaves da grade.', 'Se sobrar linha, cite que estados, DF e municípios podem regulamentar os programas (LC n.º 225/2026, art. 18, § 2.º) — útil para provas de SEFAZ.'],
),
),
]

FONTES = [
 'CTN, arts. 151, I e VI, 156, III, e 171. Lei n.º 13.988/2020, arts. 1.º, 2.º, 3.º, 4.º, 5.º e 11 (texto compilado do Planalto, com a redação da Lei n.º 14.375/2022).',
 'Constituição Federal de 1988, art. 145, § 3.º (redação da EC n.º 132/2023).',
 'Lei Complementar n.º 225, de 8 de janeiro de 2026 (Código de Defesa do Contribuinte), arts. 1.º, 2.º, 3.º, VII e XX, 11, 13, 18 a 28 (texto do Planalto).',
 'Receita Federal: notícias sobre a 1.ª edição do Programa Confia (fevereiro de 2026) e a Portaria RFB n.º 695/2026 (junho de 2026).',
 'Aulas gratuitas SEFAZ-SP 2026 (FCC) e SEFAZ-AL 2026 (Cebraspe) do @auditor_discursivas.',
]
