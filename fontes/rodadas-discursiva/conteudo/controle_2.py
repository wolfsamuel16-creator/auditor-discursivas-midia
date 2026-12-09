# -*- coding: utf-8 -*-
AREA = 'controle'
N_AREA = 2          # rodada da trilha
N_GERAL = 5         # rodada da série
DATA = '11 de dezembro de 2026'
PROXIMA = ('Fiscal', '18/12/2026')

TEMAS = [
dict(
curto='Transparência: LAI e LRF',
titulo='Transparência pública: Lei de Acesso à Informação e transparência da gestão fiscal',
eixo='transparência pública (Lei n.º 12.527/2011 e LRF, arts. 48, 48-A e 73-C)',
linhas=30, minutos=55,
motivadores=[
("<p>Os procedimentos previstos nesta Lei destinam-se a assegurar o direito fundamental de acesso à informação e devem ser executados em conformidade com os princípios básicos da administração pública e com as seguintes diretrizes: “I – observância da publicidade como preceito geral e do sigilo como exceção; II – divulgação de informações de interesse público, independentemente de solicitações; (...) V – desenvolvimento do controle social da administração pública.”</p>",
 "Lei n.º 12.527/2011, art. 3.º (com adaptações)."),
],
comando='Considerando que o texto apresentado tem caráter unicamente motivador, redija um texto dissertativo acerca da transparência na administração pública. Ao elaborar seu texto, aborde, necessariamente, os seguintes aspectos:',
aspectos=[
('publicidade como regra e sigilo como exceção, com a distinção entre transparência ativa e transparência passiva na Lei n.º 12.527/2011;', '10,00'),
('instrumentos de transparência da gestão fiscal e a liberação de informações em tempo real, conforme a Lei Complementar n.º 101/2000;', '10,00'),
('consequência, para o ente, do descumprimento do dever de liberar informações em tempo real e a relação entre transparência e controle social.', '8,00'),
],
esqueleto=[
('Abertura · 1 linha', 'Transparência = publicidade a serviço do controle.'),
('§1 · aspecto 1 · 9 linhas', 'TF: LAI, art. 3.º, I: publicidade regra, sigilo exceção · ativa (art. 8.º): divulgar sem pedido, em sítio oficial (despesas, licitações, contratos) · passiva (arts. 10 e 11): qualquer interessado, sem motivo, imediato ou até 20 dias + 10 justificados.'),
('§2 · aspecto 2 · 11 linhas', 'TF: LRF, art. 48: planos, orçamentos, LDO, prestações de contas e parecer prévio, RREO, RGF e versões simplificadas · § 1.º: participação popular e audiências públicas · tempo real · art. 48-A: despesa (processo, bem/serviço, beneficiário, licitação) e receita (lançamento e recebimento).'),
('§3 · aspecto 3 · 6 linhas', 'TF: há sanção · art. 73-C → art. 23, § 3.º, I: sem transferências voluntárias · controle social: cidadão acompanha e provoca os órgãos de controle.'),
('Fecho · 1 linha', 'Legitima a gestão e potencializa o controle.'),
],
padrao=[
('1. Regra, exceção, ativa e passiva', [
 'A Lei n.º 12.527/2011 (LAI) regula o acesso a informações previsto na Constituição (arts. 5.º, XXXIII; 37, § 3.º, II; e 216, § 2.º) e tem como primeira diretriz a observância da publicidade como preceito geral e do sigilo como exceção (art. 3.º, I).',
 'Transparência ativa: dever de divulgar, independentemente de requerimento, informações de interesse coletivo ou geral, como repasses, despesas, licitações e contratos, sendo obrigatória a divulgação em sítios oficiais na internet (art. 8.º, caput, §§ 1.º e 2.º).',
 'Transparência passiva: qualquer interessado pode pedir informações, sendo vedada a exigência de motivos (art. 10, § 3.º); o acesso deve ser imediato ou, não sendo possível, em até 20 dias, prorrogáveis por mais 10 mediante justificativa expressa (art. 11).',
 'Plus: o sigilo é excepcional e temporário (ultrassecreta 25 anos, secreta 15, reservada 5 — art. 24, § 1.º); informações pessoais têm acesso restrito por até 100 anos (art. 31, § 1.º, I).']),
('2. Transparência da gestão fiscal (LRF)', [
 'Instrumentos de transparência, com ampla divulgação, inclusive em meios eletrônicos: planos, orçamentos e leis de diretrizes orçamentárias; prestações de contas e respectivo parecer prévio; Relatório Resumido da Execução Orçamentária e Relatório de Gestão Fiscal; e versões simplificadas desses documentos (art. 48, caput).',
 'A transparência é assegurada também por incentivo à participação popular e audiências públicas na elaboração e discussão dos planos, da LDO e dos orçamentos; liberação ao pleno conhecimento da sociedade, em tempo real, de informações pormenorizadas sobre a execução orçamentária e financeira; e sistema integrado de administração financeira e controle (art. 48, § 1.º).',
 'Art. 48-A: acesso de qualquer pessoa física ou jurídica a informações sobre a despesa (atos das unidades gestoras no momento da execução, com o número do processo, o bem ou serviço, o beneficiário do pagamento e, se for o caso, a licitação) e sobre a receita (lançamento e recebimento, inclusive de recursos extraordinários).']),
('3. Sanção e controle social', [
 'O descumprimento, nos prazos do art. 73-B, da liberação em tempo real (art. 48, § 1.º, II e III, e art. 48-A) sujeita o ente à sanção do art. 23, § 3.º, I: impedimento de receber transferências voluntárias (art. 73-C).',
 'Ideia-chave esperada: a transparência é pressuposto do controle social (diretriz da LAI, art. 3.º, V): o cidadão acompanha a execução, denuncia irregularidades e provoca os órgãos de controle, que podem orientar sua atuação por esses dados.',
 'Plus: o STF fixou ser legítima a publicação, inclusive em sítio eletrônico oficial, dos nomes dos servidores e do valor de seus vencimentos (Tema 483 da repercussão geral).']),
],
apresentacao='2,00',
espelho=[
('Publicidade × sigilo; transparência ativa e passiva', [
 'Conceito 0 — não abordou o aspecto ou tratou o sigilo como regra.',
 'Conceito 1 (2,50) — afirmou que a publicidade é a regra, sem distinguir as modalidades.',
 'Conceito 2 (5,00) — distinguiu ativa e passiva de forma genérica.',
 'Conceito 3 (7,50) — distinguiu e caracterizou uma delas com elemento legal (sítio oficial; pedido sem motivação; prazo).',
 'Conceito 4 (10,00) — afirmou a regra e a exceção e caracterizou as duas modalidades com elementos legais.'], '10,00'),
('Instrumentos de transparência e tempo real (LRF)', [
 'Conceito 0 — não abordou o aspecto.',
 'Conceito 1 (2,50) — citou um ou dois instrumentos, sem o tempo real.',
 'Conceito 2 (5,00) — citou ao menos três instrumentos do art. 48, sem o tempo real.',
 'Conceito 3 (7,50) — citou os instrumentos e mencionou a liberação em tempo real, sem detalhá-la.',
 'Conceito 4 (10,00) — citou os instrumentos, a participação popular ou as audiências públicas e detalhou o conteúdo mínimo de despesa e receita (art. 48-A).'], '10,00'),
('Sanção e controle social', [
 'Conceito 0 — não abordou o aspecto.',
 'Conceito 1 (3,00) — tratou só do controle social OU indicou sanção genérica.',
 'Conceito 2 (6,00) — indicou o impedimento de receber transferências voluntárias, sem relacionar transparência e controle social.',
 'Conceito 3 (8,00) — indicou a sanção e explicou a relação entre transparência e controle social.'], '8,00'),
],
total='30,00',
texto=[
'A transparência transforma a publicidade administrativa em instrumento de controle.',
'A Lei n.º 12.527/2011 (LAI) adota a publicidade como preceito geral e o sigilo como exceção. Por isso, os órgãos devem divulgar, independentemente de requerimento, informações de interesse coletivo, como despesas, licitações e contratos, obrigatoriamente em sítios oficiais: é a transparência ativa. Já a transparência passiva atende ao pedido de qualquer interessado, vedada a exigência de motivos, com acesso imediato ou em até vinte dias, prorrogáveis por mais dez mediante justificativa.',
'Na gestão fiscal, a Lei de Responsabilidade Fiscal (LRF) define como instrumentos de transparência os planos, os orçamentos e a LDO, as prestações de contas com o parecer prévio, o Relatório Resumido da Execução Orçamentária e o Relatório de Gestão Fiscal (art. 48). Além disso, exige audiências públicas e a liberação, em tempo real, de dados pormenorizados da execução orçamentária. Pelo art. 48-A, devem constar, na despesa, o processo, o bem ou serviço, o beneficiário e a licitação; na receita, o lançamento e o recebimento.',
'O descumprimento tem consequência concreta: pelo art. 73-C da LRF, o ente que não liberar os dados em tempo real fica impedido de receber transferências voluntárias. A sanção protege o controle social, pois, com dados acessíveis, o cidadão acompanha o gasto público e provoca os órgãos de controle.',
'Conclui-se que a transparência legitima a gestão e potencializa o controle.',
],
tri=(
 ['O aspecto 1 tem duas partes: regra × exceção E ativa × passiva. Tratar só uma delas trava o conceito no meio.', 'No aspecto 3, “consequência para o ente” é a sanção institucional (transferências voluntárias), e não a responsabilização do gestor.'],
 ['Dizer que o pedido de acesso precisa ser motivado ou feito por quem tenha interesse direto.', 'Listar os relatórios da LRF e esquecer o “tempo real” e o conteúdo mínimo do art. 48-A.'],
 ['Use as palavras do comando no tópico frasal (“preceito geral”, “transparência ativa”, “tempo real”).', 'Se sobrar linha, o Tema 483 do STF (divulgação nominal da remuneração de servidores) é um bom plus no aspecto 3.'],
),
),
dict(
curto='LRF: pessoal e limitação de empenho',
titulo='LRF: despesa com pessoal e limitação de empenho',
eixo='despesa com pessoal (LRF, arts. 19 a 23 e 59; CF, art. 169) e limitação de empenho (LRF, art. 9.º)',
linhas=30, minutos=60,
motivadores=[
("<p>O Relatório de Gestão Fiscal do Poder Executivo do Município Alfa, referente ao 1.º quadrimestre de 2026, registrou despesa total com pessoal equivalente a 52% da receita corrente líquida (RCL). No 2.º quadrimestre de 2026, o percentual chegou a 55% da RCL.</p>"
 "<p>Paralelamente, ao final do 4.º bimestre de 2026, a Secretaria Municipal de Fazenda verificou que a realização da receita poderia não comportar o cumprimento da meta de resultado primário estabelecida no Anexo de Metas Fiscais da lei de diretrizes orçamentárias. O prefeito afirmou que pretende reduzir a jornada dos servidores, com redução proporcional dos vencimentos, e cortar “todas as despesas possíveis”, inclusive as de saúde e educação.</p>",
 "Situação hipotética, elaborada para treino."),
],
comando='Considerando a situação hipotética apresentada e a Lei Complementar n.º 101/2000 (LRF), redija um texto dissertativo, abordando, necessariamente, os seguintes aspectos:',
aspectos=[
('limite de despesa com pessoal aplicável ao Poder Executivo municipal e consequências da situação verificada no 1.º quadrimestre;', '10,00'),
('providências e prazo para a recondução da despesa ao limite após o 2.º quadrimestre, com as sanções aplicáveis se ela não ocorrer e a análise da medida pretendida pelo prefeito quanto à jornada;', '10,00'),
('limitação de empenho e movimentação financeira: pressuposto, prazo, responsáveis e despesas que não podem ser limitadas.', '8,00'),
],
esqueleto=[
('Abertura · 1 linha', 'LRF: limites + correção de rumo.'),
('§1 · aspecto 1 · 8 linhas', 'TF: Município 60% da RCL, Executivo 54% (arts. 19 e 20) · verificação quadrimestral (art. 22) · 52% > prudencial (95% = 51,3%) e > alerta (90% = 48,6%) · alerta do TC (art. 59) · vedações (art. 22, p. ú.).'),
('§2 · aspecto 2 · 11 linhas', 'TF: 55% = excesso de 1 p.p. · art. 23: dois quadrimestres seguintes, 1/3 no primeiro · CF, art. 169, §§ 3.º e 4.º: −20% comissionados, não estáveis, estáveis · jornada com redução de vencimentos: afastada pelo STF (ADI 2.238) · sanções: transferências voluntárias, garantia, operações de crédito.'),
('§3 · aspecto 3 · 8 linhas', 'TF: art. 9.º · fim do bimestre + receita não comporta metas · 30 dias · cada Poder e o MP, ato próprio, critérios da LDO · não limitáveis: obrigações constitucionais e legais (saúde e educação mínimas), serviço da dívida, ressalvas da LDO · recomposição proporcional.'),
('Fecho · 1 linha', 'Prevenção, correção e sanção.'),
],
padrao=[
('1. Limite e situação do 1.º quadrimestre', [
 'A despesa total com pessoal do Município não pode exceder 60% da RCL (LRF, art. 19, III), repartidos em 6% para o Legislativo, incluído o tribunal de contas do município, quando houver, e 54% para o Executivo (art. 20, III). A verificação é feita ao final de cada quadrimestre (art. 22, caput).',
 'Limite prudencial: 95% do limite (51,3% da RCL para o Executivo municipal). Ultrapassado, ficam vedados, entre outros: concessão de vantagem, aumento ou reajuste (ressalvadas sentença judicial, determinação legal ou contratual e a revisão geral anual), criação de cargo, alteração de carreira que aumente despesa, provimento ou contratação de pessoal (ressalvadas as reposições legais) e hora extra (art. 22, parágrafo único).',
 'Limite de alerta: os tribunais de contas alertam o Poder quando a despesa ultrapassa 90% do limite (48,6%) (art. 59, § 1.º, II).',
 'Aplicação: 52% supera o alerta e o prudencial, sem ultrapassar os 54%: cabem o alerta e as vedações.']),
('2. Excesso no 2.º quadrimestre', [
 'Com 55%, o Executivo excedeu o limite em 1 ponto percentual. O excedente deve ser eliminado nos dois quadrimestres seguintes, sendo pelo menos um terço no primeiro (art. 23, caput), sem prejuízo das vedações do art. 22.',
 'Medidas do art. 169, §§ 3.º e 4.º, da CF: redução de pelo menos 20% das despesas com cargos em comissão e funções de confiança; exoneração dos servidores não estáveis; e, se insuficientes, perda do cargo por servidor estável, por ato motivado.',
 'A redução de jornada com redução proporcional de vencimentos, prevista no art. 23, § 2.º, da LRF, foi afastada pelo STF (ADI 2.238, julgada em 2020), por ofensa à irredutibilidade de vencimentos: a medida do prefeito não é admitida.',
 'Sanções, enquanto perdurar o excesso após o prazo: o ente não pode receber transferências voluntárias, obter garantia de outro ente nem contratar operações de crédito, ressalvadas as hipóteses legais (art. 23, § 3.º).',
 'Plus: o prazo é duplicado em caso de crescimento real baixo ou negativo do PIB (art. 66).']),
('3. Limitação de empenho (art. 9.º)', [
 'Pressuposto: verificação, ao final de um bimestre, de que a realização da receita poderá não comportar o cumprimento das metas de resultado primário ou nominal do Anexo de Metas Fiscais.',
 'Prazo e responsáveis: nos trinta dias subsequentes, os Poderes e o Ministério Público promovem, por ato próprio e nos montantes necessários, a limitação de empenho e movimentação financeira, segundo os critérios da LDO.',
 'Não podem ser limitadas as despesas que constituam obrigações constitucionais e legais do ente (como os mínimos de saúde e educação), inclusive as destinadas ao serviço da dívida, as de inovação e desenvolvimento científico e tecnológico custeadas por fundo próprio e as ressalvadas pela LDO (§ 2.º).',
 'Restabelecida a receita, ainda que em parte, a recomposição das dotações é proporcional às reduções (§ 1.º).']),
],
apresentacao='2,00',
espelho=[
('Limite e consequências no 1.º quadrimestre', [
 'Conceito 0 — não abordou o aspecto ou indicou limite errado.',
 'Conceito 1 (2,50) — indicou o limite de 54% (ou 60% do Município), sem analisar o caso.',
 'Conceito 2 (5,00) — indicou o limite e afirmou que 52% supera o prudencial, sem as consequências.',
 'Conceito 3 (7,50) — indicou o limite, o prudencial e ao menos duas vedações do art. 22.',
 'Conceito 4 (10,00) — fez tudo isso e mencionou o alerta do tribunal de contas (90%).'], '10,00'),
('Recondução, sanções e jornada', [
 'Conceito 0 — não abordou o aspecto.',
 'Conceito 1 (2,50) — indicou o prazo de dois quadrimestres OU uma medida de redução.',
 'Conceito 2 (5,00) — indicou o prazo com o terço no primeiro quadrimestre e ao menos uma medida do art. 169 da CF.',
 'Conceito 3 (7,50) — fez isso e indicou as sanções do art. 23, § 3.º.',
 'Conceito 4 (10,00) — fez tudo isso e afirmou que a redução de jornada com redução de vencimentos foi afastada pelo STF.'], '10,00'),
('Limitação de empenho', [
 'Conceito 0 — não abordou o aspecto ou afirmou que saúde e educação podem ser livremente cortadas.',
 'Conceito 1 (3,00) — indicou o pressuposto (receita × metas, ao fim do bimestre), sem prazo nem exceções.',
 'Conceito 2 (6,00) — indicou o pressuposto, o prazo de 30 dias e quem limita, sem as exceções.',
 'Conceito 3 (8,00) — indicou pressuposto, prazo, responsáveis e as despesas que não podem ser limitadas.'], '8,00'),
],
total='30,00',
texto=[
'A LRF impõe limites à despesa com pessoal e mecanismos de correção.',
'No Município, a despesa total com pessoal não pode exceder 60% da receita corrente líquida, cabendo 54% ao Executivo (LRF, arts. 19 e 20), com verificação quadrimestral. Assim, os 52% do 1.º quadrimestre superaram o limite de alerta (48,6%), que exige alerta do tribunal de contas, e o prudencial (51,3%). Ficam vedados, entre outros, reajustes fora das exceções legais, criação de cargos, novos provimentos e hora extra.',
'No 2.º quadrimestre, os 55% excederam o limite em um ponto percentual. Pelo art. 23, o excesso deve ser eliminado nos dois quadrimestres seguintes, ao menos um terço no primeiro, com as medidas do art. 169 da Constituição, como o corte de 20% dos cargos em comissão e a exoneração de não estáveis. A redução de jornada com redução de vencimentos, porém, foi afastada pelo STF (ADI 2.238). Sem a recondução, o Município não pode receber transferências voluntárias, obter garantias nem contratar operações de crédito.',
'Quanto à receita, verificado ao fim do bimestre que ela pode não comportar a meta de resultado primário, o art. 9.º impõe aos Poderes e ao Ministério Público, por ato próprio e nos trinta dias seguintes, a limitação de empenho e movimentação financeira, segundo os critérios da LDO. Não podem ser limitadas as obrigações constitucionais e legais, como os mínimos de saúde e educação e o serviço da dívida, nem as despesas ressalvadas pela LDO. Logo, o corte amplo pretendido pelo prefeito não se sustenta.',
'Portanto, a LRF combina prevenção, correção e sanção.',
],
tri=(
 ['O caso dá percentuais da RCL do Executivo: compare com 54%, e não com os 60% do Município.', 'O prudencial é 95% do limite (51,3%), e não 95% da RCL; o alerta é 90% do limite (48,6%).'],
 ['Defender a redução de jornada com redução de vencimentos, que o STF afastou.', 'Dizer que o Executivo limita o empenho dos demais Poderes: cada Poder e o MP limitam por ato próprio.'],
 ['Escreva as contas no texto (54% × 95% = 51,3%): o corretor vê que você aplicou a regra ao caso.', 'Se sobrar linha, a duplicação dos prazos com PIB baixo (art. 66) é um bom plus no aspecto 2.'],
),
),
]

FONTES = [
 'Lei n.º 12.527/2011 (LAI), arts. 1.º, 3.º, 8.º, 10, 11, 24, § 1.º, e 31, § 1.º (texto do Planalto).',
 'Lei Complementar n.º 101/2000 (LRF), arts. 9.º, 19, 20, 22, 23, 48, 48-A, 59, § 1.º, 66, 73-B e 73-C (texto compilado do Planalto, com as redações das LC 131/2009, 177/2021, 178/2021 e 200/2023).',
 'Constituição Federal de 1988, arts. 5.º, XXXIII; 37, § 3.º, II; 169, §§ 3.º e 4.º; e 216, § 2.º.',
 'STF, ARE 652.777, Tema 483 da repercussão geral (divulgação nominal da remuneração de servidores). STF, ADI 2.238, julgada em 24/6/2020 (redução de jornada e de vencimentos).',
 'Cadernos de prova e padrões de resposta do Cebraspe para tribunais de contas e controladorias, reunidos na aula gratuita da CGU 2026 do @auditor_discursivas.',
]
