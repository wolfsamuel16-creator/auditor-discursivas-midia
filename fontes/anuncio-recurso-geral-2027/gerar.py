# Anúncio de recurso contra a nota, sem citar concurso (identidade 2027, série recurso). Texto: ideia 3 do Agente de Vendas, 22/12/2026.
import sys, pathlib
R=pathlib.Path(__file__).resolve().parents[2]; sys.path.insert(0,str(R/'fontes/identidade'))
from kit import *
from kit import _slide
s=SERIES['recurso']
capa=_slide(s['fundo'],s['texto'],topo('1/5')
 +'<h1 class="a" style="left:72px;top:172px;font-size:178px;line-height:.93;letter-spacing:-8px">RECURSO<br><span style="color:#FF6A3D;font-size:150px;letter-spacing:-6px">DISCURSIVA</span></h1>'
 +f'<div class="a" style="left:72px;right:72px;top:530px;font-size:34px;font-weight:600;color:{s["apoio"]}">Contra a nota, em qualquer concurso</div>'
 +'<div class="a" style="left:72px;top:640px;font-size:46px;font-weight:700">Você escreveu. A banca</div>'
 +'<div class="a" style="left:112px;top:734px;font-size:122px;line-height:1.1;font-weight:800;letter-spacing:-6px;white-space:nowrap">não pontuou</div>'
 +circulo(22,692,1000,230)+seta('cima_esq',64,934,'#FFFFFF')+mao('compare a folha com o espelho',210,952,'#FFFFFF',78,-3)
 +caixa('Mande RECURSO no direct',tam=48)+rodape(s['apoio']))
render([capa,
 interior('recurso',2,5,'Três lugares onde<br>o ponto pode sumir',lista(['<b>Item respondido</b> no seu texto e zerado no espelho','<b>Desconto de português</b> em trecho que está correto','<b>Resposta diferente</b> do padrão, mas com base na lei'])+'<div style="margin-top:56px;font-size:36px;line-height:1.4">Compare o seu texto com o padrão de resposta, <b>linha por linha</b>.</div>','Primeiro, confira'),
 interior('recurso',3,5,'Nem todo caso<br>dá recurso',compara('“Estudei muito e achei a nota injusta.” Sem trecho e sem fundamento, a banca não tem o que rever.','Você aponta a linha em que respondeu e o quesito que ficou sem ponto.','recurso','É fraco','Há o que discutir')+'<div style="margin-top:48px;font-size:36px;line-height:1.4">Por isso a análise vem <b>antes</b> do recurso.</div>','Seja honesto com a prova'),
 interior('recurso',4,5,'Primeiro a análise,<br>depois você decide',lista(['<b>Você envia</b> a folha de resposta, o espelho, o padrão e o enunciado','<b>Eu analiso</b> e digo se vale a pena recorrer. É gratuito','<b>Você decide.</b> Só paga se quiser seguir com o recurso'])+'<div style="margin-top:56px;font-size:32px;line-height:1.4">Não prometo aumento de nota: quem decide é a banca.</div>','Como funciona'),
 final('recurso',5,5,'O prazo é<br>curto','A análise é gratuita. Não deixe para o último dia: o recurso precisa de <b>tempo para ser bem escrito</b>.','Mande RECURSO no direct',dir='salve para o resultado'),
],R/'posts/2026-12-22-anuncio-recurso-permanente')
