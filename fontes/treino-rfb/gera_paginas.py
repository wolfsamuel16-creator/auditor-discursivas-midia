#!/usr/bin/env python3
"""Páginas /rfbanalista e /rfbauditor a partir de /tjpb.
Uso (na raiz do repo): python3 fontes/treino-rfb/gera_paginas.py treino_analista.json treino_auditor.json [--previa]
Exige 15 temas em cada treino.json; --previa aceita menos, só para conferir o layout."""
import json, re, sys, html, pathlib
R = pathlib.Path(__file__).resolve().parents[2] / "docs"
PREVIA = "--previa" in sys.argv
arqs = [a for a in sys.argv[1:] if not a.startswith("--")]
J = {}
for a in arqs:
    d = json.load(open(a, encoding="utf-8")); J[d["COD"]] = d
esc = lambda s: html.escape(s, quote=False)
js = lambda s: json.dumps(s, ensure_ascii=False)
CFG = {
 "RFBANALISTA": dict(slug="rfbanalista", cargo="Analista-Tributário", curto="RFB Analista",
   materia="Direito Tributário e Previdenciário", total=30, minimo=15, vagas=116,
   formato="1 questão de 20 a 30 linhas", resumo=[("Direito Tributário e Previdenciário, 20 a 30 linhas","30 pontos")],
   temas_txt="Direito Tributário e Direito Previdenciário, separados ou na mesma questão, como na prova de 2023",
   cargo_faq="Analista-Tributário, que faz 1 questão discursiva de Direito Tributário e Previdenciário, de 20 a 30 linhas, 30 pontos (item 9.7.2 do edital). Para Auditor-Fiscal, há um treino próprio: <a href=\"/rfbauditor/\">Receita Federal (Auditor-Fiscal)</a>.",
   nota_faq="É uma nota estimada, de 0 a 30, pelo espelho do curso: pontos para cada item do comando, como no espelho da FGV de 2023. O edital não divide os 30 pontos."),
 "RFBAUDITOR": dict(slug="rfbauditor", cargo="Auditor-Fiscal", curto="RFB Auditor",
   materia="Direito Tributário e Legislação Aduaneira", total=60, minimo=30, vagas=30,
   formato="2 questões de 20 a 30 linhas", resumo=[("Direito Tributário, 20 a 30 linhas","30 pontos"),("Legislação Aduaneira, 20 a 30 linhas","30 pontos")],
   temas_txt="8 de Direito Tributário e 7 de Legislação Aduaneira, as duas matérias da discursiva de Auditor",
   cargo_faq="Auditor-Fiscal, que faz 2 questões discursivas de 20 a 30 linhas, uma de Direito Tributário e uma de Legislação Aduaneira, 30 pontos cada (item 9.7.1 do edital). Para Analista-Tributário, há um treino próprio: <a href=\"/rfbanalista/\">Receita Federal (Analista-Tributário)</a>.",
   nota_faq="É uma nota estimada, de 0 a 30 em cada questão, pelo espelho do curso: pontos para cada item do comando, como no espelho da FGV de 2023. O edital não divide os 30 pontos."),
}
PROMO = 'new Date() <= new Date("2026-12-31T23:59:59-03:00")'
def troca(t, a, b, n=1):
    assert t.count(a) >= 1, "não achei: " + a[:90]
    return t.replace(a, b) if n == 0 else t.replace(a, b, n)
def bloco(t, ini, fim, novo):
    i = t.index(ini); f = t.index(fim, i) + len(fim); return t[:i] + novo + t[f:]
