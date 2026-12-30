# Rodadas de Discursiva — sistema (aprovado pelo Samuel em 11/11/2026)

> **ARTE (Samuel, 22/12/2026): IDENTIDADE 2027.** Carrossel, story e Reel da rodada usam o kit `fontes/identidade` (leia GUIA.md), série `aula` (verde-lousa): `capa_aula` + `interior` + `final` e `render_story`. Os HTMLs de `carrossel/` (navy e creme) e o `render_carrossel.py` ficam só como referência do CONTEÚDO de cada slide; não copie o visual. O Reel usa fundo verde-lousa #0F4A3C no lugar do navy. O PDF da aula continua no `build_aula.py`. No Drive, grave o .py da peça e o HTML do `salvar_html`.

Série semanal de aulas gratuitas em PDF, 3 trilhas × 5 rodadas = 15 rodadas, 1 por semana, alternando Controle → Fiscal → Policial.
Cada rodada = mini-aula da trilha (método, "aula bacana" baseada nas aulas já enviadas) + **2 temas inéditos**, cada um com enunciado, esqueleto, padrão de resposta, espelho e **texto definitivo completo** + palavra final com CTA de recurso.

## Calendário (publicação sexta 18h; story 18h15; anúncio sáb 18h47, R$ 20/dia × 5 dias, Mensagens, semelhantes aos seguidores, Brasil)
| # | Data | Trilha | Rodada | Tema 1 | Tema 2 |
|---|---|---|---|---|---|
| 1 | 13/11/2026 | Controle | 1 | Controle externo e interno na CF (arts. 70–75) | Governança pública (Dec. 9.203/2017) e das contratações (Lei 14.133, art. 11) |
| 2 | 20/11/2026 | Fiscal | 1 | Reforma tributária do consumo (EC 132/2023: IBS, CBS, IS, princípios) | Planejamento tributário × evasão (CTN, art. 116, p. ú.) |
| 3 | 27/11/2026 | Policial | 1 | Violência contra a mulher e a atuação policial (Lei 11.340/2006) | Câmeras corporais: transparência e proteção do policial |
| 4 | 04/12/2026 | Controle | 2 | Transparência pública (LAI + LRF, arts. 48 e 48-A) | LRF: despesa com pessoal e limitação de empenho |
| 5 | 11/12/2026 | Fiscal | 2 | Transação tributária (Lei 13.988/2020) | Conformidade cooperativa e o novo perfil da fiscalização |
| 6 | 18/12/2026 | Policial | 2 | Crime organizado e integração (Susp, Lei 13.675/2018) | Saúde mental do policial |
| 7 | 28/12/2026 (seg, por causa do Natal) | Controle | 3 | Planejamento das contratações (ETP, matriz de riscos, PCA) | Responsabilização: improbidade (Lei 14.230/2021) e tomada de contas especial |
| 8 | 04/01/2027 (seg, por causa do Ano-Novo) | Fiscal | 3 | Guerra fiscal do ICMS (LC 160/2017) e seu fim com o IBS | Tributação, progressividade e desigualdade |
| 9 | 08/01/2027 | Policial | 3 | Tecnologia na segurança pública (reconhecimento facial × privacidade) | Polícia comunitária e prevenção |
| 10 | 15/01/2027 | Controle | 4 | Avaliação de políticas públicas (CF, art. 37, § 16) | Auditoria governamental: achados (condição, critério, causa, efeito) e evidência |
| 11 | 22/01/2027 | Fiscal | 4 | Fiscalização com dados (NF-e, cruzamentos, IA) | Sigilo fiscal e compartilhamento de informações (CTN, art. 198) |
| 12 | 29/01/2027 | Policial | 4 | Sistema prisional e reincidência | Uso progressivo da força (Lei 13.060/2014) |
| 13 | 05/02/2027 | Controle | 5 | Gestão de riscos e controles internos (COSO, três linhas) | Integridade: Lei 12.846/2013 e programas de integridade |
| 14 | 12/02/2027 | Fiscal | 5 | Federalismo fiscal e o Comitê Gestor do IBS | Renúncia de receita (LRF, art. 14) |
| 15 | 19/02/2027 | Policial | 5 | Integração das forças de segurança (Susp) | Juventude, violência e prevenção |
Temas são o plano aprovado; a tarefa pode trocar um tema se o assunto ficar desatualizado (lei nova), registrando o motivo.

