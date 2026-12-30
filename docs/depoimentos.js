// Resultados e depoimentos de recurso: página /resultados, início e /recurso (30/12/2026).
// SAIU RESULTADO DE UM CONCURSO: acrescente um bloco NO TOPO e suba o ?v= de depoimentos.js em docs/index.html, docs/recurso/index.html e docs/resultados/index.html.
// REGRAS DO SAMUEL: palavras reais do aluno, sem nome, @, foto, cargo ou nota exata (só o ganho); corte com […]; comparar com o concurso inteiro quando houver lista oficial;
// só os ganhos (no TCE-SC, só "14 alunos"); quem disse que não quer fica de fora; nada de posição em cota ou outro dado sensível.
// falas: { t: texto, g: ganho (opcional), inicio: true = aparece no início, recurso: true = aparece em /recurso } (3 de cada, de concursos diferentes)
const RESULTADOS = [
  { concurso: "SEDUC-AL", banca: "Cebraspe", quando: "dezembro de 2026", numero: "8 de 8", resumo: "Todos os meus alunos subiram de nota, de 0,2 a 3,4 pontos. Um deles estava abaixo do mínimo e saiu da eliminação. No concurso inteiro, subiu 1 em cada 4 (793 de 3.132 candidatos com discursiva corrigida).",
    fonte: "Comparação das notas dos Editais nº 6 e nº 7.",
    falas: [
      { t: "O recurso foi muito bem estruturado, fui bem orientado. A análise foi minuciosamente colocada.", inicio: true },
      { t: "Achei bem construído e estruturado. Ademais, o atendimento foi rápido e atencioso.", recurso: true },
      { t: "Estava verificando agora as duas produções, a sua ficou infinitamente melhor.", nota: "Aluno que encomendou dois recursos da mesma redação e comparou" },
      { t: "Gostei bastante do seu atendimento." }
    ] },
  { concurso: "TCE-PE", banca: "FGV", quando: "dezembro de 2026", numero: "+23 pontos", resumo: "Somados por 5 alunos na discursiva. O maior ganho foi de 5,5, com aprovação. Outro aluno chegou à nota máxima e entrou nas vagas.",
    fonte: "Resultados informados pelos alunos.",
    falas: [
      { t: "Passando pra agradecer pela sua ajuda!! Consegui ser aprovada na discursiva!!! Minha pontuação passou de 7,5 para 13.", g: "+5,5", inicio: true },
      { t: "Realmente seu trabalho foi muito eficaz e personalizado, cujo efeito imediato foi a recuperação de 4 pontos, o que me deixou dentro das vagas.", g: "+4" },
      { t: "Conseguimos os 4 pontos pedidos e eu subi a classificação. […] Fui da posição 24 para a posição 15.", g: "+4", recurso: true },
      { t: "Ganhamos 4 pontos. Muita coisa! […] Manda meus agradecimentos ao Samuel! Ele foi sensacional.", g: "+4" }
    ] },
  { concurso: "TCE-SC", banca: "FGV", quando: "outubro de 2026", numero: "14 alunos", resumo: "Ganharam pontos na discursiva com o recurso. O maior ganho foi de 5,5.",
    fonte: "Resultados informados pelos alunos.",
    falas: [
      { t: "Ganhei 5,5 e subi 6 posições. Melhorou bastante a minha pontuação.", g: "+5,5" },
      { t: "Consegui mais 4 pontos, fiquei super feliz. […] Subi 47 posições na discursiva com esses 4 pontos. […] Valeu demais fazer os recursos.", g: "+4", inicio: true, recurso: true },
      { t: "Ganhamos 3 pontos!! Subimos algumas posições. […] Feliz demais! Muito obrigado por toda a tua ajuda e profissionalismo!!", g: "+3" },
      { t: "Ganhei 2,5 pontos a mais. […] Muito obrigado pelo apoio!!!", g: "+2,5" },
      { t: "Aumentou 2 pontos! […] E minha colocação subiu tb! Obrigada! Excelente trabalho!!!!", g: "+2" },
      { t: "Consegui 1,5. […] A gente sempre quer mais né, mas já fiquei feliz.", g: "+1,5" },
      { t: "Deu boa. Conseguimos ganhar 1,5 ponto com os recursos.", g: "+1,5" },
      { t: "Fiquei muito satisfeito: com uma concorrência tão acirrada, cada ponto vale muito. Agradeço pelo seu empenho, desempenho e acessibilidade na confecção do recurso!", g: "+1" }
    ] }
];
