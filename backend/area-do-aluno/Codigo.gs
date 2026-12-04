/**
 * Área do aluno · Auditor Discursivas — back-end único dos treinos de discursiva (Google Apps Script)
 * Uma conta por e-mail; dentro dela, os treinos (SEFAZ-AL, PC-PE, PM-PE e os próximos).
 * Páginas: auditordiscursivas.com.br/entrar, /cadastro, /aluno (únicas) e as vitrines /sefaz-al, /pc-pe, /pm-pe.
 * Escrito do zero pela Central de Marketing em 01/12/2026, a pedido do Samuel ("um cadastro só").
 * Roda na conta auditordiscursivas@gmail.com. App da Web: Executar como "Eu" · "Qualquer pessoa".
 *
 * Propriedades do script: SHEET_ID, PASTA_ID (criadas por configurar()), PDF_SEFAZAL, PDF_CIVIL, PDF_MILITAR,
 *   MP_TOKEN (Access Token de produção do Mercado Pago — colado pelo Samuel; o código nunca o mostra).
 *
 * Planilha "Área do aluno · controle":
 *   Contas      A token · B email · C nome · D instagram · E criado em · F senha (hash) · G sal · H código de redefinição · I vale até
 *   Matriculas  A email · B treino · C status (gratis/aguardando/pago) · D criado em · E id do pagamento · F valor · G liberado em · H cargo
 *   Envios      A carimbo · B chave · C email · D nome · E treino · F cargo · G banca · H tema · I versão · J fotos · K pasta
 *               L situação · M nota · N PDF da devolutiva · O entregue em · P token
 *               (a rotina de correção preenche L, M, N, O; L = "na fila" → "corrigindo desde …" → "entregue"; "descartada — reenvie: …" não conta como usado)
 *   Feedback    A carimbo · B email · C "treino · tema (versão)" · D 1–5 · E justa? · F comentário · G "página · envio <chave>" · H análise · I ação
 *   Pagamentos  A id · B email · C valor · D data · E token · F treino · G origem
 */

var SITE = 'https://auditordiscursivas.com.br';
var TREINOS = {
  'SEFAZ-AL': {
    nome: 'SEFAZ-AL', titulo: 'Treino de Discursiva SEFAZ-AL', banca: 'Cebraspe', vitrine: 'sefaz-al', preAte: '2026-12-09',
    pdfProp: 'PDF_SEFAZAL', arquivo: 'SEFAZ-AL 2026 - Pacote de correcoes - aula e temas.pdf', cargos: [],
    gratis: 'Amostra grátis · Créditos adicionais',
    temas: ['Sustentabilidade fiscal, metas e contingenciamento', 'Tributação, equidade e neutralidade no IBS e na CBS',
      'Política fiscal × política monetária, juros e dívida', 'Funções do governo, falhas de mercado e federalismo fiscal',
      'Imposto Seletivo e extrafiscalidade', 'Fim dos benefícios de ICMS, Fundo de Compensação e FNDR',
      'Levantamento quantitativo de estoques e omissão de receitas', 'Créditos indevidos: nota inidônea, alíquota interestadual e frete',
      'Clusterização e regras de associação na seleção de contribuintes', 'Big Data, data lake e dados abertos × sigilo fiscal']
  },
  'PC-PE': {
    nome: 'PC-PE', titulo: 'Treino de Redação PC-PE', banca: 'Cebraspe', vitrine: 'pc-pe', preAte: '2026-12-16',
    pdfProp: 'PDF_CIVIL', arquivo: 'Treino de Redação - Polícia Civil - aula e temas.pdf', cargos: ['Agente', 'Escrivão'],
    gratis: 'Amostra grátis · Tráfico de pessoas',
    temas: ['A PEC da Segurança Pública e o Susp na Constituição', 'Gestão por resultados: metas, dados e monitoramento',
      'Letalidade policial e controle do uso da força', 'A prova técnica na investigação criminal',
      'Roubo e furto de celulares e o mercado de receptação', 'Prisões, facções e a reinserção do egresso',
      'A vitimização letal da juventude negra', 'A Lei Orgânica Nacional das Polícias Civis',
      'Controle de armas de fogo e violência armada', 'Subnotificação, confiança e atendimento à vítima']
  },
  'PM-PE': {
    nome: 'PM-PE', titulo: 'Treino de Redação PM-PE', banca: 'Instituto AOCP', vitrine: 'pm-pe', preAte: '2026-12-16',
    pdfProp: 'PDF_MILITAR', arquivo: 'Treino de Redação - Polícia Militar - aula e temas.pdf', cargos: ['Soldado', '2º Tenente'], cargoObrigatorio: true,
    gratis: 'Amostra grátis · Abandono escolar no ensino médio',
    temas: ['Feminicídio', 'Golpes digitais', 'Racismo', 'Crianças e adolescentes no ambiente digital',
      'Apostas online e endividamento das famílias', 'Desinformação na era da inteligência artificial',
      'Inclusão das pessoas com deficiência', 'Violência entre torcidas organizadas', 'Trabalho infantil',
      'Segurança alimentar e o Mapa da Fome']
  }
};
var VALORES_OK = [67, 97, 147];
var REMETENTE = 'Auditor Discursivas · Samuel Wolf';

