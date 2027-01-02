const API = "https://script.google.com/macros/s/AKfycbx35Oge5hMlC3QoEjp1Q4rg-2xZcUm4fir9ayTivCf1lzjR85bAGn_sFlyNUxMCo9zw1Q/exec";
// Catálogo dos treinos (igual ao back-end). A lista do início do site sai daqui (site.js): area, nome, cargo, conteudo, provas e busca são só do site. Para um concurso novo: acrescente aqui e no Codigo.gs.
const TREINOS = {
  "SEFAZ-AL": { area: "Fiscal", conteudo: "10 questões de 30 linhas", busca: "alagoas",
    titulo: "Treino de Discursiva SEFAZ-AL", curto: "SEFAZ-AL", sub: "Auditor Fiscal · Cebraspe · prova 10/01/2027", vitrine: "sefaz-al", banca: "Cebraspe",
    texto: "resposta", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Créditos adicionais",
    gratisDesc: "Finanças públicas: créditos adicionais. 1 questão de até 30 linhas, 10 pontos.",
    gratisPdf: "/aulas/sefazal.pdf",
    material: "Aula de método e enunciados dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula de método: como o Cebraspe corrige e como montar a resposta",
    recurso: "R$ 50 de desconto no recurso da discursiva da SEFAZ-AL",
    preAte: "2026-12-09", preAteTxt: "09/12/2026", cheioTxt: "10/12", cargos: [], cargoObrigatorio: false,
    temas: ["Sustentabilidade fiscal, metas e contingenciamento", "Tributação, equidade e neutralidade no IBS e na CBS",
      "Política fiscal × política monetária, juros e dívida", "Funções do governo, falhas de mercado e federalismo fiscal",
      "Imposto Seletivo e extrafiscalidade", "Fim dos benefícios de ICMS, Fundo de Compensação e FNDR",
      "Levantamento quantitativo de estoques e omissão de receitas", "Créditos indevidos: nota inidônea, alíquota interestadual e frete",
      "Clusterização e regras de associação na seleção de contribuintes", "Big Data, data lake e dados abertos × sigilo fiscal"] },
  "PC-PE": { area: "Policial", conteudo: "10 redações de 30 linhas", busca: "policia civil pernambuco",
    titulo: "Treino de Redação PC-PE", curto: "PC-PE", sub: "Agente e Escrivão · Cebraspe · prova 07/03/2027", vitrine: "pc-pe", banca: "Cebraspe",
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Tráfico de pessoas",
    gratisDesc: "Segurança pública: tráfico de pessoas. Redação de até 30 linhas, 30 pontos. Já tem uma redação pronta de outro tema? Pode enviar com a foto da proposta: nesse caso, a correção vem sem nota.", outroTema: "Se for de outro tema, mande junto a foto da proposta. A correção vem sem nota, porque não temos o padrão de resposta desse tema.",
    gratisPdf: "/pc-pe/tema-gratis.pdf",
    material: "Aula de método e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula de método: como o Cebraspe corrige a redação e como montar as 30 linhas",
    recurso: "R$ 50 de desconto no recurso da redação da PC-PE",
    preAte: "2026-12-16", preAteTxt: "16/12/2026", cheioTxt: "17/12", cargos: ["Agente", "Escrivão"], cargoObrigatorio: false,
    temas: ["A PEC da Segurança Pública e o Susp na Constituição", "Gestão por resultados: metas, dados e monitoramento",
      "Letalidade policial e controle do uso da força", "A prova técnica na investigação criminal",
      "Roubo e furto de celulares e o mercado de receptação", "Prisões, facções e a reinserção do egresso",
      "A vitimização letal da juventude negra", "A Lei Orgânica Nacional das Polícias Civis",
      "Controle de armas de fogo e violência armada", "Subnotificação, confiança e atendimento à vítima"] },
  "PM-PE": { area: "Policial", conteudo: "10 redações de 20 linhas", busca: "policia militar pernambuco",
    titulo: "Treino de Redação PM-PE", curto: "PM-PE", sub: "Soldado e 2º Tenente · Instituto AOCP · prova 21/02/2027", vitrine: "pm-pe", banca: "Instituto AOCP",
    texto: "redação", minutos: 50, linhas: 20, gratisTema: "Amostra grátis · Abandono escolar no ensino médio",
    gratisDesc: "Tema social: abandono escolar no ensino médio. Redação de 15 a 20 linhas. Já tem uma redação pronta de outro tema? Pode enviar: mande junto a foto da proposta.", outroTema: "Se for de outro tema, mande junto a foto da proposta: sem ela, não dá para corrigir.",
    gratisPdf: "/pm-pe/tema-gratis.pdf",
    material: "Aula de método e as propostas dos 10 temas, com a folha de 20 linhas.",
    metodo: "Aula de método: como o Instituto AOCP corrige e como montar as 20 linhas",
    recurso: "R$ 50 de desconto no recurso da redação da PM-PE",
    preAte: "2026-12-16", preAteTxt: "16/12/2026", cheioTxt: "17/12", cargos: ["Soldado", "2º Tenente"], cargoObrigatorio: true,
    temas: ["Feminicídio", "Golpes digitais", "Racismo", "Crianças e adolescentes no ambiente digital",
      "Apostas online e endividamento das famílias", "Desinformação na era da inteligência artificial",
      "Inclusão das pessoas com deficiência", "Violência entre torcidas organizadas", "Trabalho infantil",
      "Segurança alimentar e o Mapa da Fome"] },
  "CAMARA": { area: "Legislativo", nome: "Câmara dos Deputados", conteudo: "7 questões e 3 pareceres",
    titulo: "Treino de Discursiva Câmara dos Deputados", curto: "Câmara", sub: "Analista Legislativo · Cebraspe · prova 17/01/2027", vitrine: "camara", banca: "Cebraspe",
    texto: "resposta", minutos: 35, linhas: 20, gratisTema: "Amostra grátis · Votação no Plenário",
    gratisDesc: "Processo legislativo: votação no Plenário (quórum, processos e verificação). 1 questão de até 20 linhas, 15 pontos.",
    gratisPdf: "/camara/tema-gratis.pdf",
    material: "Aula de método e enunciados dos 10 temas (7 questões de 20 linhas e 3 pareceres de 50 linhas), com as folhas e o encarte do cargo 11.",
    bonusPdf: "/camara/bonus-cea515a6.pdf", bonusTxt: "Baixar os 2 temas bônus resolvidos (PDF)",
    metodo: "Aula de método: como o Cebraspe corrige a P3 e como montar a questão e o parecer",
    recurso: "R$ 50 de desconto no recurso da discursiva da Câmara",
    preAte: "2026-12-11", preAteTxt: "11/12/2026", cheioTxt: "12/12", cargos: [], cargoObrigatorio: false,
    temas: ["Medida provisória: limites, prazos e trancamento de pauta", "Regimes de tramitação e urgência na Câmara",
      "Veto: prazos, alcance e apreciação pelo Congresso", "Proposta de emenda à Constituição: iniciativa, rito e limites",
      "Decoro parlamentar e perda do mandato", "Imunidades parlamentares: material e formal",
      "Emendas ao projeto de lei orçamentária e emendas impositivas", "Parecer técnico: adequação financeira e orçamentária",
      "Parecer técnico: vício de iniciativa", "Parecer técnico: sustação de ato normativo do Executivo",
      "Cargo 11 · Emendas: espécies, apoio na urgência e aumento de despesa",
      "Cargo 11 · Tramitação conjunta: requisitos, prazo e efeitos",
      "Cargo 11 · Redação do vencido, redação final e correção do texto"],
    nTemas: 10, avisoEnvio: "Cargo 11 (Registro e Redação): faça os temas 11, 12 e 13 no lugar dos temas 5, 6 e 7. Cada um ocupa a vaga do outro." },
  "CONTROLE": { area: "Controle", nome: "Controle, para vários concursos", conteudo: "15 temas em quatro formatos", busca: "tce tcu tcm tcdf cgu cge auditor",
    titulo: "Treino de Discursiva · Controle", curto: "Controle", sub: "Tribunais de contas e controladorias · Cebraspe e FGV", vitrine: "controle", banca: "Cebraspe e FGV", preco: 197,
    texto: "resposta", minutos: 40, linhas: 30, gratisTema: "Amostra grátis · Contas de governo × contas de gestão",
    gratisDesc: "O estudo de caso da aula gratuita de controle: contas de governo e contas de gestão do prefeito. Até 30 linhas, 10 pontos, padrão Cebraspe.",
    gratisPdf: "/controle/tema-gratis.pdf",
    material: "Aula de método e enunciados dos 15 temas (questões discursivas, estudos de caso, textos dissertativos e peças técnicas; 8 Cebraspe e 7 FGV), com as folhas.",
    metodo: "Aula de método: como o Cebraspe e a FGV corrigem e como montar os quatro formatos",
    recurso: "R$ 50 de desconto no recurso da discursiva de um concurso de controle",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Controle interno e controle externo: finalidades e dever de comunicar irregularidades",
      "Tomada de contas especial: instauração, prazo e gestor sucessor",
      "Prescrição das pretensões punitiva e de ressarcimento",
      "Erro grosseiro e responsabilização do gestor e do parecerista (LINDB)",
      "Auditoria operacional e avaliação de políticas públicas",
      "Transparência da gestão fiscal e controle social",
      "Parecer técnico: planejamento e preço em contratação pela Lei n.º 14.133/2021",
      "Relatório de auditoria: achado, responsabilização e proposta de encaminhamento",
      "Sanções do tribunal de contas e execução das suas decisões",
      "Organização dos tribunais de contas: composição, escolha dos membros e a EC n.º 139/2026",
      "Medida cautelar do tribunal de contas em licitação",
      "Transferências especiais (emendas Pix): uso, transparência e fiscalização",
      "Reajuste, repactuação e revisão do contrato (Lei n.º 14.133/2021)",
      "Parecer técnico: despesa com pessoal e restrições de fim de mandato (LRF)",
      "Parecer técnico: registro de aposentadorias e o prazo do Tema 445"] },
  "TRT8": { oculto: true, titulo: "Treino de Redação TRT-8", curto: "TRT-8", sub: "Analista e Técnico Judiciário · FCC · prova 17/01/2027", vitrine: "trt8", banca: "FCC", preco: 147,
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · A pressa como medida de valor",
    gratisDesc: "O tema da aula gratuita: a pressa como medida de valor. Redação de 20 a 30 linhas, nota de 0 a 10.",
    gratisPdf: "/trt8/tema-gratis.pdf",
    material: "Aula completa de redação e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FCC corrige a redação e como montar as 30 linhas",
    recurso: "R$ 50 de desconto no recurso da redação do TRT-8",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Inteligência artificial e o valor do trabalho humano", "Trabalho por aplicativo: autonomia ou precarização?",
      "Tempo de trabalho e tempo de vida", "Saúde mental e a organização do trabalho",
      "Julgamento nas redes: o cancelamento faz justiça?", "Amazônia: quem deve arcar com o custo?",
      "A linguagem da Justiça aproxima ou afasta o cidadão?", "O direito de opinar e o dever de conhecer",
      "Segurança e privacidade: quanto estamos dispostos a ceder?", "Infância conectada: proteger é proibir?"] },
  "TRTS": { area: "Tribunais", nome: "TRTs: TRT-8, TRT-4 e outros da FCC", permanente: true, provas: ["2027-01-17", "2027-01-31"], conteudo: "10 redações e 5 estudos de caso", busca: "trabalho trt",
    titulo: "Treino de Discursiva TRTs (FCC)", curto: "TRTs", sub: "Analista e Técnico Judiciário · FCC · TRT-4, TRT-8 e demais TRTs", vitrine: "trts", banca: "FCC", preco: 147,
    texto: "texto", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · A gentileza no convívio cotidiano: virtude ou ingenuidade?",
    gratisDesc: "O tema da aula gratuita: a gentileza no convívio cotidiano, virtude ou ingenuidade? Redação de 20 a 30 linhas, nota de 0 a 10.",
    gratisPdf: "/trts/tema-gratis.pdf",
    material: "Aulas completas de redação e de estudo de caso, as propostas dos 10 temas e os 5 casos, com a folha de 30 linhas.",
    metodo: "Aulas completas: como montar a redação e o estudo de caso da FCC em até 30 linhas",
    recurso: "R$ 50 de desconto no recurso da discursiva do seu TRT",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Inteligência artificial e o valor do trabalho humano", "Trabalho por aplicativo: autonomia ou precarização?", "Tempo de trabalho e tempo de vida", "Saúde mental e a organização do trabalho", "Julgamento nas redes: o cancelamento faz justiça?", "Reconstruir ou adaptar: o que as enchentes ensinam", "A linguagem da Justiça aproxima ou afasta o cidadão?", "O direito de opinar e o dever de conhecer", "Segurança e privacidade: quanto estamos dispostos a ceder?", "Infância conectada: proteger é proibir?",
      "Estudo de caso · Gestante em contrato de experiência que pede demissão",
      "Estudo de caso · Empresa terceirizada não paga: o Município responde?",
      "Estudo de caso · Ausência à audiência, nova ação e defesa sem preposto",
      "Estudo de caso · Penhora de sala em condomínio e de parte do salário",
      "Estudo de caso · Avaliação de máquinas, recusa do depósito e nova avaliação"] },
  "TJPB": { area: "Tribunais", conteudo: "10 estudos de caso", busca: "paraiba justica",
    titulo: "Treino de Discursiva TJ-PB", curto: "TJ-PB", sub: "Analista Judiciário – Área Judiciária · FGV · prova 24/01/2027", vitrine: "tjpb", banca: "FGV", preco: 147,
    texto: "resposta", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Tutela antecipada antecedente e estabilização",
    gratisDesc: "O caso da aula gratuita: tutela antecipada antecedente e estabilização. Estudo de caso de até 30 linhas, 40 pontos.",
    gratisPdf: "/tjpb/tema-gratis.pdf",
    material: "Aula completa de estudo de caso e os enunciados dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FGV avalia o estudo de caso e como montar as 30 linhas",
    recurso: "R$ 50 de desconto no recurso da discursiva do TJ-PB",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Improbidade administrativa após a Lei n.º 14.230/2021", "Contratação direta: inexigibilidade por notória especialização",
      "Anulação de ato administrativo: autotutela, decadência e contraditório", "Responsabilidade civil do Estado pela morte de preso",
      "Fraude bancária e responsabilidade pelo fato do serviço", "Bem de família: impenhorabilidade e exceção do fiador",
      "Incidente de resolução de demandas repetitivas (IRDR)", "Cumprimento de sentença que reconhece o dever de pagar quantia",
      "Medidas protetivas de urgência na Lei Maria da Penha", "Acordo de não persecução penal (ANPP)"] },
  "PMSP": { area: "Policial", conteudo: "10 redações de 30 linhas", busca: "policia militar sao paulo",
    titulo: "Treino de Redação PM-SP", curto: "PM-SP", sub: "Aluno-Soldado PM · Vunesp · prova 28/02/2027", vitrine: "pmsp", banca: "Vunesp", preco: 147,
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Cigarro eletrônico: proibir ou regular?",
    gratisDesc: "O tema da aula gratuita: a proibição do cigarro eletrônico protege a saúde ou alimenta o comércio ilegal? Redação de até 30 linhas, nota de 0 a 40.",
    gratisPdf: "/pmsp/tema-gratis.pdf",
    material: "Aula completa de redação Vunesp e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a Vunesp corrige a redação e como montar as 30 linhas",
    recurso: "Desconto no recurso da redação da PM-SP",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Menos horas de trabalho: qualidade de vida ou risco ao emprego?", "Imposto sobre o que faz mal à saúde",
      "Crianças na internet: quem deve proteger?", "Apostas on-line: lazer ou ameaça às famílias?",
      "Solidão em tempos de conexão", "Bullying é crime: isso basta?", "Golpes digitais: de quem é a culpa?",
      "Calor extremo nas cidades", "Um país que envelhece", "Canetas emagrecedoras sem acompanhamento médico"] },
  "TJSP": { area: "Tribunais", nome: "TJ-SP, Escrevente Técnico Judiciário", conteudo: "10 redações de 30 linhas", busca: "tribunal de justica sao paulo tj sp escrevente tecnico judiciario vunesp 2027 redacao",
    titulo: "Treino de Redação TJ-SP", curto: "TJ-SP", sub: "Escrevente Técnico Judiciário · Vunesp · prova 14/03/2027", vitrine: "tjsp", banca: "Vunesp", preco: 147,
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Celular fora da sala de aula",
    gratisDesc: "O tema da aula gratuita: a proibição do celular nas escolas melhora a aprendizagem ou apenas adia um problema? Redação na folha de 30 linhas, nota de 0 a 40.",
    gratisPdf: "/tjsp/tema-gratis.pdf",
    material: "Aula completa de redação Vunesp e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a Vunesp corrige a redação e como montar as 30 linhas",
    recurso: "Desconto no recurso da redação do TJ-SP",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Trabalho por aplicativo: liberdade ou precarização?", "Crédito fácil: inclusão financeira ou armadilha para as famílias?",
      "Saúde mental no trabalho", "Pessoas com deficiência no trabalho", "O hábito da leitura", "Saneamento básico",
      "Inteligência artificial na Justiça", "Violência contra a mulher", "Desigualdade de renda", "Quem cuida de quem cuida"] },
  "CBMPE": { area: "Policial", conteudo: "10 redações de 20 linhas", busca: "bombeiros pernambuco",
    titulo: "Treino de Redação CBM-PE", curto: "CBM-PE", sub: "Soldado e 2º Tenente · Instituto AOCP · prova 28/02/2027", vitrine: "cbmpe", banca: "Instituto AOCP", preco: 147,
    texto: "redação", minutos: 50, linhas: 20, gratisTema: "Amostra grátis · Prevenção de desastres causados pelas chuvas",
    gratisDesc: "O tema da aula gratuita: desafios para a prevenção de desastres causados pelas chuvas no Brasil. Redação de 15 a 20 linhas.",
    gratisPdf: "/cbmpe/tema-gratis.pdf",
    material: "Aula completa de redação AOCP e as propostas dos 10 temas, com a folha de 20 linhas.",
    metodo: "Aula completa: como o Instituto AOCP corrige a redação e como montar as 20 linhas",
    recurso: "Desconto no recurso da redação do CBM-PE",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: ["Soldado", "2º Tenente"], cargoObrigatorio: true,
    temas: ["Queimadas e incêndios florestais", "Primeiros socorros para todos", "Prevenção de afogamentos",
      "Saneamento básico para todos", "Direitos da pessoa idosa num país que envelhece", "Mortes de motociclistas no trânsito",
      "Endividamento das famílias", "Celular, escola e infância", "O fim dos lixões",
      "Saúde mental dos profissionais de segurança pública"] },
  "BCB": { area: "Outros", nome: "Banco Central, Técnico", conteudo: "10 redações de 20 a 30 linhas", busca: "banco central do brasil bacen bcb tecnico fgv 2027 redacao",
    titulo: "Treino de Redação Banco Central", curto: "Banco Central", sub: "Técnico do Banco Central · FGV · prova 11/04/2027", vitrine: "bcb", banca: "FGV", preco: 147,
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Inteligência artificial com supervisão humana",
    gratisDesc: "O tema da aula gratuita: o uso da inteligência artificial generativa no serviço público, com eficiência e supervisão humana. Redação de 20 a 30 linhas, nota de 0 a 60.",
    gratisPdf: "/bcb/tema-gratis.pdf",
    material: "Aula completa de redação FGV e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FGV corrige a redação e como montar as 30 linhas",
    recurso: "Desconto no recurso da redação do Banco Central",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Golpes digitais e o cidadão", "Dados pessoais no serviço público", "Ética e confiança nas instituições", "Prevenção de fraudes internas",
      "Transparência dos gastos públicos", "Atendimento digital e inclusão", "Planejamento das contratações", "Desempenho e capacitação",
      "Concurso e seleção de servidores", "Continuidade e crise cibernética"] },
  "ANPD": { area: "Outros", nome: "ANPD, Especialista em Regulação de Proteção de Dados", conteudo: "5 redações + 5 questões de Direito, até 20 linhas", busca: "ANPD agência nacional de proteção de dados especialista em regulação LGPD ECA digital Cebraspe 2027 discursiva redação direito",
    titulo: "Treino de Discursiva ANPD", curto: "ANPD", sub: "Especialista em Regulação de Proteção de Dados · Cebraspe · prova 18/04/2027", vitrine: "anpd", banca: "Cebraspe", preco: 147,
    texto: "resposta", minutos: 40, linhas: 20, gratisTema: "Amostra grátis · Crianças e adolescentes no ambiente digital",
    gratisDesc: "O tema da aula gratuita: proteção de crianças e adolescentes no ambiente digital, um dever compartilhado. Redação de até 20 linhas, 20 pontos, para as quatro formações.",
    gratisPdf: "/anpd/tema-gratis.pdf",
    material: "Aula completa e as propostas dos 10 temas (5 redações para todas as formações e 5 questões de situação-problema da formação Direito), com a folha de 20 linhas.",
    metodo: "Aula completa: como o Cebraspe corrige a discursiva da ANPD e como montar a redação e a questão de 20 linhas",
    recurso: "R$ 50 de desconto no recurso da discursiva da ANPD",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["A proteção de dados pessoais como direito fundamental", "Autonomia e controle das agências reguladoras",
      "Transparência pública e proteção de dados pessoais", "Conflito de interesses no serviço público",
      "Dados e inteligência artificial na regulação e na fiscalização", "Incidente de segurança: comunicação, prazos e registro",
      "Biometria facial e dados de saúde: hipóteses legais e consentimento", "Dados de crianças em aplicativo de jogos educativos",
      "Responsabilidade das plataformas por conteúdo de terceiros após o STF", "Compartilhamento de dados pelo Poder Público"],
    avisoEnvio: "Temas 1 a 5: redações, para todas as formações. Temas 6 a 10: questões da formação Direito." },
  "DPDF": { area: "Outros", nome: "DPDF, Analista de Apoio à Assistência Judiciária", conteudo: "2 dissertações de 30 linhas + 8 questões de Direito de 20 linhas", busca: "DPDF defensoria pública do distrito federal analista de apoio à assistência judiciária instituto access 2026 2027 discursiva dissertação questões direito",
    titulo: "Treino de Discursiva DPDF", curto: "DPDF", sub: "Analista de Apoio à Assistência Judiciária · Instituto ACCESS · prova 21/02/2027", vitrine: "dpdf", banca: "Instituto ACCESS", preco: 147,
    texto: "resposta", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Vinte anos de Lei Maria da Penha",
    gratisDesc: "O tema da aula gratuita: vinte anos de Lei Maria da Penha e por que a lei, sozinha, não basta. Dissertação de até 30 linhas, 20 pontos, para todos os cargos.",
    gratisPdf: "/dpdf/tema-gratis.pdf",
    material: "Aula completa e as propostas dos 10 temas (2 dissertações para todos os cargos e 8 questões de Direito e Legislação), com as folhas de 30 e de 20 linhas.",
    metodo: "Aula completa: como a discursiva da DPDF é corrigida e como montar a dissertação de 30 linhas e a questão de 20 linhas",
    recurso: "R$ 50 de desconto no recurso da discursiva da DPDF",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Acesso à justiça para quem não pode pagar: o papel da Defensoria", "População em situação de rua: da invisibilidade à garantia de direitos",
      "Prerrogativas da Defensoria Pública no processo civil", "Gratuidade da justiça", "Superendividamento do consumidor",
      "Legitimidade da Defensoria Pública para a ação civil pública", "Internação de adolescente",
      "Responsabilidade do Estado pela morte de pessoa presa", "Guarda compartilhada e risco de violência doméstica",
      "Pessoa com deficiência: capacidade, curatela e tomada de decisão apoiada"],
    avisoEnvio: "Temas 1 e 2: dissertações de até 30 linhas, para todos os cargos. Temas 3 a 10: questões de até 20 linhas de Direito e Legislação." },
  "CETESB": { area: "Outros", conteudo: "10 redações de 20 a 30 linhas", busca: "ambiental sao paulo companhia",
    titulo: "Treino de Redação CETESB", curto: "CETESB", sub: "Empregos de nível superior · FCC · prova 07/03/2027", vitrine: "cetesb", banca: "FCC", preco: 147,
    texto: "redação", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Prevenir ou remediar",
    gratisDesc: "O tema da aula gratuita: por que é tão difícil agir antes do dano? Redação de 20 a 30 linhas, nota de 0 a 10.",
    gratisPdf: "/cetesb/tema-gratis.pdf",
    material: "Aula completa de redação FCC e as propostas dos 10 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FCC corrige a redação e como montar as 30 linhas",
    recurso: "Desconto no recurso da redação da CETESB",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Desenvolvimento e proteção ambiental", "Pequenos gestos e grandes mudanças", "A cultura do descartável",
      "A natureza na cidade", "Ciência em tempos de desinformação", "O valor do tempo livre",
      "Decisões entregues às máquinas", "Desperdício de alimentos", "O carro e a cidade",
      "O que devemos às próximas gerações"] },
  "RFBANALISTA": { area: "Fiscal", nome: "Receita Federal, Analista-Tributário", cargo: "Tributário e Previdenciário", conteudo: "15 questões de 30 linhas", busca: "rfb",
    titulo: "Treino de Discursiva Receita Federal (Analista-Tributário)", curto: "RFB Analista", sub: "Analista-Tributário · FGV · prova 21/03/2027", vitrine: "rfbanalista", banca: "FGV", precoCheio: 257, precoPromo: 197, promoAte: "2026-12-31T23:59:59-03:00",
    texto: "resposta", minutos: 60, linhas: 30, gratisTema: "Amostra grátis · Serviço eventual, contribuições e multa de mora",
    gratisDesc: "O tema da aula gratuita: serviço eventual, contribuições e multa de mora. Questão discursiva de 20 a 30 linhas, 30 pontos.",
    gratisPdf: "/rfbanalista/tema-gratis.pdf",
    material: "Aula completa da questão discursiva e os enunciados dos 15 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FGV avalia a questão discursiva e como montar a resposta",
    recurso: "R$ 50 de desconto no recurso da discursiva da Receita Federal",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Código de Defesa do Contribuinte: o devedor contumaz", "Defesa contra auto de infração", "Prazo para lançar contribuições previdenciárias", "Compra de estabelecimento e grupo econômico", "Contratação de serviço de limpeza", "Folha de salários: o que entra na base da contribuição patronal", "Família no campo: previdência e ITR", "Contribuição descontada e não repassada", "Entidade beneficente: impostos, contribuições e deveres", "Certidão de regularidade para contratar com o Poder Público", "Quatro situações de filiação previdenciária", "Mudanças na lei depois do fato gerador", "Venda de imóvel por empresa com débito inscrito", "Trabalho na residência: Rosa e Paula", "Aumento de tributo e início da cobrança"] },
  "RFBAUDITOR": { area: "Fiscal", nome: "Receita Federal, Auditor-Fiscal", cargo: "Tributário e Legislação Aduaneira", conteudo: "15 questões de 30 linhas", busca: "rfb",
    titulo: "Treino de Discursiva Receita Federal (Auditor-Fiscal)", curto: "RFB Auditor", sub: "Auditor-Fiscal · FGV · prova 21/03/2027", vitrine: "rfbauditor", banca: "FGV", precoCheio: 257, precoPromo: 197, promoAte: "2026-12-31T23:59:59-03:00",
    texto: "resposta", minutos: 45, linhas: 30, gratisTema: "Amostra grátis · Importação por conta e ordem e por encomenda: quem é o contribuinte",
    gratisDesc: "O tema da aula gratuita: importação por conta e ordem e por encomenda: quem é o contribuinte. Questão discursiva de 20 a 30 linhas, 30 pontos.",
    gratisPdf: "/rfbauditor/tema-gratis.pdf",
    material: "Aula completa da questão discursiva e os enunciados dos 15 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FGV avalia a questão discursiva e como montar a resposta",
    recurso: "R$ 50 de desconto no recurso da discursiva da Receita Federal",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: ["Devedor contumaz no Código de Defesa do Contribuinte", "Decadência do lançamento e multa de ofício", "Dissolução irregular e sucessão: quem responde pelo crédito", "Medida cautelar fiscal", "Sigilo bancário, sigilo fiscal e representação para fins penais", "CBS e Imposto Seletivo na importação", "Programa OEA: adesão, benefícios e exclusão", "Remessa Conforme e tributação de remessas internacionais", "Interposição fraudulenta e pena de perdimento", "Admissão temporária para utilização econômica", "Auto de infração: impugnação, recurso e limites do julgador", "Venda de bens após a inscrição e falência do devedor", "Legalidade e anterioridade na mudança da carga tributária", "Território aduaneiro: onde a Receita Federal atua e com que autoridade", "Drawback e insumo que não foi exportado"] }
};
// Preço promocional com data (18/12/2026): vale precoPromo até promoAte e, depois, precoCheio. Igual ao preco_() do Apps Script.
Object.values(TREINOS).forEach(T => { if (T.promoAte) Object.defineProperty(T, "preco", { enumerable: true, get() { return new Date() <= new Date(T.promoAte) ? T.precoPromo : T.precoCheio; } }); });

