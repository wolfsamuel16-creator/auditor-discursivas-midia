"""Identidade visual 2027 do @auditor_discursivas (aprovada pelo Samuel em 22/12/2026). Leia GUIA.md antes.
Uso:
    import sys; sys.path.insert(0, '<repo>/fontes/identidade')
    from kit import *
    render([capa_aula('Discursiva da<br>Receita Federal', 'FGV · prova em 21/03', 'RECEITA', total=5), interior('aula', 2, 5, 'Título', lista([...])), ...], 'posts/<pasta>')
    render_story(capa_aula(...), 'posts/<pasta>/story_01.png', 'aula')
Textos aceitam HTML simples (<b>, <br>). O render avisa se algo passou da margem ou se há texto por cima de texto fixo.
"""
import pathlib, base64
A = pathlib.Path(__file__).resolve().parent
R = A.parents[1]
LARANJA, NAVY = '#F04E23', '#2A3544'
# fundo/texto/apoio = capa e slide final · claro/titulo = slides internos · tinta = laranja que dá leitura em texto sobre o fundo claro
SERIES = {
    'aula':      dict(fundo='#0F4A3C', texto='#FFFFFF', apoio='#CFE5DC', claro='#F1F6F2', titulo='#0F4A3C', tinta='#B8330F'),
    'comentado': dict(fundo='#FCFBF7', texto=NAVY, apoio='#5B6B82', claro='#FCFBF7', titulo=NAVY, tinta='#C93A14'),
    'radar':     dict(fundo='#D5D9D8', texto=NAVY, apoio='#4A5563', claro='#EEF0EF', titulo=NAVY, tinta='#A92F0E'),
    'treino':    dict(fundo='#CBC2F7', texto='#221C4A', apoio='#221C4A', claro='#F4F1FE', titulo='#221C4A', tinta='#A92F0E'),
    'recurso':   dict(fundo=NAVY, texto='#FFFFFF', apoio='#D5DCE4', claro='#F6F2EC', titulo=NAVY, tinta='#C93A14'),
    'paragrafo': dict(fundo='#F6F2EC', texto=NAVY, apoio='#5B6470', claro='#F6F2EC', titulo=NAVY, tinta='#C93A14'),
}
MAO = "font-family:Caveat;font-weight:700;letter-spacing:-1px"
CSS = ''.join(f"@font-face{{font-family:{f};font-weight:{w};src:url('{(A/'fonts'/n).as_uri()}')}}" for f, w, n in [
    ('Poppins', 500, 'Poppins-Medium.ttf'), ('Poppins', 600, 'Poppins-SemiBold.ttf'), ('Poppins', 700, 'Poppins-Bold.ttf'),
    ('Poppins', 800, 'Poppins-ExtraBold.ttf'), ('Caveat', 700, 'Caveat.ttf')]) + """
*{box-sizing:border-box}body{margin:0}b{font-weight:800}h1,h2{margin:0;font-weight:800}
.slide{position:relative;width:1080px;height:1350px;padding:64px 72px;overflow:hidden;font-family:Poppins;font-weight:500}
.a{position:absolute}.corpo{position:absolute;left:72px;right:72px;top:150px}
.li{display:flex;gap:30px;align-items:flex-start;font-size:38px;line-height:1.36}
.n{flex:none;width:68px;height:68px;border-radius:50%;background:#F04E23;color:#fff;font:800 36px/68px Poppins;text-align:center}
.card{background:#fff;border-radius:22px;padding:34px 38px;font-size:37px;line-height:1.4}
.pilha{display:flex;flex-direction:column;gap:26px;margin-top:48px}
"""
# ---------- peças pequenas ----------
def topo(n, cor='inherit'):
    return f'<div style="position:relative;display:flex;justify-content:space-between;font-size:26px;font-weight:700;letter-spacing:3px;color:{cor}"><span>AUDITOR DISCURSIVAS</span><span style="letter-spacing:1px">{n}</span></div>'
def rodape(cor, dir='arraste'):
    return f'<div class="a fixo" style="left:72px;right:72px;bottom:54px;display:flex;justify-content:space-between;font-size:26px;font-weight:600;color:{cor}"><span>@auditor_discursivas</span><span>{dir}</span></div>'