// ------------------------------------------------------------------ entrada
function doGet() { return saida_({ ok: true, servico: 'Área do aluno · Auditor Discursivas' }); }

function doPost(e) {
  var d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return saida_({ ok: false, erro: 'Pedido inválido.' }); }
  try {
    var acoes = { cadastro: cadastro_, iniciar: iniciar_, login: login_, esqueci: esqueci_, link: esqueci_,
      redefinir: redefinir_, senha: senha_, area: area_, matricular: matricular_, envio: envio_, pdf: pdf_,
      pacote: pacote_, feedback: feedback_ };
    var f = acoes[d.acao];
    if (!f) return saida_({ ok: false, erro: 'Ação desconhecida.' });
    return saida_(f(d));
  } catch (err) {
    console.error(d.acao + ': ' + (err && err.stack || err));
    return saida_({ ok: false, erro: 'Tivemos um problema aqui. Tente de novo em alguns minutos.' });
  }
}
function saida_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }

// ------------------------------------------------------------------ utilidades
function props_() { return PropertiesService.getScriptProperties(); }
var _ss = null;
function planilha_() { if (!_ss) _ss = SpreadsheetApp.openById(props_().getProperty('SHEET_ID')); return _ss; }
function aba_(nome) { return planilha_().getSheetByName(nome); }
function limpa_(v, max) { return String(v == null ? '' : v).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max || 200); }
function emailOk_(e) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e); }
function normEmail_(e) { return limpa_(e, 120).toLowerCase(); }
function primeiro_(nome) { return String(nome || '').trim().split(/\s+/)[0] || ''; }
function hojeBR_() { return Utilities.formatDate(new Date(), 'America/Sao_Paulo', 'yyyy-MM-dd'); }
function quando_(d) { return Utilities.formatDate(new Date(d), 'America/Sao_Paulo', "dd/MM/yyyy 'às' HH:mm"); }
function sem_(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/\s+/g, ' ').trim(); }
function treino_(p) { return TREINOS[p] ? p : null; }
function preco_(p) { return hojeBR_() <= TREINOS[p].preAte ? 67 : 147; }
function token_() { return Utilities.getUuid().replace(/-/g, '') + Utilities.getUuid().replace(/-/g, '').slice(0, 8); }
function trava_(f) { var l = LockService.getScriptLock(); l.waitLock(20000); try { return f(); } finally { l.releaseLock(); } }

function hash_(senha, sal) {
  var h = sal + '|' + senha;
  for (var i = 0; i < 300; i++) h = Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, h, Utilities.Charset.UTF_8));
  return h;
}
function senhaValida_(s) { return typeof s === 'string' && s.length >= 6 && s.length <= 100; }

// ------------------------------------------------------------------ contas e matrículas
function contas_() {
  var a = aba_('Contas'), n = a.getLastRow();
  if (n < 2) return [];
  return a.getRange(2, 1, n - 1, 9).getValues().map(function (v, i) {
    return { linha: i + 2, t: String(v[0]), email: String(v[1]).toLowerCase(), nome: v[2], insta: v[3], criado: v[4],
      hash: String(v[5]), sal: String(v[6]), cod: String(v[7]), codAte: v[8] };
  });
}
function porToken_(t) { t = String(t || ''); if (t.length < 20) return null; return contas_().filter(function (c) { return c.t === t; })[0] || null; }
function porEmail_(e) { e = normEmail_(e); return contas_().filter(function (c) { return c.email === e; })[0] || null; }
function gravaConta_(c, col, valor) { aba_('Contas').getRange(c.linha, col).setValue(valor); }

function novaConta_(d, senha) {
  var t = token_(), sal = '', h = '';
  if (senha) { sal = Utilities.getUuid(); h = hash_(senha, sal); }
  aba_('Contas').appendRow([t, normEmail_(d.email), limpa_(d.nome, 80), limpa_(d.instagram, 60), new Date(), h, sal, '', '']);
  return porToken_(t);
}

function matriculas_(email) {
  var a = aba_('Matriculas'), n = a.getLastRow();
  if (n < 2) return [];
  return a.getRange(2, 1, n - 1, 8).getValues().map(function (v, i) {
    return { linha: i + 2, email: String(v[0]).toLowerCase(), treino: String(v[1]), status: String(v[2]), criado: v[3],
      pagId: v[4], valor: v[5], liberado: v[6], cargo: String(v[7]) };
  }).filter(function (m) { return !email || m.email === email; });
}
function matricula_(email, p) { return matriculas_(email).filter(function (m) { return m.treino === p; })[0] || null; }
function garanteMatricula_(email, p, status) {
  var m = matricula_(email, p);
  if (m) return m;
  aba_('Matriculas').appendRow([email, p, status || 'gratis', new Date(), '', '', '', '']);
  return matricula_(email, p);
}
function gravaMat_(m, col, valor) { aba_('Matriculas').getRange(m.linha, col).setValue(valor); }

