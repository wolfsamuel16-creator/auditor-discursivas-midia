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


# ---------------------------------------------------------------------------
# Variante TRF3 / Vunesp (criada em 30/12/2026 para a Rodada 2 de Tribunais).
# Base: Edital NI n.º 1/2026 do TRF da 3.ª Região (Vunesp), itens 9.26 a 9.57, 11, 12 e 15,
# lido no PDF oficial (trf3.jus.br/documentos/sege/RING_-_Concursos/2026/Editais/Edital_01_2026_completo.pdf).
def aula_trf3():
    return [
'''<section class="pb"><div class="parte"><span class="eyebrow">Mini-aula · Trilha Tribunais · TRF3</span><h2>Como a discursiva do TRF3 pontua</h2><p>Os dois formatos do concurso do TRF3 (Vunesp, prova em 31/01/2027), o que o edital manda avaliar e o parágrafo que responde ao corretor.</p></div>
<span class="eyebrow">01</span><h2 class="sec">Dois formatos, no mesmo dia da objetiva</h2>
<p>No TRF3, a discursiva é feita no mesmo período da prova objetiva, num total de 4h30. O cargo decide o formato: o <b>Analista Judiciário</b> resolve uma <b>questão prática</b> (estudo de caso); o <b>Técnico Judiciário</b> escreve uma <b>redação</b> dissertativo-argumentativa.</p>
<table><thead><tr><th>Regra do edital</th><th>Analista · questão prática</th><th>Técnico · redação</th></tr></thead><tbody>
<tr><td class="k">Formato</td><td>1 questão prática, com a solução por escrito (9.26.2)</td><td>Texto dissertativo-argumentativo, em prosa, na norma-padrão (9.51)</td></tr>
<tr><td class="k">Linhas</td><td>Até 30, “sob pena de perda de pontos” (9.26.2.2)</td><td>Sem máximo expresso; com 7 linhas ou menos, zera (9.53)</td></tr>
<tr><td class="k">Nota</td><td>0 a 10; habilitado com 5,00 (11.1)</td><td>0 a 10; habilitado com 5,00 (12.1)</td></tr>
<tr><td class="k">Quem é corrigido</td><td>Os mais bem classificados na objetiva, até o corte de cada cargo (9.26.2.4)</td><td>Conforme o quadro do edital para cada cargo</td></tr>
</tbody></table>
<div class="box nv"><span class="eyebrow">O que o edital manda avaliar no estudo de caso</span>A capacidade teórico-prática de desenvolver a proposta <b>“de forma precisa”</b>, além de clareza, coerência, objetividade, organização, análise e síntese, gramática, raciocínio, <b>fundamentação</b> e interpretação (9.38). O edital não dá peso numérico a cada critério: a nota é única, de 0 a 10.</div>
<h3>O que zera a prova</h3>
<p>Resposta inadequada ao caso, marca que identifique o candidato, uso de corretivo ou marca-texto, folha em branco, letra ilegível e texto definitivo fora do espaço reservado (9.40). Na redação, também zeram a fuga ao tema ou ao gênero e o texto com predomínio de cópia (9.53).</p>
<p class="nota">Fonte: Edital NI n.º 1/2026 do TRF da 3.ª Região (Vunesp). Na redação, cotistas e PcD são habilitados com 4,00. Vista com a grade e recurso em 2 dias úteis após o resultado preliminar (15.2 e 15.8).</p>
</section>''',
'''<section class="pb"><span class="eyebrow">02</span><h2 class="sec">Como a Vunesp corrige a redação</h2>
<p>A redação do Técnico é corrigida por dois examinadores (9.54.1) em quatro critérios, sem peso numérico no edital (9.52):</p>
<table><thead><tr><th>Critério</th><th>O que avalia</th><th>O que derruba a nota</th></tr></thead><tbody>
<tr><td class="k">A · Tema</td><td>Se o texto responde à proposta</td><td>Fuga total zera; tangenciar reduz</td></tr>
<tr><td class="k">B · Estrutura</td><td>Tipo dissertativo-argumentativo e coerência</td><td>Narrar em vez de argumentar; tese que muda no meio</td></tr>
<tr><td class="k">C · Expressão</td><td>Norma-padrão, registro, convenções da escrita</td><td>Desvios gramaticais; informalidade</td></tr>
<tr><td class="k">D · Coesão</td><td>Ligação entre frases e parágrafos</td><td>Conectivo errado ou repetido; pronome sem referente</td></tr>
</tbody></table>
<div class="box lr"><span class="eyebrow">Três regras que pouca gente lê</span><b>1.</b> Com 20 linhas ou menos, a redação não alcança a nota máxima em C e D; com 15 ou menos, perde 1 ponto nesses critérios (9.54.4). Escreva de 25 a 30. <b>2.</b> O título não é avaliado (9.54.3). <b>3.</b> Não se exige proposta de intervenção (9.54.6): a conclusão pode fechar a tese sem “o governo deve...”.</div>
<span class="eyebrow">03</span><h2 class="sec">Roteiro de 4 passos para a questão prática</h2>
<div class="passo"><div class="bn">1</div><div><h4>Leia os itens antes do caso</h4>Assim você lê a narrativa já sabendo o que procurar, e marca as datas e os valores de cada item.</div></div>
<div class="passo"><div class="bn">2</div><div><h4>Responda em uma palavra</h4>Pode ou não pode, devolve ou não devolve, procede ou não procede. Essa palavra abre o parágrafo.</div></div>
<div class="passo"><div class="bn">3</div><div><h4>Um fundamento por ideia</h4>Artigo de lei ou tese de tribunal superior. Se não lembrar o número, cite o diploma: “a Lei do Processo Administrativo”, “o STJ, em recurso repetitivo”.</div></div>
<div class="passo"><div class="bn">4</div><div><h4>Feche aplicando ao caso</h4>Diga o que acontece com as partes: o desconto é anulado, o servidor devolve só uma parcela, o pedido procede em parte.</div></div>
</section>''',
'''<section class="pb"><span class="eyebrow">04</span><h2 class="sec">O parágrafo que pontua</h2>
<p>Na questão prática, escreva <b>um parágrafo por item</b>, na ordem do comando, sem letras (a, b, c) e ligando os parágrafos por conectivos. “De forma precisa”, como pede o edital, quer dizer: resposta, fundamento e consequência no caso, sem rodeio.</p>
<div class="box bad"><span class="eyebrow">Assim não pontua</span>“A Administração Pública deve sempre obedecer ao princípio da legalidade e pode rever seus atos a qualquer tempo, conforme a Súmula 473 do STF.” — genérico e incompleto: ignora o prazo e o direito de defesa.</div>
<div class="box good"><span class="eyebrow">Assim pontua</span>“A universidade podia anular a gratificação, pois a Lei n.º 9.784/1999 lhe dá cinco anos, contados do primeiro pagamento, prazo que só termina em março de 2027. Não podia, porém, cortá-la sem processo com contraditório.” — resposta, fundamento, data do caso e limite.</div>
<h3>Na redação, a estrutura que os critérios premiam</h3>
<table><thead><tr><th>Parágrafo</th><th>O que faz</th><th>Critério que alimenta</th></tr></thead><tbody>
<tr><td class="k">Introdução</td><td>Situa o tema e apresenta a tese em uma frase</td><td>A · Tema</td></tr>
<tr><td class="k">Desenvolvimento 1</td><td>Primeiro argumento, com um exemplo concreto</td><td>B · Estrutura</td></tr>
<tr><td class="k">Desenvolvimento 2</td><td>Enfrenta a objeção mais forte</td><td>B e D · Coesão</td></tr>
<tr><td class="k">Conclusão</td><td>Retoma a tese e mostra a consequência</td><td>B · Estrutura</td></tr>
</tbody></table>
<h3>Conectivos que fazem a coesão</h3>
<p><b>Abrir:</b> “De início”, “Em primeiro lugar”. <b>Somar:</b> “Além disso”, “Ademais”. <b>Opor:</b> “Contudo”, “Por outro lado”. <b>Passar ao próximo item do caso:</b> “Quanto a...”, “Por fim,”. <b>Concluir:</b> “Portanto”, “Dessa forma”. Varie: repetir o mesmo conectivo empobrece a coesão.</p>
</section>''',
    ]

VARIANTES = {
    'trf3': dict(
        PADRAO_BANCA='padrão Vunesp',
        FORMATO_CURTO='questão prática e redação',
        NOTA_DESCONTO=('No edital do TRF3 2026 (Vunesp), a questão prática e a redação valem de 0 a 10 pontos, com habilitação a partir de 5,00 '
                       '(4,00 para cotistas e PcD). O edital lista os critérios, mas não dá peso numérico a cada um: o espelho acima é um modelo '
                       'didático, e a grade oficial aparece na vista da prova. Confira sempre o edital do seu concurso.'),
        aula=aula_trf3,
    ),
}
