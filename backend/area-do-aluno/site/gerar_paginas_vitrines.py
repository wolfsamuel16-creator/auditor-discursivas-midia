# Gera docs/pc-pe e docs/pm-pe a partir de docs/sefaz-al (mesmo visual e mesmo fluxo).
# Uso: python3 gerar_paginas.py <docs>
import sys, os, re, shutil, html

DOCS = sys.argv[1]
SRC = os.path.join(DOCS, "sefaz-al")
API_SEFAZ = "https://script.google.com/macros/s/AKfycbzoCCSV6Mby7zHqYniB0g1dp3xsZOz4js1RBaGB7RgXGVcaxikH8OueI_CfzS1oGKBK/exec"
API_PE = os.environ.get("API_PE", "COLAR_AQUI_A_URL_DO_APPS_SCRIPT_PE")

CONF = {
  "pc-pe": dict(
    cod="PC-PE", chave="pcpe", nome="PC-PE", nome_longo="Treino de Discursiva PC-PE",
    banca="Cebraspe", linha_concurso="PC-PE 2026, Agente e Escrivão de Polícia, banca Cebraspe",
    titulo_h1="Treine a redação da PC-PE com correção em até 2 horas",
    lead="Você escreve à mão, manda a foto e recebe a correção no formato do Cebraspe: nota estimada por aspecto, o desconto por erros de língua, o que faltou e um parágrafo seu reescrito.",
    prova="07/03/2027", prova_curta="07/03", formato="redação de até 30 linhas, 30 pontos",
    linhas=30, minutos=60, unidade="redação", unidade_pl="redações",
    meta_desc="Redação da PC-PE (Cebraspe): escreva à mão, envie a foto e receba em até 2 horas a correção com nota estimada por aspecto e desconto por erros. Teste grátis.",
    tema_padrao="Tema inédito no padrão Cebraspe, sobre segurança pública, com a folha de 30 linhas.",
    escrever="Planejamento, texto e revisão, à mão. Na prova, a redação divide as 4 horas com a objetiva.",
    espelho="Nota estimada por aspecto (conceitos de 0 a 3) e o desconto por erros de língua.",
    padrao="Os aspectos que a banca cobra e o que cada um espera.",
    aula_tema="O assunto explicado, com dados e leis, e como montar as 30 linhas.",
    gratis_txt="Um tema de segurança pública (tráfico de pessoas), redação de até 30 linhas, 30 pontos. Você cria a sua área do aluno com nome, e-mail e senha, envia a foto e baixa a devolutiva completa ali mesmo, igual à do pacote. Uma correção grátis por e-mail.",
    gratis_passo="Segurança pública: tráfico de pessoas. Redação de até 30 linhas, 30 pontos. À mão, em até 60 minutos.",
    gratis_tema="Amostra grátis · Tráfico de pessoas",
    metodo="Como o Cebraspe corrige a redação (aspectos, conceitos de 0 a 3 e a fórmula do desconto por erros), o roteiro de planejamento, o parágrafo que pontua e a divisão das 30 linhas.",
    temas_desc="Os assuntos de segurança pública com mais chance de cair em 2027, com dados do Anuário 2026, leis recentes e fatos de Pernambuco.",
    temas=["A PEC da Segurança Pública e o Susp na Constituição",
           "Gestão por resultados: metas, dados e monitoramento",
           "Letalidade policial e controle do uso da força",
           "A prova técnica na investigação criminal",
           "Roubo e furto de celulares e o mercado de receptação",
           "Prisões, facções e a reinserção do egresso",
           "A vitimização letal da juventude negra",
           "A Lei Orgânica Nacional das Polícias Civis",
           "Controle de armas de fogo e violência armada",
           "Subnotificação, confiança e atendimento à vítima"],
    faq_nota="Não. É uma nota estimada pelo critério do Cebraspe: conteúdo por aspecto, em conceitos de 0 a 3, menos o desconto por erros de língua (NC − 6 × erros ÷ linhas). Serve para você ver onde perde ponto e o que mudar.",
    recurso="R$ 50 de desconto no recurso da redação da PC-PE, feito pelo Samuel.",
    recurso_curto="R$ 50 de desconto no recurso da redação da PC-PE",
    pre_ate="2026-12-21", pre_ate_txt="21/12/2026", cheio_desde="2026-12-22", cheio_desde_txt="22/12",
    cargo=False,
  ),
  "pm-pe": dict(
    cod="PM-PE", chave="pmpe", nome="PM-PE", nome_longo="Treino de Redação PM-PE",
    banca="Instituto AOCP", linha_concurso="PM-PE 2026, Soldado e 2º Tenente, banca Instituto AOCP",
    titulo_h1="Treine a redação da PM-PE com correção em até 2 horas",
    lead="Você escreve à mão, manda a foto e recebe a correção pelos 4 critérios do edital do Instituto AOCP: nota estimada, os erros marcados, o que faltou e um parágrafo seu reescrito.",
    prova="21/02/2027", prova_curta="21/02", formato="redação de 15 a 20 linhas",
    linhas=20, minutos=50, unidade="redação", unidade_pl="redações",
    meta_desc="Redação da PM-PE (Instituto AOCP): escreva à mão, envie a foto e receba em até 2 horas a correção pelos 4 critérios do edital. Teste grátis.",
    tema_padrao="Proposta inédita no padrão do Instituto AOCP, com textos de apoio e a folha de 20 linhas.",
    escrever="Planejamento, texto e revisão, à mão. Na prova, a redação divide as 5 horas com a objetiva.",
    espelho="Nota estimada nos 4 critérios do edital (Soldado: 40 pontos; 2º Tenente: 30) e os erros de língua marcados.",
    padrao="O recorte do tema e a abordagem que a banca espera.",
    aula_tema="O assunto explicado, com dados e leis, e como montar as 20 linhas.",
    gratis_txt="Um tema social (abandono escolar no ensino médio), redação de 15 a 20 linhas, no padrão do Instituto AOCP. Você cria a sua área do aluno com nome, e-mail e senha, envia a foto e baixa a devolutiva completa ali mesmo, igual à do pacote. Uma correção grátis por e-mail.",
    gratis_passo="Tema social: abandono escolar no ensino médio. Redação de 15 a 20 linhas. À mão, em até 50 minutos.",
    gratis_tema="Amostra grátis · Abandono escolar no ensino médio",
    metodo="Como o Instituto AOCP corrige (os 4 critérios, o que zera a redação e o desconto por erros), o roteiro de planejamento e como encaixar introdução, dois argumentos e conclusão em 20 linhas.",
    temas_desc="Temas sociais e de segurança, escolhidos pelo histórico da banca e pelo que está em evidência em 2026: dados do Anuário, do Censo e da PNAD, leis recentes e fatos de Pernambuco.",
    temas=["Feminicídio",
           "Golpes digitais",
           "Racismo",
           "Crianças e adolescentes no ambiente digital",
           "Apostas online e endividamento das famílias",
           "Desinformação na era da inteligência artificial",
           "Inclusão das pessoas com deficiência",
           "Violência entre torcidas organizadas",
           "Trabalho infantil",
           "Segurança alimentar e o Mapa da Fome"],
    faq_nota="Não. É uma nota estimada pelos 4 critérios do edital do Instituto AOCP (tema e argumentação, coerência e coesão, estrutura e língua). Serve para você ver onde perde ponto e o que mudar.",
    recurso="R$ 50 de desconto no recurso da redação da PM-PE, feito pelo Samuel.",
    recurso_curto="R$ 50 de desconto no recurso da redação da PM-PE",
    pre_ate="2027-01-11", pre_ate_txt="11/01/2027", cheio_desde="2027-01-12", cheio_desde_txt="12/01",
    cargo=True,
  ),
}

