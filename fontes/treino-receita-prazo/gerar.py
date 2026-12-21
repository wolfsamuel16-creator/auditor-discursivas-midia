# Stories "Treino Receita Federal: R$ 197 até 31/12" (Central de Marketing, 21/12/2026).
# Fatos: docs/treinos.js (precoPromo 197, precoCheio 257, promoAte 2026-12-31 23:59) e páginas /rfbanalista e /rfbauditor.
import pathlib, sys
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).resolve().parent
F = (AQUI.parent / 'resultado-recursos-tcepe' / 'fonts').as_uri()
CSS = f"""
@font-face{{font-family:P;src:url({F}/Poppins-ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:P;src:url({F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url({F}/Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:L;src:url({F}/Lato-Regular.ttf);font-weight:400}}
@font-face{{font-family:L;src:url({F}/Lato-Bold.ttf);font-weight:700}}
@font-face{{font-family:L;src:url({F}/Lato-Black.ttf);font-weight:900}}
*{{box-sizing:border-box;margin:0;padding:0}}
section{{width:1080px;height:1920px;position:relative;overflow:hidden;background:#2A3544;color:#fff;font-family:L}}
.topo{{position:absolute;top:90px;left:84px;right:84px;display:flex;justify-content:space-between;font-family:P;font-weight:700;font-size:22px;letter-spacing:4px}}
.topo .m{{color:#F04E23}} .topo .c{{color:#8A929B;letter-spacing:2px}}
.in{{position:absolute;top:220px;left:84px;right:84px}}
.selo{{display:inline-block;background:#F04E23;font-family:P;font-weight:800;font-size:56px;letter-spacing:1px;line-height:1;padding:22px 34px;border-radius:18px;transform:rotate(-2deg);box-shadow:0 14px 30px rgba(0,0,0,.25)}}
.selo small{{display:block;font-size:24px;letter-spacing:5px;font-weight:700;margin-top:10px}}
.h1{{font-family:P;font-weight:800;font-size:82px;line-height:1.02;letter-spacing:-2px;margin-top:44px}}
.h1 span{{color:#F04E23}}
.preco{{margin-top:34px;display:flex;align-items:flex-end;gap:30px}}
.preco .v{{font-family:P;font-weight:800;font-size:150px;line-height:.9;color:#fff}}
.preco .v small{{font-size:60px;vertical-align:top;margin-right:6px;color:#F04E23}}
.preco .d{{font-size:34px;line-height:1.35;color:#DCE2EA;padding-bottom:10px}}
.preco .d b{{color:#fff}} .preco .d s{{color:#AEB7C4}}
.itens{{margin-top:36px;display:flex;flex-direction:column;gap:14px}}
.it{{background:rgba(255,255,255,.08);border-left:8px solid #F04E23;border-radius:12px;padding:20px 26px;font-size:32px;line-height:1.3}}
.it b{{font-family:P;font-weight:700;color:#ffb39e;font-size:22px;letter-spacing:3px;display:block}}
.ctaw{{position:absolute;left:84px;right:84px;bottom:160px;text-align:center}}
.ctaw .a{{font-size:40px;margin-bottom:24px}}
.palavra{{font-family:P;font-weight:800;font-size:118px;letter-spacing:6px;background:#F04E23;border-radius:26px;padding:24px 0;box-shadow:0 18px 40px rgba(0,0,0,.3)}}
.ctaw .s{{font-size:28px;color:#AEB7C4;margin-top:20px;line-height:1.4}}
.rod{{position:absolute;bottom:70px;left:84px;right:84px;display:flex;justify-content:space-between;font-size:24px;color:#8A929B}}
.rod b{{font-family:P;color:#F04E23}}
"""
COMUM = """<div class=itens>
<div class=it><b>ANALISTA-TRIBUTÁRIO E AUDITOR-FISCAL</b>Um treino para cada cargo, no formato da FGV</div>
<div class=it><b>15 TEMAS INÉDITOS</b>15 correções e 15 reescritas, devolutiva em até 2 horas</div>
<div class=it><b>TESTE ANTES</b>1 correção grátis, sem cartão</div></div>"""
S = [
 dict(selo='VALOR DE LANÇAMENTO<small>TREINO · RECEITA FEDERAL · FGV</small>',
      h='Treine a discursiva<br>da <span>Receita</span>', d='até <b>31/12, 23h59</b>.<br>Depois, <s>R$ 257</s>.'),
 dict(selo='ATÉ QUINTA, 31/12<small>TREINO · RECEITA FEDERAL · FGV</small>',
      h='O valor de<br><span>lançamento</span> acaba<br>em 31/12', d='até <b>31/12, 23h59</b>.<br>Depois, <s>R$ 257</s>.'),
 dict(selo='ÚLTIMO DIA<small>TREINO · RECEITA FEDERAL · FGV</small>',
      h='Hoje é o<br><span>último dia</span><br>do lançamento', d='até <b>hoje, 23h59</b>.<br>Amanhã, <s>R$ 257</s>.'),
]
h = '<html><head><meta charset=utf-8><style>' + CSS + '</style></head><body>'
for s in S:
    h += f"""<section><div class=topo><span class=m>AUDITOR DISCURSIVAS</span><span class=c>PROVA 21/03/2027</span></div>
<div class=in><div class=selo>{s['selo']}</div><div class=h1>{s['h']}</div>
<div class=preco><div class=v><small>R$</small>197</div><div class=d>{s['d']}</div></div>{COMUM}</div>
<div class=ctaw><div class=a>Mande no direct:</div><div class=palavra>RECEITA</div>
<div class=s>ou veja em auditordiscursivas.com.br/rfbauditor<br>e /rfbanalista</div></div>
<div class=rod><span>@auditor_discursivas</span><b>treino receita</b></div></section>"""
h += '</body></html>'
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
out.mkdir(parents=True, exist_ok=True)
(AQUI / 'stories.html').write_text(h)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    pg.goto((AQUI / 'stories.html').as_uri()); pg.wait_for_timeout(800)
    for i, el in enumerate(pg.query_selector_all('section'), 1):
        el.screenshot(path=str(out / f'story_{i:02d}.png'))
    print(pg.evaluate("""[...document.querySelectorAll('section')].map(s=>{const a=s.querySelector('.itens').getBoundingClientRect(),c=s.querySelector('.ctaw').getBoundingClientRect(),t=s.getBoundingClientRect();return [Math.round(a.bottom-t.top),Math.round(c.top-t.top)]})"""))
    b.close()
