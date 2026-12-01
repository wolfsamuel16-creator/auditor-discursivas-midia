/**
 * Treino de Redação · Carreiras Policiais — back-end da página (Google Apps Script)
 * auditordiscursivas.com.br/pc-pe e /pm-pe (vendas, grátis, entrar, aluno). A área de cada conta fica na vitrine do concurso dela.
 * Escrito do zero pela Central de Marketing em 01/12/2026, a pedido do Samuel.
 * Roda na conta auditordiscursivas@gmail.com. App da Web: Executar como "Eu" · "Qualquer pessoa".
 *
 * Propriedades do script (Configurações do projeto → Propriedades do script):
 *   SHEET_ID, PASTA_ID (criadas por configurar()), PDF_CIVIL, PDF_MILITAR (ids dos PDFs do pacote),
 *   MP_TOKEN (Access Token de produção do Mercado Pago — colado pelo Samuel; o código nunca o mostra).
 *
 * Planilha "Corretor Policial · controle":
 *   Acessos  A token · B email · C nome · D instagram · E criado em · F status (gratis/aguardando/pago)
 *            G id pagamento · H valor · I liberado em · J hash · K sal · L código redefinição
 *            M redefinição vale até · N concurso · O cargo · P linha
 *   Envios   A carimbo · B chave · C email · D nome · E concurso · F cargo · G linha · H tema · I versão
 *            J fotos (links) · K pasta · L situação · M nota · N PDF da devolutiva · O entregue em · P token
 *            (a rotina de correção preenche L, M, N, O; L = "na fila" → "corrigindo" → "entregue")
 *   Feedback A carimbo · B email · C "tema (versão)" · D 1–5 · E justa? · F comentário · G "página · envio <chave>" · H · I
 *   Pagamentos A id · B email · C valor · D data · E token · F origem
 */

var SITE = 'https://auditordiscursivas.com.br';
var CONC = {
  'PC-PE': { linha: 'civil',   nome: 'PC-PE', banca: 'Cebraspe',       preAte: '2026-12-21', vitrine: 'pc-pe', cargos: ['Agente', 'Escrivão'] },
  'PM-PE': { linha: 'militar', nome: 'PM-PE', banca: 'Instituto AOCP', preAte: '2027-01-11', vitrine: 'pm-pe', cargos: ['Soldado', '2º Tenente'] }
};
var LINHAS = {
  civil: {
    titulo: 'Treino de Redação · Polícia Civil (Cebraspe)', pdfProp: 'PDF_CIVIL',
    arquivo: 'Treino de Redação - Polícia Civil - aula e temas.pdf',
    gratis: 'Amostra grátis · Tráfico de pessoas',
    temas: ['A PEC da Segurança Pública e o Susp na Constituição', 'Gestão por resultados: metas, dados e monitoramento',
      'Letalidade policial e controle do uso da força', 'A prova técnica na investigação criminal',
      'Roubo e furto de celulares e o mercado de receptação', 'Prisões, facções e a reinserção do egresso',
      'A vitimização letal da juventude negra', 'A Lei Orgânica Nacional das Polícias Civis',
      'Controle de armas de fogo e violência armada', 'Subnotificação, confiança e atendimento à vítima']
  },
  militar: {
    titulo: 'Treino de Redação · Polícia Militar (Instituto AOCP)', pdfProp: 'PDF_MILITAR',
    arquivo: 'Treino de Redação - Polícia Militar - aula e temas.pdf',
    gratis: 'Amostra grátis · Abandono escolar no ensino médio',
    temas: ['Feminicídio', 'Golpes digitais', 'Racismo', 'Crianças e adolescentes no ambiente digital',
      'Apostas online e endividamento das famílias', 'Desinformação na era da inteligência artificial',
      'Inclusão das pessoas com deficiência', 'Violência entre torcidas organizadas', 'Trabalho infantil',
      'Segurança alimentar e o Mapa da Fome']
  }
};
var VALORES_OK = [67, 147];
var REMETENTE = 'Auditor Discursivas · Samuel Wolf';

