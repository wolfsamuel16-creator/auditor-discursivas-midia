#!/usr/bin/env python3
"""Site 2027 (30/12/2026). Na raiz do repositório: python3 fontes/site-2027/gera.py [paginas|treinos]
paginas: refaz início, /recurso, /enviar, /gratis, /termos, /privacidade, 404 e sitemap a partir dos textos deste arquivo.
treinos: migra para o modelo novo as páginas de treino que ainda estão no modelo antigo (as já migradas são puladas).
Listas de treinos e de PDFs NÃO ficam aqui: docs/treinos.js e docs/gratis.js."""
import re, sys, json, subprocess, pathlib
R = pathlib.Path(__file__).resolve().parents[2] / "docs"
V = "3"
BASE = "https://auditordiscursivas.com.br"
BEACON = """<!-- Cloudflare Web Analytics: conta visitas por página, sem cookie -->
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "0660c36054e24d1ea1b5fbf1de2343c6"}'></script>"""
FONTES = """<link rel="icon" href="/foto.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css?v=""" + V + '">'
INSTA = "https://www.instagram.com/auditor_discursivas/"
RISCO = '<svg aria-hidden="true" viewBox="0 0 860 50" preserveAspectRatio="none"><path d="M8 30 C 200 8 420 10 850 20 C 620 22 400 28 250 42" fill="none" stroke="#F04E23" stroke-width="6" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'
ITA = '<div class="ita"><img src="/logo-ita.png?v=2" width="486" height="186" loading="lazy" alt="ITA, Instituto Tecnológico de Aeronáutica"><span>Engenharia de Infraestrutura Aeronáutica</span></div>'
CIRCULO = '<svg aria-hidden="true" viewBox="0 0 980 250" preserveAspectRatio="none"><path d="M60 130 C 60 20 480 10 760 40 C 960 62 930 210 700 222 C 420 240 40 230 50 110 C 56 60 180 30 330 24" fill="none" stroke="#F04E23" stroke-width="6" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>'

def cabeca(ativo="", entrar="/entrar/"):
    itens = [("treinos", "/#treinos", "Treinos"), ("recurso", "/recurso/", "Recurso"), ("gratis", "/gratis/", "Grátis"), ("resultados", "/resultados/", "Resultados")]
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == ativo else ""}>{t}</a>' for k, h, t in itens)
    return f'''<header class="cabeca"><div class="wrap">
  <a class="marca" href="/">AUDITOR DISCURSIVAS</a>
  <nav aria-label="Principal">{nav}</nav>
  <a class="entrar" href="{entrar}">Entrar</a>
</div></header>'''

def rodape(nota=""):
    return f'''<footer class="pe"><div class="wrap">
  <div><strong>AUDITOR DISCURSIVAS</strong><p>{nota or "Discursivas para concursos, da primeira linha ao recurso."}</p><p><a href="mailto:contato@auditordiscursivas.com.br">contato@auditordiscursivas.com.br</a></p></div>
  <div class="col"><a href="/#treinos">Treinos por concurso</a><a href="/recurso/">Recurso contra a nota</a><a href="/resultados/">Resultados e depoimentos</a><a href="/gratis/">Aulas e rodadas grátis</a><a href="/entrar/">Área do aluno</a></div>
  <div class="col"><a href="{INSTA}">@auditor_discursivas</a><a href="/termos/">Termos de uso e cancelamento</a><a href="/privacidade/">Política de privacidade</a></div>
</div></footer>'''

def pagina(caminho, titulo, desc, corpo, ativo="", scripts="", extra="", rod=""):
    url = BASE + caminho
    canon = "" if "noindex" in extra else f'<link rel="canonical" href="{url}">\n'
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{desc}">
{extra}{canon}<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/og-logo.jpg">
<meta name="theme-color" content="#FCFBF7">
{FONTES}
</head>
<body>
{cabeca(ativo)}
{corpo}
{rodape(rod)}
{scripts}
{BEACON}
</body>
</html>
'''

def faq(itens):
    return "\n".join(f'<details class="faq"{" open" if n == 0 else ""}><summary>{p}</summary><p>{r}</p></details>' for n, (p, r) in enumerate(itens))

# ------------------------------------------------------------------ início
def inicio():
    corpo = f'''<!-- COMO MANTER (30/12/2026): treino novo → docs/treinos.js (a lista daqui se monta sozinha) · rodada ou aula nova → docs/gratis.js · textos → fontes/site-2027/gera.py.
     NÃO acrescente cartões nem linhas neste arquivo. -->
<main>
<section class="wrap abre" id="topo">
  <div>
    <h1>Treine antes da prova. <span class="risco">Recorra{RISCO}</span> depois da nota.</h1>
    <p class="lead">Discursiva de concurso, da primeira linha ao recurso, com um auditor de tribunal de contas que lê espelho de banca há mais de 6 anos.</p>
  </div>
  <div class="rosto"><img src="/foto.jpg" alt="Samuel Wolf" width="84" height="84"><p><strong>Samuel Wolf</strong><br>Engenheiro pelo ITA, Auditor de Controle Externo do TCE-RJ</p></div>
</section>