def pagina(cod):
    c, d = CFG[cod], J[cod]; s = c["slug"]; temas = [x["titulo"] for x in d["temas"]]; g = d["tema_gratis"]["titulo"]
    if len(temas) != 15 and not PREVIA: sys.exit(f"{cod}: {len(temas)} temas; precisa de 15")
    nome = f"Receita Federal ({c['cargo']})"
    t = (R/"tjpb/index.html").read_text(encoding="utf-8")
    t = re.sub(r"<title>.*?</title>", f"<title>Treino de Discursiva Receita Federal, {c['cargo']}: correção em até 2 horas | Samuel Wolf</title>", t)
    t = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="Discursiva da Receita Federal (FGV), {c["cargo"]}: escreva à mão, envie a foto e receba em até 2 horas a correção item por item. 15 temas inéditos. Teste grátis.">', t)
    t = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="Treino de Discursiva Receita Federal, {c["cargo"]}">', t)
    t = re.sub(r'<meta property="og:description" content=".*?">', '<meta property="og:description" content="15 questões inéditas no formato da FGV, correção em até 2 horas. Faça o teste grátis.">', t)
    t = troca(t, "</style>", "  .preco .de{text-decoration:line-through;color:var(--suave);font-size:18px}\n  .oculto{display:none!important}\n</style>")
    t = bloco(t, '<p class="concurso">', '</p>', f'<p class="concurso">Receita Federal 2026/2027 · {c["cargo"]} · banca FGV</p>')
    t = bloco(t, "<h1>", "</h1>", f"<h1>Treine a discursiva de {c['cargo']} da Receita com correção em até 2 horas</h1>")
    t = bloco(t, '<p class="lead">', "</p>", '<p class="lead">Você escreve à mão, manda a foto e recebe a correção item por item, no formato da FGV: nota estimada de 0 a 30, onde você perdeu ponto, o que faltou e um parágrafo seu reescrito.</p>')
    t = troca(t, "10 temas, 10 correções e 10 reescritas", "15 temas, 15 correções e 15 reescritas")
    t = bloco(t, '<p class="fatos">', "</p>", f'<p class="fatos"><span><b>Prova:</b> 21/03/2027</span><span><b>Formato:</b> {c["formato"]}</span><span><b>Nota:</b> {c["total"]} pontos, mínimo {c["minimo"]}</span><span><b>Correção:</b> IA com supervisão do Samuel</span></p>')
    res = "".join(f"\n        <li><span>{a}</span><b>{b}</b></li>" for a,b in c["resumo"])
    t = bloco(t, '<p class="doc">O que o edital pede', '<p class="min">', f'''<p class="doc">O que o edital avalia (item 9.7.5)</p>
      <p class="grupo">Responda só ao que foi perguntado</p>
      <ul>
        <li><span>Acerto das respostas</span><b>✓</b></li>
        <li><span>Grau de conhecimento do tema</span><b>✓</b></li>
        <li><span>Fluência e coerência</span><b>✓</b></li>
      </ul>
      <p class="grupo">A nota</p>
      <ul>{res}
        <li><span>Nota mínima</span><b>{c["minimo"]} pontos</b></li>
      </ul>
      <p class="min">''')
    t = bloco(t, "O edital não divide os 40 pontos. A", "publica.", "O edital não divide os 30 pontos da questão. A devolutiva usa o espelho do curso, item por item, como no espelho que a FGV publicou em 2023.")
    t = troca(t, "O mesmo ritmo da prova: um caso por vez, escrito à mão e sem consulta.", "O mesmo ritmo da prova: uma questão por vez, escrita à mão e sem consulta.")
    t = troca(t, "Estudo de caso inédito no estilo da FGV, com os itens do comando e a folha de 30 linhas.", "Questão inédita no estilo da FGV, com os itens do comando e a folha de 30 linhas.")
    t = troca(t, "Leitura do caso, esqueleto e resposta, à mão, em até 30 linhas.", "Leitura do comando, esqueleto e resposta, à mão, de 20 a 30 linhas.")
    t = troca(t, "<span>Quesito avaliado | Nota, com o total possível, de 0 a 40.</span>", "<span>Item avaliado | Nota, com o total possível, de 0 a 30.</span>")
    t = troca(t, "A resposta-modelo completa, em 30 linhas.", "A resposta-modelo completa, em até 30 linhas.")
    t = bloco(t, "<p>O caso da aula gratuita:", "com correção grátis. ", f"<p>O tema da aula gratuita: “{esc(g)}”. Questão discursiva de 20 a 30 linhas, 30 pontos, com correção grátis. ")
    t = bloco(t, '<p class="intro">Tudo o que você precisa', "</p>", '<p class="intro">Tudo o que você precisa para chegar em 21/03 com 15 questões corrigidas e reescritas.</p>')
    t = bloco(t, '<ul class="inclui">', "</ul>", f'''<ul class="inclui">
          <li><b>Aula completa da questão discursiva</b><span>O que o edital avalia, a leitura do comando, a resposta item por item, sem introdução nem conclusão, e exemplos resolvidos.</span></li>
          <li><b>15 questões inéditas</b><span>{c["temas_txt"]}. Todas ligadas a itens do conteúdo programático, com as normas conferidas.</span></li>
          <li><b>15 correções e 15 reescritas</b><span>Uma de cada por tema, com devolutiva em até 2 horas.</span></li>
          <li><b>Bônus no recurso</b><span>R$ 50 de desconto no recurso da discursiva da Receita Federal, feito pelo Samuel.</span></li>
        </ul>''')
    li = "".join(f"\n            <li>{esc(x)}</li>" for x in temas)
    t = bloco(t, "<summary>Ver os 10 temas</summary>", "</ol>", f"<summary>Ver os 15 temas</summary>\n          <ol>{li}\n          </ol>")
    t = troca(t, '<span class="por" id="precoPor">R$ 147</span>', '<span class="por" id="precoPor">R$ 257</span><span class="de oculto" id="precoDe">R$ 257</span>')
    t = troca(t, '<span id="fixoPreco">R$ 147</span>', '<span id="fixoPreco">R$ 257</span>')
    t = troca(t, "const BASE = TREINOS[TREINO].preco || 147;", '''const BASE = TREINOS[TREINO].preco;
// promoção: R$ 197 até 31/12/2026, 23h59 (Brasília); a data e os valores estão em treinos.js
if (BASE < TREINOS[TREINO].precoCheio) {
  $("precoPor").textContent = $("fixoPreco").textContent = "R$ " + BASE;
  $("precoDe").classList.remove("oculto");
  $("precoObs").textContent = "Preço promocional até 31/12/2026. A partir de 01/01/2027, R$ " + TREINOS[TREINO].precoCheio + ". Pix, ou cartão em até 12x com acréscimo das taxas.";
}''')
    t = bloco(t, "É uma nota estimada, de 0 a 40,", "40 pontos.", c["nota_faq"])
    t = bloco(t, "<p>Analista Judiciário – Área Judiciária (Direito), que faz", "</p>", f"<p>{c['cargo_faq']}</p>")
    t = troca(t, "(item 10.8.1)", "(item 9.7.5)")
    t = troca(t, "calibrada com o critério do edital do TJ-PB e com os espelhos da FGV", "calibrada com o critério do edital da Receita Federal e com os espelhos da FGV")
    t = troca(t, "recurso da discursiva do TJ-PB", "recurso da discursiva da Receita Federal", 0)
    t = troca(t, "Os casos são hipotéticos, inéditos", "As questões são hipotéticas, inéditas")
    t = t.replace("/tjpb/", f"/{s}/").replace("TJPB", cod)
    for ruim in ("TJ-PB","TJPB","tjpb","studo de caso","studos de caso","10 temas","10 corre","24/01","0 a 40","R$ 67"):
        assert ruim not in t, f"{cod}: sobrou '{ruim}'"
    p = R/s; p.mkdir(exist_ok=True); (p/"index.html").write_text(t, encoding="utf-8")
    for sub in ("entrar","gratis","aluno"):
        (p/sub).mkdir(exist_ok=True); (p/sub/"index.html").write_text((R/"tjpb"/sub/"index.html").read_text(encoding="utf-8").replace("TJPB", cod), encoding="utf-8")
