// ===== Envio de documentos do recurso pelo site (sem conta Google) =====
// Central de Marketing, 14/12/2026. Projeto Apps Script da conta gerencial@auditordiscursivas.com.br.
// /exec: https://script.google.com/macros/s/AKfycby5eTepsW3qcabiE32FkJiHMtSOH-DJxRZaQLqCzHqXNm8uULbsh8mPaZcYz8IRXHqnHA/exec
// Projeto: script.google.com/u/2/home/projects/1zi_Kowee6KJqCQc6Mw5FGq9iYcv0IvvaF4_rKh3PVTaGiQnnCIeyxcpq/edit
// Implantação: App da Web · Executar como: Eu (gerencial@) · Quem tem acesso: Qualquer pessoa.
// A página auditordiscursivas.com.br/enviar manda cada arquivo num POST ("arquivo") e depois os dados ("finalizar").
// Os arquivos ficam no Drive do gerencial@ (a Central lê sem problema) e a linha vai para a aba "Envios do site"
// da planilha de respostas, que a aba 1 espelha (fórmula na linha 94). O disparo da análise e o aviso no Telegram
// ficam no projeto "Formulário de recurso → rotina imediata" (função verificarEnviosSite, a cada minuto).

const SHEET_ID = '1csLvyiXlHtxAJ6srTVo6X_aSJ2yrTJjHUDtZcdu4FL4';
const ABA = 'Envios do site';
const PASTA_MAE = '138xE-gycKQtMNBmk7dmpquLT6qHVsAl7'; // Drive corporativo › Auditor Discursivas
const NOME_PASTA = 'Envios de recurso pelo site';
const CAMPOS = ['prova', 'espelho', 'padrao', 'enunciado', 'transcricao'];
const MAX_ARQ = 40;                   // por envio
const MAX_BYTES = 35 * 1024 * 1024;   // por arquivo
const CAB = ['Carimbo de data/hora', 'Nome completo', 'Seu @ no Instagram', 'Concurso e cargo', 'Banca',
  'Prova escrita (folha de resposta) — foto ou PDF de cada página', 'Espelho de correção individual (com a nota por quesito)',
  'Padrão de resposta definitivo da banca', 'Enunciado das questões (caderno de prova)',
  'Na sua opinião, o que pode ser recorrido e por quê?', 'Observações (prazo do recurso, dúvidas, outras informações)',
  'Autorização de uso dos documentos', 'Transcrição da prova (Word)', 'E-mail ou WhatsApp', 'Pasta do envio',
  'Endereço (nota fiscal)'];
const AUTORIZA = 'Autorizo o uso dos documentos enviados exclusivamente para a análise de viabilidade e a elaboração do meu recurso.';

function doGet() { return json_({ ok: true, servico: 'envio de recursos' }); }

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents || '{}');
    if (d.acao === 'arquivo') return json_(arquivo_(d));
    if (d.acao === 'finalizar') return json_(finalizar_(d));
    return json_({ ok: false, erro: 'Ação desconhecida.' });
  } catch (err) {
    console.error(err);
    return json_({ ok: false, erro: 'Erro no servidor. Tente de novo em instantes.' });
  }
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function limpa_(s, n) { s = String(s == null ? '' : s).replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, n || 300); return /^[=+\-@]/.test(s) ? "'" + s : s; }
function idEnvio_(s) { s = String(s || ''); if (!/^[a-z0-9]{12,40}$/.test(s)) throw new Error('envio inválido'); return s; }

function pastaRaiz_() {
  const p = PropertiesService.getScriptProperties();
  let id = p.getProperty('PASTA_ID');
  if (id) { try { return DriveApp.getFolderById(id); } catch (e) {} }
  const f = DriveApp.getFolderById(PASTA_MAE).createFolder(NOME_PASTA);
  p.setProperty('PASTA_ID', f.getId());
  return f;
}

function pastaEnvio_(envio) {
  const raiz = pastaRaiz_();
  const it = raiz.getFoldersByName('envio-' + envio);
  return it.hasNext() ? it.next() : raiz.createFolder('envio-' + envio);
}

