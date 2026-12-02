# -*- coding: utf-8 -*-
# Trilha TRIBUNAIS — mini-aula (criada em 02/12/2026 para a Rodada 1 de Tribunais).
# Base: Edital n.º 01/2026 do TRT-4 (FCC), lido para a aula TRT-4 2026 do @auditor_discursivas
# (Drive: Campanhas/Aulas PDF/2026-11-28 - Aula TRT-4, fontes.md), e padrões de correção da FCC já usados nas aulas.
NOME = 'Tribunais'
PALAVRA = 'TRIBUNAIS'
SUBTITULO = 'Treino de discursiva para TRT, TRE e TRF.'
PUBLICO = 'ANALISTA JUDICIÁRIO · TÉCNICO JUDICIÁRIO · OFICIAL DE JUSTIÇA · TRT · TRE · TRF'
FORMATO_CURTO = 'estudo de caso e redação'
PADRAO_BANCA = 'padrão FCC'
NOTA_DESCONTO = ('No edital do TRT-4 2026 (FCC), cada prova discursiva vale de 0 a 10 pontos e exige nota mínima de 6,00. '
                 'Na redação, a grade é pública: Tema 7,00 + Norma-padrão 3,00. No estudo de caso, a grade de correção '
                 'só aparece na vista da prova; o espelho acima é um modelo didático por item. Confira sempre o edital do seu concurso.')