## Arquivos
- `build_aula.py conteudo/<area>_<n>.py` → `saida/<area>-<n>.pdf` (+ .html). Confere que o texto definitivo cabe nas linhas.
- `areas/<area>.py` → mini-aula da trilha (NOME, PALAVRA, SUBTITULO, PUBLICO, FORMATO_CURTO, PADRAO_BANCA, NOTA_DESCONTO, aula()). `controle.py` pronto. **fiscal.py** (base: docs/aulas/sefazsp.pdf e sefazal.pdf — estudo de caso/questão técnica de 30 l., FCC/Cebraspe/FGV) e **policial.py** (base: docs/aulas/pmsc.pdf e fontes/aula-pmsc-2026 — redação dissertativo-argumentativa de 20–30 l. com proposta, AOCP/Cebraspe/FGV) são criados na 1.ª rodada de cada trilha e reaproveitados depois (pode variar o recorte da mini-aula a cada rodada).
- `conteudo/<area>_<n>.py` → AREA, N_AREA, N_GERAL, DATA, PROXIMA, TEMAS (2), FONTES. Modelo: `conteudo/controle_1.py`.
- `carrossel/<area>-<n>.html` → 5 slides 1080×1350 + 1 story 1080×1920; `python3 render_carrossel.py carrossel/<area>-<n>.html <saida> foto.jpg` (fontes em /home/claude/carrossel/fonts — baixar Poppins/Lato do google/fonts se faltar). Modelo: `carrossel/controle-1.html` (capa navy com selo AULA GRATUITA · PDF, temas, calendário das trilhas, o que tem, prévia de conteúdo, CTA com foto).

## Publicação de cada rodada
1. PDF → `docs/rodadas/<area>-<n>.pdf` e cópia em `docs/rodadas/<area>.pdf` (link fixo da trilha, usado pela IA do direct); linha nova no TOPO de RODADAS em `docs/gratis.js` (site novo desde 30/12/2026; NÃO editar docs/index.html). O início e /gratis se montam sozinhos. Aula nova: topo de AULAS, no mesmo arquivo. Depois, suba o número de `gratis.js?v=` em docs/index.html e docs/gratis/index.html.
2. `posts/<data>-rodadas-<area>-<n>/` (slides, legenda.txt, post.json com palavra_chave) e `posts/<data>-story-rodadas-<area>-<n>/`.
3. Metricool (blogId 7469898): carrossel 18h, story 18h15, autoPublish true.
4. Planilha "Anúncios – controle semanal" (1niXBXQGUd0WHBea1JWwkjx4Q7Cmc-iUmtq09iZZz3A4): linha PLANEJADO — post da rodada, Mensagens, semelhantes aos seguidores (Brasil), R$ 20/dia × 5 dias, sobe no dia seguinte às 18h47.
5. Drive: Campanhas/Rodadas de Discursiva/<area>-<n>/ com o HTML do carrossel, a legenda e o PDF.

## Palavras-chave e entrega (fixas — não exigem mexer no InfluenciMax a cada semana)
CONTROLE → auditordiscursivas.com.br/rodadas/controle.pdf · FISCAL → /rodadas/fiscal.pdf · POLICIAL → /rodadas/policial.pdf. Todas as rodadas: auditordiscursivas.com.br (seção "Rodadas de Discursiva").
InfluenciMax (11/11/2026): comentários em qualquer post — RODADAS · CONTROLE 30771, RODADAS · FISCAL 30775, RODADAS · POLICIAL 30776 (resposta pública + DM com botão do link fixo + IA pós-aula). Direct: a Porta de entrada (26757) já reconhece CONTROLE/FISCAL/POLICIAL e manda o link. fiscal.pdf e policial.pdf são avisos provisórios até a 1.ª rodada de cada trilha.
Exceção da Rodada 1: anúncio sobe seg 16/11 18h47 (a semana 09–15/11 já estava no teto com o TCE-PE).