def rep(s, a, b, n=1):
    c = s.count(a)
    assert c >= 1, ("não achei", a[:80])
    if n == 1: assert c == 1, ("mais de um", a[:80], c)
    return s.replace(a, b)

def api_js(s, c):
    s = rep(s, API_SEFAZ, API_PE)
    s = rep(s, 'const API = "' + API_PE + '";', 'const API = "' + API_PE + '";\nconst CONCURSO = "' + c["cod"] + '";')
    s = s.replace('body: JSON.stringify(dados) }', 'body: JSON.stringify(Object.assign({ concurso: CONCURSO }, dados)) }')
    s = s.replace('"sefazal_t"', '"policial_t"').replace('"sefazal_pagando"', '"policial_pagando"')
    return s

def preco_js(s, c):
    return s.replace('new Date("2026-12-10T00:00:00-03:00")', 'new Date("' + c["cheio_desde"] + 'T00:00:00-03:00")')

def comum(s, c):
    s = s.replace("Treino de Discursiva SEFAZ-AL", c["nome_longo"]).replace("Treino SEFAZ-AL", "Treino " + c["nome"])
    s = s.replace("Posso digitar a resposta?", "Posso digitar a redação?")
    s = s.replace("Ex.: o quesito 2 considerou que eu não citei a lei, mas citei na linha 12.",
                  "Ex.: o critério 1 disse que fugi do recorte, mas tratei dele na linha 3." if c["cargo"] else "Ex.: o aspecto 2 considerou que eu não citei a lei, mas citei na linha 12.")
    return s