def aula():
    return [
'''<section class="pb"><div class="parte"><span class="eyebrow">Mini-aula · Trilha Tribunais</span><h2>Como a discursiva de tribunal pontua</h2><p>Os dois formatos que caem em TRT, TRE e TRF, como a FCC corrige cada um e o parágrafo que responde ao corretor.</p></div>
<span class="eyebrow">01</span><h2 class="sec">Dois formatos, uma lógica</h2>
<p>Nos concursos de tribunal, o cargo decide o formato da discursiva. Para as áreas jurídicas (Analista Judiciário – Área Judiciária e Oficial de Justiça), o mais comum é o <b>estudo de caso</b>: uma situação concreta, com nomes e datas, e itens que pedem uma decisão fundamentada. Para as demais áreas (Analista administrativo e de apoio especializado, Técnico), costuma ser a <b>redação</b> dissertativa sobre tema de interesse geral.</p>
<table><thead><tr><th>Formato</th><th>Para quem</th><th>O que o corretor procura</th></tr></thead><tbody>
<tr><td class="k">Estudo de caso (20 a 30 l.)</td><td>TRT-4 2026: códigos 01 (Área Judiciária) e 02 (Oficial de Justiça)</td><td>Resposta direta a cada item, fundamento legal ou jurisprudencial e aplicação aos fatos do caso</td></tr>
<tr><td class="k">Redação (20 a 30 l.)</td><td>TRT-4 2026: códigos 03 a 23 (demais Analistas e Técnicos)</td><td>Recorte do tema, diálogo crítico com os textos de apoio, progressão das ideias e norma-padrão</td></tr>
</tbody></table>
<div class="box nv"><span class="eyebrow">TRT, TRE e TRF</span>A banca muda de concurso para concurso (FCC, FGV, Cebraspe), mas a lógica se repete: no caso, <b>decidir e fundamentar</b>; na redação, <b>tomar posição e sustentá-la</b>. O que muda é o conteúdo: trabalhista no TRT, eleitoral no TRE, administrativo e processual nos três.</div>
<h3>O que o edital do TRT-4 2026 deixa claro</h3>
<table><thead><tr><th>Regra</th><th>Consequência prática</th></tr></thead><tbody>
<tr><td class="k">Nota de 0 a 10, mínimo 6,00</td><td>Não basta “ir bem na objetiva”: a discursiva elimina</td></tr>
<tr><td class="k">Redação com proposta única, de interesse geral</td><td>Não precisa sair do conteúdo programático, mas costuma conversar com o órgão</td></tr>
<tr><td class="k">Cópia dos textos de apoio prejudica a nota</td><td>Use as ideias dos textos com as suas palavras</td></tr>
<tr><td class="k">Vista e recurso no mesmo prazo, curto</td><td>Quem não se preparou para recorrer perde a janela</td></tr>
</tbody></table>
<p class="nota">Fonte: Edital n.º 01/2026 do TRT da 4.ª Região (FCC), capítulos de provas e de recursos. Prova prevista para 31/01/2027.</p>
</section>''',
'''<section class="pb"><span class="eyebrow">02</span><h2 class="sec">Como a FCC corrige</h2>
<p>Na <b>redação</b>, a grade do edital do TRT-4 é pública e divide os 10 pontos assim:</p>
<table><thead><tr><th>Critério</th><th>Pontos</th><th>O que derruba a nota</th></tr></thead><tbody>
<tr><td class="k">Recorte temático</td><td>2,00</td><td>Falar do assunto sem responder à pergunta do tema</td></tr>
<tr><td class="k">Interpretação crítica dos textos de apoio</td><td>2,00</td><td>Ignorar um dos textos ou copiar frases deles</td></tr>
<tr><td class="k">Progressão textual</td><td>3,00</td><td>Parágrafos que repetem a mesma ideia; conclusão solta</td></tr>
<tr><td class="k">Norma-padrão: vocabulário (0,80), coesão (1,60), morfossintaxe (0,60)</td><td>3,00</td><td>Conectivo errado, pronome sem referente, períodos longos demais</td></tr>
</tbody></table>
<p>No <b>estudo de caso</b>, a grade só aparece na vista. Mas o padrão é estável: cada item do comando vale uma fatia da nota, e dentro de cada item há pontos para a <b>resposta</b>, para o <b>fundamento</b> e para a <b>aplicação ao caso</b>. Quem cita a lei e não diz o que acontece com as partes deixa pontos na mesa.</p>
<div class="formula">Item = <span>Resposta</span> direta + <span>Fundamento</span> (lei, súmula, tese) + <span>Aplicação</span> aos fatos</div>
<div class="box lr"><span class="eyebrow">Todo dado do caso tem função</span>Datas, valores, quem notificou quem, o tipo de contrato: a banca põe no enunciado o que quer ver usado. Ao ler, sublinhe cada dado e pergunte “para qual item isto serve?”. Dado sem uso costuma ser requisito perdido.</div>
<span class="eyebrow">03</span><h2 class="sec">Roteiro de 4 passos para o estudo de caso</h2>
<div class="passo"><div class="bn">1</div><div><h4>Leia os itens antes do caso</h4>Assim você lê a narrativa já sabendo o que procurar, e marca os fatos de cada item.</div></div>
<div class="passo"><div class="bn">2</div><div><h4>Responda em uma palavra</h4>Sim ou não, cabe ou não cabe, responde ou não responde. Essa palavra abre o parágrafo.</div></div>
<div class="passo"><div class="bn">3</div><div><h4>Escolha um fundamento por ideia</h4>Lei, súmula ou tese de repercussão geral. Se não lembrar o número, cite o diploma: “a Lei de Licitações”, “o STF, em repercussão geral”.</div></div>
<div class="passo"><div class="bn">4</div><div><h4>Feche aplicando ao caso</h4>Diga o que acontece com as partes: o pedido procede, o ente responde, o juiz indefere.</div></div>
</section>''',
'''<section class="pb"><span class="eyebrow">04</span><h2 class="sec">O parágrafo que pontua</h2>
<p>No estudo de caso, escreva <b>um parágrafo por item</b>, na ordem do comando, sem letras (a, b, c) e ligando os parágrafos por conectivos. O corretor encontra cada resposta onde espera, e o texto continua corrido.</p>
<div class="box bad"><span class="eyebrow">Assim não pontua</span>“A terceirização é um fenômeno muito importante no mundo atual, e a Administração Pública deve sempre observar os princípios da legalidade e da moralidade em seus contratos.” — genérico, sem resposta, sem caso.</div>
<div class="box good"><span class="eyebrow">Assim pontua</span>“O mero inadimplemento da contratada não basta para responsabilizar o ente público. A Lei n.º 14.133/2021 exige falha na fiscalização, e o STF, em repercussão geral, fixou que essa falha deve ser provada pelo autor.” — resposta, fundamento, regra aplicável.</div>
<h3>Na redação, a estrutura que a grade premia</h3>
<table><thead><tr><th>Parágrafo</th><th>O que faz</th><th>Critério que alimenta</th></tr></thead><tbody>
<tr><td class="k">Introdução</td><td>Situa o tema, faz uma concessão ao outro lado e apresenta a tese</td><td>Recorte temático</td></tr>
<tr><td class="k">Desenvolvimento 1</td><td>Primeiro argumento, em diálogo com um texto de apoio</td><td>Interpretação crítica</td></tr>
<tr><td class="k">Desenvolvimento 2</td><td>Responde à objeção do outro texto</td><td>Interpretação crítica e progressão</td></tr>
<tr><td class="k">Conclusão</td><td>Retoma a tese e indica quem deve fazer o quê</td><td>Progressão textual</td></tr>
</tbody></table>
<h3>Conectivos que fazem a coesão (1,60 da nota)</h3>
<p><b>Abrir:</b> “De início”, “Em primeiro lugar”. <b>Somar:</b> “Além disso”, “Ademais”. <b>Opor:</b> “Contudo”, “Por outro lado”. <b>Passar ao próximo item do caso:</b> “Quanto a...”, “Por fim,”. <b>Concluir:</b> “Portanto”, “Dessa forma”. Varie: repetir o mesmo conectivo empobrece a coesão.</p>
</section>''',
    ]