<section class="portas" aria-label="Escolha o seu momento">
  <a class="porta treino" href="#treinos"><span class="quando">Minha prova está chegando</span><span class="oque">Treino com correção em até 2 horas</span><span>Escreva à mão, mande a foto e veja onde perderia ponto.</span><span class="ir">Achar meu concurso ↓</span></a>
  <a class="porta recurso" href="/recurso/"><span class="quando fraco">Minha nota saiu</span><span class="oque">Recurso contra a nota</span><span class="fraco">A análise de viabilidade é gratuita. Você só contrata depois dela.</span><span class="ir">Enviar minha prova →</span></a>
  <a class="porta gratis" href="/gratis/"><span class="quando fraco">Quero começar de graça</span><span class="oque">Aulas e rodadas em PDF</span><span class="fraco">Por concurso e por área. O PDF abre na hora, sem cadastro.</span><span class="ir">Ver o material →</span></a>
</section>

<section class="secao" id="treinos"><div class="wrap" id="produtos">
  <div class="busca-linha">
    <div><h2>Qual é o seu concurso?</h2><p class="intro">A prova mais próxima vem primeiro. A primeira correção de cada treino é grátis, sem cartão.</p></div>
    <div class="busca"><label for="busca">Buscar concurso, cargo ou banca</label><input id="busca" type="search" placeholder="Ex.: Receita, soldado, FGV" autocomplete="off"></div>
  </div>
  <div class="filtros" id="filtroTreinos" role="group" aria-label="Filtrar por área"></div>
  <ul class="treinos" id="listaTreinos"></ul>
  <p class="vazio" id="semTreino" hidden>Ainda não há treino para essa busca. Mande o nome do concurso no direct do <a href="{INSTA}">@auditor_discursivas</a> ou veja as <a href="/gratis/">aulas gratuitas</a> da sua área.</p>
  <noscript><p class="vazio">Para ver a lista de treinos, ative o JavaScript do navegador ou peça o link no direct do @auditor_discursivas.</p></noscript>
</div></section>

<section class="secao f-lilas"><div class="wrap duas" style="align-items:center">
  <div>
    <h2>O que volta para você em até 2 horas</h2>
    <p style="margin-top:18px">Um PDF com o seu texto transcrito e corrigido como a banca corrige: nota estimada item por item, a linha exata em que o ponto se perdeu, um parágrafo seu reescrito e a resposta-modelo.</p>
    <p style="margin-top:14px">Aí você reescreve e manda de novo. A segunda correção compara as duas versões.</p>
    <p class="nota" style="margin-top:14px">Correção por IA com supervisão do Samuel, calibrada com provas, espelhos e recursos de várias bancas.</p>
    <div class="acoes"><a class="btn pri" href="/rfbauditor/#devolutiva">Ver uma correção por dentro</a></div>
  </div>
  <div><div class="folha"><img src="/exemplo-devolutiva.jpg" width="962" height="1302" loading="lazy" alt="Primeira página de uma correção de demonstração: nota estimada 11,17 de 30, resumo e questão"></div>
  <p class="nota" style="margin-top:14px">Correção de demonstração, com aluno fictício.</p></div>
</div></section>

<section class="secao f-navy" id="recurso"><div class="wrap">
  <h2 style="max-width:20em;text-wrap:balance">SEDUC-AL: os 8 alunos que recorreram comigo subiram de nota</h2>
  <div class="duas" style="margin-top:36px;gap:40px 72px">
    <div class="barras">
      <div><p class="r">Meus alunos</p><div class="barra-g cheia"><span>8 de 8</span></div></div>
      <div><p class="r">Todos os candidatos com discursiva corrigida</p><div class="barra-g"><i style="width:25.3%"></i><span>1 em cada 4</span></div></div>
      <p class="nota">Ganhos de 0,2 a 3,4 pontos. No concurso, 793 de 3.132 candidatos subiram. Fonte: Editais nº 6 e nº 7 da SEDUC-AL (Cebraspe). Nem todo recurso é aceito, por isso a análise vem antes.</p>
    </div>
    <div class="falas">
      <div class="falas" id="falasInicio"></div>
      <p class="nota">Mensagens reais de alunos, sem nome.</p>
      <div class="acoes" style="margin-top:0"><a class="btn claro" href="/recurso/">Quero a análise gratuita</a><a class="link" href="/resultados/" style="color:#fff">Ver todos os depoimentos</a></div>
    </div>
  </div>
</div></section>

<section class="secao f-lousa" id="gratis"><div class="wrap" id="rodadas">
  <h2>Rodadas gratuitas mais recentes</h2>
  <p class="intro">Cada PDF traz uma mini-aula e dois temas inéditos, com espelho e texto definitivo.</p>
  <ul class="pdfs" id="rodadasInicio"></ul>
  <a class="btn vazado" id="aulas" href="/gratis/">Ver todas as rodadas e aulas por concurso</a>
</div></section>

<section class="secao" id="samuel"><div class="wrap duas" style="gap:48px 80px">
  <div>
    <img src="/foto.jpg" alt="Samuel Wolf" width="180" height="180" loading="lazy">
    <h2 class="media" style="margin-top:24px">Quem corrige e recorre</h2>
    <p style="margin-top:14px">Sou Samuel Wolf, Engenheiro de Infraestrutura Aeronáutica pelo ITA e Auditor de Controle Externo do TCE-RJ. Também fui nomeado Auditor Fiscal na SEFAZ-RS e na SEFIN Manaus.</p>
    <p style="margin-top:14px">Passei por discursivas de controle e de fisco como candidato. Há mais de 6 anos trabalho com elas do outro lado: comparo folha com espelho e escrevo recursos, com centenas deles deferidos.</p>
    {ITA}
  </div>
  <div>
    <h2 class="media" style="margin-bottom:14px">Dúvidas comuns</h2>
    {faq([("Como funciona a correção grátis?", "Você cria a conta, baixa o tema gratuito do treino, escreve à mão e envia a foto. A correção é completa, igual à do pacote, e não pede cartão."),
    ("A nota da correção é a que vou tirar?", "Não. É uma nota estimada pelo critério da banca. Serve para você ver onde perde ponto e o que mudar."),
    ("Vocês fazem recurso de qualquer concurso?", "Sim, de qualquer prova discursiva, de qualquer banca. Envie a sua folha e o espelho para a análise gratuita."),
    ("Quem compra o treino tem desconto no recurso?", "Sim. A condição está na página de cada treino.")])}
  </div>
