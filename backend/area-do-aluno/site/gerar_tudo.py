# Gera o site da área única a partir das páginas da SEFAZ-AL (docs/sefaz-al) e do gerador das vitrines PE.
# Uso: API=<url /exec> python3 gerar_tudo.py <docs>
import os, re, sys, shutil, importlib.util
DOCS = sys.argv[1]; API = os.environ["API"]
SRC = os.path.join(DOCS, "sefaz-al")
API_SEFAZ = "https://script.google.com/macros/s/AKfycbzoCCSV6Mby7zHqYniB0g1dp3xsZOz4js1RBaGB7RgXGVcaxikH8OueI_CfzS1oGKBK/exec"
AQUI = os.path.dirname(os.path.abspath(__file__))
def ler(p): return open(p, encoding="utf-8").read()
def grava(p, s):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(s)
def rep(s, a, b, n=1):
    c = s.count(a); assert c >= 1, ("não achei", a[:90]); assert n == 0 or c == n, ("contagem", a[:90], c); return s.replace(a, b)

# 1) catálogo + API
grava(os.path.join(DOCS, "treinos.js"), 'const API = "' + API + '";\n' + ler(os.path.join(AQUI, "treinos.js")))
# 2) área única
grava(os.path.join(DOCS, "aluno", "index.html"), ler(os.path.join(AQUI, "aluno.html")))
# 3) entrar único (aceita ?treino=)
s = ler(os.path.join(AQUI, "sefaz-al-entrar-original.html"))
s = rep(s, "<title>Entrar: área do aluno, Treino de Discursiva SEFAZ-AL</title>", "<title>Entrar: área do aluno · Auditor Discursivas</title>")
s = s.replace('href="../../foto.jpg"', 'href="/foto.jpg"').replace('href="../estilo.css?v=5"', 'href="/sefaz-al/estilo.css?v=5"')
s = rep(s, '<a class="logo" href="../">', '<a class="logo" href="/">')
s = rep(s, '<nav aria-label="Atalhos"><a href="../">Treino SEFAZ-AL</a></nav>', '<nav aria-label="Atalhos"><a href="/">Início</a></nav>')
s = rep(s, '<a href="../gratis/">Crie a sua conta e faça o teste grátis</a>', '<a href="/cadastro/" id="lnkCad">Crie a sua conta e faça o teste grátis</a>')
s = rep(s, 'const API = "' + API_SEFAZ + '";\nconst AREA = "../aluno/";',
  '<!-- API vem de /treinos.js -->\nconst TREINO = new URLSearchParams(location.search).get("treino") || "";\nconst AREA = "/aluno/" + (TREINO ? "?treino=" + encodeURIComponent(TREINO) : "");\nif (TREINO) document.getElementById("lnkCad").href = "/cadastro/?treino=" + encodeURIComponent(TREINO);')
s = s.replace("<!-- API vem de /treinos.js -->\n", "")
s = rep(s, "<script>\nconst TREINO", '<script src="/treinos.js?v=1"></script>\n<script>\nconst TREINO')
s = s.replace('"sefazal_t"', '"aluno_t"')
s = rep(s, 'chama({ acao: "login", email: d.email, senha: d.senha })', 'chama({ acao: "login", email: d.email, senha: d.senha, treino: TREINO })')
s = rep(s, 'if (R) { history.replaceState(null, "", location.pathname); modo("modoNova"); }', 'if (R) { history.replaceState(null, "", location.pathname); modo("modoNova"); }')
assert "sefaz" not in s.lower().replace("/sefaz-al/estilo.css", "")
grava(os.path.join(DOCS, "entrar", "index.html"), s)
# 4) cadastro único (grátis), com escolha do treino
s = ler(os.path.join(AQUI, "sefaz-al-gratis-original.html"))
open("/tmp/gratis_src.html", "w").write(s)
grava(os.path.join(DOCS, "cadastro", "index.html"), s)  # ajustado no passo seguinte (ver ajusta_cadastro.py)
print("ok base")
# 4b) ajusta o cadastro
s = ler("/tmp/gratis_src.html")
s = rep(s, "<title>Teste grátis: correção de discursiva SEFAZ-AL | Samuel Wolf</title>", "<title>Teste grátis: correção de discursiva | Samuel Wolf</title>")
s = rep(s, '<meta name="description" content="Baixe um tema inédito no padrão Cebraspe, escreva à mão e receba a correção completa em até 2 horas. Grátis, sem cadastro.">',
        '<meta name="description" content="Crie a sua conta, escolha o treino do seu concurso, escreva à mão e receba a correção completa em até 2 horas. Grátis.">')