function validaCadastro_(d) {
  if (limpa_(d.nome, 80).length < 3) return 'Escreva o seu nome.';
  if (!emailOk_(normEmail_(d.email))) return 'Confira o seu e-mail.';
  if (!senhaValida_(d.senha)) return 'A senha precisa ter pelo menos 6 caracteres.';
  return '';
}

/** Cadastro gratuito. Com "treino" (ou "concurso"), já matricula no treino escolhido. */
function cadastro_(d) {
  var p = treino_(d.treino || d.concurso);
  var erro = validaCadastro_(d);
  if (erro) return { ok: false, erro: erro };
  if (!d.aceite) return { ok: false, erro: 'Marque o aceite para continuar.' };
  var c = trava_(function () {
    if (porEmail_(d.email)) return null;
    var nova = novaConta_(d, d.senha);
    if (p) garanteMatricula_(nova.email, p, 'gratis');
    return nova;
  });
  if (!c) return { ok: false, existe: true, erro: 'Este e-mail já tem cadastro. Entre com o e-mail e a senha' + (p ? ': o treino escolhido é adicionado na sua área.' : '.') };
  emailBoasVindas_(c, p);
  return { ok: true, t: c.t };
}

/** Adiciona um treino à conta (grátis). */
function matricular_(d) {
  var c = porToken_(d.t), p = treino_(d.treino);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (!p) return { ok: false, erro: 'Treino inválido.' };
  trava_(function () { garanteMatricula_(c.email, p, 'gratis'); });
  return { ok: true };
}

/** Compra: com t (conta logada) ou com nome/e-mail/senha (cria a conta). */
function iniciar_(d) {
  var p = treino_(d.treino || d.concurso);
  if (!p) return { ok: false, erro: 'Treino inválido. Recarregue a página.' };
  var c;
  if (d.t) {
    c = porToken_(d.t);
    if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  } else {
    var erro = validaCadastro_(d);
    if (erro) return { ok: false, erro: erro };
    var r = trava_(function () {
      var ex = porEmail_(d.email);
      if (ex) return { existe: ex };
      var nova = novaConta_(d, d.senha);
      garanteMatricula_(nova.email, p, 'aguardando');
      return { nova: nova };
    });
    if (r.existe) {
      if (!r.existe.hash) enviarRedefinicao_(r.existe, true);
      return { ok: false, existe: true, erro: 'Este e-mail já tem cadastro. Entre na sua área e compre o treino por lá.' };
    }
    c = r.nova;
  }
  var m = trava_(function () { return garanteMatricula_(c.email, p, 'aguardando'); });
  if (m.status === 'pago') return { ok: true, jaAluno: true };
  var url = checkout_(c, p);
  if (!url) return { ok: false, erro: 'Não consegui abrir o pagamento agora. Tente de novo em alguns minutos ou chame no direct do @auditor_discursivas.' };
  if (m.status === 'gratis') gravaMat_(m, 3, 'aguardando');
  return { ok: true, url: url, t: c.t };
}

function login_(d) {
  var email = normEmail_(d.email), cache = CacheService.getScriptCache(), k = 'lg_' + email;
  var n = Number(cache.get(k) || 0);
  if (n >= 8) return { ok: false, erro: 'Muitas tentativas. Espere 15 minutos ou use "Esqueci minha senha".' };
  var c = porEmail_(email);
  if (!c) { cache.put(k, String(n + 1), 900); return { ok: false, erro: 'E-mail ou senha não conferem.' }; }
  if (!c.hash) { enviarRedefinicao_(c, true); return { ok: false, erro: 'Sua conta ainda não tem senha. Mandamos agora um e-mail para você criar a senha.' }; }
  if (hash_(String(d.senha || ''), c.sal) !== c.hash) { cache.put(k, String(n + 1), 900); return { ok: false, erro: 'E-mail ou senha não conferem.' }; }
  cache.remove(k);
  var p = treino_(d.treino);
  if (p) trava_(function () { garanteMatricula_(c.email, p, 'gratis'); });
  return { ok: true, t: c.t };
}

function esqueci_(d) {
  var generica = { ok: true, msg: 'Se este e-mail tiver cadastro, você vai receber em instantes o link para criar uma senha nova. Confira também o spam.' };
  var email = normEmail_(d.email);
  if (!emailOk_(email)) return { ok: false, erro: 'Confira o seu e-mail.' };
  var cache = CacheService.getScriptCache();
  if (cache.get('esq_' + email)) return generica;
  cache.put('esq_' + email, '1', 60);
  var c = porEmail_(email);
  if (c) enviarRedefinicao_(c, false);
  return generica;
}

function enviarRedefinicao_(c, primeiraSenha) {
  var cod = token_(), ate = new Date(Date.now() + (primeiraSenha ? 48 : 2) * 3600 * 1000);
  gravaConta_(c, 8, cod); gravaConta_(c, 9, ate);
  var link = SITE + '/entrar/?redefinir=' + cod;
  email_(c.email, primeiraSenha ? 'Crie a sua senha · Área do aluno' : 'Nova senha · Área do aluno',
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '!</p><p>' + (primeiraSenha ? 'Crie a senha da sua área do aluno' : 'Para criar uma senha nova') +
    ', toque no botão abaixo. O link vale por ' + (primeiraSenha ? '48 horas' : '2 horas') + ' e só pode ser usado uma vez.</p>' +
    botao_(link, 'Criar a senha') + '<p style="color:#8A919C;font-size:13px">Se você não pediu, ignore este e-mail.</p>');
}