def entrada(cod):
    c, d = CFG[cod], J[cod]; g = d["tema_gratis"]["titulo"]; temas = [x["titulo"] for x in d["temas"]]
    return f'''  {js(cod)}: {{ titulo: {js("Treino de Discursiva Receita Federal (" + c["cargo"] + ")")}, curto: {js(c["curto"])}, sub: {js(c["cargo"] + " · FGV · prova 21/03/2027")}, vitrine: {js(c["slug"])}, banca: "FGV", precoCheio: 257, precoPromo: 197, promoAte: "2026-12-31T23:59:59-03:00",
    texto: "resposta", minutos: 60, linhas: 30, gratisTema: {js("Amostra grátis · " + g)},
    gratisDesc: {js("O tema da aula gratuita: " + g[0].lower() + g[1:] + ". Questão discursiva de 20 a 30 linhas, 30 pontos.")},
    gratisPdf: {js("/" + c["slug"] + "/tema-gratis.pdf")},
    material: "Aula completa da questão discursiva e os enunciados dos 15 temas, com a folha de 30 linhas.",
    metodo: "Aula completa: como a FGV avalia a questão discursiva e como montar a resposta",
    recurso: "R$ 50 de desconto no recurso da discursiva da Receita Federal",
    preAte: "2026-01-01", preAteTxt: "", cheioTxt: "", cargos: [], cargoObrigatorio: false,
    temas: {json.dumps(temas, ensure_ascii=False)} }}'''