// ------------------------------------------------------------------ entrada
function doGet() { return saida_({ ok: true, servico: 'Treino de Redação · Carreiras Policiais' }); }

function doPost(e) {
  var d;
  try { d = JSON.parse(e.postData.contents); } catch (err) { return saida_({ ok: false, erro: 'Pedido inválido.' }); }
  try {
    var acoes = { cadastro: cadastro_, iniciar: iniciar_, login: login_, esqueci: esqueci_, link: esqueci_,
      redefinir: redefinir_, senha: senha_, area: area_, envio: envio_, pdf: pdf_, pacote: pacote_, feedback: feedback_ };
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
function planilha_() { return SpreadsheetApp.openById(props_().getProperty('SHEET_ID')); }
function aba_(nome) { return planilha_().getSheetByName(nome); }
function limpa_(v, max) { return String(v == null ? '' : v).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, max || 200); }
function emailOk_(e) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e); }
function normEmail_(e) { return limpa_(e, 120).toLowerCase(); }
function primeiro_(nome) { return String(nome || '').trim().split(/\s+/)[0] || ''; }
function hojeBR_() { return Utilities.formatDate(new Date(), 'America/Sao_Paulo', 'yyyy-MM-dd'); }
function quando_(d) { return Utilities.formatDate(new Date(d), 'America/Sao_Paulo', "dd/MM/yyyy 'às' HH:mm"); }
function sem_(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/\s+/g, ' ').trim(); }
function conc_(c) { return CONC[c] ? c : null; }
function vit_(c) { return SITE + '/' + (CONC[c.concurso] || CONC['PC-PE']).vitrine; }
function preco_(c) { return hojeBR_() <= CONC[c].preAte ? 67 : 147; }
function token_() { return Utilities.getUuid().replace(/-/g, '') + Utilities.getUuid().replace(/-/g, '').slice(0, 8); }

function hash_(senha, sal) {
  var h = sal + '|' + senha;
  for (var i = 0; i < 300; i++) {
    h = Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, h, Utilities.Charset.UTF_8));
  }
  return h;
}
function senhaValida_(s) { return typeof s === 'string' && s.length >= 6 && s.length <= 100; }

// ------------------------------------------------------------------ contas (aba Acessos)
function contas_() {
  var a = aba_('Acessos'), n = a.getLastRow();
  if (n < 2) return [];
  return a.getRange(2, 1, n - 1, 16).getValues().map(function (v, i) {
    return { linha: i + 2, t: String(v[0]), email: String(v[1]).toLowerCase(), nome: v[2], insta: v[3], criado: v[4],
      status: String(v[5]), pagId: v[6], valor: v[7], liberado: v[8], hash: String(v[9]), sal: String(v[10]),
      cod: String(v[11]), codAte: v[12], concurso: String(v[13]), cargo: String(v[14]), linhaProd: String(v[15]) };
  });
}
function porToken_(t) { t = String(t || ''); if (t.length < 20) return null; return contas_().filter(function (c) { return c.t === t; })[0] || null; }
function porEmail_(e) { e = normEmail_(e); return contas_().filter(function (c) { return c.email === e; })[0] || null; }
function grava_(c, col, valor) { aba_('Acessos').getRange(c.linha, col).setValue(valor); }

function novaConta_(d, status, senha) {
  var t = token_(), sal = '', h = '';
  if (senha) { sal = Utilities.getUuid(); h = hash_(senha, sal); }
  var c = conc_(d.concurso) || 'PC-PE';
  aba_('Acessos').appendRow([t, normEmail_(d.email), limpa_(d.nome, 80), limpa_(d.instagram, 60), new Date(), status,
    '', '', '', h, sal, '', '', c, limpa_(d.cargo, 30), CONC[c].linha]);
  return porToken_(t);
}

