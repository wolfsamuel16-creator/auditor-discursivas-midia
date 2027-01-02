// PDFs gratuitos do site (início e /gratis). RODADA NOVA: acrescente a linha NO TOPO de RODADAS. AULA NOVA: no topo de AULAS.
// area: "Fiscal" | "Controle" | "Tribunais" | "Legislativo" | "Policial". Campanha encerrada: tire a linha. Suba o ?v= em docs/index.html e docs/gratis/index.html.
const RODADAS = [
  { area: "Tribunais", titulo: "Tribunais, rodada 2", texto: "Anulação de vantagem e reposição ao erário (TRF3, questão prática). Linguagem simples e acesso à Justiça.", pdf: "/rodadas/tribunais-2.pdf" },
  { area: "Policial", titulo: "Policial, rodada 2", texto: "Crime organizado e integração das forças (Susp e Lei Antifacção). Saúde mental do policial.", pdf: "/rodadas/policial-2.pdf" },
  { area: "Fiscal", titulo: "Fiscal, rodada 2", texto: "Transação tributária (Lei 13.988/2020). Conformidade cooperativa (LC 225/2026).", pdf: "/rodadas/fiscal-2.pdf" },
  { area: "Controle", titulo: "Controle, rodada 2", texto: "Transparência (LAI e LRF). Despesa com pessoal e limitação de empenho.", pdf: "/rodadas/controle-2.pdf" },
  { area: "Tribunais", titulo: "Tribunais, rodada 1", texto: "Terceirização e responsabilidade subsidiária. IA no Judiciário.", pdf: "/rodadas/tribunais-1.pdf" },
  { area: "Policial", titulo: "Policial, rodada 1", texto: "Medidas protetivas de urgência. Câmeras corporais.", pdf: "/rodadas/policial-1.pdf" },
  { area: "Fiscal", titulo: "Fiscal, rodada 1", texto: "Reforma tributária (IBS, CBS e IS). Planejamento e evasão.", pdf: "/rodadas/fiscal-1.pdf" },
  { area: "Controle", titulo: "Controle, rodada 1", texto: "Controle externo e interno. Governança pública.", pdf: "/rodadas/controle-1.pdf" }
];
const AULAS = [
  { area: "Outros", titulo: "CETESB", texto: "Nível superior, redação, FCC", pdf: "/aulas/cetesb.pdf" },
  { area: "Outros", titulo: "DPDF", texto: "Analista de Apoio à Assistência Judiciária, Instituto ACCESS", pdf: "/aulas/dpdf.pdf" },
  { area: "Tribunais", titulo: "TJ-SP", texto: "Escrevente, redação, Vunesp", pdf: "/aulas/tjsp.pdf" },
  { area: "Outros", titulo: "Banco Central", texto: "Técnico, redação, FGV", pdf: "/aulas/bcb.pdf" },
  { area: "Outros", titulo: "ANPD", texto: "Especialista em Regulação, Cebraspe", pdf: "/aulas/anpd.pdf" },
  { area: "Fiscal", titulo: "Receita Federal, Auditor-Fiscal", texto: "FGV", pdf: "/aulas/rfbauditor.pdf" },
  { area: "Fiscal", titulo: "Receita Federal, Analista-Tributário", texto: "FGV", pdf: "/aulas/rfbanalista.pdf" },
  { area: "Fiscal", titulo: "SEFAZ-AL", texto: "Auditor Fiscal, Cebraspe", pdf: "/aulas/sefazal.pdf" },
  { area: "Fiscal", titulo: "ISS Manaus", texto: "Peça prática, FCC", pdf: "/aulas/manaus.pdf" },
  { area: "Fiscal", titulo: "SEFAZ-SP", texto: "APOFP, FCC", pdf: "/aulas/sefazsp.pdf" },
  { area: "Legislativo", titulo: "Câmara dos Deputados", texto: "Analista Legislativo, Cebraspe", pdf: "/aulas/camara.pdf" },
  { area: "Tribunais", titulo: "TJ-PB", texto: "Analista Judiciário, FGV", pdf: "/aulas/tjpb.pdf" },
  { area: "Tribunais", titulo: "TRT-8", texto: "Redação, FCC", pdf: "/aulas/trt8.pdf" },
  { area: "Tribunais", titulo: "TRT-4", texto: "Redação, FCC", pdf: "/aulas/trt4.pdf" },
  { area: "Controle", titulo: "Área de controle", texto: "Tribunais de contas e controladorias, Cebraspe e FGV", pdf: "/aulas/controle.pdf" },
  { area: "Controle", titulo: "CGU", texto: "Auditor Federal de Finanças e Controle, Cebraspe", pdf: "/aulas/cgu.pdf" },
  { area: "Controle", titulo: "TCDF", texto: "Analista, Cebraspe", pdf: "/aulas/tcdf.pdf" },
  { area: "Controle", titulo: "TCE-MA", texto: "Auditor Estadual de Controle Externo, Cebraspe", pdf: "/aulas/tcema.pdf" },
  { area: "Policial", titulo: "PM-SP", texto: "Redação, Vunesp", pdf: "/aulas/pmsp.pdf" },
  { area: "Policial", titulo: "CBM-PE", texto: "Redação, Instituto AOCP", pdf: "/aulas/cbmpe.pdf" },
  { area: "Policial", titulo: "PM-PE e PC-PE", texto: "Redação, Instituto AOCP e Cebraspe", pdf: "/aulas/pernambuco.pdf" },
  { area: "Policial", titulo: "CFO PM-MG", texto: "Redação, banca própria", pdf: "/aulas/pmmg.pdf" },
  { area: "Policial", titulo: "PM-AL e CBM-AL", texto: "Cebraspe", pdf: "/aulas/alagoas.pdf" },
  { area: "Policial", titulo: "PM-SC", texto: "Soldado, Instituto AOCP", pdf: "/aulas/pmsc.pdf" }
];
