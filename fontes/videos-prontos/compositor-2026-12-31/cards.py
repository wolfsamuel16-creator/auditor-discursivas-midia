from playwright.sync_api import sync_playwright
import base64,glob
R='/home/claude/auditor-discursivas-midia/'; F=R+'fontes/identidade/fonts/'
css=''.join(f"@font-face{{font-family:P;font-weight:{w};src:url(file://{F}Poppins-{n}.ttf)}}" for w,n in [(500,'Medium'),(600,'SemiBold'),(700,'Bold'),(800,'ExtraBold')])+"""
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;font-family:P;background:transparent;position:relative}
.c{position:absolute;left:60px;width:900px;top:236px;border-radius:26px;padding:28px 36px;box-shadow:0 10px 34px rgba(0,0,0,.28)}
.g{background:#0F4A3C;color:#fff}.w{background:#FCFBF7;color:#1B2028}
.k{font-weight:700;font-size:28px;letter-spacing:.04em;color:#C93A14;margin-bottom:8px}.g .k{color:#FFB08F}
h1{font-weight:800;font-size:76px;line-height:1.02;letter-spacing:-.01em}h2{font-weight:700;font-size:46px;line-height:1.2}
.s{font-weight:600;font-size:40px;line-height:1.25;margin-top:12px}.t{font-weight:600;font-size:27px;opacity:.85;margin-top:12px}
.o{color:#E0441B}.g .o{color:#FFB08F}.row{display:flex;gap:7px;margin-top:18px}.b{flex:1;height:64px;border-radius:7px;background:#DDE3E0}
.lab{display:flex;margin-top:8px;font-weight:700;font-size:29px;text-align:center}
.li{display:flex;align-items:center;gap:20px;font-weight:700;font-size:42px;padding:3px 0}.n{width:56px;height:56px;border-radius:50%;background:#F04E23;color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;flex:none}
.h{visibility:hidden}.u{border-bottom:8px solid #F04E23}
.v{width:62px;height:62px;border-radius:50%;background:#DDE3E0;flex:none}.on{background:#0F4A3C}.no{background:#F04E23}
.btn{display:inline-block;background:#F04E23;color:#fff;border-radius:18px;padding:12px 28px;font-weight:800;font-size:44px;margin-top:16px}
"""
def bar(gr):  # lista de (n,cor)
    return '<div class="row">'+''.join(f'<div class="b" style="background:{c}"></div>'*n for n,c in gr)+'</div>'
V,O,B='#0F4A3C','#F04E23','#6FA897'; Z='#DDE3E0'
C={}
hook=lambda a,b,c='':f'<div class="c g"><h1>{a}</h1><div class="s o">{b}</div>'+(f'<div class="t">{c}</div>' if c else '')+'</div>'
C['cam_h']=hook('CÂMARA DOS DEPUTADOS','20 linhas por questão. Como caber?','Exceto cargos de Engenharia')
C['cam_1']='<div class="c w"><div class="k">A CONTA</div><h2>20 linhas ÷ número de itens</h2>'+bar([(20,Z)])+'</div>'
C['cam_2']='<div class="c w"><div class="k">EXEMPLO: 3 ITENS</div><h2>6 a 7 linhas para cada um</h2>'+bar([(7,V),(7,O),(6,B)])+'<div class="lab"><div style="flex:7">item 1</div><div style="flex:7">item 2</div><div style="flex:6">item 3</div></div></div>'
for i in range(1,4):
    C[f'cam_3{i}']='<div class="c w"><div class="k">EM CADA ITEM</div>'+''.join(f'<div class="li {"" if j<i else "h"}"><div class="n">{j+1}</div>{x}</div>' for j,x in enumerate(['Comece pela resposta','Explique com a regra','Aplique ao caso']))+'</div>'
