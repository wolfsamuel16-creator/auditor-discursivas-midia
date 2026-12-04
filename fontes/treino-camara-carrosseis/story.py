# Story "Novo post" do Treino Câmara (mesmo modelo de fontes/stories-dos-posts). Uso: python3 story.py <saida.png>
import pathlib, sys, base64
from playwright.sync_api import sync_playwright
AQUI = pathlib.Path(__file__).parent
base = (AQUI.parent / 'stories-dos-posts' / 'gerar.py').read_text(encoding='utf-8')
CSS = base.split('CSS=f"""', 1)[1].split('"""', 1)[0].replace('{{', '{').replace('}}', '}').replace('{F}', '/home/claude/fonts')
card = 'data:image/png;base64,' + base64.b64encode((AQUI / 'img' / 'c1.png').read_bytes()).decode()
h = f"""<html><head><style>{CSS}</style></head><body><section class=st><div class=glow></div><div class=wm>AUDITOR DISCURSIVAS</div>
<div class=top><span class=pill>NOVO POST NO PERFIL</span></div>
<div class=wrap><img class=card src="{card}" style="width:440px;height:550px">
<div class=box><div class=t>Treino de Discursiva da <span>Câmara</span></div><div class=li><b>›</b> 7 questões de 20 linhas + 3 pareceres de 50<br><b>›</b> Correção no padrão Cebraspe em até 2 h<br><b>›</b> 1ª correção grátis · R$ 67 até 11/12</div></div>
<div class=cta><div class=a>Responda este story com</div><div class=k>CAMARA</div><div class=s>e eu te mando a correção grátis no direct</div></div></div>
<div class=ft>@auditor_discursivas</div></section></body></html>"""
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
    tmp = pathlib.Path('/tmp/_story_camara.html'); tmp.write_text(h, encoding='utf-8'); pg.goto('file://' + str(tmp)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(500); pg.locator('section').screenshot(path=sys.argv[1]); b.close()
print('ok')