## Regras vigentes (prevalecem sobre o texto acima)
- **CTA (16/11/2026):** a Meta rejeitou o anúncio da Rodada 1 por "Comente CONTROLE ... de graça". Nenhuma peça (slides, story, Reel, legenda, 1.º comentário, PDF) usa "Comente <PALAVRA>": o CTA é sempre **"Mande <PALAVRA> no direct"**. A automação de comentários continua ligada. O build_aula.py já usa "mande <PALAVRA> no direct" (ajustado em 18/11/2026).
- **Anúncio (13/11 e 16/11/2026):** R$ 100 por rodada, divididos em R$ 50 no carrossel (R$ 10/dia × 5) e R$ 50 no Reel (R$ 10/dia × 5); cada um sobe NO DIA da sua publicação, na rodada das 18h47 da tarefa "Anúncios · acompanhamento diário". Teste de canal: Rodada 1 Controle = Gerenciador; Rodada 2 (Fiscal 1) = Turbinar. Depois vale o vencedor registrado na planilha.
- **Reel da rodada (16/11/2026):** vídeo dos 5 slides (1080×1920, 20–40 s, sem áudio próprio, música do Instagram via Metricool), publicado no dia seguinte ao carrossel às 12h (13h30 se houver outro post de feed/Reel a menos de 3 h), **fora da grade** (showReelOnFeed false), em posts/<data+1>-reel-rodadas-<area>-<n>/; anunciado pelo Gerenciador como publicação existente.
- **Horário (18/11/2026):** se houver outro post de feed a menos de 3 h das 18h no dia da rodada, o carrossel vai às 19h30 e o story às 19h45 (ex.: Fiscal 1, em 20/11, por causa do carrossel do catálogo de aulas às 18h).
- Modelo de carrossel com o CTA novo: carrossel/fiscal-1.html (controle-1.html é anterior à regra e ainda tem "Comente").
- Mini-aulas prontas: areas/controle.py, areas/fiscal.py (base: aulas SEFAZ-SP 2026 e SEFAZ-AL 2026) e areas/policial.py (base: aula PM-SC 2026; criada em 25/11/2026).
- Policial 1 (27/11/2026): Tema 1 recortado para "Desafios para a efetividade das medidas protetivas de urgência" (a aula PM-SC já tinha o papel da PM na violência doméstica; incorpora Lei 14.994/2024 e Lei 15.125/2025). Carrossel às 21h (story 21h15) porque 27/11 já tinha carrossel às 18h e Reel às 19h30 — quando 19h30 também estiver ocupado, usar o próximo horário livre à noite.
- Modelo de carrossel mais recente: carrossel/policial-1.html.