</div></section>
</main>'''
    return pagina("/", "Auditor Discursivas: treino, correção e recurso de discursiva para concursos",
        "Treino de discursiva com correção em até 2 horas, recurso contra a nota com análise de viabilidade gratuita e aulas grátis em PDF. Com Samuel Wolf, auditor do TCE-RJ e engenheiro pelo ITA.",
        corpo, scripts=f'<script src="/treinos.js?v=20"></script>\n<script src="/gratis.js?v={V}"></script>\n<script src="/depoimentos.js?v={V}"></script>\n<script src="/site.js?v={V}"></script>')

# ------------------------------------------------------------------ envio de documentos (formulário único de /recurso e /enviar)
BANCAS = "".join(f"<option>{b}</option>" for b in "Cebraspe|FGV|FCC|Vunesp|Instituto AOCP|Fundatec|IBFC|Cesgranrio|IBAM|Outra".split("|"))
def form(tit, h="h2"):
    return f'''<div class="cartao" id="enviar">
  <div id="envio">
    <{h} style="font-size:26px;margin-bottom:16px">{tit}</{h}>
    <form id="f" novalidate>
      <label>Nome completo<input type="text" name="nome" autocomplete="name" required></label>
      <label>Seu @ no Instagram (a resposta vai por lá)<input type="text" name="insta" autocomplete="off" placeholder="@seuperfil" required></label>
      <label>Concurso e cargo<input type="text" name="concurso" placeholder="Ex.: SEDUC-AL, Professor" required></label>
      <label>Banca<select name="banca" required><option value="">Escolha…</option>{BANCAS}</select></label>
      <label>Folha de resposta (foto ou PDF de cada página)<input type="file" data-campo="prova" multiple accept="image/*,application/pdf"></label>
      <label>Espelho com a sua nota (foto ou PDF)<input type="file" data-campo="espelho" multiple accept="image/*,application/pdf"></label>
      <details class="mais-docs"><summary>Tenho mais documentos ou observações</summary><div>
        <label>Padrão de resposta da banca<input type="file" data-campo="padrao" multiple accept="image/*,application/pdf"></label>
        <label>Enunciado das questões<input type="file" data-campo="enunciado" multiple accept="image/*,application/pdf"></label>
        <label>O que você acha que cabe recurso, e por quê?<textarea name="opiniao" rows="3"></textarea></label>
        <label>Prazo do recurso, dúvidas ou outro contato<textarea name="obs" rows="2"></textarea></label>
      </div></details>
      <label class="aut"><input type="checkbox" name="autoriza" required><span>Autorizo o uso dos documentos só para a análise e a elaboração do meu recurso. <a href="/privacidade/" target="_blank" rel="noopener">Privacidade</a></span></label>
      <div class="barra-prog" id="prog"><div></div></div>
      <div class="msg" role="status" id="m"></div>
      <button class="btn pri cheio" type="submit" id="bt">Enviar para análise</button>
    </form>
  </div>
  <div id="feito" class="oculto">
    <h2 style="font-size:26px;margin-bottom:16px">Recebido, obrigado pelo envio!</h2>
    <p>O Samuel vai analisar os seus documentos e mandar a análise de viabilidade, gratuita, pelo direct do Instagram (<a href="{INSTA}">@auditor_discursivas</a>).</p>
    <div id="oi" class="oculto" style="margin-top:18px"><p><strong>Falta só um passo:</strong> se você ainda não escreveu no direct, mande um oi. Sem isso, o Instagram pode não deixar a análise chegar.</p>
    <a class="btn pri cheio" style="margin-top:12px" href="https://ig.me/m/auditor_discursivas" target="_blank" rel="noopener">Mandar um oi no direct</a></div>
    <p class="nota" style="margin-top:18px">Esqueceu algum arquivo? Envie de novo com o mesmo nome e o mesmo @: os novos se juntam aos anteriores.</p>
    <a class="btn claro cheio" style="margin-top:12px" id="mais" href="/enviar/">Enviar mais arquivos</a>
  </div>
</div>'''

def recurso():
    corpo = f'''<main>
<section class="secao f-navy r-topo" style="padding:clamp(28px,5vw,64px) 0"><div class="wrap duas" style="gap:40px 72px">
  <div style="flex-basis:480px">
    <h1>A nota veio abaixo do que você <span class="risco">escreveu?{RISCO}</span></h1>
    <p class="lead">Eu comparo a sua folha com o espelho da banca, linha por linha, e digo onde há argumento para recorrer. A análise é gratuita e sai em até 2 horas. Você só contrata se quiser seguir.</p>
    <div class="rosto"><img src="/foto.jpg" alt="Samuel Wolf" width="68" height="68"><p><strong>Samuel Wolf</strong><br>Auditor de Controle Externo do TCE-RJ e engenheiro pelo ITA. Mais de 6 anos e centenas de recursos deferidos.</p></div>
  </div>
  {form("Análise gratuita")}