s = rep(s, '<meta property="og:title" content="Teste grátis: correção de discursiva SEFAZ-AL">', '<meta property="og:title" content="Teste grátis: correção de discursiva">')
s = s.replace('href="../../foto.jpg"', 'href="/foto.jpg"').replace('href="../estilo.css?v=5"', 'href="/sefaz-al/estilo.css?v=5"')
s = rep(s, '<a class="logo" href="../">', '<a class="logo" href="/">')
s = rep(s, '<nav aria-label="Atalhos"><a href="../">Treino SEFAZ-AL</a><a class="so-largo" href="../#pacote">Pacote</a></nav>', '<nav aria-label="Atalhos"><a href="/">Início</a><a href="/entrar/" id="lnkEntrar1">Entrar</a></nav>')
s = rep(s, "Escreva uma questão no padrão Cebraspe e receba no e-mail a mesma devolutiva do pacote, em até 2 horas.", "Escolha o treino do seu concurso, escreva um tema à mão e receba a mesma devolutiva do pacote, em até 2 horas.")
s = rep(s, "Uma correção grátis por e-mail.", "Uma correção grátis por treino.")
s = rep(s, '<label>Seu nome completo<input', '<label>Seu concurso<select name="treino" id="selTreino" required></select></label>\n      <label>Seu nome completo<input')
s = rep(s, "da minha redação para a correção", "do meu texto para a correção")
s = rep(s, '<p class="txt">Finanças públicas: créditos adicionais. 1 questão, até 30 linhas, 10 pontos. À mão, em até 60 minutos, como na prova.</p>', '<p class="txt" id="passo2">O tema da correção grátis do seu treino, no formato da prova. À mão, no tempo da prova.</p>')
s = rep(s, '<a class="btn pri" href="../entrar/">Entrar na minha área</a>', '<a class="btn pri" href="/entrar/" id="lnkEntrar2">Entrar na minha área</a>')
s = rep(s, '<footer class="rodape" style="padding-bottom:40px">© 2026 Auditor Discursivas, <a href="../">Treino de Discursiva SEFAZ-AL</a></footer>', '<footer class="rodape" style="padding-bottom:40px">© 2026 Auditor Discursivas, <a href="/">auditordiscursivas.com.br</a></footer>')
s = rep(s, '<script>\nconst API = "' + API_SEFAZ + '";\n', '''<script src="/treinos.js?v=1"></script>
<script>
''')
s = rep(s, 'function msg(el, tipo, texto){ el.className = "msg " + tipo; el.textContent = texto; el.scrollIntoView({ behavior: "smooth", block: "nearest" }); }',
'''function msg(el, tipo, texto){ el.className = "msg " + tipo; el.textContent = texto; el.scrollIntoView({ behavior: "smooth", block: "nearest" }); }
const sel = $("selTreino"), pedido = new URLSearchParams(location.search).get("treino") || "";
{ const o = document.createElement("option"); o.value = ""; o.textContent = "Escolha o seu concurso"; sel.appendChild(o); }
Object.keys(TREINOS).forEach(k => { const o = document.createElement("option"); o.value = k; o.textContent = TREINOS[k].titulo + " · " + TREINOS[k].sub; sel.appendChild(o); });
function atualiza(){
  const k = sel.value, C = TREINOS[k];
  $("passo2").textContent = C ? C.gratisDesc + " À mão, em até " + C.minutos + " minutos, como na prova." : "O tema da correção grátis do seu treino, no formato da prova. À mão, no tempo da prova.";
  ["lnkEntrar1", "lnkEntrar2"].forEach(id => $(id).href = "/entrar/" + (k ? "?treino=" + encodeURIComponent(k) : ""));
}
if (TREINOS[pedido]) sel.value = pedido;
sel.addEventListener("change", atualiza); atualiza();''')
s = rep(s, '  if (!d.nome || d.nome.trim()', '  if (!d.treino) return msg(m, "erro", "Escolha o seu concurso.");\n  if (!d.nome || d.nome.trim()')
s = rep(s, 'JSON.stringify({ acao: "cadastro", nome: d.nome,', 'JSON.stringify({ acao: "cadastro", treino: d.treino, nome: d.nome,')
s = rep(s, '''if (r.ok && r.t) { try { localStorage.setItem("sefazal_t", r.t); } catch (e) {} location.href = "../aluno/"; return; }''',
        '''if (r.ok && r.t) { try { localStorage.setItem("aluno_t", r.t); localStorage.setItem("aluno_treino", d.treino); } catch (e) {} location.href = "/aluno/?treino=" + encodeURIComponent(d.treino); return; }''')