function validaCadastro_(d, comSenha) {
  if (!conc_(d.concurso)) return 'Concurso inválido. Recarregue a página.';
  if (limpa_(d.nome, 80).length < 3) return 'Escreva o seu nome.';
  if (!emailOk_(normEmail_(d.email))) return 'Confira o seu e-mail.';
  if (comSenha && !senhaValida_(d.senha)) return 'A senha precisa ter pelo menos 6 caracteres.';
  return '';
}

function cadastro_(d) {
  var erro = validaCadastro_(d, true);
  if (erro) return { ok: false, erro: erro };
  if (!d.aceite) return { ok: false, erro: 'Marque o aceite para continuar.' };
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var c = porEmail_(d.email);
    if (c) return { ok: false, existe: true, erro: 'Este e-mail já tem cadastro. Entre na sua área com o e-mail e a senha.' };
    c = novaConta_(d, 'gratis', d.senha);
  } finally { lock.releaseLock(); }
  emailBoasVindas_(c);
  return { ok: true, t: c.t };
}

function iniciar_(d) {
  var c;
  if (d.t) {
    c = porToken_(d.t);
    if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
    if (c.status === 'pago') return { ok: true, jaAluno: true };
  } else {
    var erro = validaCadastro_(d, true);
    if (erro) return { ok: false, erro: erro };
    var lock = LockService.getScriptLock(); lock.waitLock(20000);
    try {
      c = porEmail_(d.email);
      if (c) {
        if (!c.hash) enviarRedefinicao_(c, true);
        return { ok: false, existe: true, erro: c.status === 'pago'
          ? 'Este e-mail já tem o pacote liberado. Entre na sua área com o e-mail e a senha.'
          : 'Este e-mail já tem cadastro. Entre na sua área e compre o pacote por lá.' };
      }
      c = novaConta_(d, 'aguardando', d.senha);
    } finally { lock.releaseLock(); }
  }
  var url = checkout_(c);
  if (!url) return { ok: false, erro: 'Não consegui abrir o pagamento agora. Tente de novo em alguns minutos ou chame no direct do @auditor_discursivas.' };
  if (c.status === 'gratis') grava_(c, 6, 'aguardando');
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
  grava_(c, 12, cod); grava_(c, 13, ate);
  var link = vit_(c) + '/entrar/?redefinir=' + cod;
  email_(c.email, primeiraSenha ? 'Crie a sua senha · Treino de Redação' : 'Nova senha · Treino de Redação',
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
  grava_(c, 10, hash_(d.senha, sal)); grava_(c, 11, sal); grava_(c, 12, ''); grava_(c, 13, '');
  return { ok: true, t: c.t };
}

function senha_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (c.hash) return { ok: false, erro: 'Sua conta já tem senha. Para trocar, use "Esqueci minha senha".' };
  if (!senhaValida_(d.senha)) return { ok: false, erro: 'A senha precisa ter pelo menos 6 caracteres.' };
  var sal = Utilities.getUuid();
  grava_(c, 10, hash_(d.senha, sal)); grava_(c, 11, sal);
  return { ok: true, msg: 'Senha criada. Use o seu e-mail e esta senha para entrar.' };
}

// ------------------------------------------------------------------ área do aluno
function area_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  var pendente = false;
  if (c.status !== 'pago') {
    var p = pagamentoDoToken_(c.t);
    if (p && p.aprovado) { liberar_(c, p.id, p.valor, 'checkout'); c = porToken_(c.t); }
    else if (p && p.pendente) pendente = true;
  }
  var envios = enviosDo_(c.email);
  var linha = CONC[c.concurso] ? CONC[c.concurso].linha : 'civil';
  return { ok: true, nome: primeiro_(c.nome), email: c.email, pago: c.status === 'pago', pendente: pendente,
    gratisUsada: envios.some(function (e) { return e.gratis && !e.descartada; }), temSenha: !!c.hash,
    concurso: c.concurso, cargo: c.cargo, linha: linha, preco: preco_(c.concurso || 'PC-PE'),
    envios: envios.map(function (e) { delete e.gratis; delete e.descartada; return e; }) };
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
      return { tema: String(v[7]), versao: String(v[8]), quando: quando_(v[0]), pronta: sit === 'entregue' && !!pdf,
        nota: String(v[12] || ''), pdf: pdf, situacao: sit, chave: String(v[1]), avaliada: !!avaliadas[String(v[1])],
        gratis: String(v[7]).indexOf('Amostra grátis') === 0, descartada: sit.indexOf('descartada') === 0 };
    });
}