## Calendário vigente (regra do Samuel, 26/11/2026 — substitui a tabela acima a partir da rodada 4)
4 trilhas em rodízio: Controle → Fiscal → Policial → **Tribunais** (TRT, TRE, TRF — Analista e Técnico Judiciário). Publicação sexta 18h, story 18h15, Reel no dia seguinte 12h (fora da grade). Controle/Fiscal/Policial seguem os temas da tabela acima na ordem da trilha (rodada n da trilha = linha n da trilha).
| # | Data | Trilha | Rodada | Temas |
|---|---|---|---|---|
| 4 | 04/12/2026 | Tribunais | 1 | Terceirização na Administração e responsabilidade subsidiária (estudo de caso) · IA no Judiciário (redação) — publicada 19h30 (story 19h45) e Reel 05/12 13h30, por causa de outros posts no horário |
| 5 | 11/12/2026 | Controle | 2 | Transparência (LAI + LRF) · LRF: despesa com pessoal (caso de município) e limitação de empenho — publicada 19h30 (story 19h45) e Reel 12/12 13h30, por causa de outros posts no horário |
| 6 | 18/12/2026 | Fiscal | 2 | Transação tributária (caso com as contas do art. 11 da Lei 13.988/2020) · Conformidade cooperativa (LC 225/2026: Confia e devedor contumaz) — carrossel 18h (story 18h15) e Reel 19/12 13h30, por causa do Reel das 12h |
| 7 | 28/12/2026 (seg, Natal) | Policial | 2 | Integração das forças contra o crime organizado (Susp + Lei Antifacção) · Saúde mental do policial como dever institucional — carrossel 18h (story 18h15) e Reel 29/12 13h30, por causa do Reel das 12h |
| 8 | 04/01/2027 (seg, Ano-Novo) | Tribunais | 2 | Foco TRF3 (Vunesp): anulação de vantagem e reposição ao erário (questão prática) · Linguagem simples e acesso à Justiça (redação) — carrossel 18h (story 18h15) e Reel 05/01 12h |
| 9 | 08/01/2027 | Controle | 3 | |
| 10 | 15/01/2027 | Fiscal | 3 | |
| 11 | 22/01/2027 | Policial | 3 | |
| 12 | 29/01/2027 | Tribunais | 3 | |
| 13 | 05/02/2027 | Controle | 4 | |
| 14 | 12/02/2027 | Fiscal | 4 | |
| 15 | 19/02/2027 | Policial | 4 | |
| 16 | 26/02/2027 | Tribunais | 4 | |
Depois, o rodízio continua semanal (sexta) com os temas restantes e temas novos pesquisados.

## Trilha Tribunais (criada em 02/12/2026, Rodada 4)
- `areas/tribunais.py`: NOME "Tribunais", PALAVRA "TRIBUNAIS", PADRAO_BANCA "padrão FCC". Mini-aula: dois formatos (estudo de caso para Área Judiciária/Oficial de Justiça; redação para os demais), grade pública da redação FCC (Tema 7,00 = recorte 2,00 + interpretação 2,00 + progressão 3,00; norma-padrão 3,00), roteiro de 4 passos e o parágrafo resposta + fundamento + aplicação. Base: Edital n.º 01/2026 do TRT-4 (FCC; prova 31/01/2027), lido para a aula TRT-4 (Drive: Campanhas/Aulas PDF/2026-11-28 - Aula TRT-4, fontes.md).
- Escolha dos temas da Rodada 1 (Tribunais): concurso de tribunal mais próximo = TRT-4 (FCC), que cobra estudo de caso (códigos 01 e 02) e redação (03 a 23). Por isso, 1 tema de cada formato, sem repetir os da aula TRT-4 (execução/grupo econômico, oficial de justiça, desconexão). Tema 1: terceirização e responsabilidade subsidiária — STF, Tema 1.118 (RE 1.298.647, 12/2/2025; ficha "Informação à sociedade" do STF), Lei 14.133/2021, art. 121 (legjur, texto conferido), Súmula 331 do TST. Tema 2: IA no Judiciário — Resolução CNJ n.º 615/2025 (atos.cnj.jus.br/atos/detalhar/6001: arts. 10, 19 e 33).
- Nas próximas rodadas da trilha, alternar TRT (trabalhista), TRE (eleitoral) e TRF (administrativo/processual) e conferir o edital do tribunal mais próximo em concursos.md.
- `build_aula.py` (02/12/2026): texto fala em 4 trilhas; capa sem "de 5"; `apresentacao=None` omite o quesito de apresentação (espelho FCC); `aspectos=[]` + `extra` para redação sem itens.
- Palavra TRIBUNAIS → auditordiscursivas.com.br/rodadas/tribunais.pdf. Inrō: cenários "RODADAS TRIBUNAIS · Comentários" (43325) e "· Resposta em story" (43326), ligados pela Central de Marketing.
- Modelo de carrossel mais recente: carrossel/tribunais-1.html (não existe controle-1-anuncio.html; usar este).

