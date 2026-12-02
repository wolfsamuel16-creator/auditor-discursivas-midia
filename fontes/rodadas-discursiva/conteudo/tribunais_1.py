# -*- coding: utf-8 -*-
AREA = 'tribunais'
N_AREA = 1          # rodada da trilha
N_GERAL = 4         # rodada da série
DATA = '4 de dezembro de 2026'
PROXIMA = ('Controle', '11/12/2026')

TEMAS = [
dict(
curto='Terceirização: quando o ente público paga a conta',
titulo='Terceirização na Administração Pública e responsabilidade subsidiária pelos créditos trabalhistas',
eixo='Direito do Trabalho e Direito Administrativo (Lei n.º 14.133/2021, art. 121; Súmula 331 do TST; STF, Tema 1.118) · Analista Judiciário – Área Judiciária',
linhas=30, minutos=60,
motivadores=[
("<p>A Universidade Federal do Vale contratou, em 2024, a Limpa Bem Serviços Ltda. para a prestação de serviços contínuos de limpeza, com regime de dedicação exclusiva de mão de obra. O contrato não previu garantia com cobertura para verbas rescisórias nem conta vinculada, e a universidade pagava as faturas mensais sem exigir comprovação do pagamento dos salários.</p>"
 "<p>Em março de 2026, o sindicato da categoria enviou ofício à universidade comunicando que os empregados da contratada estavam sem receber salários havia dois meses. O ofício foi protocolado e não teve resposta, e as faturas continuaram a ser pagas integralmente. Em maio de 2026, a empresa encerrou as atividades e dispensou todos os empregados sem pagar as verbas rescisórias.</p>"
 "<p>Joana, que trabalhou como auxiliar de limpeza na universidade durante todo o contrato, ajuizou reclamação trabalhista contra a Limpa Bem e contra a universidade, pedindo a condenação desta de forma subsidiária. Em contestação, a universidade sustentou que a Lei de Licitações proíbe transferir à Administração os encargos da contratada. Na réplica, Joana alegou que caberia à universidade provar que fiscalizou o contrato.</p>",
 "Caso hipotético, elaborado para treino."),
],
comando='Considerando a situação hipotética apresentada, na condição de Analista Judiciário incumbido de minutar a sentença, responda, fundamentadamente, aos seguintes questionamentos:',
aspectos=[
('O inadimplemento da contratada basta para responsabilizar a universidade? A quem cabe provar a falha na fiscalização?', '3,50'),
('No caso, a universidade deve responder pelos créditos de Joana? Em que condições e com que alcance?', '3,50'),
('Que medidas a universidade poderia ter adotado no contrato para evitar o prejuízo dos empregados?', '3,00'),
],
esqueleto=[
('1.º parágrafo · 9 linhas', 'Resposta: não · Lei 14.133, art. 121: regra = só o contratado responde; § 2.º: dedicação exclusiva + falha comprovada na fiscalização → subsidiária (trabalhista) · STF, Tema 1.118: inversão do ônus não basta → autora prova negligência ou nexo.'),
('2.º parágrafo · 10 linhas', 'Resposta: sim · Tema 1.118: inércia após notificação formal (sindicato) = negligência · ofício sem resposta + faturas pagas sem conferência · alcance: subsidiária, todas as verbas do período (Súmula 331, VI) · primeiro a empresa.'),
('3.º parágrafo · 9 linhas', 'Art. 121, § 3.º: garantia com cobertura de rescisórias · pagamento condicionado à quitação · conta vinculada · pagamento direto descontado da fatura · Tema 1.118: exigir capital social compatível (Lei 6.019, art. 4.º-B).'),
],
padrao=[
('1. Inadimplemento e ônus da prova', [
 'Regra: somente o contratado responde pelos encargos trabalhistas, previdenciários, fiscais e comerciais resultantes do contrato, e a sua inadimplência não transfere à Administração a responsabilidade pelo pagamento (Lei n.º 14.133/2021, art. 121, caput e § 1.º). O STF já havia declarado constitucional a regra equivalente da lei anterior (ADC 16).',
 'Exceção: nos serviços contínuos com regime de dedicação exclusiva de mão de obra, a Administração responde subsidiariamente pelos encargos trabalhistas se comprovada falha na fiscalização (art. 121, § 2.º). No mesmo sentido, a Súmula 331, V, do TST: a responsabilidade não decorre do mero inadimplemento.',
 'Ônus da prova: o STF, no Tema 1.118 da repercussão geral (RE 1.298.647, julgado em fevereiro de 2025), afastou a responsabilização baseada apenas na inversão do ônus da prova; cabe à parte autora comprovar o comportamento negligente ou o nexo de causalidade. A tese da réplica de Joana deve ser rejeitada.']),
('2. Responsabilidade da universidade no caso', [
 'Segundo o Tema 1.118, há comportamento negligente quando a Administração permanece inerte depois de receber notificação formal de que a contratada descumpre obrigações trabalhistas, enviada pelo trabalhador, pelo sindicato, pelo Ministério do Trabalho, pelo Ministério Público, pela Defensoria ou por outro meio idôneo.',
 'Aplicação: o ofício do sindicato (março de 2026) é notificação formal; a universidade não respondeu e continuou pagando as faturas sem conferir os salários. A negligência está provada por documento, sem inversão do ônus.',
 'Conclusão: o pedido procede. A universidade responde de forma subsidiária (benefício de ordem: primeiro a empregadora), e a condenação abrange todas as verbas referentes ao período da prestação laboral (Súmula 331, VI, do TST), inclusive as rescisórias.',
 'Plus: a universidade participou da fase de conhecimento, o que permite que a execução a alcance.']),
('3. Medidas preventivas', [
 'Lei n.º 14.133/2021, art. 121, § 3.º, nos contratos com dedicação exclusiva de mão de obra: exigir caução, fiança bancária ou seguro-garantia com cobertura para verbas rescisórias; condicionar o pagamento à comprovação de quitação das obrigações trabalhistas vencidas; depositar valores em conta vinculada; pagar diretamente as verbas inadimplidas, deduzindo-as da fatura.',
 'Tema 1.118: exigir da contratada capital social integralizado compatível com o número de empregados (Lei n.º 6.019/1974, art. 4.º-B) e adotar as medidas do art. 121, § 3.º, como condicionar o pagamento à quitação das obrigações do mês anterior.',
 'Aplicação: com qualquer dessas medidas, o atraso apareceria antes do pagamento da fatura, e haveria recursos para quitar as rescisórias.']),
],
apresentacao=None,
espelho=[
('Inadimplemento e ônus da prova', [
 'Resposta negativa expressa (0,50).',
 'Regra do art. 121 e exceção do § 2.º: dedicação exclusiva + falha comprovada na fiscalização (1,25).',
 'Ônus da prova do autor, segundo o STF (Tema 1.118), com rejeição da tese da réplica (1,25).',
 'Súmula 331, V, do TST ou ADC 16 como reforço (0,50).'], '3,50'),
('Responsabilidade no caso', [
 'Resposta: a universidade responde (0,50).',
 'Inércia após notificação formal do sindicato como comportamento negligente (1,50).',
 'Natureza subsidiária, com benefício de ordem (0,75).',
 'Alcance: todas as verbas do período, inclusive rescisórias (0,75).'], '3,50'),
('Medidas preventivas', [
 'Duas ou mais medidas do art. 121, § 3.º, corretamente descritas (2,00).',
 'Capital social compatível (Tema 1.118 / Lei n.º 6.019/1974) ou ligação das medidas ao caso (1,00).'], '3,00'),
],
total='10,00',
texto=[
'O simples inadimplemento da contratada não basta para responsabilizar a universidade. Em regra, a Lei n.º 14.133/2021 atribui somente ao contratado os encargos trabalhistas do contrato. Nos serviços contínuos com dedicação exclusiva de mão de obra, porém, a Administração responde subsidiariamente se comprovada falha na fiscalização, entendimento também da Súmula 331 do TST. Além disso, o STF, no Tema 1.118 da repercussão geral, afastou a inversão do ônus da prova: cabe à autora demonstrar a negligência do ente público. Rejeita-se, portanto, a tese da réplica.',
'No caso, contudo, a negligência está provada. Segundo o STF, há comportamento negligente quando a Administração permanece inerte após receber notificação formal do descumprimento, inclusive do sindicato. A universidade recebeu o ofício em março de 2026, não respondeu e continuou pagando as faturas sem conferir os salários. Assim, deve responder pelos créditos de Joana, de forma subsidiária, depois da empregadora, e a condenação abrange todas as verbas do período trabalhado, inclusive as rescisórias. Como a universidade integrou a ação desde a fase de conhecimento, a execução poderá alcançá-la se a empregadora não pagar.',
'Por fim, a universidade poderia ter evitado o prejuízo com as medidas do art. 121, § 3.º, da Lei n.º 14.133/2021: exigir garantia com cobertura para verbas rescisórias, condicionar o pagamento à prova de quitação dos salários, manter conta vinculada ou pagar diretamente os empregados, deduzindo o valor da fatura. Também deveria exigir capital social compatível com o número de empregados. Com essas cautelas, o atraso dos salários seria percebido antes do pagamento da fatura, e haveria recursos reservados para quitar as verbas rescisórias.',
],
tri=(
 ['A contestação da universidade é a regra geral da lei (art. 121, § 1.º): reconheça-a antes de mostrar a exceção do § 2.º.', 'A réplica de Joana (“a universidade é que tem de provar”) é a armadilha: o STF afastou a inversão do ônus em 2025.'],
 ['Condenar o ente “porque a empresa não pagou”: mero inadimplemento não basta.', 'Dizer que a responsabilidade é solidária: na terceirização trabalhista, ela é subsidiária.'],
 ['O ofício do sindicato está no caso para você usar o item 2 da tese do Tema 1.118: cite a data.', 'Se não lembrar o número do tema, escreva “o STF, em repercussão geral,”: o fundamento já pontua.'],
),
),
dict(
curto='IA no Judiciário: eficiência e garantias',
titulo='Inteligência artificial no Judiciário: ganho de eficiência ou risco às garantias do cidadão?',
eixo='redação dissertativa de interesse geral (tecnologia, serviço público e direitos) · Analista – áreas administrativa e de apoio · Técnico Judiciário',
linhas=30, minutos=60,
motivadores=[
("<p><b>Texto I.</b> Em março de 2025, o Conselho Nacional de Justiça editou a Resolução n.º 615, com diretrizes para o desenvolvimento e o uso de inteligência artificial no Poder Judiciário. A norma permite que magistrados e servidores usem ferramentas de IA generativa como apoio à gestão e à decisão, mas proíbe soluções que não possibilitem a revisão humana dos resultados e determina que o magistrado permaneça integralmente responsável pelas decisões tomadas.</p>",
 "Elaborado com base na Resolução CNJ n.º 615, de 11 de março de 2025."),
("<p><b>Texto II.</b> Para quem espera anos por uma sentença, a demora também é uma forma de injustiça. Ferramentas capazes de resumir processos, localizar precedentes e redigir minutas em segundos prometem devolver tempo a juízes e servidores. Há quem tema, porém, que a pressa troque o exame atento de cada caso pela repetição automática de modelos, e que o cidadão já não saiba quem, afinal, decidiu a sua causa.</p>",
 "Texto elaborado para este treino."),
],
comando='Com base nos textos de apoio e em seus conhecimentos, redija um texto dissertativo-argumentativo, em norma-padrão da língua portuguesa, de 20 a 30 linhas, sobre o tema: <b>Inteligência artificial no Judiciário: ganho de eficiência ou risco às garantias do cidadão?</b>',
aspectos=[],
extra='<p class="comando" style="font-size:9.4pt">Não copie trechos dos textos de apoio. Grade (padrão FCC): Tema 7,00 (recorte temático 2,00 · interpretação crítica dos textos 2,00 · progressão textual 3,00) + Norma-padrão 3,00.</p>',
esqueleto=[
('Introdução · 6 linhas', 'Demora também é injustiça (Texto II) · IA promete agilidade · concessão: risco existe · TESE: eficiência e garantias são compatíveis se a decisão continuar humana.'),
('Desenvolvimento 1 · 8 linhas', 'Ganho real: tarefas repetitivas (resumo, triagem, precedentes) → tempo do juiz para o que exige julgamento · CF: razoável duração do processo · eficiência como direito do cidadão.'),
('Desenvolvimento 2 · 8 linhas', 'Responde ao risco (Texto II): modelo repetido, viés, opacidade · Res. CNJ 615/2025: revisão humana obrigatória, juiz integralmente responsável (Texto I) · limite: máquina sugere, pessoa decide.'),
('Conclusão · 6 linhas', 'Retoma a tese · tribunais: capacitar, auditar, informar o cidadão · fecho ligado à abertura: rapidez sem perder quem decide.'),
],
padrao=[
('Recorte temático (2,00)', [
 'Responder à pergunta do tema: a IA é ganho de eficiência, risco às garantias, ou ambos sob condições? Falar só de “tecnologia no mundo atual” é abordagem tangencial.',
 'Posição clara na introdução, mantida até o fim.']),
('Interpretação crítica dos textos (2,00)', [
 'Dialogar com os dois textos: o Texto I traz a regra (apoio permitido, revisão humana e responsabilidade do magistrado); o Texto II traz a tensão (demora × decisão automática).',
 'Usar as ideias com palavras próprias: a cópia prejudica a nota em todos os critérios.']),
('Progressão textual (3,00)', [
 'Cada parágrafo acrescenta uma ideia: o problema da demora, o ganho da IA, a resposta ao risco, a conclusão com encaminhamento.',
 'Repertório pertinente: razoável duração do processo (CF, art. 5.º, LXXVIII), dever de fundamentar as decisões (CF, art. 93, IX), Resolução CNJ n.º 615/2025.']),
('Norma-padrão (3,00)', [
 'Propriedade vocabular (0,80), coesão (1,60) e morfossintaxe (0,60).',
 'Conectivos entre os parágrafos, pronomes com referente claro, períodos de tamanho médio.']),
],
apresentacao=None,
espelho=[
('Recorte temático', [
 'Responde à pergunta do tema com posição clara (até 2,00).',
 'Tangencia: fala de IA em geral, sem o Judiciário ou sem a tensão eficiência × garantias (nota parcial).'], '2,00'),
('Interpretação crítica dos textos de apoio', [
 'Dialoga com os dois textos, sem cópia (até 2,00).',
 'Usa só um texto, ou reproduz frases dele (nota parcial).'], '2,00'),
('Progressão textual', [
 'Ideias encadeadas, sem repetição, com conclusão que decorre dos argumentos (até 3,00).'], '3,00'),
('Domínio da norma-padrão', [
 'Propriedade vocabular 0,80 · coesão textual 1,60 · morfossintaxe (ortografia, acentuação, concordância, regência, crase) 0,60.'], '3,00'),
],
total='10,00',
texto=[
'Para quem espera anos por uma sentença, a demora é também uma forma de injustiça. Nesse cenário, a inteligência artificial surge como promessa de agilidade, embora desperte o receio de decisões tomadas por máquinas. Esse risco existe, mas não anula o ganho: eficiência e garantias são compatíveis, desde que a decisão continue a ser humana.',
'Em primeiro lugar, a tecnologia pode devolver tempo à Justiça. Resumir processos, organizar pedidos e localizar precedentes são tarefas repetitivas que consomem horas de juízes e servidores. Quando a ferramenta as executa, sobra mais atenção para o que exige julgamento. Ademais, a triagem automática ajuda a identificar demandas repetidas, que podem ser julgadas de forma coerente. Assim, a inovação favorece a razoável duração do processo, que a Constituição assegura a todos.',
'Por outro lado, a pressa não pode substituir o exame de cada caso. Um modelo que repete minutas sem critério pode reproduzir erros e esconder de quem recorre as razões da decisão. Por isso, a Resolução n.º 615/2025 do CNJ proíbe soluções que impeçam a revisão humana e mantém o magistrado integralmente responsável pelo que assina, ainda que o texto tenha sido sugerido por uma ferramenta. A máquina, portanto, pode sugerir, mas a decisão continua a ser de uma pessoa, que deve fundamentá-la.',
'Dessa forma, a inteligência artificial é ganho, e não ameaça, quando serve ao juiz sem tomar o seu lugar. Cabe aos tribunais capacitar quem usa essas ferramentas, auditar os sistemas e informar o cidadão sobre o seu uso. Só assim a Justiça ficará mais rápida sem que o cidadão deixe de saber quem decidiu a sua causa.',
],
tri=(
 ['O tema é uma pergunta com dois lados: quem só elogia ou só condena a IA perde o recorte.', 'O Texto I é a regra; o Texto II, a tensão. Ignorar um deles custa pontos em interpretação crítica.'],
 ['Despejar artigos da resolução: a redação é argumentativa, não um estudo de caso.', 'Conclusão genérica (“é preciso conscientizar a sociedade”), sem dizer quem faz o quê.'],
 ['Uma concessão na introdução (“embora...”) mostra que você leu os dois lados.', 'Feche retomando a imagem da abertura: o corretor percebe a unidade do texto.'],
),
),
]

FONTES = [
 'Lei n.º 14.133/2021, art. 121, caput e §§ 1.º a 3.º. Lei n.º 6.019/1974, art. 4.º-B. Súmula 331, V e VI, do TST. STF, ADC 16.',
 'STF, RE 1.298.647, Tema 1.118 da repercussão geral, rel. Min. Nunes Marques, julgado em 12/2/2025 (ficha “Informação à sociedade” do STF; Informativo STF n.º 1.165).',
 'Resolução CNJ n.º 615, de 11/3/2025, arts. 10, 19 e 33. CF/1988, arts. 5.º, LXXVIII, e 93, IX.',
 'Edital n.º 01/2026 do TRT da 4.ª Região (FCC): formatos da prova discursiva e grade da redação, como reunidos pelo @auditor_discursivas.',
]