// Formas de pagamento (10/12/2026): Pix pelo valor da tabela; cartão em até 12x com as taxas por conta do aluno
// (taxa do cartão + antecipação). Igual ao cartao_() do Asaas.gs: mudou lá, mude aqui.
function cartao(base, n) {
  const promo = new Date() < new Date("2027-03-03T00:00:00-03:00");
  const taxa = ((n === 1 ? 1.99 : n <= 6 ? 2.49 : 2.99) + (promo ? 0 : 1)) / 100;
  const ant = (n === 1 ? 0.0115 : 0.016) * (n + 1) / 2;
  const total = (base / (1 - ant) + 0.49) / (1 - taxa);
  const parcela = Math.ceil(total * 100 / n - 1e-6) / 100;
  return { parcela: parcela, total: Math.round(parcela * n * 100) / 100 };
}
function reais(v) { return "R$ " + v.toLocaleString("pt-BR", { minimumFractionDigits: 2, maximumFractionDigits: 2 }); }
function montaFormas(sel, base) {
  const antes = sel.value; sel.innerHTML = "";
  const add = (v, txt) => { const o = document.createElement("option"); o.value = v; o.textContent = txt; sel.appendChild(o); };
  add("pix", "Pix: " + reais(base));
  for (let n = 1; n <= 12; n++) { const k = cartao(base, n); add(String(n), n === 1 ? "Cartão em 1x: " + reais(k.total) : "Cartão em " + n + "x de " + reais(k.parcela) + " (total " + reais(k.total) + ")"); }
  if (antes) sel.value = antes;
  const pt = document.getElementById("parcelaTxt"); // parcela à vista, junto do preço (30/12/2026)
  if (pt) pt.textContent = "No cartão: 12x de " + reais(cartao(base, 12).parcela) + ".";
}
function formaEscolhida(sel) { return sel.value === "pix" ? { forma: "pix" } : { forma: "cartao", parcelas: Number(sel.value) }; }