def _svg(d, w, h, x, y, e=8, cor=LARANJA):
    return f'<svg class="a" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="left:{x}px;top:{y}px;overflow:visible"><path d="{d}" fill="none" stroke="{cor}" stroke-width="{e}" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></svg>'
def circulo(x, y, w, h, e=9, cor=LARANJA):
    """Círculo de caneta em volta de uma área (x, y, largura, altura em px)."""
    return f'<svg class="a" width="{w}" height="{h}" viewBox="0 0 980 250" preserveAspectRatio="none" style="left:{x}px;top:{y}px;overflow:visible"><path d="M60 130 C 60 20 480 10 760 40 C 960 62 930 210 700 222 C 420 240 40 230 50 110 C 56 60 180 30 330 24" fill="none" stroke="{cor}" stroke-width="{e}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
def sublinhado(x, y, w=860, e=11, cor=LARANJA):
    return f'<svg class="a" width="{w}" height="50" viewBox="0 0 860 50" preserveAspectRatio="none" style="left:{x}px;top:{y}px"><path d="M8 30 C 200 8 420 10 850 20 C 620 22 400 28 250 42" fill="none" stroke="{cor}" stroke-width="{e}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
SETAS = {'baixo': ('M10 40 C 130 0 260 40 250 190 M210 150 L 250 200 L 292 152', 300, 210), 'cima': ('M10 80 C 60 90 110 60 120 12 M96 38 L 121 10 L 142 40', 150, 100),
         'cima_esq': ('M130 86 C 60 90 18 60 16 14 M-2 40 L 16 12 L 38 38', 140, 100), 'direita': ('M8 20 C 60 60 110 60 170 40 M136 14 L 174 38 L 146 74', 190, 90)}
def seta(tipo, x, y, cor=LARANJA, e=7):
    d, w, h = SETAS[tipo]; return _svg(d, w, h, x, y, e, cor)
def mao(texto, x, y, cor, tam=80, giro=-2):
    """Anotação à mão: até ~6 palavras. No máximo uma por slide."""
    return f'<div class="a" style="left:{x}px;top:{y}px;{MAO};font-size:{tam}px;line-height:.95;color:{cor};transform:rotate({giro}deg);transform-origin:left top;white-space:nowrap">{texto}</div>'
def caixa(texto, fundo=LARANJA, cor='#FFFFFF', tam=46):
    return f'<div class="a fixo" style="left:72px;right:72px;bottom:122px;padding:30px 40px;background:{fundo};color:{cor};border-radius:22px;font-size:{tam}px;font-weight:800;letter-spacing:-1px;line-height:1.2">{texto}</div>'
def _slide(fundo, cor, miolo): return f'<div class="slide" style="background:{fundo};color:{cor}">{miolo}</div>'
def _foto(p=None): return 'data:image/jpeg;base64,' + base64.b64encode(pathlib.Path(p or R/'docs/foto.jpg').read_bytes()).decode()
# ---------- capas ----------
def capa_aula(titulo, linha, palavra, total=5, nota='você escreve à mão,<br>eu corrijo de graça', verbo='Mande', cta=None):
    s = SERIES['aula']
    giz = ''.join(_svg(d, 1080, 1350, 0, 0, w, 'rgba(255,255,255,.07)') for d, w in [('M-40 250 C 300 180 700 330 1120 210', 90), ('M-40 820 C 340 740 760 900 1120 770', 120), ('M200 1240 C 520 1180 800 1290 1120 1200', 80)])
    return _slide(s['fundo'], s['texto'], giz + topo(f'1/{total}') + '<h1 class="a" style="left:72px;top:170px;font-size:172px;line-height:.96;letter-spacing:-6px">AULA<br>GRATUITA</h1>' + sublinhado(72, 508)
        + f'<div class="a" style="left:72px;right:72px;top:596px"><h2 style="font-size:62px;line-height:1.12;letter-spacing:-1.5px;font-weight:700">{titulo}</h2><div style="margin-top:18px;font-size:32px;line-height:1.4;color:{s["apoio"]}">{linha}</div></div>'
        + mao(nota, 72, 890, '#FFFFFF', 86, 0) + seta('baixo', 700, 850, '#FFFFFF') + caixa(cta or f'{verbo} {palavra} no direct', tam=48) + rodape(s['apoio']))
