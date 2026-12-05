import sys
F="/home/claude/carrossel/fonts"
def page(sub1, sub2):
    return f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>
@font-face{{font-family:P;src:url(file://{F}/Poppins-ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:P;src:url(file://{F}/Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url(file://{F}/Poppins-SemiBold.ttf);font-weight:600}}
body{{margin:0}}.c{{width:1200px;height:630px;background:#2A3544;position:relative;font-family:P;color:#fff;overflow:hidden}}
.bar{{position:absolute;left:0;top:0;bottom:0;width:22px;background:#F04E23}}
.box{{position:absolute;left:110px;top:120px;right:90px}}
.mk{{display:inline-block;border:5px solid #F04E23;padding:18px 34px;font-weight:800;font-size:64px;letter-spacing:6px;line-height:1}}
.mk span{{color:#F04E23}}
.t{{margin-top:58px;font-weight:800;font-size:58px;line-height:1.1}}
.t span{{color:#F04E23}}
.s{{margin-top:22px;font-weight:600;font-size:30px;color:#DCE2EA;letter-spacing:1px}}
.u{{position:absolute;right:90px;bottom:48px;font-weight:600;font-size:24px;color:#8A929B;letter-spacing:2px}}
</style></head><body><div class=c><div class=bar></div><div class=box>
<div class=mk>AUDITOR <span>DISCURSIVAS</span></div>
<div class=t>{sub1}</div><div class=s>{sub2}</div></div>
<div class=u>auditordiscursivas.com.br</div></div></body></html>"""
open("treino.html","w").write(page("Treino de <span>Discursiva</span>","Correção em até 2 horas · 1ª correção grátis"))
open("logo.html","w").write(page("Recursos e treino de <span>discursivas</span>","Provas discursivas de concursos públicos"))