function redefinir_(d) {
  var cod = String(d.r || '');
  if (cod.length < 20) return { ok: false, erro: 'Link inválido. Peça um novo em "Esqueci minha senha".' };
  if (!senhaValida_(d.senha)) return { ok: false, erro: 'A senha precisa ter pelo menos 6 caracteres.' };
  var c = contas_().filter(function (x) { return x.cod === cod; })[0];
  if (!c || !(c.codAte instanceof Date) || c.codAte.getTime() < Date.now()) return { ok: false, erro: 'Este link venceu ou já foi usado. Peça um novo em "Esqueci minha senha".' };
  var sal = Utilities.getUuid();
  gravaConta_(c, 6, hash_(d.senha, sal)); gravaConta_(c, 7, sal); gravaConta_(c, 8, ''); gravaConta_(c, 9, '');
  return { ok: true, t: c.t };
}

function senha_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (c.hash) return { ok: false, erro: 'Sua conta já tem senha. Para trocar, use "Esqueci minha senha".' };
  if (!senhaValida_(d.senha)) return { ok: false, erro: 'A senha precisa ter pelo menos 6 caracteres.' };
  var sal = Utilities.getUuid();
  gravaConta_(c, 6, hash_(d.senha, sal)); gravaConta_(c, 7, sal);
  return { ok: true, msg: 'Senha criada. Use o seu e-mail e esta senha para entrar.' };
}

// ------------------------------------------------------------------ área do aluno
function area_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  var mats = matriculas_(c.email), pendente = false;
  mats.forEach(function (m) {
    if (m.status === 'aguardando' && TREINOS[m.treino]) {
      var pg = pagamentoDo_(c.t, m.treino);
      if (pg && pg.aprovado) liberar_(c, m.treino, pg.id, pg.valor, 'checkout');
      else if (pg && pg.pendente) pendente = true;
    }
  });
  mats = matriculas_(c.email);
  var envios = enviosDo_(c.email);
  var treinos = mats.filter(function (m) { return TREINOS[m.treino]; }).map(function (m) {
    var T = TREINOS[m.treino], meus = envios.filter(function (e) { return e.treino === m.treino; });
    return { treino: m.treino, titulo: T.titulo, pago: m.status === 'pago', aguardando: m.status === 'aguardando',
      cargo: m.cargo, preco: preco_(m.treino),
      gratisUsada: meus.some(function (e) { return e.gratis && !e.descartada; }),
      envios: meus.map(function (e) { return { tema: e.tema, versao: e.versao, quando: e.quando, pronta: e.pronta, nota: e.nota,
        pdf: e.pdf, situacao: e.situacao, chave: e.chave, avaliada: e.avaliada }; }) };
  });
  return { ok: true, nome: primeiro_(c.nome), email: c.email, temSenha: !!c.hash, pendente: pendente, treinos: treinos };
}

function enviosDo_(email) {
  var a = aba_('Envios'), n = a.getLastRow();
  if (n < 2) return [];
  var avaliadas = {};
  var f = aba_('Feedback'), nf = f.getLastRow();
  if (nf >= 2) f.getRange(2, 1, nf - 1, 7).getValues().forEach(function (v) {
    if (String(v[1]).toLowerCase() === email) avaliadas[String(v[6]).replace('página · envio ', '')] = true;
  });
  return a.getRange(2, 1, n - 1, 16).getValues().filter(function (v) { return String(v[2]).toLowerCase() === email; })
    .map(function (v) {
      var sit = String(v[11] || 'na fila'), pdf = String(v[13] || '');
      return { treino: String(v[4]), tema: String(v[7]), versao: String(v[8]), quando: quando_(v[0]),
        pronta: sit === 'entregue' && !!pdf, nota: String(v[12] || ''), pdf: pdf, situacao: sit, chave: String(v[1]),
        avaliada: !!avaliadas[String(v[1])], gratis: String(v[7]).indexOf('Amostra grátis') === 0,
        descartada: sit.indexOf('descartada') === 0 };
    });
}