def capa_comentado(titulo, linhas, fonte, nota, total=5, primeira=15):
    """linhas = 1 ou 2 linhas literais da folha (até ~29 letras cada). titulo em até 3 linhas curtas (<br>)."""
    s = SERIES['comentado']; txt = dict(zip([2, 3], linhas)); r = ''
    for i in range(7):
        r += f'<div style="display:flex;align-items:flex-end;height:88px;border-bottom:2px solid #A9BEDA"><span style="width:92px;flex:none;padding-bottom:8px;font-size:26px;font-weight:600;color:#5B6B82">{primeira+i}</span><span style="{MAO};font-size:76px;line-height:.86;color:#1D3F94;white-space:nowrap">{txt.get(i, "")}</span></div>'
    return _slide(s['fundo'], s['texto'], topo(f'1/{total}') + f'<div class="a" style="left:72px;top:150px;font-size:32px;font-weight:700;color:{s["tinta"]}">Recurso comentado</div><h1 class="a" style="left:72px;right:60px;top:212px;font-size:84px;line-height:1.04;letter-spacing:-3px">{titulo}</h1>'
        + f'<div class="a" style="left:0;right:0;top:540px;padding:0 72px;border-top:2px solid #A9BEDA">{r}</div><div class="a" style="left:138px;top:540px;width:3px;height:618px;background:#F2A38E"></div>'
        + circulo(76, 694, 980, 250 if len(linhas) > 1 else 160, 8) + seta('cima', 350, 945) + mao(nota, 480, 968, s['tinta'], 80, -3)
        + f'<div class="a" style="left:72px;right:72px;bottom:116px;font-size:28px;font-weight:600">{fonte}</div>' + rodape(s['apoio']))
def _pal(s, n, cor='#F6F2EC'):
    return '<div style="display:flex;gap:5px">' + ''.join(f'<div style="position:relative;width:66px;height:104px;border-radius:8px;background:#23262B;font:700 68px/104px Poppins;text-align:center;color:{cor}">{c.strip()}<div class="a" style="left:0;right:0;top:51px;height:2px;background:rgba(14,16,19,.7)"></div></div>' for c in s.ljust(n)[:n]) + '</div>'
def capa_radar(semana, provas, manchete, titulo='Provas de 2027<br>com discursiva', coluna='Prova', total=10):
    """provas = até 5 pares (sigla de até 7 letras, 'DD/MM')."""
    s = SERIES['radar']; b = ''.join(f'<div style="display:flex;justify-content:space-between">{_pal(x, 7)}{_pal(d, 5, "#FF8A5C")}</div>' for x, d in provas[:5])
    return _slide(s['fundo'], s['texto'], topo(f'1/{total}') + f'<div class="a" style="left:72px;top:150px;font-size:32px;font-weight:700;color:{s["tinta"]}">Radar dos concursos · {semana}</div><h1 class="a" style="left:72px;top:210px;font-size:88px;line-height:1.03;letter-spacing:-3px">{titulo}</h1>'
        + f'<div class="a" style="left:48px;right:48px;top:424px;padding:34px 32px 38px;background:#0E1013;border-radius:26px"><div style="display:flex;justify-content:space-between;padding:0 4px 18px;font-size:26px;font-weight:600;color:#B9C0C7"><span>Concurso</span><span style="width:350px">{coluna}</span></div><div style="display:flex;flex-direction:column;gap:14px">{b}</div></div>'
        + f'<div class="a" style="left:72px;right:72px;bottom:116px;font-size:32px;line-height:1.35;font-weight:600">{manchete}</div>' + rodape(s['apoio'], 'salve'))