// Cupons de parceiros (16/12/2026). O desconto é conferido e aplicado no servidor (Apps Script, ação "cupom");
// aqui só mostramos o preço. Link com ?cupom=CODIGO guarda o cupom neste aparelho por 30 dias.
const CUPOM = { codigo: "", precos: null };
function cupomGuardado() {
  try {
    const u = new URLSearchParams(location.search).get("cupom");
    if (u) localStorage.setItem("cupom_ad", JSON.stringify({ c: u.trim().toUpperCase(), em: Date.now() }));
    const g = JSON.parse(localStorage.getItem("cupom_ad") || "null");
    if (g && Date.now() - g.em < 30 * 864e5) return g.c;
  } catch (e) {}
  return "";
}
function comCupom(treino, base) { const v = CUPOM.precos && CUPOM.precos[treino]; return (v && v < base) ? v : base; }
function cupomEnviar() { return CUPOM.codigo ? { cupom: CUPOM.codigo } : {}; }
// Põe o campo "Cupom de desconto" antes da forma de pagamento. atualiza() redesenha preço e parcelas.
function ligaCupom(sel, atualiza) {
  if (!sel || document.getElementById("cupomBox")) return;
  const ref = sel.closest("label") || sel, box = document.createElement("div");
  box.id = "cupomBox"; box.style.cssText = "margin:0 0 14px";
  box.innerHTML = '<label style="' + (ref.getAttribute("style") || "") + ';margin-bottom:6px">Cupom de desconto <small>(se tiver)</small>' +
    '<span style="display:flex;gap:8px;align-items:stretch"><input type="text" id="cupomIn" autocomplete="off" placeholder="Ex.: MALU30" style="flex:1;text-transform:uppercase;margin:0">' +
    '<button type="button" id="cupomBtn" style="padding:0 16px;border:0;border-radius:10px;background:#e8792b;color:#fff;font-weight:700;cursor:pointer">Aplicar</button></span></label>' +
    '<div id="cupomMsg" style="font-size:14px;min-height:18px"></div>';
  ref.parentNode.insertBefore(box, ref);
  const inp = document.getElementById("cupomIn"), btn = document.getElementById("cupomBtn"), m = document.getElementById("cupomMsg");
  async function aplica(c, quieto) {
    c = String(c || "").trim().toUpperCase().replace(/\s+/g, "");
    if (!c) { CUPOM.codigo = ""; CUPOM.precos = null; m.textContent = ""; atualiza(); try { localStorage.removeItem("cupom_ad"); } catch (e) {} return; }
    btn.disabled = true; btn.textContent = "…";
    try {
      const r = await (await fetch(API, { method: "POST", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify({ acao: "cupom", cupom: c }) })).json();
      if (r.ok) {
        CUPOM.codigo = r.cupom; CUPOM.precos = r.precos; inp.value = r.cupom;
        try { localStorage.setItem("cupom_ad", JSON.stringify({ c: r.cupom, em: Date.now() })); } catch (e) {}
        m.style.color = "#1f8a4c"; m.textContent = "Cupom " + r.cupom + " aplicado: " + Math.round(r.desconto * 100) + "% de desconto no pacote.";
      } else { CUPOM.codigo = ""; CUPOM.precos = null; if (!quieto) { m.style.color = "#c0392b"; m.textContent = r.erro || "Cupom não encontrado."; } }
    } catch (e) { if (!quieto) { m.style.color = "#c0392b"; m.textContent = "Sem conexão. Tente de novo."; } }
    btn.disabled = false; btn.textContent = "Aplicar"; atualiza();
  }
  btn.addEventListener("click", () => aplica(inp.value));
  inp.addEventListener("keydown", ev => { if (ev.key === "Enter") { ev.preventDefault(); aplica(inp.value); } });
  const g = cupomGuardado(); if (g) { inp.value = g; aplica(g, true); }
}
// Preço na vitrine com cupom: "R$ 102,90" e o cheio riscado.
function mostraPrecoCupom(treino, base) {
  const v = comCupom(treino, base), fmt = x => "R$ " + (Number.isInteger(x) ? x : x.toFixed(2).replace(".", ","));
  const por = document.getElementById("precoPor"), de = document.getElementById("precoDe"), fx = document.getElementById("fixoPreco");
  if (v < base) {
    if (por) { if (!por.dataset.orig) por.dataset.orig = por.textContent; por.textContent = fmt(v); }
    if (de) { if (!de.dataset.orig) { de.dataset.orig = de.textContent; de.dataset.oc = de.classList.contains("oculto") ? "1" : ""; } de.textContent = fmt(base); de.classList.remove("oculto"); }
    if (fx) { if (!fx.dataset.orig) fx.dataset.orig = fx.textContent; fx.textContent = fmt(v); }
  } else {
    if (por && por.dataset.orig) por.textContent = por.dataset.orig;
    if (de && de.dataset.orig) { de.textContent = de.dataset.orig; de.classList.toggle("oculto", de.dataset.oc === "1"); }
    if (fx && fx.dataset.orig) fx.textContent = fx.dataset.orig;
  }
  return v;
}
cupomGuardado();

// apelidos de código (links antigos de aulas): ?treino=TRT4 → TRTS
(function(){ var A = { TRT4: "TRTS" };
  try { var u = new URL(location.href), t = (u.searchParams.get("treino") || "").toUpperCase();
    if (A[t]) { u.searchParams.set("treino", A[t]); history.replaceState(null, "", u.toString()); } } catch (e) {} })();