s = rep(s, '''a.href = "../entrar/"; a.textContent''', '''a.href = "/entrar/?treino=" + encodeURIComponent(d.treino); a.textContent''')
assert "sefazal" not in s and "SEFAZ-AL" not in s, [l for l in s.split("\n") if "SEFAZ" in l]
grava(os.path.join(DOCS, "cadastro", "index.html"), s)

# 5) redirecionamentos das páginas antigas da SEFAZ-AL
def redir(dest):
    return ('<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
            '<title>Redirecionando…</title><script>location.replace("' + dest + '" + location.search.replace(/^\\?/, "' + ('&' if '?' in dest else '?') + '").replace(/[?&]$/, "") + location.hash);</script>'
            '<meta http-equiv="refresh" content="0;url=' + dest + '"></head><body><p><a href="' + dest + '">Continuar</a></p></body></html>')
grava(os.path.join(DOCS, "sefaz-al", "gratis", "index.html"), redir("/cadastro/?treino=SEFAZ-AL"))
grava(os.path.join(DOCS, "sefaz-al", "entrar", "index.html"), redir("/entrar/?treino=SEFAZ-AL"))
grava(os.path.join(DOCS, "sefaz-al", "aluno", "index.html"), redir("/aluno/?treino=SEFAZ-AL"))
print("ok cadastro + redirecionamentos")

# 6) vitrines: SEFAZ-AL (a própria página) e PC-PE / PM-PE (geradas a partir dela)
def vitrine(s, treino):
    s = re.sub(r'const API = "[^"]*";\n(const CONCURSO = "[^"]*";\n)?', '', s, count=1)
    s = rep(s, "<script>\nconst AREA", '<script src="/treinos.js?v=1"></script>\n<script>\nconst TREINO = "' + treino + '";\nconst AREA')
    s = rep(s, 'const AREA = "aluno/?t=";', 'const AREA = "/aluno/?treino=" + TREINO;')
    s = s.replace('body: JSON.stringify(Object.assign({ concurso: CONCURSO }, dados)) }', 'body: JSON.stringify(Object.assign({ treino: TREINO }, dados)) }')
    s = s.replace('body: JSON.stringify(dados) }', 'body: JSON.stringify(Object.assign({ treino: TREINO }, dados)) }')
    assert "Object.assign({ treino: TREINO }, dados)" in s
    for k in ("sefazal_t", "policial_t", "pcpe_t", "pmpe_t"): s = s.replace('"' + k + '"', '"aluno_t"')
    s = s.replace('href="entrar/#esqueci"', 'href="/entrar/?treino=' + treino + '#esqueci"')
    s = s.replace('href="entrar/"', 'href="/entrar/?treino=' + treino + '"')
    s = s.replace('href="gratis/"', 'href="/cadastro/?treino=' + treino + '"')
    s = s.replace('a.href = "entrar/";', 'a.href = "/entrar/?treino=" + TREINO;')
    s = rep(s, 'location.href = "aluno/"; return;', 'location.href = AREA; return;')
    s = s.replace('function salvarToken(t){ try { localStorage.setItem("aluno_t", t); } catch (e) {} }',
                  'function salvarToken(t){ try { localStorage.setItem("aluno_t", t); localStorage.setItem("aluno_treino", TREINO); } catch (e) {} }')
    assert 'href="aluno/' not in s and 'href="gratis/' not in s and 'href="entrar/' not in s
    return s