def capa_treino(rotulo, numero, ao_lado, titulo, nota, aviso='', total=5, cta=None):
    """numero = até 4 caracteres (ex.: '7,31', '15'); ao_lado = 'de 15', 'temas'."""
    s = SERIES['treino']
    pe = caixa(cta) if cta else f'<div class="a" style="left:72px;right:72px;bottom:116px;font-size:26px;font-weight:600">{aviso}</div>'
    return _slide(s['fundo'], s['texto'], topo(f'1/{total}') + f'<div class="a" style="left:72px;top:150px;font-size:32px;font-weight:700">{rotulo}</div><div class="a" style="left:56px;top:240px;font-size:470px;line-height:.95;font-weight:800;letter-spacing:-26px;white-space:nowrap">{numero}</div><div class="a" style="right:72px;top:690px;font-size:64px;font-weight:700">{ao_lado}</div>'
        + sublinhado(72, 716, 620, 12) + f'<h1 class="a" style="left:72px;right:72px;top:{800 if cta else 818}px;font-size:{84 if cta else 100}px;line-height:1.02;letter-spacing:-4px">{titulo}</h1>'
        + ('' if cta else mao(nota, 72, 1040, s['tinta'], 82) + seta('direita', 824, 1040, s['tinta'])) + pe + rodape(s['apoio']))
def capa_recurso(concurso, cargo_banca, prazo, nota='compare a folha com o espelho', rotulo='Prazo contra a nota', total=5):
    """concurso = até ~8 letras por linha; prazo = '23 a 30/12'."""
    s = SERIES['recurso']; p = 170 if len(prazo) <= 10 else int(170*10/len(prazo)); t = 178 if len(concurso) <= 9 else int(178*9/len(concurso))
    return _slide(s['fundo'], s['texto'], topo(f'1/{total}') + f'<h1 class="a" style="left:72px;top:172px;font-size:178px;line-height:.93;letter-spacing:-8px">RECURSO<br><span style="color:#FF6A3D;font-size:{t}px;letter-spacing:-{t//24}px">{concurso}</span></h1><div class="a" style="left:72px;right:72px;top:530px;font-size:34px;font-weight:600;color:{s["apoio"]}">{cargo_banca}</div>'
        + f'<div class="a" style="left:72px;top:640px;font-size:34px;font-weight:600;color:{s["apoio"]}">{rotulo}</div><div class="a" style="left:88px;top:{690+(170-p)//2}px;font-size:{p}px;line-height:1.1;font-weight:800;letter-spacing:-7px;white-space:nowrap">{prazo}</div>'
        + circulo(22, 672, 980, 250) + seta('cima_esq', 64, 930, '#FFFFFF') + mao(nota, 210, 948, '#FFFFFF', 78, -3) + caixa('Análise de viabilidade gratuita', '#FFFFFF', NAVY, 42) + rodape(s['apoio']))
def capa_paragrafo(numero, tema, orgao_ano, banca, total=10):
    s = SERIES['paragrafo']
    return _slide(s['fundo'], s['texto'], f'<div class="a" style="left:40px;top:110px;font-size:600px;line-height:1;font-weight:800;color:{LARANJA}">¶</div>' + topo('Toda quinta')
        + f'<h1 class="a" style="left:72px;top:660px;font-size:128px;line-height:.98;letter-spacing:-5px">Parágrafo<br>da Semana</h1><div class="a" style="left:72px;top:934px;width:800px;font-size:34px;line-height:1.35;font-weight:600">Uma questão real de prova, analisada com o espelho oficial.</div>'
        + f'<div class="a fixo" style="left:72px;right:72px;bottom:122px;padding:28px 40px;background:{NAVY};color:#fff;border-radius:22px"><div style="font-size:28px;font-weight:600;color:#D5DCE4">Nº {numero} · {orgao_ano} · {banca}</div><div style="margin-top:4px;font-size:48px;line-height:1.15;font-weight:800;letter-spacing:-1.5px">{tema}</div></div>' + rodape(s['apoio']))