## Anúncio (regra de 29/11/2026 — substitui a regra de R$ 100/rodada acima)
Cada rodada ganha UM anúncio de 10 dias, cerca de R$ 150 no total, com o carrossel E o Reel no mesmo anúncio (Gerenciador, "Usar posts existentes", objetivo Mensagens). A tarefa "Rodadas de Discursiva" só registra a linha PLANEJADO na planilha; quem sobe, aumenta e pausa é a tarefa "Anúncios · acompanhamento diário".

## Controle 2 (Rodada 5, 11/12/2026)
- Tema 1: texto dissertativo (LAI: regra × exceção, transparência ativa e passiva; LRF arts. 48, 48-A e 73-C; controle social). Tema 2: situação hipotética de município (Executivo a 52% e 55% da RCL: alerta 48,6%, prudencial 51,3%, limite 54%; art. 23 + CF, art. 169; ADI 2.238 afastou redução de jornada com redução de vencimentos; limitação de empenho do art. 9.º).
- Fontes conferidas: LRF (texto compilado do Planalto, Lcp101.htm), LAI (Planalto, L12527.htm), STF Tema 483 (ARE 652.777), ADI 2.238 (julgada em 24/6/2020). O § 3.º do art. 9.º (Executivo limita os demais Poderes) não foi usado: consta "Vide ADI 2238".
- Carrossel: carrossel/controle-2.html (modelo tribunais-1). Reel: slide 01 com gancho "Prefeitura estourou o limite de pessoal: e agora?" (3,5 s) → 04 → 03 → 02 → 05, 28 s, feito com PIL + ffmpeg (fundo navy, slide em y=285, @auditor_discursivas embaixo).
- Modelo de carrossel mais recente: carrossel/controle-2.html.