GET = '''// Preço promocional com data (18/12/2026): vale precoPromo até promoAte e, depois, precoCheio. Igual ao preco_() do Apps Script.
Object.values(TREINOS).forEach(T => { if (T.promoAte) Object.defineProperty(T, "preco", { enumerable: true, get() { return new Date() <= new Date(T.promoAte) ? T.precoPromo : T.precoCheio; } }); });
'''
def catalogo():
    f = R/"treinos.js"; t = f.read_text(encoding="utf-8")
    t = re.sub(r',\n  "RFBANALISTA": \{.*?\] \}(?=\n\};)', "", t, flags=re.S)
    i = t.index("\n};\n"); t = t[:i] + ",\n" + ",\n".join(entrada(k) for k in CFG) + t[i:]
    if "Preço promocional com data" not in t:
        i = t.index("\n};\n") + 4; t = t[:i] + GET + t[i:]
    f.write_text(t, encoding="utf-8")
    for p in R.rglob("*.html"):
        x = p.read_text(encoding="utf-8"); y = re.sub(r"treinos\.js\?v=1[34]", "treinos.js?v=14", x)
        if x != y: p.write_text(y, encoding="utf-8")
def vitrine():
    f = R/"index.html"; t = f.read_text(encoding="utf-8")
    if "rfbanalista/" in t: return
    modelo = '''        <a class="prod surge" href="{s}/">
          <span class="tag novo">NOVO</span>
          <span class="ico"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg></span>
          <span class="tipo">Treino · Receita Federal</span>
          <h3>Receita Federal: {cargo}</h3>
          <p>{materia} (FGV). 15 questões inéditas, 15 correções e 15 reescritas. Devolutiva em até 2 horas.</p>
          <span class="ir">Correção grátis</span>
        </a>
'''
    anc = '        <a class="prod surge" href="controle/">'
    t = troca(t, anc, "".join(modelo.format(s=c["slug"], cargo=c["cargo"], materia=c["materia"]) for c in CFG.values()) + anc)
    anc = '      <a href="sefaz-al/">Treino de Discursiva SEFAZ-AL</a>\n'
    t = troca(t, anc, "".join(f'      <a href="{c["slug"]}/">Treino Receita Federal ({c["cargo"]})</a>\n' for c in CFG.values()) + anc)
    f.write_text(t, encoding="utf-8")
def area():
    f = R/"aluno/index.html"; t = f.read_text(encoding="utf-8")
    if "C.promoAte" in t: return
    a = '''  else { $("ofPreco").textContent = "R$ " + p;'''
    t = troca(t, a, '''  else if (C.promoAte && p < C.precoCheio) { $("ofPreco").innerHTML = "R$ " + p + "<s>R$ " + C.precoCheio + "</s>"; $("ofObs").textContent = "Preço promocional até 31/12/2026 (a partir de 01/01/2027, R$ " + C.precoCheio + "). Pix, ou cartão em até 12x com acréscimo das taxas."; }
''' + a)
    f.write_text(t, encoding="utf-8")
for k in CFG: pagina(k)
catalogo(); vitrine(); area(); print("ok", {k: len(J[k]["temas"]) for k in J})