def vendas(c):
    s = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
    e = html.escape
    s = rep(s, "<title>Treino de Discursiva SEFAZ-AL: correção em até 2 horas | Samuel Wolf</title>",
            "<title>" + c["nome_longo"] + ": correção em até 2 horas | Samuel Wolf</title>")
    s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="' + e(c["meta_desc"]) + '">', s, count=1)
    s = rep(s, '<meta property="og:title" content="Treino de Discursiva SEFAZ-AL: correção em até 2 horas">',
            '<meta property="og:title" content="' + c["nome_longo"] + ': correção em até 2 horas">')
    s = rep(s, '<meta property="og:description" content="Correção no padrão Cebraspe em até 2 horas. Faça o teste grátis.">',
            '<meta property="og:description" content="Correção no padrão ' + c["banca"] + ' em até 2 horas. Faça o teste grátis.">')
    s = rep(s, 'href="estilo.css?v=5"', 'href="../sefaz-al/estilo.css?v=5"')
    s = rep(s, "SEFAZ-AL 2026, Auditor Fiscal, banca Cebraspe", c["linha_concurso"])
    s = rep(s, "<h1>Treine a discursiva com correção em até 2 horas</h1>", "<h1>" + c["titulo_h1"] + "</h1>")
    s = rep(s, '<p class="lead">Você escreve à mão, manda a foto e recebe no e-mail a correção no formato do Cebraspe: nota estimada por quesito, o que faltou e um parágrafo seu reescrito.</p>',
            '<p class="lead">' + c["lead"] + '</p>')
    s = rep(s, "<small>10 temas, 10 correções e 10 reescritas</small>", "<small>10 temas, 10 correções e 10 reescritas</small>")
    s = rep(s, '<span><b>Prova:</b> 10/01/2027</span><span><b>Formato:</b> 4 questões de até 30 linhas</span>',
            '<span><b>Prova:</b> ' + c["prova"] + '</span><span><b>Formato:</b> ' + c["formato"] + '</span>')
    # sem vídeo por enquanto: cartão com o que vem na devolutiva
    ini = s.index('    <div class="video-como">'); fim = s.index("</div>\n  </div>\n</section>", ini)
    cartao = ('    <div class="sumario resumo">\n      <p class="doc">Em até 2 horas, na sua área do aluno</p>\n      <ol>\n'
              '        <li><b>Nota estimada</b><span>' + e(c["espelho"]) + '</span></li>\n'
              '        <li><b>O seu texto transcrito</b><span>Com os erros marcados, linha a linha.</span></li>\n'
              '        <li><b>O que faltou</b><span>E um parágrafo seu reescrito do jeito que pontua.</span></li>\n'
              '        <li><b>Texto definitivo</b><span>A redação-modelo completa do tema.</span></li>\n'
              '      </ol>\n      <a class="btn pri cheio" href="gratis/" style="margin-top:14px">Fazer o teste grátis</a>\n    ')
    s = s[:ini] + cartao + s[fim:]
    s = rep(s, "<p class=\"intro\">O mesmo ritmo da prova: um tema por vez, escrito à mão, no tempo de uma questão.</p>",
            "<p class=\"intro\">O mesmo ritmo da prova: um tema por vez, escrito à mão, no tempo da redação.</p>")
    s = rep(s, "<p>Questão inédita no padrão Cebraspe, com a folha de 30 linhas.</p>", "<p>" + c["tema_padrao"] + "</p>")
    s = rep(s, "<h3>Escreva em até 60 minutos</h3><p>Planejamento, texto e revisão, à mão, como no dia da prova.</p>",
            "<h3>Escreva em até " + str(c["minutos"]) + " minutos</h3><p>" + c["escrever"] + "</p>")
    s = rep(s, "<li><b>A questão</b><span>Como no caderno de prova.</span></li>", "<li><b>A proposta</b><span>Como no caderno de prova.</span></li>")
    s = rep(s, "<span>Os quesitos e os conceitos que a banca espera.</span>", "<span>" + c["padrao"] + "</span>")
    s = rep(s, "<span>Nota estimada por quesito e desconto por erros de língua.</span>", "<span>" + c["espelho"] + "</span>")
    s = rep(s, "<span>O assunto explicado e como montar a resposta de 30 linhas.</span>", "<span>" + c["aula_tema"] + "</span>")
    s = rep(s, "<li><b>Proposta de solução</b><span>A resposta-modelo completa.</span></li>", "<li><b>Texto definitivo</b><span>A redação-modelo completa.</span></li>")
    s = rep(s, "<p>Um tema de finanças públicas (créditos adicionais), 1 questão de 30 linhas e 10 pontos. Você cria a sua área do aluno com nome e e-mail, envia a foto e baixa a devolutiva completa ali mesmo, igual à do pacote. Uma correção grátis por e-mail.</p>",
            "<p>" + c["gratis_txt"] + "</p>")
    s = rep(s, "Tudo o que você precisa para chegar em 10/01 com 10 respostas corrigidas e reescritas.",
            "Tudo o que você precisa para chegar em " + c["prova_curta"] + " com 10 redações corrigidas e reescritas.")
    s = rep(s, "<span>Como o Cebraspe corrige, o roteiro de planejamento, o parágrafo que pontua e a divisão das 30 linhas.</span>", "<span>" + c["metodo"] + "</span>")
    s = rep(s, "<span>4 de finanças públicas, 2 de reforma tributária, 2 de auditoria fiscal e 2 de ciência de dados.</span>", "<span>" + c["temas_desc"] + "</span>")
    s = rep(s, "<span>R$ 50 de desconto no recurso da discursiva da SEFAZ-AL, feito pelo Samuel.</span>", "<span>" + c["recurso"] + "</span>")
    ini = s.index("          <ol>\n            <li>Sustentabilidade"); fim = s.index("</ol>", ini) + 5
    s = s[:ini] + "          <ol>\n" + "".join("            <li>" + e(t) + "</li>\n" for t in c["temas"]) + "          </ol>" + s[fim:]
    s = rep(s, "Preço de pré-estreia até 09/12/2026 (a partir de 10/12, R$ 147).",
            "Preço de pré-estreia até " + c["pre_ate_txt"] + " (a partir de " + c["cheio_desde_txt"] + ", R$ 147).")
    s = rep(s, "A correção é feita por IA com a supervisão do Samuel, treinada com centenas de provas, espelhos e recursos de discursivas de diversas bancas.",
            "A correção é feita por IA com a supervisão do Samuel, treinada com centenas de provas, espelhos e recursos de discursivas de diversas bancas, e calibrada com os critérios do edital da " + c["nome"] + ".")
    s = rep(s, "<p>Não. É uma nota estimada pelo critério do Cebraspe (conteúdo por quesito menos o desconto por erros de língua). Serve para você ver onde perde ponto e o que mudar.</p>",
            "<p>" + c["faq_nota"] + "</p>")
    s = rep(s, "<p>Quem compra o pacote tem R$ 50 de desconto no recurso da discursiva da SEFAZ-AL, feito pelo Samuel.</p>",
            "<p>Quem compra o pacote tem " + c["recurso"] + "</p>")
    s = rep(s, "Depois da devolutiva de um tema, você reescreve a resposta", "Depois da devolutiva de um tema, você reescreve a redação")
    if c["cargo"]:
        s = rep(s, '<details class="faq"><summary>Em quanto tempo chega a correção?</summary>',
                '<details class="faq"><summary>Serve para Soldado e para 2º Tenente?</summary><p>Sim. Os temas valem para os dois cargos. No envio, você escolhe o seu cargo e a nota sai na escala dele: Soldado, 40 pontos (mínimo 12); 2º Tenente, 30 pontos (mínimo 9).</p></details>\n      <details class="faq"><summary>Em quanto tempo chega a correção?</summary>')
    else:
        s = rep(s, '<details class="faq"><summary>Em quanto tempo chega a correção?</summary>',
                '<details class="faq"><summary>Serve para Agente e para Escrivão?</summary><p>Sim. A redação tem o mesmo formato e a mesma nota nos dois cargos: até 30 linhas, 30 pontos, mínimo de 15.</p></details>\n      <details class="faq"><summary>Em quanto tempo chega a correção?</summary>')
    s = rep(s, "Os enunciados são inéditos e de autoria do curso; órgãos e valores dos casos são fictícios.",
            "Os temas e textos de apoio são inéditos e de autoria do curso; não são padrão oficial da banca. O edital prevalece.")
    s = preco_js(s, c)
    s = s.replace("// preço vigente: pré-estreia de 03 a 09/12/2026; R$ 147 a partir de 10/12 (Brasília)",
                  "// preço vigente: pré-estreia até " + c["pre_ate_txt"] + "; R$ 147 a partir de " + c["cheio_desde_txt"] + " (Brasília)")
    s = api_js(s, c)
    s = s.replace(".palco{", ".resumo{justify-self:center;width:100%;max-width:420px;color:var(--tinta)}\n  .palco{")
    return comum(s, c)