</div></section>

<section class="secao" id="resultados"><div class="wrap">
  <h2>O que mudou para quem recorreu</h2>
  <div class="placar">
    <div><h3>SEDUC-AL, Cebraspe</h3><p class="n">8 de 8</p><p>Todos os meus alunos subiram, de 0,2 a 3,4 pontos. Um deles estava abaixo do mínimo e saiu da eliminação. No concurso, subiu 1 em cada 4.</p></div>
    <div><h3>TCE-PE, FGV</h3><p class="n">+23</p><p>Pontos somados por 5 alunos. O maior ganho foi de 5,5, com aprovação na discursiva. Outro chegou à nota máxima.</p></div>
    <div><h3>TCE-SC, FGV</h3><p class="n">14 alunos</p><p>Ganharam pontos na discursiva com o recurso. O maior ganho também foi de 5,5.</p></div>
  </div>
  <div class="tres" id="falasRecurso">
  </div>
  <p class="nota" style="margin-top:26px;max-width:52em">SEDUC-AL: comparação das notas dos Editais nº 6 e nº 7. TCE-PE e TCE-SC: resultados informados pelos alunos. Mensagens do direct, sem nome. Resultado passado não garante o seu: quem decide é a banca.</p>
  <div class="acoes"><a class="btn claro" href="/resultados/">Ver todos os resultados e depoimentos</a></div>
</div></section>

<section class="secao f-cinza"><div class="wrap duas" style="gap:48px 80px">
  <div>
    <h2 class="media">Do envio ao protocolo</h2>
    <ol class="passos">
      <li><h3>Você envia a folha e o espelho</h3><p>Não precisa transcrever nada.</p></li>
      <li><h3>Eu respondo com a viabilidade</h3><p>Em até 2 horas: quais itens têm argumento, quais não têm e o valor.</p></li>
      <li><h3>Você decide</h3><p>Se seguir, paga por texto recorrido: questão, redação ou peça.</p></li>
      <li><h3>Você recebe o texto pronto</h3><p>Antes do fim do prazo da banca, para colar no sistema.</p></li>
    </ol>
  </div>
  <div>
    <h2 class="media">O que enviar</h2>
    <dl class="papeis">
      <div><dt>Folha de resposta</dt><dd>A imagem do seu texto manuscrito, na área do candidato.</dd></div>
      <div><dt>Espelho individual</dt><dd>A tela ou o PDF com a sua nota por quesito.</dd></div>
      <div><dt>Padrão de resposta e enunciado, se tiver</dt><dd>Se faltar algum, envie o que tem. A gente avisa pelo direct.</dd></div>
    </dl>
  </div>
</div></section>

<section class="secao"><div class="wrap duas" style="gap:48px 80px">
  <div>
    <h2 class="media">Quem escreve o seu recurso</h2>
    <p style="margin-top:16px">O meu trabalho no TCE-RJ é apontar o que está errado e provar com documento. No recurso é igual: o trecho da sua folha, o quesito do espelho e a norma, lado a lado.</p>
    <p style="margin-top:14px">Também fui nomeado Auditor Fiscal na SEFAZ-RS e na SEFIN Manaus.</p>
    <div class="ita"><img src="/logo-ita.png?v=2" width="486" height="186" loading="lazy" alt="ITA, Instituto Tecnológico de Aeronáutica"><span>Engenharia de Infraestrutura Aeronáutica</span></div>
  </div>
  <div>
    <h2 class="media" style="margin-bottom:14px">Dúvidas sobre recurso</h2>
    {faq([("Minha nota pode cair?", "Em mais de 6 anos, nunca vi uma nota cair por causa de recurso. A regra está no edital de cada concurso, e eu confiro a do seu na análise."),
    ("Quanto custa?", "A análise é gratuita. O recurso é cobrado por texto da prova (questão, redação ou peça), não por item, e o valor vem junto com a análise, antes de você decidir."),
    ("Vale recorrer por poucos décimos?", "Pode valer. Na SEDUC-AL, um aluno saiu da eliminação por décimos. A análise mostra quanto está em jogo no seu caso."),
    ("Atende o meu concurso?", "Sim. Qualquer concurso com prova discursiva, de qualquer banca.")])}
    <div class="acoes"><a class="btn pri" href="#enviar">Enviar minha prova</a></div>
  </div>
</div></section>
</main>'''
    return pagina("/recurso/", "Recurso de prova discursiva: análise de viabilidade gratuita | Auditor Discursivas",
        "Recebeu a nota da discursiva e acha que merecia mais? Envie a folha e o espelho: a análise de viabilidade é gratuita e sai em até 2 horas. Qualquer concurso, qualquer banca.",
        corpo, "recurso", f'<script src="/envio.js?v={V}"></script>\n<script src="/depoimentos.js?v={V}"></script>\n<script src="/site.js?v={V}"></script>')

def enviar():
    corpo = f'''<main class="secao f-navy" style="padding-top:clamp(28px,4vw,52px)"><div class="wrap estreito">
  <h1 style="font-size:clamp(30px,4.4vw,48px)">Envie seus documentos para a análise do recurso</h1>
  <p class="intro" style="margin-bottom:28px">A análise de viabilidade é gratuita. Não precisa de conta Google nem de transcrever o texto.</p>
  {form("Seus documentos")}