function envio_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  var p = treino_(d.treino);
  if (!p) return { ok: false, erro: 'Escolha o treino.' };
  if (!d.autorizo) return { ok: false, erro: 'Marque a autorização para podermos corrigir o seu texto.' };
  var T = TREINOS[p], m = matricula_(c.email, p);
  if (!m) m = trava_(function () { return garanteMatricula_(c.email, p, 'gratis'); });
  var tema = limpa_(d.tema, 140), versao = /^Reescrita/.test(String(d.versao || '')) ? 'Reescrita' : '1ª versão';
  var gratis = tema === T.gratis;
  if (gratis) versao = '1ª versão';
  else {
    if (m.status !== 'pago') return { ok: false, erro: 'Este tema faz parte do pacote. Compre o pacote para enviar.' };
    var num = Number((tema.match(/^(\d+)\s·/) || [])[1]);
    if (!(num >= 1 && num <= 10) || tema !== num + ' · ' + T.temas[num - 1]) return { ok: false, erro: 'Escolha o tema na lista.' };
  }
  var cargo = limpa_(d.cargo, 30);
  if (T.cargoObrigatorio && T.cargos.indexOf(cargo) < 0) return { ok: false, erro: 'Escolha o seu cargo: a nota sai na escala dele.' };
  if (T.cargos.length && T.cargos.indexOf(cargo) < 0) cargo = m.cargo || '';
  var fotos = (d.fotos || []).slice(0, 4);
  if (!fotos.length) return { ok: false, erro: 'Anexe a foto da folha do seu texto.' };
  var envios = enviosDo_(c.email).filter(function (e) { return e.treino === p && !e.descartada; });
  if (gratis && envios.some(function (e) { return e.gratis; })) return { ok: false, erro: 'Você já usou a correção grátis deste treino. Para continuar treinando, compre o pacote.' };
  if (!gratis && envios.some(function (e) { return e.tema === tema && e.versao === versao; }))
    return { ok: false, erro: 'Você já enviou a ' + versao.toLowerCase() + ' deste tema. Escolha outro tema ou envie a reescrita.' };
  if (!gratis && versao === 'Reescrita' && !envios.some(function (e) { return e.tema === tema && e.versao === '1ª versão' && e.pronta; }))
    return { ok: false, erro: 'A reescrita vem depois da devolutiva da 1ª versão deste tema.' };
  var raiz = DriveApp.getFolderById(props_().getProperty('PASTA_ID'));
  var nomePasta = c.email + ' · ' + limpa_(c.nome, 40);
  var it = raiz.getFoldersByName(nomePasta), pasta = it.hasNext() ? it.next() : raiz.createFolder(nomePasta);
  var agora = new Date(), carimbo = Utilities.formatDate(agora, 'America/Sao_Paulo', 'yyyyMMdd-HHmmss');
  var links = fotos.map(function (f, i) {
    var tipo = f.tipo === 'application/pdf' ? 'application/pdf' : 'image/jpeg';
    var blob = Utilities.newBlob(Utilities.base64Decode(String(f.base64 || '')), tipo,
      carimbo + ' · ' + p + ' · ' + (gratis ? 'gratis' : 'tema ' + tema.split(' · ')[0]) + ' · ' + versao + ' · ' + (i + 1) + (tipo === 'application/pdf' ? '.pdf' : '.jpg'));
    try { MailApp.sendEmail({ to: 'auditordiscursivas@gmail.com', subject: '[envio-foto] ' + carimbo + ' · ' + c.email + ' · ' + (i + 1), body: 'Foto do envio para o corretor.', attachments: [blob] }); } catch (err) {}
    return pasta.createFile(blob).getUrl();
  });
  var chave = carimbo + '-' + Utilities.getUuid().slice(0, 6);
  trava_(function () {
    aba_('Envios').appendRow([agora, chave, c.email, limpa_(c.nome, 80), p, cargo, T.banca, tema, versao,
      links.join('\n'), pasta.getUrl(), 'na fila', '', '', '', c.t]);
    if (cargo && cargo !== m.cargo) gravaMat_(m, 8, cargo);
  });
  return { ok: true, msg: 'Recebemos o seu texto. A devolutiva fica pronta em até 2 horas, aqui e no seu e-mail.' };
}

function pdf_(d) {
  var c = porToken_(d.t), p = treino_(d.treino);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (!p) return { ok: false, erro: 'Treino inválido.' };
  var m = matricula_(c.email, p);
  if (!m || m.status !== 'pago') return { ok: false, erro: 'O material é liberado depois do pagamento.' };
  var f = DriveApp.getFileById(props_().getProperty(TREINOS[p].pdfProp));
  return { ok: true, pdf: Utilities.base64Encode(f.getBlob().getBytes()), arquivo: TREINOS[p].arquivo };
}

function feedback_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  var e = enviosDo_(c.email).filter(function (x) { return x.chave === String(d.chave || ''); })[0];
  if (!e || !e.pronta) return { ok: false, erro: 'Não achei esta correção na sua área.' };
  if (e.avaliada) return { ok: false, erro: 'Você já avaliou esta correção. Obrigado!' };
  var util = Number(d.util);
  if (!(util >= 1 && util <= 5)) return { ok: false, erro: 'Escolha de 1 a 5.' };
  aba_('Feedback').appendRow([new Date(), c.email, e.treino + ' · ' + e.tema + ' (' + e.versao + ')', util, limpa_(d.justa, 40),
    limpa_(d.texto, 2000), 'página · envio ' + e.chave, '', '']);
  return { ok: true, msg: 'Você avaliou esta correção. Obrigado!' };
}