orig_sefaz = ler(os.path.join(AQUI, "sefaz-al-index-original.html"))
grava(os.path.join(DOCS, "sefaz-al", "index.html"), vitrine(orig_sefaz, "SEFAZ-AL"))

# PC-PE e PM-PE: o gerador antigo monta a vitrine a partir da SEFAZ-AL original
spec = importlib.util.spec_from_file_location("gp", os.path.join(AQUI, "gerar_paginas_vitrines.py"))
gp = importlib.util.module_from_spec(spec)
sys.argv = ["x", "/tmp/docs_sefaz_original"]
os.makedirs("/tmp/docs_sefaz_original/sefaz-al", exist_ok=True)
for sub in ("", "gratis", "entrar", "aluno"):
    os.makedirs(os.path.join("/tmp/docs_sefaz_original/sefaz-al", sub), exist_ok=True)
shutil.copy(os.path.join(AQUI, "sefaz-al-index-original.html"), "/tmp/docs_sefaz_original/sefaz-al/index.html")
os.environ["API_PE"] = API
spec.loader.exec_module(gp) if False else None
src = ler(os.path.join(AQUI, "gerar_paginas_vitrines.py"))
src = src.split("for slug, c in CONF.items():")[0]
ns = {"__name__": "gp"}; exec(compile(src, "gp", "exec"), ns)
ns["SRC"] = "/tmp/docs_sefaz_original/sefaz-al"; ns["API_PE"] = API
for slug, c in ns["CONF"].items():
    s = ns["vendas"](c)
    s = vitrine(s, c["cod"])
    grava(os.path.join(DOCS, slug, "index.html"), s)
    for sub in ("gratis", "entrar", "aluno"):
        p = os.path.join(DOCS, slug, sub, "index.html")
        dest = {"gratis": "/cadastro/?treino=", "entrar": "/entrar/?treino=", "aluno": "/aluno/?treino="}[sub] + c["cod"]
        grava(p, redir(dest))
print("ok vitrines")
for slug in ("pc-pe", "pm-pe"):
    shutil.copy(os.path.join(AQUI, "tema-gratis-" + slug + ".pdf"), os.path.join(DOCS, slug, "tema-gratis.pdf"))
print("ok PDFs grátis")

# 7) página inicial: área única e cards dos treinos policiais
p = os.path.join(DOCS, "index.html"); s = ler(p)
s = s.replace('href="sefaz-al/entrar/"', 'href="entrar/"').replace('href="sefaz-al/gratis/"', 'href="cadastro/?treino=SEFAZ-AL"')
if 'href="pc-pe/"' not in s:
    ancora = '        <a class="prod surge" href="#recurso">'
    cards = ''
    for slug, tipo, h3, txt in (("pc-pe", "Treino · PC-PE", "Treino de Redação Polícia Civil", "Agente e Escrivão (Cebraspe). 10 temas inéditos de segurança pública, 10 correções e 10 reescritas. Devolutiva em até 2 horas."),
                                ("pm-pe", "Treino · PM-PE", "Treino de Redação Polícia Militar", "Soldado e 2º Tenente (Instituto AOCP). 10 temas inéditos, 10 correções e 10 reescritas. Devolutiva em até 2 horas.")):
        cards += ('        <a class="prod surge" href="' + slug + '/">\n          <span class="tag novo">NOVO</span>\n'
                  '          <span class="ico"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg></span>\n'
                  '          <span class="tipo">' + tipo + '</span>\n          <h3>' + h3 + '</h3>\n          <p>' + txt + '</p>\n'
                  '          <span class="ir">Correção grátis</span>\n        </a>\n')
    s = rep(s, ancora, cards + ancora)
grava(p, s)
print("ok home")