def gratis(c):
    s = open(os.path.join(SRC, "gratis", "index.html"), encoding="utf-8").read()
    s = rep(s, "<title>Teste grátis: correção de discursiva SEFAZ-AL | Samuel Wolf</title>", "<title>Teste grátis: correção de redação " + c["nome"] + " | Samuel Wolf</title>")
    s = rep(s, '<meta name="description" content="Baixe um tema inédito no padrão Cebraspe, escreva à mão e receba a correção completa em até 2 horas. Grátis, sem cadastro.">',
            '<meta name="description" content="Baixe um tema inédito no padrão ' + c["banca"] + ', escreva à mão e receba a correção completa em até 2 horas. Grátis.">')
    s = rep(s, '<meta property="og:title" content="Teste grátis: correção de discursiva SEFAZ-AL">', '<meta property="og:title" content="Teste grátis: correção de redação ' + c["nome"] + '">')
    s = rep(s, 'href="../estilo.css?v=5"', 'href="../../sefaz-al/estilo.css?v=5"')
    s = rep(s, "Escreva uma questão no padrão Cebraspe e receba", "Escreva uma redação no padrão " + c["banca"] + " e receba")
    s = rep(s, "Finanças públicas: créditos adicionais. 1 questão, até 30 linhas, 10 pontos. À mão, em até 60 minutos, como na prova.", c["gratis_passo"])
    s = s.replace('body: JSON.stringify({ acao: "cadastro"', 'body: JSON.stringify({ concurso: "' + c["cod"] + '", acao: "cadastro"')
    s = api_js(s, c)
    return comum(s, c)