// ------------------------------------------------------------------ Mercado Pago
function mp_(metodo, caminho, corpo) {
  var tok = props_().getProperty('MP_TOKEN');
  if (!tok) { console.error('MP_TOKEN ausente'); return null; }
  var op = { method: metodo, muteHttpExceptions: true, headers: { Authorization: 'Bearer ' + tok } };
  if (corpo) { op.contentType = 'application/json'; op.payload = JSON.stringify(corpo); }
  var r = UrlFetchApp.fetch('https://api.mercadopago.com' + caminho, op);
  if (r.getResponseCode() >= 300) { console.error('MP ' + caminho.split('?')[0] + ' ' + r.getResponseCode()); return null; }
  return JSON.parse(r.getContentText());
}

function checkout_(c, p) {
  var T = TREINOS[p], valor = preco_(p), volta = SITE + '/aluno/?t=' + c.t + '&treino=' + p;
  var r = mp_('post', '/checkout/preferences', {
    items: [{ id: 'treino-' + T.vitrine, title: T.titulo + ' · 10 correções', quantity: 1, currency_id: 'BRL', unit_price: valor }],
    payer: { email: c.email, name: primeiro_(c.nome) },
    external_reference: c.t + '|' + p,
    back_urls: { success: volta, pending: volta, failure: SITE + '/' + T.vitrine + '/' },
    auto_return: 'approved',
    statement_descriptor: 'AUDITORDISCURSIVAS'
  });
  return r && r.init_point;
}

function pagamentoDo_(t, p) {
  var r = mp_('get', '/v1/payments/search?external_reference=' + encodeURIComponent(t + '|' + p) + '&sort=date_created&criteria=desc');
  if (!r || !r.results) return null;
  var ap = r.results.filter(function (x) { return x.status === 'approved' && VALORES_OK.indexOf(Math.round(x.transaction_amount)) >= 0; })[0];
  if (ap) return { aprovado: true, id: String(ap.id), valor: Math.round(ap.transaction_amount) };
  return { aprovado: false, pendente: r.results.some(function (x) { return x.status === 'pending' || x.status === 'in_process'; }) };
}

function usados_() {
  var a = aba_('Pagamentos'), n = a.getLastRow(), u = {};
  if (n >= 2) a.getRange(2, 1, n - 1, 1).getValues().forEach(function (v) { u[String(v[0])] = true; });
  return u;
}

function liberar_(c, p, pagId, valor, origem) {
  var feito = trava_(function () {
    var m = garanteMatricula_(c.email, p, 'aguardando');
    if (m.status === 'pago' || usados_()[String(pagId)]) return false;
    aba_('Pagamentos').appendRow([String(pagId), c.email, valor, new Date(), c.t, p, origem]);
    gravaMat_(m, 3, 'pago'); gravaMat_(m, 5, String(pagId)); gravaMat_(m, 6, valor); gravaMat_(m, 7, new Date());
    return true;
  });
  if (feito) emailLiberado_(porToken_(c.t), p);
}

/** "Paguei pelo direct": pagamento aprovado (R$ 67/97/147, últimos 3 dias), sem checkout de site, ainda não usado, que bata com o e-mail ou o nome. */
function pacote_(d) {
  var p = treino_(d.treino || d.concurso);
  if (!p) return { ok: false, erro: 'Treino inválido. Recarregue a página.' };
  var email = normEmail_(d.email), nome = limpa_(d.nome, 80), pagador = limpa_(d.pagador, 80) || nome;
  if (!emailOk_(email)) return { ok: false, erro: 'Confira o seu e-mail.' };
  if (nome.length < 3) return { ok: false, erro: 'Escreva o seu nome.' };
  var cache = CacheService.getScriptCache(), k = 'pc_' + email, n = Number(cache.get(k) || 0);
  if (n >= 6) return { ok: false, erro: 'Muitas tentativas. Espere 15 minutos ou chame no direct do @auditor_discursivas.' };
  cache.put(k, String(n + 1), 900);
  var existente = porEmail_(email), mEx = existente && matricula_(email, p);
  if (mEx && mEx.status === 'pago') return { ok: true, t: existente.t, msg: 'Seu pacote já está liberado. Abrindo a sua área…' };
  var fim = new Date(), ini = new Date(fim.getTime() - 3 * 24 * 3600 * 1000);
  var iso = function (x) { return Utilities.formatDate(x, 'UTC', "yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"); };
  var r = mp_('get', '/v1/payments/search?status=approved&sort=date_created&criteria=desc&limit=100&range=date_created&begin_date=' +
    encodeURIComponent(iso(ini)) + '&end_date=' + encodeURIComponent(iso(fim)));
  if (!r || !r.results) return { ok: false, erro: 'Não consegui conferir agora. Tente de novo em 2 minutos.' };
  var usados = usados_(), alvo = sem_(pagador).split(' ');
  var achou = r.results.filter(function (x) {
    if (usados[String(x.id)] || VALORES_OK.indexOf(Math.round(x.transaction_amount)) < 0) return false;
    if (x.external_reference) return false; // checkout de site: é liberado pelo próprio checkout
    var pe = String((x.payer && x.payer.email) || '').toLowerCase();
    if (pe && pe === email) return true;
    var nm = sem_([(x.payer && x.payer.first_name) || '', (x.payer && x.payer.last_name) || ''].join(' '));
    return alvo.length >= 2 && nm.indexOf(alvo[0]) >= 0 && nm.indexOf(alvo[alvo.length - 1]) >= 0;
  })[0];
  if (!achou) return { ok: false, erro: 'Ainda não localizei o seu pagamento. Confira o nome de quem pagou e o e-mail, espere 2 minutos e tente de novo. Se continuar, chame no direct.' };
  var c = existente || trava_(function () { return porEmail_(email) || novaConta_({ nome: nome, email: email, instagram: '' }, ''); });
  liberar_(c, p, achou.id, Math.round(achou.transaction_amount), 'direct');
  return { ok: true, t: c.t, msg: 'Pagamento confirmado! Abrindo a sua área…' };
}