</div></main>'''
    return pagina("/enviar/", "Enviar documentos do recurso · Auditor Discursivas", "Mande a prova e o espelho para a análise gratuita do recurso. Não precisa de conta Google.",
        corpo, "recurso", f'<script src="/envio.js?v={V}"></script>', '<meta name="robots" content="noindex,nofollow">\n<meta name="referrer" content="no-referrer">\n')

def gratis():
    corpo = '''<main>
<section class="secao f-lousa"><div class="wrap">
  <h1 style="font-size:clamp(34px,5vw,60px)">Aulas e rodadas grátis em PDF</h1>
  <p class="intro">Toque e o PDF abre na hora, sem cadastro. Filtre pela sua área.</p>
  <div class="filtros" id="filtroGratis" role="group" aria-label="Filtrar por área"></div>
</div></section>
<section class="secao"><div class="wrap">
  <div id="rodadas"><h2>Rodadas de discursiva</h2><p class="intro">Uma mini-aula e dois temas inéditos em cada PDF, com espelho e texto definitivo. A mais nova vem primeiro.</p><ul class="pdfs" id="listaRodadas"></ul></div>
  <div id="aulas" style="margin-top:56px"><h2>Aulas por concurso</h2><p class="intro">Como a banca corrige, o que costuma cair e como montar a resposta.</p><ul class="pdfs" id="listaAulas"></ul></div>
</div></section>
<section class="secao f-lilas"><div class="wrap"><h2 class="media">Leu a aula? Escreva e receba a correção</h2><p class="intro">A primeira correção de cada treino é grátis, sem cartão.</p><div class="acoes"><a class="btn pri" href="/#treinos">Achar meu concurso</a></div></div></section>
</main>'''
    return pagina("/gratis/", "Aulas e rodadas de discursiva grátis em PDF | Auditor Discursivas",
        "Mini-aulas, temas inéditos com espelho e texto definitivo e aulas por concurso: fiscal, controle, tribunais, legislativo e policial. Abre na hora, sem cadastro.",
        corpo, "gratis", f'<script src="/gratis.js?v={V}"></script>\n<script src="/site.js?v={V}"></script>')

def resultados():
    corpo = f'''<main>
<section class="secao f-navy"><div class="wrap">
  <h1 style="font-size:clamp(34px,5vw,60px)">Resultados e depoimentos de recurso</h1>
  <p class="intro">O que mudou na nota e o que os alunos me escreveram, concurso por concurso. São mensagens reais, sem nome.</p>
</div></section>
<section class="secao"><div class="wrap">
  <div id="listaResultados"></div>
  <p class="nota" style="max-width:52em">Trechos de mensagens recebidas no direct e no WhatsApp; os cortes estão marcados com […]. Nem todo recurso é aceito, e resultado passado não garante o seu: quem decide é a banca.</p>
</div></section>
<section class="secao f-cinza"><div class="wrap"><h2 class="media">E a sua nota, dá para subir?</h2><p class="intro">Envie a folha e o espelho. A análise de viabilidade é gratuita e sai em até 2 horas.</p><div class="acoes"><a class="btn pri" href="/recurso/">Quero a análise gratuita</a></div></div></section>
</main>'''
    return pagina("/resultados/", "Resultados e depoimentos de recurso de discursiva | Auditor Discursivas", "Notas que subiram e mensagens de alunos que recorreram da discursiva: SEDUC-AL, TCE-PE e TCE-SC.",
        corpo, "resultados", f'<script src="/depoimentos.js?v={V}"></script>\n<script src="/site.js?v={V}"></script>')

def termos():
    corpo = '''<main class="secao"><div class="wrap estreito texto">
<h1>Termos de uso e cancelamento</h1>
<p class="nota">Atualizado em 30/12/2026.</p>
<h2>O que você contrata</h2>
<p>Nos treinos, você recebe o material e as correções descritos na página de cada treino. As correções são feitas por inteligência artificial com supervisão do Samuel Wolf. A nota é estimada: não é a nota da banca nem garantia de resultado.</p>
<p>No recurso, você recebe o texto de argumentação dos itens contratados, para protocolar no sistema da banca dentro do prazo do edital. O protocolo é feito por você, e quem decide é a banca.</p>
<h2>Acesso e uso</h2>
<p>A conta e o material são pessoais. Não repasse, revenda nem publique os temas, as aulas e as devolutivas. Os temas são inéditos e de autoria do curso; não são padrão oficial da banca, e o edital prevalece.</p>
<h2>Pagamento</h2>
<p>O pagamento é por Pix ou cartão, processado pelo Asaas. No parcelamento, o valor inclui as taxas do cartão, mostradas antes de você confirmar.</p>
<h2>Cancelamento dos treinos</h2>
<p>Você pode desistir da compra do treino em até 7 dias, com devolução integral do valor. Peça por e-mail, em contato@auditordiscursivas.com.br, ou no direct do @auditor_discursivas.</p>
<h2>Dúvidas</h2>
<p>Escreva para contato@auditordiscursivas.com.br.</p>
</div></main>'''
    return pagina("/termos/", "Termos de uso e cancelamento | Auditor Discursivas", "Condições de uso dos treinos e do serviço de recurso do Auditor Discursivas.", corpo)

def privacidade():
    corpo = '''<main class="secao"><div class="wrap estreito texto">
