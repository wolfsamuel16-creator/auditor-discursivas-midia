"""Série "Discursiva na prática" (ter 12h e qui 18h). Usa o kit da identidade 2027, série 'paragrafo'."""
import sys, pathlib
RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ/'fontes/identidade'))
from kit import *
import kit
T = 7
S = SERIES['paragrafo']
AZ = '#1D3F94'
kit.CSS += """
.risca{text-decoration:line-through;text-decoration-color:#F04E23;text-decoration-thickness:7px}
.sub{text-decoration:underline;text-decoration-color:#F04E23;text-decoration-thickness:7px;text-underline-offset:10px}
.tf{background:#FFD9CC;padding:2px 6px;border-radius:6px;-webkit-box-decoration-break:clone}
.de{background:#D9E4FA;padding:2px 6px;border-radius:6px;-webkit-box-decoration-break:clone}
.fp{background:#D5EBDD;padding:2px 6px;border-radius:6px;-webkit-box-decoration-break:clone}
.tab{margin-top:44px;background:#fff;border-radius:22px;overflow:hidden}
.tr{display:flex;gap:28px;padding:25px 34px;font-size:34px;line-height:1.34;border-top:2px solid #E9E2D6;align-items:center}
.tr:first-child{border-top:0}.tr>div:first-child{flex:none;width:300px;font-weight:800}
.ck{display:flex;gap:26px;align-items:flex-start;font-size:37px;line-height:1.34}
.fit{display:flow-root}h2{text-wrap:balance}.tx{text-wrap:pretty}
.bx{flex:none;width:50px;height:50px;border:5px solid #F04E23;border-radius:10px;margin-top:2px}
"""
def capa(num, titulo, linhas, nota='', tam=112):
    """linhas: trecho manuscrito (até 4 linhas de ~27 letras)."""
    r = ''.join(f'<div style="height:104px;border-bottom:2px solid #A9BEDA;padding-left:96px;display:flex;align-items:flex-end"><span style="{MAO};font-size:80px;line-height:.9;color:{AZ};white-space:nowrap">{l}</span></div>' for l in linhas)
    h = 104*len(linhas)
    return kit._slide(S['fundo'], S['texto'], topo(f'1/{T}')
      + f'<div class="a" style="left:72px;top:150px;font-size:32px;font-weight:700;color:{S["tinta"]}">Discursiva na prática · nº {num}</div>'
      + f'<h1 class="a" style="left:72px;right:50px;top:214px;font-size:{tam}px;line-height:1.02;letter-spacing:-5px">{titulo}</h1>'
      + f'<div class="a" style="left:72px;right:72px;bottom:{250 if nota else 150}px;background:#fff;border-radius:22px;padding:26px 0 44px;overflow:hidden"><div class="a" style="left:70px;top:0;bottom:0;width:3px;background:#F2A38E"></div>{r}</div>'
      + (f'<div class="a" style="left:120px;bottom:140px;{MAO};font-size:76px;line-height:.95;color:{S["tinta"]};transform:rotate(-2deg)">{nota}</div>' if nota else '')
      + rodape(S['apoio']))
def sl(n, titulo, corpo, rotulo='', dir='arraste'): return interior('paragrafo', n, T, titulo, f'<div class="fit">{corpo}</div>', rotulo, dir)
# aumenta o conteúdo de cada slide até ocupar a página (no máximo 1,32x)
FIT = "<script>document.fonts.ready.then(()=>document.querySelectorAll('.fit').forEach(f=>{const s=f.closest('.slide').getBoundingClientRect();let z=1.32;for(;z>=1;z-=.02){f.style.zoom=z;const b=f.getBoundingClientRect();const over=[...f.querySelectorAll('*')].some(e=>e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&getComputedStyle(e).display!='inline');if(b.bottom<=s.top+1222&&!over)break;}}))</script>"
def tx(t, tam=40, mt=40): return f'<div class="tx" style="margin-top:{mt}px;font-size:{tam}px;line-height:1.42">{t}</div>'
def card(t, tam=38, mt=40, escuro=False, rot=''):
    st = f'background:{NAVY};color:#fff;' if escuro else ''
    rr = f'<div style="font-size:28px;font-weight:700;margin-bottom:10px;color:{"#FFB59C" if escuro else S["tinta"]}">{rot}</div>' if rot else ''
    return f'<div class="card" style="margin-top:{mt}px;font-size:{tam}px;{st}">{rr}{t}</div>'
def tab(rows, w=300): return '<div class="tab">' + ''.join(f'<div class="tr"><div style="width:{w}px">{a}</div><div>{b}</div></div>' for a, b in rows) + '</div>'
def cmp(e, c, r1='Não pontua', r2='Pontua'): return compara(e, c, 'paragrafo', r1, r2)
def chk(itens): return '<div class="pilha" style="gap:24px">' + ''.join(f'<div class="ck"><span class="bx"></span><div>{i}</div></div>' for i in itens) + '</div>'
def leg(*q):
    d = {'tf': 'resposta', 'de': 'regra e fato', 'fp': 'resultado'}
    return '<div style="margin-top:26px;font-size:30px;font-weight:600;display:flex;gap:26px">' + ''.join(f'<span class="{k}">{d[k]}</span>' for k in q) + '</div>'
def fim(titulo, cta):
    if cta == 'CONTROLE': return FIT + final('paragrafo', T, T, titulo, 'Tenho uma aula gratuita de discursiva para a área de controle, com uma correção grátis do seu texto.', 'Mande CONTROLE no direct')
    return FIT + final('paragrafo', T, T, titulo, 'No link da bio há aulas gratuitas de discursiva, separadas por concurso. Escolha a sua.', 'Aulas gratuitas no link da bio')