def capa_foto(foto, rotulo, titulo, acao='assista', selo='Reel'):
    """Foto real do Samuel (nunca gerada por IA). titulo curto, em 2 a 4 linhas, na coluna da esquerda."""
    return _slide('#1B2028', '#FFFFFF', f'<img class="a" src="{_foto(foto)}" style="left:0;top:0;width:1080px;height:1350px;object-fit:cover"><div class="a" style="inset:0;background:linear-gradient(rgba(20,24,31,.62),rgba(20,24,31,0) 16%,rgba(20,24,31,0) 86%,rgba(20,24,31,.85)),radial-gradient(ellipse 700px 720px at 60px 1230px,rgba(20,24,31,.94) 40%,rgba(20,24,31,0))"></div>' + topo(selo)
        + f'<div class="a" style="left:72px;bottom:128px"><div style="font-size:32px;font-weight:700;margin-bottom:18px">{rotulo}</div><h1 style="font-size:92px;line-height:1;letter-spacing:-4px">{titulo}</h1></div>' + rodape('#FFFFFF', acao))
# ---------- slides internos e final ----------
def lista(itens): return '<div class="pilha">' + ''.join(f'<div class="li"><span class="n">{i}</span><div style="padding-top:7px">{t}</div></div>' for i, t in enumerate(itens, 1)) + '</div>'
def cartoes(itens): return '<div class="pilha">' + ''.join(f'<div class="card">{t}</div>' for t in itens) + '</div>'
def compara(errado, certo, serie, r1='Assim você perde', r2='Assim você pontua'):
    s = SERIES[serie]; f = s['titulo']
    return f'<div class="pilha"><div class="card" style="border:3px solid #E3B5A6"><div style="font-size:28px;font-weight:700;color:{s["tinta"]};margin-bottom:10px">{r1}</div>{errado}</div><div class="card" style="background:{f};color:#fff"><div style="font-size:28px;font-weight:700;margin-bottom:10px">{r2}</div>{certo}</div></div>'
def interior(serie, n, total, titulo, corpo, rotulo='', dir='arraste', extra=''):
    s = SERIES[serie]
    return _slide(s['claro'], s['titulo'], topo(f'{n}/{total}') + f'<div class="corpo">' + (f'<div style="font-size:30px;font-weight:700;color:{s["tinta"]};margin-bottom:12px">{rotulo}</div>' if rotulo else '') + f'<h2 style="font-size:76px;line-height:1.06;letter-spacing:-3px">{titulo}</h2>{corpo}</div>' + extra + rodape(s['titulo'], dir))
def _logo_ita(): return 'data:image/png;base64,' + base64.b64encode((A/'logo-ita.png').read_bytes()).decode()
def final(serie, n, total, titulo, texto, cta, foto=None, dir='salve'):
    """Último slide: foto, credenciais e a chamada. Fundo na cor da série.
    Série 'recurso' (regra do Samuel, 23/12/2026): traz sempre a logo do ITA grande, centralizada no retângulo branco, com "Engenharia de Infraestrutura Aeronáutica" embaixo. Título em até 2 linhas, texto em até 3, CTA em até 2."""
    s = SERIES[serie]; r = serie == 'recurso'
    if r:  # palavra-chave do CTA em grafite, para destacar do branco (Samuel, 23/12/2026)
        import re; cta = re.sub(r'(RECURSO.*?)(?=<br>|\s+no direct|$)', r'<span style="color:#1B2028">\1</span>', cta, count=1)
        # caneta laranja sob a última linha do título, para conversar com a capa (Samuel, 23/12/2026)
        *ini, ult = titulo.split('<br>')
        risco = f'<svg viewBox="0 0 860 50" preserveAspectRatio="none" style="position:absolute;left:0;bottom:-30px;width:100%;height:36px;overflow:visible"><path d="M8 30 C 200 8 420 10 850 20 C 620 22 400 28 250 42" fill="none" stroke="{LARANJA}" stroke-width="9" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
        titulo = '<br>'.join(ini + [f'<span style="position:relative;display:inline-block">{ult}{risco}</span>'])
    form = '' if r else 'Engenheiro pelo ITA<br>'
    ita = f'<div style="margin-top:28px;padding:20px 34px 18px;background:#fff;border-radius:22px;color:{NAVY};text-align:center"><img src="{_logo_ita()}" style="display:block;width:420px;margin:0 auto 12px"><div style="font-size:35px;line-height:1.25;font-weight:700;letter-spacing:-.5px;white-space:nowrap">Engenharia de Infraestrutura Aeronáutica</div></div>' if r else ''
    return _slide(s['fundo'], s['texto'], topo(f'{n}/{total}') + f'<div class="corpo"><h2 style="font-size:{88 if r else 104}px;line-height:1.02;letter-spacing:-4px">{titulo}</h2><div style="margin-top:{44 if r else 30}px;font-size:{35 if r else 38}px;line-height:1.42">{texto}</div>'
        + f'<div style="display:flex;gap:36px;align-items:center;margin-top:{28 if r else 60}px"><img src="{_foto(foto)}" style="width:{186 if r else 230}px;height:{186 if r else 230}px;border-radius:50%;border:7px solid {LARANJA};object-fit:cover"><div style="font-size:29px;line-height:1.45"><div style="font-size:46px;font-weight:800;letter-spacing:-1px">Samuel Wolf</div>{form}Auditor de Controle Externo do TCE-RJ<br>Nomeado Auditor Fiscal da SEFAZ-RS<br>e da SEFIN Manaus</div></div>{ita}</div>' + caixa(cta) + rodape(s['apoio'], dir))