<h1>Política de privacidade</h1>
<p class="nota">Atualizada em 30/12/2026.</p>
<h2>O que coletamos</h2>
<ul>
<li>No cadastro e na compra: nome, e-mail, @ do Instagram (se você informar) e senha, guardada de forma cifrada.</li>
<li>No envio para o recurso: nome, @ do Instagram, concurso, banca e os documentos que você anexa.</li>
<li>Nos treinos: as fotos dos seus textos e as correções.</li>
<li>No pagamento: os dados pedidos pelo Asaas, inclusive o endereço usado na nota fiscal. Não recebemos o número do seu cartão.</li>
</ul>
<h2>Para que usamos</h2>
<p>Para analisar a sua prova, escrever o recurso, corrigir os seus textos, dar acesso à área do aluno, emitir a nota fiscal e falar com você sobre o serviço. Não vendemos os seus dados.</p>
<h2>Com quem compartilhamos</h2>
<p>Com os serviços que fazem o site funcionar: Google (arquivos, planilhas e e-mail), Asaas (pagamento e nota fiscal), Instagram (atendimento no direct) e ferramentas de inteligência artificial usadas na leitura e na correção dos textos.</p>
<h2>Resultados e depoimentos</h2>
<p>Podemos divulgar resultados e mensagens sem nome, foto ou outro dado que identifique o aluno. Se não quiser, avise e retiramos.</p>
<h2>Medição de visitas</h2>
<p>Contamos as visitas por página com o Cloudflare Web Analytics, que não usa cookies. O navegador guarda neste aparelho a sua sessão de aluno e o cupom, se houver.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir acesso, correção ou exclusão dos seus dados pelo e-mail contato@auditordiscursivas.com.br. Alguns registros, como os de nota fiscal, precisam ser mantidos pelo prazo da lei.</p>
</div></main>'''
    return pagina("/privacidade/", "Política de privacidade | Auditor Discursivas", "Quais dados o Auditor Discursivas coleta, para que usa e como pedir a exclusão.", corpo)

def nao_achei():
    corpo = '''<main class="secao"><div class="wrap estreito"><h1 style="font-size:clamp(34px,5vw,56px)">Esta página não existe mais</h1>
