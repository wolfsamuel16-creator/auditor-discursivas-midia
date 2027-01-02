#!/usr/bin/env python3
"""Põe a amostra de devolutiva (aluno fictício) na seção #devolutiva das páginas dos treinos.
Uso, na raiz do repositório: python3 fontes/amostra-devolutiva/aplica.py
Pode rodar de novo sem duplicar. Rode sempre que uma página de treino for refeita.
Imagens: docs/<slug>/amostra/*.jpg. Nunca usar devolutiva de aluno real nem o tema da correção grátis."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[2] / "docs"
N, C, P = "Nota estimada e resumo", "Espelho, com a nota em cada item", "Onde perdeu ponto e como escrever"
PAG = {
 "rfbanalista": [("1", "Nota estimada, resumo e questão"), ("2", C), ("3", P), ("4", "Parágrafo reescrito e checklist")],
 "rfbauditor":  [("1", "Nota estimada, resumo e questão"), ("2", C), ("3", P), ("4", "Parágrafo reescrito e checklist")],
 "tjpb":        [("1", "Nota estimada, resumo e questão"), ("2", C), ("3", P), ("4", "Parágrafo reescrito e checklist")],
 "trts":        [("1", "Redação: nota nos 6 critérios"), ("2", "Redação: texto marcado e correção"), ("5", "Redação: erros de língua e parágrafo reescrito"), ("caso-1", "Estudo de caso: nota em cada item"), ("caso-3", "Estudo de caso: correção comentada")],
 "controle":    [("1", "Nota estimada e espelho"), ("2", P), ("4", "Parágrafo reescrito e erros recorrentes")],
 "camara":      [("1", "Nota estimada e espelho"), ("2", "Seu texto, com as marcações"), ("3", "Parágrafo reescrito")],
 "pc-pe":       [("1", "Nota estimada e espelho"), ("2", "Seu texto e a correção"), ("3", "Parágrafo reescrito e erros recorrentes")],
 "pm-pe":       [("1", "Nota estimada por critério"), ("2", P), ("3", "Parágrafo reescrito e erros recorrentes")],
 "pmsp":        [("1", "Nota estimada nos 4 critérios"), ("2", "Seu texto e a correção comentada"), ("3", "Erros de língua e parágrafo reescrito")],
 "tjsp":        [("1", "Nota estimada nos 4 critérios"), ("2", "Seu texto, transcrito"), ("3", "Parágrafo reescrito e erros recorrentes")],
 "bcb":         [("1", "Nota estimada nos 4 critérios"), ("2", "Onde perdeu ponto e como escrever"), ("3", "Erros de língua e parágrafo reescrito")],
 "cbmpe":       [("1", "Nota estimada nos 4 critérios"), ("2", "Seu texto e a correção comentada"), ("3", "Erros de língua e parágrafo reescrito")],
 "anpd":        [("1", "Nota estimada e espelho"), ("2", "Seu texto, com as marcações"), ("3", "Erros de língua e parágrafo reescrito")],
 "dpdf":        [("1", "Nota estimada e espelho"), ("2", "Seu texto, com as marcações"), ("3", "Parágrafo reescrito e erros recorrentes")],
 "cetesb":      [("1", "Nota estimada nos 6 critérios"), ("2", "Seu texto e a correção comentada"), ("3", "Erros de língua e parágrafo reescrito")],
 "sefaz-al":    [("1", N), ("2", C), ("3", P), ("5", "Parágrafo reescrito e erros recorrentes")],
}
CSS = """<style>
  .amostra{margin-top:44px}
  .amostra h3{font-family:Poppins,sans-serif;font-weight:800;font-size:24px;line-height:1.25;margin:0 0 8px}
  .amostra .leg{color:var(--suave);font-size:16px;max-width:68ch;margin:0 0 18px}
  .amostra .fitas{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x proximity;padding:4px 4px 18px;margin:0 -4px;align-items:flex-start;-webkit-overflow-scrolling:touch}
  .amostra figure{flex:0 0 min(78vw,300px);margin:0;scroll-snap-align:start}
  .amostra figure a{display:block;background:#fff;border:1px solid var(--linha);border-radius:6px;overflow:hidden;box-shadow:0 14px 30px -24px rgba(31,40,53,.6)}
  .amostra figure a:focus-visible{outline:3px solid var(--laranja);outline-offset:2px}
  .amostra img{display:block;width:100%;height:auto}
  .amostra figcaption{font-family:Poppins,sans-serif;font-weight:700;font-size:14px;line-height:1.4;margin-top:10px}
</style>"""
def tam(p):
    b = p.read_bytes(); i = 2
    while True:
        m, n = b[i+1], int.from_bytes(b[i+2:i+4], "big")
        if m in (0xC0, 0xC1, 0xC2): return int.from_bytes(b[i+7:i+9], "big"), int.from_bytes(b[i+5:i+7], "big")
        i += 2 + n
for s, fs in PAG.items():
    f = R / s / "index.html"; t = f.read_text(encoding="utf-8")
    t = re.sub(r"\n?<!-- amostra:ini -->.*?<!-- amostra:fim -->", "", t, flags=re.S)
    figs = ""
    for n, leg in fs:
        w, h = tam(R / s / "amostra" / f"{n}.jpg")
        figs += f'        <figure><a href="/{s}/amostra/{n}.jpg" target="_blank" rel="noopener"><img src="/{s}/amostra/{n}.jpg" width="{w}" height="{h}" loading="lazy" alt="Exemplo de devolutiva: {leg[0].lower()+leg[1:]}"></a><figcaption>{leg}</figcaption></figure>\n'
    bloco = f"""
<!-- amostra:ini -->
{CSS}
    <div class="wrap"><div class="amostra" id="exemplo">
      <h3>Veja um exemplo de devolutiva</h3>
      <p class="leg">Trechos de uma correção de demonstração, com aluno fictício e erros plantados de propósito. Deslize para o lado e toque na imagem para ampliar.</p>
      <div class="fitas" tabindex="0" role="region" aria-label="Páginas do exemplo de devolutiva">
{figs}      </div>
    </div></div>
<!-- amostra:fim -->"""
    i = t.index('id="devolutiva"'); j = t.index("</section>", i); k = t.rindex("</div>", i, j) + 6
    f.write_text(t[:k] + bloco + t[k:], encoding="utf-8"); print(s, len(fs))