// ------------------------------------------------------------------ e-mails
function esc_(s) { return String(s).replace(/[&<>"]/g, function (ch) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]; }); }
function botao_(url, txt) { return '<p><a href="' + url + '" style="display:inline-block;background:#F04E23;color:#fff;text-decoration:none;font-weight:bold;padding:12px 22px;border-radius:8px">' + txt + '</a></p>'; }
function email_(para, assunto, corpo, anexos) {
  var html = '<div style="font-family:Arial,sans-serif;color:#2A3544;max-width:560px;line-height:1.5">' + corpo +
    '<p style="margin-top:24px">Samuel Wolf<br><span style="color:#8A919C;font-size:13px">Engenheiro pelo ITA · Auditor de Controle Externo do TCE-RJ · @auditor_discursivas</span></p></div>';
  var op = { to: para, subject: assunto, htmlBody: html, name: REMETENTE };
  if (anexos) op.attachments = anexos;
  MailApp.sendEmail(op);
}
function emailBoasVindas_(c, p) {
  email_(c.email, 'Sua área do aluno · Auditor Discursivas',
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '! Seu cadastro está feito.</p>' +
    '<p>Na sua área ' + (p ? 'já está o ' + esc_(TREINOS[p].titulo) + '. Baixe o tema da correção grátis, escreva à mão, envie a foto e' : 'você escolhe o treino do seu concurso, faz a correção grátis e') +
    ' recebe a devolutiva em até 2 horas.</p>' + botao_(SITE + '/entrar/', 'Entrar na área do aluno') +
    '<p>Para entrar, use este e-mail e a senha que você criou. Todos os treinos ficam na mesma área.</p>');
}
function emailLiberado_(c, p) {
  var T = TREINOS[p], anexos = null;
  try { anexos = [DriveApp.getFileById(props_().getProperty(T.pdfProp)).getBlob().setName(T.arquivo)]; } catch (e) { console.error('PDF do pacote: ' + e); }
  email_(c.email, 'Pacote liberado · ' + T.titulo,
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '! Pagamento confirmado e pacote liberado.</p>' +
    '<p>O material (aula de método e os 10 temas) segue em anexo e também fica na sua área, onde você envia cada texto e baixa as devolutivas.</p>' +
    botao_(SITE + '/entrar/', 'Entrar na área do aluno') +
    (c.hash ? '<p>Entre com este e-mail e a sua senha.</p>' : '<p>Sua conta ainda não tem senha: mandamos em seguida um e-mail para você criar.</p>'), anexos);
  if (!c.hash) enviarRedefinicao_(c, true);
}

// ------------------------------------------------------------------ reembolsos (acionador de hora em hora)
/**
 * Só LÊ o Mercado Pago: não devolve dinheiro. O estorno é feito pelo Samuel no Mercado Pago.
 * Para cada pagamento da aba Pagamentos (últimos 60 dias) que o Mercado Pago mostra como devolvido
 * (refunded / charged_back): matrícula volta a "gratis" (pode comprar de novo), "liberado em" vira
 * "reembolsado em …", envios ainda na fila são descartados, e o aluno recebe um e-mail.
 */
function verificarReembolsos() {
  var a = aba_('Pagamentos'), n = a.getLastRow();
  if (n < 2) return;
  var linhas = a.getRange(2, 1, n - 1, 7).getValues(), limite = new Date().getTime() - 60 * 24 * 3600 * 1000;
  linhas.forEach(function (v, i) {
    var id = String(v[0]), origem = String(v[6] || '');
    if (!id || origem.indexOf('reembolsado') >= 0) return;
    if (v[3] && new Date(v[3]).getTime() < limite) return;
    var pg = mp_('get', '/v1/payments/' + encodeURIComponent(id));
    if (!pg || !pg.status) return;
    var total = Number(pg.transaction_amount || 0), devolvido = Number(pg.transaction_amount_refunded || 0);
    var integral = pg.status === 'refunded' || pg.status === 'charged_back' || (total > 0 && devolvido >= total);
    if (!integral) return;
    var email = String(v[1]).toLowerCase(), p = String(v[5]), dia = Utilities.formatDate(new Date(), 'America/Sao_Paulo', 'dd/MM/yyyy');
    trava_(function () {
      a.getRange(i + 2, 7).setValue((origem ? origem + ' · ' : '') + 'reembolsado ' + dia);
      var m = matricula_(email, p);
      if (m && m.status === 'pago') { gravaMat_(m, 3, 'gratis'); gravaMat_(m, 7, 'reembolsado em ' + dia); }
      var e = aba_('Envios'), ne = e.getLastRow();
      if (ne >= 2) e.getRange(2, 1, ne - 1, 12).getValues().forEach(function (x, j) {
        var sit = String(x[11] || 'na fila');
        if (String(x[2]).toLowerCase() === email && String(x[4]) === p && String(x[7]).indexOf('Amostra grátis') !== 0 &&
            sit !== 'entregue' && sit.indexOf('descartada') !== 0) e.getRange(j + 2, 12).setValue('descartada · reembolso');
      });
    });
    var c = porEmail_(email);
    if (c && TREINOS[p]) {
      try { emailReembolso_(c, p, total); } catch (err) { console.error('e-mail de reembolso: ' + err); }
    }
    console.log('Reembolso registrado: ' + id + ' · ' + p);
  });
}
function emailReembolso_(c, p, valor) {
  email_(c.email, 'Reembolso confirmado · ' + TREINOS[p].titulo,
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '! O seu pedido de cancelamento foi atendido e o reembolso de R$ ' + Math.round(valor) +
    ' já foi feito pelo Mercado Pago, pelo mesmo meio de pagamento (no Pix, cai na conta de origem; no cartão, aparece na fatura, no prazo do banco).</p>' +
    '<p>O acesso ao pacote do ' + esc_(TREINOS[p].titulo) + ' foi encerrado. A sua conta continua ativa: se quiser voltar a treinar, é só comprar de novo pela sua área.</p>' +
    botao_(SITE + '/entrar/', 'Entrar na área do aluno'));
}

// ------------------------------------------------------------------ instalação (rodar pelo editor)
function configurar() {
  var p = props_();
  if (!p.getProperty('SHEET_ID')) {
    var ss = SpreadsheetApp.create('Área do aluno · controle');
    var cab = {
      Contas: ['token', 'email', 'nome', 'instagram', 'criado em', 'senha (hash)', 'sal', 'código de redefinição', 'vale até'],
      Matriculas: ['email', 'treino', 'status', 'criado em', 'id do pagamento', 'valor', 'liberado em', 'cargo'],
      Envios: ['carimbo', 'chave', 'email', 'nome', 'treino', 'cargo', 'banca', 'tema', 'versão', 'fotos', 'pasta', 'situação', 'nota', 'PDF da devolutiva', 'entregue em', 'token'],
      Feedback: ['carimbo', 'email', 'treino · tema (versão)', 'ajudou (1-5)', 'nota justa?', 'comentário', 'origem', 'análise', 'ação'],
      Pagamentos: ['id do pagamento', 'email', 'valor', 'data', 'token', 'treino', 'origem']
    };
    var primeira = ss.getSheets()[0];
    Object.keys(cab).forEach(function (nome, i) {
      var a = i === 0 ? primeira.setName(nome) : ss.insertSheet(nome);
      a.getRange(1, 1, 1, cab[nome].length).setValues([cab[nome]]).setFontWeight('bold');
      a.setFrozenRows(1);
    });
    ss.addEditor('wolfsamuel16@gmail.com');
    p.setProperty('SHEET_ID', ss.getId());
  }
  if (!p.getProperty('PASTA_ID')) {
    var pasta = DriveApp.createFolder('Área do aluno · envios dos alunos');
    pasta.addEditor('wolfsamuel16@gmail.com');
    p.setProperty('PASTA_ID', pasta.getId());
  }
  if (!p.getProperty('PDF_SEFAZAL')) p.setProperty('PDF_SEFAZAL', '1CbxAiKU4iiDBj2MY3PunbFH9HGVhdxss');
  if (!p.getProperty('PDF_CIVIL')) p.setProperty('PDF_CIVIL', '1Lr_NLSUMSxDmIaylSI0rLinNqU4Qx2Yy');
  if (!p.getProperty('PDF_MILITAR')) p.setProperty('PDF_MILITAR', '1BhG7_rLmw7fj4whIERB-I76qww0ZM3Ke');
  ['PDF_SEFAZAL', 'PDF_CIVIL', 'PDF_MILITAR'].forEach(function (k) {
    try { console.log(k + ': ' + DriveApp.getFileById(p.getProperty(k)).getName()); } catch (e) { console.log(k + ': SEM ACESSO'); }
  });
  console.log('Planilha: ' + planilha_().getUrl());
  console.log('Pasta: ' + DriveApp.getFolderById(p.getProperty('PASTA_ID')).getUrl());
  console.log('MP_TOKEN configurado: ' + (p.getProperty('MP_TOKEN') ? 'sim' : 'NÃO'));
}

/** Conferência: só diz se a conta do Mercado Pago responde (não mostra o token). */
function testarMercadoPago() {
  var r = mp_('get', '/v1/payments/search?limit=1');
  console.log(r ? 'Mercado Pago OK (' + (r.paging && r.paging.total) + ' pagamentos na conta)' : 'Mercado Pago NÃO respondeu: confira MP_TOKEN');
}
