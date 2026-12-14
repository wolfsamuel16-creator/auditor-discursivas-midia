// ===== Envios pelo SITE (auditordiscursivas.com.br/enviar) -> rotina imediata (API) — Central de Marketing, 14/12/2026 =====
// Arquivo do projeto "Formulário de recurso → rotina imediata" (conta wolfsamuel16).
// O site grava na aba "Envios do site" (pelo script "Envio de recursos pelo site", conta gerencial@).
// Gravação por script não aciona o gatilho de formulário; por isso esta função roda a cada minuto,
// pega as linhas novas e chama a mesma onEnvioPlanilha (corporativo.gs): aviso 📥 no Telegram + disparo da rotina.
const SITE_PLANILHA = '1csLvyiXlHtxAJ6srTVo6X_aSJ2yrTJjHUDtZcdu4FL4';
const SITE_ABA = 'Envios do site';

function verificarEnviosSite() {
  const trava = LockService.getScriptLock();
  if (!trava.tryLock(5000)) return;
  try {
    const aba = SpreadsheetApp.openById(SITE_PLANILHA).getSheetByName(SITE_ABA);
    if (!aba) return;
    const props = PropertiesService.getScriptProperties();
    const ult = Number(props.getProperty('SITE_ULTIMA_LINHA') || 1);
    const n = aba.getLastRow();
    for (let r = ult + 1; r <= n; r++) {
      if (!aba.getRange(r, 1).getValue()) continue;
      props.setProperty('SITE_ULTIMA_LINHA', String(r));
      try { onEnvioPlanilha({ range: aba.getRange(r, 1) }); } catch (err) { console.error('linha ' + r + ': ' + err); }
    }
  } finally {
    trava.releaseLock();
  }
}

// Rodar uma vez: cria o gatilho de 1 em 1 minuto e marca as linhas que já existem como vistas.
function instalarSite() {
  ScriptApp.getProjectTriggers().filter(t => t.getHandlerFunction() === 'verificarEnviosSite').forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger('verificarEnviosSite').timeBased().everyMinutes(1).create();
  const aba = SpreadsheetApp.openById(SITE_PLANILHA).getSheetByName(SITE_ABA);
  PropertiesService.getScriptProperties().setProperty('SITE_ULTIMA_LINHA', String(aba ? Math.max(1, aba.getLastRow()) : 1));
  console.log('Gatilho verificarEnviosSite instalado.');
}