function envio_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (!d.autorizo) return { ok: false, erro: 'Marque a autorização para podermos corrigir a sua redação.' };
  var cc = CONC[c.concurso] || CONC['PC-PE'], L = LINHAS[cc.linha];
  var tema = limpa_(d.tema, 140), versao = /^Reescrita/.test(String(d.versao || '')) ? 'Reescrita' : '1ª versão';
  var gratis = tema === L.gratis;
  if (!gratis) {
    if (c.status !== 'pago') return { ok: false, erro: 'Este tema faz parte do pacote. Compre o pacote para enviar.' };
    var num = Number((tema.match(/^(\d+)\s·/) || [])[1]);
    if (!(num >= 1 && num <= 10) || tema !== num + ' · ' + L.temas[num - 1]) return { ok: false, erro: 'Escolha o tema na lista.' };
  }
  var cargo = limpa_(d.cargo, 30);
  if (cc.linha === 'militar') {
    if (cc.cargos.indexOf(cargo) < 0) return { ok: false, erro: 'Escolha o seu cargo: a nota sai na escala dele.' };
  } else cargo = cargo || c.cargo || '';
  var fotos = (d.fotos || []).slice(0, 4);
  if (!fotos.length) return { ok: false, erro: 'Anexe a foto da folha da sua redação.' };
  var envios = enviosDo_(c.email).filter(function (e) { return !e.descartada; });
  if (gratis && envios.some(function (e) { return e.gratis; })) return { ok: false, erro: 'Você já usou a sua correção grátis. Para continuar treinando, compre o pacote.' };
  if (!gratis) {
    var mesmos = envios.filter(function (e) { return e.tema === tema && e.versao === versao; });
    if (mesmos.length) return { ok: false, erro: 'Você já enviou a ' + versao.toLowerCase() + ' deste tema. Escolha outro tema ou envie a reescrita.' };
  }
  var raiz = DriveApp.getFolderById(props_().getProperty('PASTA_ID'));
  var nomePasta = c.email + ' · ' + limpa_(c.nome, 40);
  var it = raiz.getFoldersByName(nomePasta), pasta = it.hasNext() ? it.next() : raiz.createFolder(nomePasta);
  var agora = new Date(), carimbo = Utilities.formatDate(agora, 'America/Sao_Paulo', 'yyyyMMdd-HHmmss');
  var links = fotos.map(function (f, i) {
    var tipo = f.tipo === 'application/pdf' ? 'application/pdf' : 'image/jpeg';
    var blob = Utilities.newBlob(Utilities.base64Decode(String(f.base64 || '')), tipo,
      carimbo + ' · ' + (gratis ? 'gratis' : tema.split(' · ')[0]) + ' · ' + versao + ' · ' + (i + 1) + (tipo === 'application/pdf' ? '.pdf' : '.jpg'));
    return pasta.createFile(blob).getUrl();
  });
  var chave = carimbo + '-' + Utilities.getUuid().slice(0, 6);
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    aba_('Envios').appendRow([agora, chave, c.email, limpa_(c.nome, 80), c.concurso, cargo, cc.linha, tema, versao,
      links.join('\n'), pasta.getUrl(), 'na fila', '', '', '', c.t]);
    if (cargo && cargo !== c.cargo) grava_(c, 15, cargo);
  } finally { lock.releaseLock(); }
  return { ok: true, msg: 'Recebemos a sua redação. A devolutiva fica pronta em até 2 horas, aqui e no seu e-mail.' };
}