<p class="intro">O endereço pode ter mudado. Escolha por onde seguir.</p>
<div class="acoes"><a class="btn" href="/#treinos">Ver os treinos</a><a class="btn pri" href="/recurso/">Análise gratuita do recurso</a><a class="link" href="/gratis/">Aulas grátis</a></div></div></main>'''
    return pagina("/404.html", "Página não encontrada | Auditor Discursivas", "Endereço não encontrado.", corpo, extra='<meta name="robots" content="noindex">\n')

# ------------------------------------------------------------------ treinos
SLUGS = {"sefaz-al": "SEFAZ-AL", "camara": "CAMARA", "trts": "TRTS", "tjpb": "TJPB", "pm-pe": "PM-PE", "pmsp": "PMSP", "cbmpe": "CBMPE", "pc-pe": "PC-PE", "rfbauditor": "RFBAUDITOR", "rfbanalista": "RFBANALISTA", "controle": "CONTROLE"}
# nota da devolutiva de demonstração (docs/<slug>/amostra/1.jpg) e o que mais pesou nela
PLACA = {
 "camara": ("7,31", "15", "A imunidade formal está perfeita. O que pesou foi a imunidade material sem o nexo com o mandato."),
 "controle": ("2,70", "20", "O texto usou 60% como limite do Executivo. Isso derrubou o item a e a conclusão."),
 "sefaz-al": ("5,97", "10", "O produto X está impecável. No Y, o texto chamou de omissão de saídas o que é omissão de entradas."),
 "pc-pe": ("19,75", "30", "O primeiro aspecto está ótimo, mas a receptação, centro do tema, ficou em duas frases."),
 "pm-pe": ("24,50", "40", "São 13 linhas, abaixo do mínimo de 15, e os desafios da prevenção não aparecem."),
 "trts": ("2,34", "10", "O texto fala do aquecimento global em geral e sai do recorte. Tem 15 linhas, e o edital pede 20."),
 "tjpb": ("10,50", "40", "A monitoração eletrônica, pedida no item c, ficou de fora, e o item b usa uma pena antiga."),
 "pmsp": ("8,00", "40", "Fala da violência escolar em geral e não responde se a lei do bullying basta. Tem só 11 linhas."),
 "cbmpe": ("8,40", "30", "Fala do trânsito em geral, e não dos motociclistas. Tem só 9 linhas."),
 "rfbanalista": ("9,00", "30", "O texto usou o prazo antigo de 30 dias corridos. A regra atual é de 20 dias úteis."),
 "rfbauditor": ("11,17", "30", "Prazos trocados, um item incompleto e 15 linhas onde o edital pede 20."),
}
def catalogo():
    js = "const fs=require('fs');const T=new Function('location','localStorage','history','document',fs.readFileSync(process.argv[1],'utf8')+';return TREINOS')({search:'',href:'https://a.b/'},{getItem(){},setItem(){}},{},{});console.log(JSON.stringify(T))"
    return json.loads(subprocess.check_output(["node", "-e", js, str(R / "treinos.js")]))
def um(p, s, f=re.S):
    m = re.search(p, s, f); assert m, p[:80]; return m.group(1)
def miolo(s, ini):  # conteúdo da <div> que começa em ini (texto exato da etiqueta)
    i = s.index(ini) + len(ini); n = 1; j = i
    for m in re.finditer(r"<(/?)div\b", s[i:]):
        n += -1 if m.group(1) else 1
        if n == 0: j = i + m.start(); break
    return s[i:j]

def recolhe(h):  # lista longa vira "abrir para ver" (no computador, site.js já deixa aberta)
    return re.sub(r'<p class="doc">(.*?)</p>(.*?)(?=</div>|$)', r'<details class="lista"><summary class="doc">\1</summary>\2</details>', h, count=1, flags=re.S)
def treino(slug, T):
    f = R / slug / "index.html"; s = f.read_text(encoding="utf-8")
    if "/site.css" in s: print("já migrada:", slug); return
    cod = SLUGS[slug]; t = T[cod]; n = t.get("nTemas") or len(t["temas"]); ini = t["curto"] if slug[:3] != "rfb" else "Receita Federal"
    cab = s[:s.index('<link rel="icon"')]
    if "canonical" not in cab: cab += f'<link rel="canonical" href="{BASE}/{slug}/">\n'
    js = s[s.index('<script src="/treinos.js'):]
    js = re.sub(r"/treinos\.js\?v=\d+", "/treinos.js?v=20", js)
    js = js.replace("</script>\n<!-- Cloudflare", f'</script>\n<script src="/site.js?v={V}"></script>\n<!-- Cloudflare', 1); assert "/site.js" in js
    conc = um(r'(<p class="concurso"[^>]*>.*?</p>)', s); conc_id = ' id="concursoLinha"' if 'id="concursoLinha"' in conc else ""
    conc_t = re.sub(r"<[^>]+>", "", conc)
    h1, lead, fatos = um(r"<h1>(.*?)</h1>", s), um(r'<p class="lead">(.*?)</p>', s), um(r'<p class="fatos">(.*?)</p>', s)
    video = um(r'(<div class="video-como">.*?</div>)', s) if 'class="video-como"' in s else ""
    video = re.sub(r'\s*<a class="btn.*?</a>', "", video, flags=re.S)
    como = s[s.index('id="como"'):s.index('id="devolutiva"')]
    grade = '<div class="sumario resumo"' in s and re.search(r'<div class="sumario resumo"[^>]*>', s).group(0)
    grade = miolo(s, grade) if grade else ""
    if "Em até 2 horas, na sua área do aluno" in grade: grade = ""   # Câmara: repete o que a devolutiva já diz
    grade = re.sub(r'\s*<a class="btn.*?</a>', "", grade, flags=re.S)
    passos = um(r'<ol class="tempo">(.*?)</ol>', como); intro = um(r'<p class="intro">(.*?)</p>', como)
    dev = s[s.index('<section class="secao papel" id="devolutiva">'):]; dev = dev[:dev.index("</section>") + 10].replace("secao papel", "secao")
    dev = recolhe(dev).replace("Item avaliado | Nota, com", "Cada item avaliado, com a sua nota e")
    gp = re.sub(r' style="[^"]*"', "", um(r"<p>(.*?)</p>", s[s.index('id="gratis"'):]))
    pac = s[s.index('id="pacote"'):s.index('class="painel compra"')]
    ph2, pint = um(r"<h2>(.*?)</h2>", pac), um(r'<p class="intro">(.*?)</p>', pac)
    inclui, temas = um(r'<ul class="inclui">(.*?)</ul>', pac), "".join(re.findall(r'<details class="temas">\s*<summary>.*?</summary>(.*?)</details>', pac, re.S))
    compra = miolo(s, '<div class="painel compra">')
    preco = um(r'(<div class="preco">.*?</div>)', compra); obs = um(r'<p class="prazo" id="precoObs">(.*?)</p>', compra)
    if "R$ 67" in preco:   # pré-estreia vencida: o texto fixo passa a ser o preço cheio
        preco = '<div class="preco"><span class="por" id="precoPor">R$ 147</span><span class="de oculto" id="precoDe">R$ 147</span></div>'; obs = "Pix, ou cartão em até 12x com acréscimo das taxas."
    frm = um(r'(<form id="fComprar".*?</form>)', compra); dep = um(r'<p class="depois">(.*?)</p>', compra)
    frm = frm.replace("Seu @ no Instagram<", "Seu @ no Instagram <small>(opcional)</small><")
    cheio = um(r'id="precoPor">(.*?)<', preco)
    quem = um(r'<p class="intro" style="margin:22px 0 0">(.*?)</p>', s[s.index('id="quem"'):])
    cargo = um(r'<p class="cargo">(.*?)</p>', s)
    duv = "\n".join(re.findall(r'<details class="faq">.*?</details>', s[s.index('id="duvidas"'):], re.S))
    alu = miolo(s, '<div class="aluno">')
    alu, k = re.subn(r'<h3>(Paguei pelo direct)</h3>(.*?</form>)', r'<details class="lista"><summary><b>\1</b></summary>\2</details>', alu, flags=re.S); assert k == 1, slug
    rod = um(r'<footer class="rodape">(.*?)<br>', s)
    assert temas.count('<li>') >= n, slug
    nota, de, peso = PLACA[slug]
    desc = "R$ 50" if "R$ 50" in t["recurso"] else "Sim"
    linhas = [("Temas inéditos", "1", n), ("Correções completas", "1", n), ("Reescritas corrigidas", "Não", n), ("Aula", "Mini-aula do tema", "Completa"), ("Desconto no recurso", "Não", desc)]
    tab = "".join(f'<tr><th scope="row">{a}</th><td>{b}</td><td class="pac">{c}</td></tr>\n' for a, b, c in linhas)
    html = f'''{cab}{FONTES}
</head>
<body>

{cabeca("treinos", "/entrar/?treino=" + cod)}