def entrar(c):
    s = open(os.path.join(SRC, "entrar", "index.html"), encoding="utf-8").read()
    s = rep(s, 'href="../estilo.css?v=5"', 'href="../../sefaz-al/estilo.css?v=5"')
    s = api_js(s, c)
    return comum(s, c)

def aluno(c):
    s = open(os.path.join(SRC, "aluno", "index.html"), encoding="utf-8").read()
    e = html.escape
    s = rep(s, 'href="../estilo.css?v=5"', 'href="../../sefaz-al/estilo.css?v=5"')
    s = rep(s, "<p class=\"explica\">Baixe o tema, escreva à mão em até 60 minutos, na folha de 30 linhas, e envie a foto aqui.",
            "<p class=\"explica\">Baixe o tema, escreva à mão em até " + str(c["minutos"]) + " minutos, na folha de " + str(c["linhas"]) + " linhas, e envie a foto aqui.")
    s = rep(s, 'href="https://drive.google.com/file/d/1ILC3ED1LQVDLWasNWdA6iTcqYxq9ViNW/view"', 'href="../tema-gratis.pdf"')
    s = rep(s, "Aula de método e enunciados dos 10 temas, com a folha de 30 linhas.", "Aula de método e as propostas dos 10 temas, com a folha de " + str(c["linhas"]) + " linhas.")
    s = rep(s, "<h2>Enviar um tema</h2>", "<h2>Enviar uma redação</h2>")
    s = rep(s, "<p class=\"explica\">À mão, em até 60 minutos.", "<p class=\"explica\">À mão, em até " + str(c["minutos"]) + " minutos.")
    ini = s.index('            <option>1 · Sustentabilidade'); fim = s.index("          </select>", ini)
    s = s[:ini] + "".join("            <option>" + str(i + 1) + " · " + e(t) + "</option>\n" for i, t in enumerate(c["temas"])) + s[fim:]
    s = rep(s, "<li>Aula de método: como o Cebraspe corrige e como montar a resposta</li>", "<li>Aula de método: como o " + c["banca"] + " corrige e como montar a redação</li>")
    s = rep(s, "<li>R$ 50 de desconto no recurso da discursiva da SEFAZ-AL</li>", "<li>" + c["recurso_curto"] + "</li>")
    s = rep(s, "Pré-estreia até 09/12/2026 (a partir de 10/12, R$ 147).", "Pré-estreia até " + c["pre_ate_txt"] + " (a partir de " + c["cheio_desde_txt"] + ", R$ 147).")
    s = rep(s, "auditordiscursivas.com.br/sefaz-al/entrar", "auditordiscursivas.com.br/" + c["cod"].lower() + "/entrar")
    s = s.replace('"Pacote SEFAZ-AL.pdf"', '"Pacote ' + c["nome"] + '.pdf"')
    s = rep(s, 'ligaEnvio("fGratis", "miniG", "Amostra grátis · Créditos adicionais");', 'ligaEnvio("fGratis", "miniG", "' + c["gratis_tema"] + '");')
    if c["cargo"]:
        sel = ('<label>Seu cargo\n          <select name="cargo" required>\n            <option value="">Escolha o cargo</option>\n'
               '            <option>Soldado</option>\n            <option>2º Tenente</option>\n          </select>\n        </label>\n        ')
        # no envio grátis e no do pacote
        s = rep(s, '<form id="fGratis" class="painel" novalidate>\n          <label class="arquivo">',
                '<form id="fGratis" class="painel" novalidate>\n          ' + sel.replace("\n        ", "\n          ") + '<label class="arquivo">')
        s = rep(s, '<form id="fPacote" class="painel" novalidate>\n        <label>Tema', '<form id="fPacote" class="painel" novalidate>\n        ' + sel + '<label>Tema')
        s = rep(s, '    if (!tema) return msg(m, "erro", "Escolha o tema da sua redação.");',
                '    if (!tema) return msg(m, "erro", "Escolha o tema da sua redação.");\n    if (!d.cargo) return msg(m, "erro", "Escolha o seu cargo: a nota sai na escala dele.");\n    try { localStorage.setItem("' + c["chave"] + '_cargo", d.cargo); } catch (e) {}')
        s = rep(s, 'autorizo: true, fotos });', 'autorizo: true, cargo: d.cargo, fotos });')
        s = rep(s, "ligaEnvio(\"fPacote\", \"miniP\", \"\");",
                "ligaEnvio(\"fPacote\", \"miniP\", \"\");\n// lembra o cargo escolhido neste aparelho\ntry { const cg = localStorage.getItem(\"" + c["chave"] + "_cargo\"); if (cg) document.querySelectorAll(\"select[name=cargo]\").forEach(x => x.value = cg); } catch (e) {}")
    # conta de outro concurso: abre a área na vitrine certa
    s = rep(s, '  // voltou do Mercado Pago e o pagamento ainda não apareceu: espera aqui',
            '  const VIT = { "PC-PE": "pc-pe", "PM-PE": "pm-pe" };\n'
            '  if (r.concurso && VIT[r.concurso] && VIT[r.concurso] !== "' + c["cod"].lower() + '") return location.replace("/" + VIT[r.concurso] + "/aluno/");\n'
            '  // voltou do Mercado Pago e o pagamento ainda não apareceu: espera aqui')
    s = preco_js(s, c)
    s = api_js(s, c)
    return comum(s, c)

for slug, c in CONF.items():
    base = os.path.join(DOCS, slug)
    for sub, fn in (("", vendas), ("gratis", gratis), ("entrar", entrar), ("aluno", aluno)):
        d = os.path.join(base, sub); os.makedirs(d, exist_ok=True)
        out = fn(c)
        resto = [w for w in ("SEFAZ", "sefazal", "Alagoas", "Créditos adicionais", "AKfycbzo") if w in out.replace("SEFAZ-RS", "")]
        assert not resto, (slug, sub, resto)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(out)
    print("ok", slug)