function pdf_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  if (c.status !== 'pago') return { ok: false, erro: 'O material é liberado depois do pagamento.' };
  var L = LINHAS[(CONC[c.concurso] || CONC['PC-PE']).linha];
  var f = DriveApp.getFileById(props_().getProperty(L.pdfProp));
  return { ok: true, pdf: Utilities.base64Encode(f.getBlob().getBytes()), arquivo: L.arquivo };
}

function feedback_(d) {
  var c = porToken_(d.t);
  if (!c) return { ok: false, sair: true, erro: 'Sessão expirada. Entre de novo.' };
  var e = enviosDo_(c.email).filter(function (x) { return x.chave === String(d.chave || ''); })[0];
  if (!e || !e.pronta) return { ok: false, erro: 'Não achei esta correção na sua área.' };
  if (e.avaliada) return { ok: false, erro: 'Você já avaliou esta correção. Obrigado!' };
  var util = Number(d.util);
  if (!(util >= 1 && util <= 5)) return { ok: false, erro: 'Escolha de 1 a 5.' };
  aba_('Feedback').appendRow([new Date(), c.email, e.tema + ' (' + e.versao + ')', util, limpa_(d.justa, 40), limpa_(d.texto, 2000),
    'página · envio ' + e.chave, '', '']);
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

function checkout_(c) {
  var cc = CONC[c.concurso] || CONC['PC-PE'], valor = preco_(c.concurso || 'PC-PE');
  var volta = SITE + '/' + cc.vitrine + '/aluno/?t=' + c.t;
  var r = mp_('post', '/checkout/preferences', {
    items: [{ id: 'treino-redacao-' + cc.vitrine, title: 'Treino de Redação ' + cc.nome + ' · 10 correções', quantity: 1, currency_id: 'BRL', unit_price: valor }],
    payer: { email: c.email, name: primeiro_(c.nome) },
    external_reference: c.t,
    back_urls: { success: volta, pending: volta, failure: SITE + '/' + cc.vitrine + '/' },
    auto_return: 'approved',
    statement_descriptor: 'AUDITORDISCURSIVAS'
  });
  return r && r.init_point;
}

function pagamentoDoToken_(t) {
  var r = mp_('get', '/v1/payments/search?external_reference=' + encodeURIComponent(t) + '&sort=date_created&criteria=desc');
  if (!r || !r.results) return null;
  var ap = r.results.filter(function (p) { return p.status === 'approved' && VALORES_OK.indexOf(Math.round(p.transaction_amount)) >= 0; })[0];
  if (ap) return { aprovado: true, id: String(ap.id), valor: Math.round(ap.transaction_amount) };
  var pend = r.results.some(function (p) { return p.status === 'pending' || p.status === 'in_process'; });
  return { aprovado: false, pendente: pend };
}

function usados_() {
  var a = aba_('Pagamentos'), n = a.getLastRow(), u = {};
  if (n >= 2) a.getRange(2, 1, n - 1, 1).getValues().forEach(function (v) { u[String(v[0])] = true; });
  return u;
}

function liberar_(c, pagId, valor, origem) {
  var lock = LockService.getScriptLock(); lock.waitLock(20000);
  try {
    var atual = porToken_(c.t);
    if (atual.status === 'pago') return;
    if (usados_()[String(pagId)]) return;
    aba_('Pagamentos').appendRow([String(pagId), c.email, valor, new Date(), c.t, origem]);
    grava_(atual, 6, 'pago'); grava_(atual, 7, String(pagId)); grava_(atual, 8, valor); grava_(atual, 9, new Date());
  } finally { lock.releaseLock(); }
  emailLiberado_(porToken_(c.t));
}

/** "Paguei pelo direct": procura um pagamento aprovado de R$ 67/147 dos últimos 3 dias, ainda não usado, que bata com o e-mail ou o nome. */
function pacote_(d) {
  if (!conc_(d.concurso)) return { ok: false, erro: 'Concurso inválido. Recarregue a página.' };
  var email = normEmail_(d.email), nome = limpa_(d.nome, 80), pagador = limpa_(d.pagador, 80) || nome;
  if (!emailOk_(email)) return { ok: false, erro: 'Confira o seu e-mail.' };
  if (nome.length < 3) return { ok: false, erro: 'Escreva o seu nome.' };
  var cache = CacheService.getScriptCache(), k = 'pc_' + email, n = Number(cache.get(k) || 0);
  if (n >= 6) return { ok: false, erro: 'Muitas tentativas. Espere 15 minutos ou chame no direct do @auditor_discursivas.' };
  cache.put(k, String(n + 1), 900);
  var existente = porEmail_(email);
  if (existente && existente.status === 'pago') return { ok: true, t: existente.t, msg: 'Seu pacote já está liberado. Abrindo a sua área…' };
  var fim = new Date(), ini = new Date(fim.getTime() - 3 * 24 * 3600 * 1000);
  var iso = function (x) { return Utilities.formatDate(x, 'UTC', "yyyy-MM-dd'T'HH:mm:ss.SSS'Z'"); };
  var r = mp_('get', '/v1/payments/search?status=approved&sort=date_created&criteria=desc&limit=100&range=date_created&begin_date=' +
    encodeURIComponent(iso(ini)) + '&end_date=' + encodeURIComponent(iso(fim)));
  if (!r || !r.results) return { ok: false, erro: 'Não consegui conferir agora. Tente de novo em 2 minutos.' };
  var usados = usados_(), alvoNome = sem_(pagador).split(' ');
  var achou = r.results.filter(function (p) {
    if (usados[String(p.id)] || VALORES_OK.indexOf(Math.round(p.transaction_amount)) < 0) return false;
    if (p.external_reference) return false; // pagamento de checkout de site (este ou o da SEFAZ-AL): libera pelo próprio checkout
    if (/sefaz/i.test(String(p.description || ''))) return false; // pacote SEFAZ-AL
    var pe = String((p.payer && p.payer.email) || '').toLowerCase();
    if (pe && pe === email) return true;
    var nm = sem_([(p.payer && p.payer.first_name) || '', (p.payer && p.payer.last_name) || '',
      (p.additional_info && p.additional_info.payer && p.additional_info.payer.first_name) || ''].join(' '));
    return alvoNome.length >= 2 && nm.indexOf(alvoNome[0]) >= 0 && nm.indexOf(alvoNome[alvoNome.length - 1]) >= 0;
  })[0];
  if (!achou) return { ok: false, erro: 'Ainda não localizei o seu pagamento. Confira o nome de quem pagou e o e-mail, espere 2 minutos e tente de novo. Se continuar, chame no direct.' };
  var c = existente;
  if (!c) { var lock = LockService.getScriptLock(); lock.waitLock(20000); try { c = novaConta_({ nome: nome, email: email, instagram: '', concurso: d.concurso }, 'aguardando', ''); } finally { lock.releaseLock(); } }
  liberar_(c, achou.id, Math.round(achou.transaction_amount), 'direct');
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
function emailBoasVindas_(c) {
  var cc = CONC[c.concurso] || CONC['PC-PE'];
  email_(c.email, 'Sua área do aluno · Treino de Redação ' + cc.nome,
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '! Seu cadastro está feito.</p>' +
    '<p>Na sua área você baixa o tema da correção grátis, escreve à mão, envia a foto e recebe a devolutiva em até 2 horas.</p>' +
    botao_(vit_(c) + '/entrar/', 'Entrar na área do aluno') +
    '<p>Para entrar, use este e-mail e a senha que você criou.</p>');
}
function emailLiberado_(c) {
  var cc = CONC[c.concurso] || CONC['PC-PE'], L = LINHAS[cc.linha], anexos = null;
  try { anexos = [DriveApp.getFileById(props_().getProperty(L.pdfProp)).getBlob().setName(L.arquivo)]; } catch (e) { console.error('PDF do pacote: ' + e); }
  email_(c.email, 'Pacote liberado · Treino de Redação ' + cc.nome,
    '<p>Olá, ' + esc_(primeiro_(c.nome)) + '! Pagamento confirmado e pacote liberado.</p>' +
    '<p>O material (aula de método e os 10 temas) segue em anexo e também fica na sua área, onde você envia cada redação e baixa as devolutivas.</p>' +
    botao_(vit_(c) + '/entrar/', 'Entrar na área do aluno') +
    (c.hash ? '<p>Entre com este e-mail e a sua senha.</p>' : '<p>Sua conta ainda não tem senha: mandamos em seguida um e-mail para você criar.</p>'), anexos);
  if (!c.hash) enviarRedefinicao_(c, true);
}

// ------------------------------------------------------------------ instalação (rodar 1 vez pelo editor)
function configurar() {
  var p = props_();
  if (!p.getProperty('SHEET_ID')) {
    var ss = SpreadsheetApp.create('Corretor Policial · controle');
    var cab = {
      Acessos: ['token', 'email', 'nome', 'instagram', 'criado em', 'status', 'id do pagamento', 'valor', 'liberado em', 'senha (hash)', 'sal', 'código de redefinição', 'redefinição vale até', 'concurso', 'cargo', 'linha'],
      Envios: ['carimbo', 'chave', 'email', 'nome', 'concurso', 'cargo', 'linha', 'tema', 'versão', 'fotos', 'pasta', 'situação', 'nota', 'PDF da devolutiva', 'entregue em', 'token'],
      Feedback: ['carimbo', 'email', 'tema (versão)', 'ajudou (1-5)', 'nota justa?', 'comentário', 'origem', 'análise', 'ação'],
      Pagamentos: ['id do pagamento', 'email', 'valor', 'data', 'token', 'origem']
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
    var pasta = DriveApp.createFolder('Corretor Policial · envios dos alunos');
    pasta.addEditor('wolfsamuel16@gmail.com');
    p.setProperty('PASTA_ID', pasta.getId());
  }
  if (!p.getProperty('PDF_CIVIL')) p.setProperty('PDF_CIVIL', '1Lr_NLSUMSxDmIaylSI0rLinNqU4Qx2Yy');
  if (!p.getProperty('PDF_MILITAR')) p.setProperty('PDF_MILITAR', '1BhG7_rLmw7fj4whIERB-I76qww0ZM3Ke');
  console.log('PDFs acessíveis: ' + DriveApp.getFileById(p.getProperty('PDF_CIVIL')).getName() + ' | ' + DriveApp.getFileById(p.getProperty('PDF_MILITAR')).getName());
  console.log('Planilha: ' + planilha_().getUrl());
  console.log('Pasta: ' + DriveApp.getFolderById(p.getProperty('PASTA_ID')).getUrl());
  console.log('MP_TOKEN configurado: ' + (p.getProperty('MP_TOKEN') ? 'sim' : 'NÃO'));
  console.log('PDF_CIVIL: ' + (p.getProperty('PDF_CIVIL') ? 'sim' : 'NÃO') + ' · PDF_MILITAR: ' + (p.getProperty('PDF_MILITAR') ? 'sim' : 'NÃO'));
}

/** Conferência rápida: só diz se a conta do Mercado Pago responde (não mostra o token). */
function testarMercadoPago() {
  var r = mp_('get', '/v1/payments/search?limit=1');
  console.log(r ? 'Mercado Pago OK (' + (r.paging && r.paging.total) + ' pagamentos na conta)' : 'Mercado Pago NÃO respondeu: confira MP_TOKEN');
}