C['cam_4']='<div class="c w"><div class="k">PASSOU DA CONTA NO 1º ITEM</div><h2>Falta linha para os <span class="o">próximos</span></h2>'+bar([(14,V),(3,O),(3,B)])+'<div class="lab"><div style="flex:14">item 1</div><div style="flex:3">2</div><div style="flex:3">3</div></div></div>'
C['cam_5']='<div class="c g"><h2>Treine a conta <span class="o">antes</span> da prova</h2></div>'
cta=lambda k:f'<div class="c g"><div class="k">1ª CORREÇÃO GRÁTIS</div><h2>Descubra a sua nota estimada</h2><div class="btn">Mande {k} no direct</div></div>'
C['cam_c']=cta('CÂMARA');C['con_c']=cta('CONTROLE');C['rec_c']=cta('RECEITA')
C['con_h']=hook('TRIBUNAIS DE CONTAS','Parecer contra as contas do prefeito. Acabou?')
C['con_1']='<div class="c g"><h1>Acabou? <span class="o">Não.</span></h1></div>'
C['con_2']='<div class="c w"><div class="k">CONTAS DE GOVERNO</div><h2>Quem julga é a<br><span class="u">Câmara Municipal</span></h2></div>'
C['con_3']='<div class="c w"><div class="k">PARA DERRUBAR O PARECER</div><h1>2/3 <span style="font-size:52px">dos vereadores</span></h1><div class="t">Constituição Federal, art. 31, § 2º</div></div>'
def ver(n,k,cl,t): return f'<div class="c w"><div class="k">{k}</div><h2>{t}</h2><div style="display:flex;gap:13px;margin-top:22px">'+''.join(f'<div class="v {cl if i<n else ""}"></div>' for i in range(11))+'</div></div>'
C['con_4']=ver(0,'EXEMPLO','','Câmara com 11 vereadores')
C['con_5']=ver(8,'11 VEREADORES','on','8 votos: o parecer cai')
C['con_6']=ver(7,'11 VEREADORES','no','7 votos: o parecer <span class="o">continua</span>')
C['rec_h']=hook('RECEITA FEDERAL','Precisa de introdução e conclusão?')
C['rec_1']='<div class="c w"><div class="k">NA DISCURSIVA DA RECEITA</div>'+''.join(f'<div class="li"><div class="n">✕</div>{x}</div>' for x in ['Introdução','Conclusão'])+'</div>'
C['rec_2']='<div class="c w"><div class="k">ONDE ESTÁ A PONTUAÇÃO</div><h2>Na resposta de <span class="u">cada pergunta</span></h2></div>'
q='<div class="c w"><div class="k">COMECE ASSIM</div><h2>“Quanto ao item A, <span class="o">sim</span>, a empresa responde pela dívida.”</h2>'
C['rec_3']=q+'<div class="s h">+ o porquê</div></div>'
C['rec_4']=q+'<div class="s o">+ o porquê <span class="h">→ item B</span></div></div>'
C['rec_5']=q+'<div class="s o">+ o porquê → item B</div></div>'
C['rec_6']='<div class="c w"><div class="k">5 LINHAS + 5 LINHAS</div><h2><span class="o">10 linhas a menos</span><br>para o que pontua</h2></div>'
ft=base64.b64encode(open(R+'docs/foto.jpg','rb').read()).decode()
def fim(k): return f'''<div style="position:absolute;inset:0;background:#0F4A3C;color:#fff;text-align:center;padding-top:350px">
<img src="data:image/jpeg;base64,{ft}" style="width:450px;height:450px;border-radius:50%;border:10px solid #F04E23;object-fit:cover">
<div style="font-weight:800;font-size:84px;margin-top:36px">Samuel Wolf</div><div style="font-weight:500;font-size:42px;line-height:1.42;margin-top:8px">Auditor de Controle Externo do TCE-RJ<br>Engenheiro pelo ITA<br>Nomeado Auditor Fiscal da SEFAZ-RS<br>e da SEFIN Manaus</div>
<div class="btn" style="font-size:50px;padding:22px 40px;margin-top:44px">Mande {k} no direct</div><div style="font-weight:600;font-size:42px;margin-top:26px">1ª correção grátis</div><div style="font-weight:600;font-size:38px;margin-top:44px;color:#FFB08F">@auditor_discursivas</div></div>'''
C['cam_f']=fim('CÂMARA');C['con_f']=fim('CONTROLE');C['rec_f']=fim('RECEITA')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=(glob.glob('/usr/bin/google-chrome')+glob.glob('/opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell')+[None])[0]); pg=b.new_page(viewport={'width':1080,'height':1920})
    open('cards/x.html','w').write('x')
    for k,h in C.items():
        open('cards/x.html','w').write(f'<meta charset=utf8><style>{css}</style><body>{h}</body>'); pg.goto('file:///home/claude/r/cards/x.html'); pg.wait_for_timeout(60)
        r=pg.evaluate("()=>{let e=document.querySelector('.c');return e?e.getBoundingClientRect().bottom:0}")
        pg.screenshot(path=f'cards/{k}.png',omit_background=True)
        if r>560: print('ALTO',k,r)