function arquivo_(d) {
  const envio = idEnvio_(d.envio);
  const campo = String(d.campo || '');
  if (CAMPOS.indexOf(campo) < 0) return { ok: false, erro: 'Campo inválido.' };
  const mime = String(d.mime || 'application/octet-stream');
  if (!/^(image\/|application\/pdf|application\/msword|application\/vnd\.openxmlformats-officedocument\.wordprocessingml|application\/vnd\.oasis\.opendocument\.text|text\/plain)/.test(mime))
    return { ok: false, erro: 'Tipo de arquivo não aceito. Mande foto, PDF ou Word.' };
  const bytes = Utilities.base64Decode(String(d.b64 || ''));
  if (!bytes.length) return { ok: false, erro: 'Arquivo vazio.' };
  if (bytes.length > MAX_BYTES) return { ok: false, erro: 'Arquivo grande demais (máx. 35 MB).' };
  const lock = LockService.getScriptLock(); lock.waitLock(20000);
  let pasta;
  try {
    pasta = pastaEnvio_(envio);
    let n = 0; const it = pasta.getFiles(); while (it.hasNext()) { it.next(); n++; }
    if (n >= MAX_ARQ) return { ok: false, erro: 'Limite de arquivos deste envio atingido.' };
  } finally { lock.releaseLock(); }
  const nome = campo + '_' + limpa_(d.nome, 120).replace(/[\\/]/g, '-');
  const arq = pasta.createFile(Utilities.newBlob(bytes, mime, nome));
  arq.setDescription(campo);
  return { ok: true, id: arq.getId() };
}

function finalizar_(d) {
  const envio = idEnvio_(d.envio);
  const nome = limpa_(d.nome, 150), insta = limpa_(d.insta, 80), concurso = limpa_(d.concurso, 200), banca = limpa_(d.banca, 80);
  if (!nome || !insta || !concurso || !banca) return { ok: false, erro: 'Preencha nome, @ do Instagram, concurso e banca.' };
  if (!d.autoriza) return { ok: false, erro: 'Marque a autorização de uso dos documentos.' };
  // Endereço obrigatório (Samuel, 14/12/2026). Só a página nova manda endv; a versão em cache antiga continua passando.
  let endereco = '';
  if (d.endv) {
    const cep = String(d.cep || '').replace(/\D/g, ''), log = limpa_(d.logradouro, 200), comp = limpa_(d.complemento, 120),
      bai = limpa_(d.bairro, 120), cid = limpa_(d.cidade, 120), uf = limpa_(d.uf, 2).toUpperCase();
    if (cep.length !== 8 || !log || !bai || !cid || !/^[A-Z]{2}$/.test(uf))
      return { ok: false, erro: 'Preencha o endereço completo: CEP, rua com número, bairro, cidade e UF.' };
    endereco = log + (comp ? ' — ' + comp : '') + ' · ' + bai + ' · ' + cid + '/' + uf + ' · CEP ' + cep.slice(0, 5) + '-' + cep.slice(5);
  }
  if (CacheService.getScriptCache().get('fim_' + envio)) return { ok: true, repetido: true };
  const pasta = pastaEnvio_(envio);
  const porCampo = {}; CAMPOS.forEach(c => porCampo[c] = []);
  const it = pasta.getFiles(); const arqs = [];
  while (it.hasNext()) arqs.push(it.next());
  arqs.sort((a, b) => a.getDateCreated() - b.getDateCreated());
  arqs.forEach(f => { const c = f.getDescription(); if (porCampo[c]) porCampo[c].push('https://drive.google.com/open?id=' + f.getId()); });
  if (!porCampo.prova.length) return { ok: false, erro: 'Falta a prova escrita (foto ou PDF da sua redação/resposta).' };

  const lock = LockService.getScriptLock(); lock.waitLock(30000);
  try {
    const cache = CacheService.getScriptCache();
    if (cache.get('fim_' + envio)) return { ok: true, repetido: true };
    const aba = abaEnvios_();
    const agora = new Date();
    aba.appendRow([agora, nome, insta, concurso, banca,
      porCampo.prova.join(', '), porCampo.espelho.join(', '), porCampo.padrao.join(', '), porCampo.enunciado.join(', '),
      limpa_(d.opiniao, 5000), limpa_(d.obs, 5000), AUTORIZA, porCampo.transcricao.join(', '), limpa_(d.contato, 150), pasta.getUrl(), endereco]);
    const lin = aba.getLastRow();
    aba.getRange(lin, 1).setNumberFormat('dd/MM/yyyy HH:mm:ss');
    pasta.setName(Utilities.formatDate(agora, 'America/Sao_Paulo', 'yyyy-MM-dd HH.mm') + ' · ' + nome);
    cache.put('fim_' + envio, '1', 21600);
  } finally { lock.releaseLock(); }
  return { ok: true };
}

function abaEnvios_() {
  const ss = SpreadsheetApp.openById(SHEET_ID);
  let aba = ss.getSheetByName(ABA);
  if (!aba) {
    aba = ss.insertSheet(ABA);
    aba.getRange(1, 1, 1, CAB.length).setValues([CAB]).setFontWeight('bold');
    aba.setFrozenRows(1);
  }
  if (!aba.getRange(1, CAB.length).getValue()) aba.getRange(1, CAB.length).setValue(CAB[CAB.length - 1]).setFontWeight('bold');
  return aba;
}

// Rodar uma vez no editor: cria a pasta e a aba e confere o acesso.
function configurar() {
  const p = pastaRaiz_();
  const a = abaEnvios_();
  console.log('Pasta: ' + p.getUrl() + ' · Aba: ' + a.getName());
}