## Fiscal 2 (Rodada 6, 18/12/2026)
- Tema 1: estudo de caso (Ômega Ltda., R$ 40 mi em dívida ativa: 12 de principal e 28 de acréscimos, difícil recuperação). Pedidos de 80% de desconto, 150 parcelas e manter a ação anulatória → teto de 65% do total sem tocar o principal (desconto máx. 26 mi, saldo 14 mi), 120 meses (70%/145 só PF, ME, EPP), prejuízo fiscal até 70% do saldo (9,8 mi); compromisso de desistir/renunciar, confissão, extinção só com cumprimento integral, rescisão e 2 anos sem nova transação. Tema 2: texto dissertativo sobre conformidade cooperativa (CF, art. 145, § 3.º; LC 225/2026, arts. 1.º, 2.º, 3.º, VII e XX, 11, 13, 18 a 28).
- Fontes conferidas: Lei 13.988/2020 (texto compilado do Planalto, arts. 1.º a 6.º, 11 e 16; redação da Lei 14.375/2022); LC 225/2026 (Planalto, Lcp225.htm, até o art. 26, e legjur para os arts. 19 a 29 — Confia); Receita Federal (notícias de fev./2026 sobre a 1.ª edição do Confia, 40 vagas, e de jun./2026 sobre a Portaria RFB 695/2026). Sintonia e OEA citados só pelo art. 18 (arts. 30 a 39 não conferidos no texto oficial).
- Carrossel: carrossel/fiscal-2.html. Reel: gancho "Pediu 80% de desconto na dívida: o fisco pode dar?" (3,5 s) → 04 → 03 → 02 → 05, 28 s.
- Fontes de render: copiar fontes/rodadas-discursiva/fonts/*.ttf para /home/claude/carrossel/fonts (o render_carrossel.py lê de lá).
- Modelo de carrossel mais recente: carrossel/fiscal-2.html.

## Policial 2 (Rodada 7, 28/12/2026) — 1.ª rodada na identidade 2027
- Tema 1: redação sobre a integração das forças de segurança como condição para enfrentar o crime organizado. Fundamentos: CF, art. 144; Lei 13.675/2018 (arts. 1.º, 5.º, IV e VIII, 6.º, VII e X — texto do Planalto); Lei 15.358/2026, Lei Antifacção (sancionada em 24/3/2026: "domínio social estruturado", 20 a 40 anos; perda de bens em alguns casos sem condenação; Banco Nacional de Dados de Organizações Criminosas integrado às bases estaduais — Agência Senado 25/3/2026 e Agência Gov 24/3/2026; a íntegra no Planalto não foi lida, por isso o texto cita só esses pontos); Operação Carbono Oculto (28/8/2025, cerca de 1.400 agentes, R$ 52 bi movimentados por postos 2020–2024 — Correio Braziliense e InfoMoney).
- Tema 2: redação sobre a saúde mental do policial como dever institucional. Fundamentos: Anuário FBSP 2026 (110 suicídios de policiais em 2025, 126 em 2024 — Jornal de Brasília 29/7/2026 e Revista Oeste 27/7/2026); Lei 14.531/2023, que incluiu o art. 42-A na Lei 13.675/2018 (Pró-Vida: diretrizes de prevenção da violência autoprovocada e do suicídio, atendimento não compulsório, discrição, acompanhamento psicológico regular, prevenção primária/secundária/terciária). Os números de policiais mortos em confronto em 2025 divergem entre as reportagens: não usados.
- Arte: kit fontes/identidade, série aula (carrossel/policial-2.py). Reel: carrossel/policial-2-reel.py (fundo verde-lousa #0F4A3C, gancho "Crime organizado na redação: o que a banca quer ver?" 3,5 s → 04 → 03 → 02 → 05, 28 s).
- Modelo mais recente: carrossel/policial-2.py (identidade 2027).

## Tribunais 2 (Rodada 8, 04/01/2027) — foco TRF3 (Vunesp)
- Escolha: concursos de tribunal mais próximos em concursos.md = TRT-8 (17/01, FCC), TRT-4 e TRF3 (ambos 31/01). A Rodada 1 já foi TRT/FCC; pela alternância TRT → TRE → TRF e por não haver TRE com prova próxima, a Rodada 2 foi para o **TRF3** (Vunesp): Analista = 1 questão prática (até 30 l., 0–10, mín. 5,00); Técnico = redação dissertativo-argumentativa (critérios A tema, B estrutura, C expressão, D coesão; ≤ 20 l. não alcança nota máxima em C e D; sem proposta de intervenção). Fonte: Edital NI 1/2026 do TRF3 (PDF oficial no trf3.jus.br), itens 9.26–9.57, 11, 12 e 15.
- Mini-aula: variante `trf3` em areas/tribunais.py (`VARIANTES`), ligada por `VARIANTE = 'trf3'` no conteudo. `build_aula.py` aplica a variante (30/12/2026); sem VARIANTE, nada muda.
- Tema 1 (questão prática, Direito Administrativo do edital: Lei 8.112 e Lei 9.784): servidor de universidade federal com gratificação paga por erro de interpretação desde mar./2022 + adicional de férias em dobro por falha do sistema; ofício de 10/11/2026 cancela e desconta tudo em parcela única. Fundamentos conferidos: Lei 9.784, arts. 2.º, 53, 54 e §§ 1.º e 2.º (Planalto); Lei 8.112, art. 46 e §§ 1.º e 2.º (Planalto, compilado, redação MP 2.225-45/2001); STF Tema 138 (Damásio; RE 594.296, julgado em 21/9/2011); STJ Temas 531 (REsp 1.244.182/PB) e 1.009 (REsp 1.769.306/AL) — Dizer o Direito e Damásio. Modulação do Tema 1.009 não conferida: não usada.
- Tema 2 (redação): linguagem simples no Judiciário — Lei 15.263/2025, arts. 1.º, 4.º e 5.º (Planalto).
- Arte: carrossel/tribunais-2.py (kit identidade, série aula). Reel: carrossel/tribunais-2-reel.py (gancho "Pagaram a mais ao servidor: ele tem de devolver?" 3,5 s → 04 → 03 → 02 → 05, 28 s).
- Próxima de Tribunais (Rodada 12, 29/01): TRE (eleitoral) ou TRT, conforme concursos.md.