<section class="t-topo"><div class="wrap duas">
  <div>
    <p class="migalha"><a href="/#treinos">Treinos</a> / <span{conc_id}>{conc_t}</span></p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
    <div class="acoes"><a class="btn pri" href="/cadastro/?treino={cod}">Fazer a correção grátis</a><a class="link" href="#pacote">Ver o pacote</a></div>
    <p class="fatos">{fatos}</p>
  </div>
  <div class="placa">
    <p class="n">{nota}{CIRCULO}</p>
    <p class="de">de {de}. A nota de um texto de exemplo na nossa correção.</p>
    <p>{peso} <a href="#devolutiva"><b>Veja por dentro</b></a></p>
  </div>
</div></section>

<main>
  {dev}

  <section class="secao f-lilas" id="como"><div class="wrap metodo">
    {video}
    <div class="txt">
      <h2>Como funciona</h2>
      <p class="intro">{intro}</p>
      <ol class="passos">{passos}</ol>
      {('<div class="sumario">' + recolhe(grade) + "</div>") if grade.strip() else ""}
    </div>
  </div></section>

  <section class="secao" id="pacote"><div class="wrap">
    <h2>Comece de graça ou leve o treino inteiro</h2>
    <table class="oferta">
      <thead><tr><th scope="col">O que você recebe</th><th scope="col">Grátis</th><th scope="col" class="pac">Pacote</th></tr></thead>
      <tbody>
{tab}<tr><th scope="row">Preço</th><td><span class="v">R$ 0</span></td><td class="pac"><span class="v" id="tabPreco">{cheio}</span><small id="tabObs">Pix ou cartão</small></td></tr>
      </tbody>
    </table>
    <div class="acoes" id="gratis"><a class="btn pri" href="/cadastro/?treino={cod}">Fazer a correção grátis</a><a class="btn" href="#comprar">Comprar o pacote</a></div>
    <p class="nota" style="margin-top:18px;max-width:52em"><b>O tema grátis:</b> {gp}</p>
    <div class="dentro">
      <div><h3>{ph2}</h3><p class="intro" style="margin:0 0 16px">{pint}</p><ul class="inclui">{inclui}</ul></div>
      <div class="temas"><h3>Os {n} temas</h3>{temas}</div>
    </div>
  </div></section>

  <section class="secao" id="comprar"><div class="wrap duas">
    <div class="txt">
      <h2>Comprar o pacote</h2>
      <p>{t["titulo"]}. O material é liberado assim que o pagamento é aprovado.</p>
      {preco}
      <p id="precoObs">{obs}</p>
    </div>
    <div>
      {frm}
      <p class="depois" style="margin-top:16px">{dep} <a href="/termos/">Termos de uso e cancelamento</a>.</p>
    </div>
  </div></section>

  <section class="secao" id="quem"><div class="wrap duas" style="gap:48px 80px">
    <div>
      <div class="quem"><img src="/foto.jpg" alt="Samuel Wolf" width="130" height="130" loading="lazy"><div><h2 class="media">Samuel Wolf</h2><p class="cargo">{cargo}</p></div></div>
      <p style="margin-top:22px">{quem}</p>
      {ITA}
    </div>
    <div id="duvidas"><h2 class="media" style="margin-bottom:14px">Antes de decidir</h2>
{duv}
    </div>
  </div></section>

  <section class="secao fio" id="ja-aluno"><div class="wrap">
    <h2 class="media">Já é aluno?</h2>
    <div class="aluno">{alu}</div>
  </div></section>
</main>

{rodape(rod)}

<div class="fixo" id="fixo">
  <a class="btn claro" href="#comprar">Pacote <span id="fixoPreco">{cheio}</span></a>
  <a class="btn pri" href="/cadastro/?treino={cod}">Correção grátis</a>
</div>

{js}'''
    # a tabela repete o preço do bloco de compra (promoção com data e cupom)
    html = html.replace("function atualizaPreco(){ montaFormas(", 'function atualizaPreco(){ setTimeout(() => { $("tabPreco").textContent = $("precoPor").textContent; const p = TREINOS[TREINO]; $("tabObs").textContent = p.promoAte && BASE < p.precoCheio ? "Até " + p.promoAte.slice(8, 10) + "/" + p.promoAte.slice(5, 7) + ". Depois, R$ " + p.precoCheio : "Pix ou cartão"; }, 0); montaFormas(', 1)
    assert "tabPreco\").text" in html
    f.write_text(html, encoding="utf-8"); print("migrada:", slug)

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else "tudo"
    if q in ("paginas", "tudo"):
        for c, g in {"index.html": inicio, "recurso/index.html": recurso, "enviar/index.html": enviar, "gratis/index.html": gratis, "resultados/index.html": resultados, "termos/index.html": termos, "privacidade/index.html": privacidade, "404.html": nao_achei}.items():
            (R / c).parent.mkdir(exist_ok=True); (R / c).write_text(g(), encoding="utf-8")
        T = catalogo(); us = ["/", "/recurso/", "/resultados/", "/gratis/"] + [f"/{t['vitrine']}/" for t in T.values() if not t.get("oculto")] + ["/termos/", "/privacidade/"]
        (R / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc></url>\n" for u in us) + "</urlset>\n")
        (R / "robots.txt").write_text(f"User-agent: *\nDisallow: /aluno/\nDisallow: /pagar/\nSitemap: {BASE}/sitemap.xml\n")
    if q in ("treinos", "tudo"):
        T = catalogo()
        for s in SLUGS: treino(s, T)