# ---------- saída ----------
def _pg(b): return f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{b}</body></html>'
def _abre(pw):
    import os
    ex = '/usr/bin/google-chrome'
    try: return pw.chromium.launch()
    except Exception: return pw.chromium.launch(executable_path=ex if os.path.exists(ex) else None)
CONF = """()=>[...document.querySelectorAll('.slide')].map((s,i)=>{const r=s.getBoundingClientRect(),p=[];
 const fix=[...s.querySelectorAll('.fixo')].map(f=>f.getBoundingClientRect());
 const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){if(!t.data.trim()||t.data=='¶')continue;const g=document.createRange();g.selectNodeContents(t);const q=g.getBoundingClientRect();
  if(q.right>r.right-20||q.left<r.left||q.bottom>r.bottom-40)p.push('fora da margem: '+t.data.slice(0,40));
  if(!t.parentElement.closest('.fixo')&&fix.some(f=>q.bottom>f.top-8&&q.top<f.bottom&&q.right>f.left&&q.left<f.right))p.push('encosta no rodapé/caixa: '+t.data.slice(0,40));}
 return p.length?('slide '+(i+1)+' → '+p.join(' | ')):null}).filter(Boolean)"""
def render(slides, pasta, prefixo='slide_', salvar_html=None):
    from playwright.sync_api import sync_playwright
    pasta = pathlib.Path(pasta); pasta.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(salvar_html) if salvar_html else pasta/'_tmp.html'; tmp.write_text(_pg(''.join(slides)), encoding='utf-8')
    with sync_playwright() as pw:
        b = _abre(pw); q = b.new_page(viewport={'width': 1080, 'height': 1350}); q.goto(tmp.resolve().as_uri()); q.evaluate('document.fonts.ready'); q.wait_for_timeout(300)
        av = q.evaluate(CONF)
        for i, e in enumerate(q.query_selector_all('.slide'), 1): e.screenshot(path=str(pasta/f'{prefixo}{i:02d}.png'))
        b.close()
    if not salvar_html: tmp.unlink()
    print('CONFERÊNCIA:', av or 'ok'); return av
def render_story(capa, arquivo, serie):
    """Story 1080x1920: a própria capa, com o fundo da série completando em cima e embaixo."""
    from playwright.sync_api import sync_playwright
    arq = pathlib.Path(arquivo).resolve(); arq.parent.mkdir(parents=True, exist_ok=True); tmp = arq.with_suffix('.tmp.html'); f = SERIES.get(serie, {'fundo': '#1B2028'})['fundo']
    tmp.write_text(_pg(f'<div id="st" style="width:1080px;height:1920px;background:{f};padding-top:235px;overflow:hidden">{capa}</div>'), encoding='utf-8')
    with sync_playwright() as pw:
        b = _abre(pw); q = b.new_page(viewport={'width': 1080, 'height': 1920}); q.goto(tmp.as_uri()); q.evaluate('document.fonts.ready'); q.wait_for_timeout(300); q.locator('#st').screenshot(path=str(arq)); b.close()
    tmp.unlink()
