// ia-meta — Instagram (app próprio na Meta) → Claude
// Auditor Discursivas (@auditor_discursivas). Versão 1 (02/11/2026).
//
// Bindings / variáveis (Cloudflare → Worker ia-meta → Settings):
//   CONVERSAS     KV ia-direct-conversas (o mesmo do ia-direct: chave "prompt", contextos, pausas)
//   META_VERIFY   texto combinado com a Meta na verificação do webhook (variável comum)
//   IG_APP_SECRET segredo do app na Meta (SECRET — só o Samuel cola)
//   (token: obtido pelo próprio servidor no login /conectar e guardado no KV "meta:auth")
//   ANTHROPIC_API_KEY  chave da Anthropic (SECRET — só o Samuel cola; só precisa no modo "responder")
//   NTFY_TOKEN    token do ntfy.sh (SECRET, tk_...) — a cota diária passa a ser da conta, não do IP compartilhado da Cloudflare
//   TG_TOKEN      token do bot do Telegram (SECRET) — aviso "falar com Samuel" no celular (TG_CHAT opcional)
//   MODO          "ouvir" (padrão: só registra e pausa) | "teste" (responde SÓ a quem está em PERMITIDOS) | "responder" (todos)
//   PERMITIDOS    @ (ou id) liberados no modo "teste", separados por vírgula (vazio = ninguém); o @ é conferido na Meta
//   CEREBRO       service binding → Worker ia-pausa (POST /ia): mesmo texto-base, preços e links do atendimento atual
//   MODO_COMENTARIOS "sombra" (padrão: registra o que faria) | "responder" (resposta pública + aula no direct)
//   MODELO        opcional (padrão claude-opus-5-5)
//   NTFY_TOPICO   tópico do aviso no celular
//
// Rotas: GET / (status) · GET /meta (verificação) · POST /meta (eventos) ·
//        GET /privacidade · GET /exclusao-dados · GET /log?k=<META_VERIFY> (últimos eventos, sem conteúdo)
//        GET|POST /aviso?k=<META_VERIFY>&u=&m=&o= (webhook do InfluenciMax → Telegram)
//        GET /conectar (Samuel faz login na Meta) → GET /retorno (troca o código pelo token, acha Página e Instagram, assina webhooks)
//        GET /app (painel em inglês para o App Review: login Meta, Pages, Webhooks, Comments, Messages, Engagement)
//        v5.6: o painel usa token PRÓPRIO da sessão (KV app:sess:*); NÃO mexe em meta:auth (token do robô).

import { painel, painelLogin, painelPagina, guardarEvento, setDeps } from "./painel.js";

const VERSAO = "ia-meta v5.10 (30/12/2026)";
const GRAPH = "https://graph.facebook.com/v24.0";
const APP_ID = "2312368952948712";      // app "Auditor Discursivas IA" na Meta
const CONFIG_ID = "1433066778420394";   // configuração "Pagina + Instagram (usuario)" (token de usuário → token da Página)
// (a 1313923144139531, "API do Instagram (login unificado)", deu token de sistema sem a conta — não usar)
const NEGOCIO = "1530179278566154";     // portfólio "Samuel Wolf | Recursos Profissionais"
const IG_CONHECIDO = "17841472070663168"; // @auditor_discursivas (Configurações do negócio → Contas do Instagram)
const PAUSA_SEG = 60 * 60;             // v5.8: 1 h (regra do Samuel de 29/11/2026)
const ESPERA_MS = 3000;                // junta mensagens mandadas em sequência
const LOG_MAX = 80;

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, "") || "/";

    setDeps({ registrar, assinarPagina });
    if (p === "/app" || p.startsWith("/app/")) return painel(req, url, p, env);
    if (req.method === "GET" && p === "/" && (req.headers.get("accept") || "").includes("text/html")) return Response.redirect(url.origin + "/app", 302);
    if (req.method === "GET" && (p === "/" || p === "/status")) {
      const auth = await env.CONVERSAS.get("meta:auth", "json");
      return json({ versao: VERSAO, modo: env.MODO || "ouvir", permitidos: permitidos(env).length, cerebro: !!env.CEREBRO, segredo_app: !!env.IG_APP_SECRET, conectado: !!(auth && auth.page_token), instagram: auth?.ig_username || null, pagina: auth?.page_name || null, assinatura: auth?.assinatura || null, conectado_em: auth?.em || null, chave_anthropic: !!env.ANTHROPIC_API_KEY });
    }
    if (req.method === "GET" && p === "/conectar") {
      if (!env.IG_APP_SECRET) return html(pagina("Falta um passo", "Antes de conectar, cole o <b>IG_APP_SECRET</b> no Cloudflare (Workers → ia-meta → Settings → Variables and Secrets, tipo Secret)."));
      const state = crypto.randomUUID();
      await env.CONVERSAS.put("meta:state:" + state, "1", { expirationTtl: 900 });
      const u = new URL("https://www.facebook.com/v24.0/dialog/oauth");
      u.searchParams.set("client_id", APP_ID); u.searchParams.set("config_id", CONFIG_ID);
      u.searchParams.set("redirect_uri", url.origin + "/retorno"); u.searchParams.set("response_type", "code");
      u.searchParams.set("override_default_response_type", "true"); u.searchParams.set("state", state);
      return Response.redirect(u.toString(), 302);
    }
    if (req.method === "GET" && p === "/diagnostico") {
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const auth = await env.CONVERSAS.get("meta:auth", "json");
      if (!auth?.user_token) return json({ erro: "sem token: abra /conectar" });
      return json(await configurarInstagram(auth.user_token, env, auth));
    }
    if (req.method === "GET" && p === "/consulta") {
      // Consulta de leitura na Graph API com o token guardado (diagnóstico; o token nunca é devolvido).
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const auth = await env.CONVERSAS.get("meta:auth", "json");
      const q = url.searchParams.get("q") || "me";
      const r = await fetch(`${GRAPH}/${q}`, { headers: { authorization: "Bearer " + auth.user_token } });
      return new Response(await r.text(), { status: r.status, headers: { "content-type": "application/json" } });
    }
    if (req.method === "GET" && p === "/assinar") {
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const auth = await env.CONVERSAS.get("meta:auth", "json");
      if (!auth?.page_id) return json({ erro: "sem Página: abra /conectar" });
      auth.assinatura = await assinarPagina(auth.page_id, auth.page_token);
      await env.CONVERSAS.put("meta:auth", JSON.stringify(auth));
      const atual = await (await fetch(`${GRAPH}/${auth.page_id}/subscribed_apps`, { headers: { authorization: "Bearer " + auth.page_token } })).json();
      return json({ assinatura: auth.assinatura, apps_assinados: (atual.data || []).map(a => ({ app: a.name, id: a.id, campos: a.subscribed_fields })), erro: atual.error?.message });
    }
    if (req.method === "GET" && p === "/token-pagina") {
      // v5.9: troca o token guardado pelo token da PÁGINA (não expira). Nunca devolve token. ?u=<igsid> testa a leitura do @.
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      return json(await usarTokenDaPagina(env, url.searchParams.get("u")));
    }
    if (req.method === "GET" && p === "/retorno") {
      const r = await conectar(url, env);
      return r instanceof Response ? r : html(r);
    }
    if (req.method === "GET" && p === "/meta") {
      const mode = url.searchParams.get("hub.mode");
      const tok = url.searchParams.get("hub.verify_token");
      const ch = url.searchParams.get("hub.challenge");
      if (mode === "subscribe" && ((env.META_VERIFY && tok === env.META_VERIFY) || (env.META_VERIFY_IG && tok === env.META_VERIFY_IG))) return new Response(ch || "", { status: 200 });
      return new Response("forbidden", { status: 403 });
    }
    if (req.method === "POST" && p === "/meta") {
      const raw = await req.text();
      if (env.IG_APP_SECRET) {
        const sig = req.headers.get("x-hub-signature-256");
        // v5.7: webhooks do login pelo Instagram podem vir assinados com a chave secreta do app do Instagram (IG_APP_SECRET_IG).
        const ok = (await assinaturaOk(raw, sig, env.IG_APP_SECRET)) || (env.IG_APP_SECRET_IG ? await assinaturaOk(raw, sig, env.IG_APP_SECRET_IG) : false);
        if (!ok) { ctx.waitUntil(registrar(env, { t: agora(), tipo: "assinatura_invalida" })); return new Response("bad signature", { status: 401 }); }
      }
      let body; try { body = JSON.parse(raw); } catch { return new Response("bad json", { status: 400 }); }
      // v5.7: resumo de cada POST recebido (diagnóstico das DMs) — KV app:brutos, últimos 30.
      ctx.waitUntil((async () => { try {
        const resumo = { t: agora(), obj: body.object, itens: (body.entry || []).map(e => ({ id: e.id, msg: (e.messaging || []).length, stb: (e.standby || []).length, ch: (e.changes || []).map(c => c.field) })) };
        const l = (await env.CONVERSAS.get("app:brutos", "json")) || []; l.unshift(resumo);
        await env.CONVERSAS.put("app:brutos", JSON.stringify(l.slice(0, 30)), { expirationTtl: 7 * 86400 });
      } catch (e) {} })());
      ctx.waitUntil(processar(body, env, !env.IG_APP_SECRET).catch(e => registrar(env, { t: agora(), tipo: "erro", erro: String(e).slice(0, 200) })));
      return new Response("EVENT_RECEIVED", { status: 200 });
    }
    if (req.method === "GET" && p === "/privacidade") return html(PAG_PRIVACIDADE);
    if (req.method === "GET" && p === "/exclusao-dados") return html(PAG_EXCLUSAO);
    if (req.method === "POST" && p === "/exclusao-dados") {
      // Callback de exclusão de dados da Meta: confirma e devolve código de acompanhamento.
      const cod = crypto.randomUUID();
      return json({ url: `${url.origin}/exclusao-dados?codigo=${cod}`, confirmation_code: cod });
    }
    if (p === "/aviso") {
      // Webhook do InfluenciMax (bloco "Enviar Webhook" depois do encaminhamento para "Aguardando"):
      // manda o aviso no Telegram do Samuel. Aceita GET (?u=&m=&o=) ou POST (JSON/form). k = META_VERIFY.
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      let corpo = {};
      if (req.method === "POST") {
        const raw = await req.text().catch(() => "");
        try { corpo = JSON.parse(raw); } catch { try { corpo = Object.fromEntries(new URLSearchParams(raw)); } catch { corpo = {}; } }
      }
      const achar = (...ch) => { for (const c of ch) { const v = url.searchParams.get(c) ?? buscar(corpo, c); if (v != null && String(v).trim() && !/^\{\{.*\}\}$/.test(String(v).trim())) return String(v).trim(); } return ""; };
      const user = achar("u", "username", "instagram_username", "ig_username", "user").replace(/^@/, "");
      const nome = achar("n", "name", "nome", "first_name", "full_name");
      const msg = achar("m", "message", "mensagem", "last_message", "text");
      const origem = achar("o", "origem", "automacao", "automation", "automation_name");
      const chave = "aviso:" + (user || nome || "anon");
      if (user || nome) {
        if (await env.CONVERSAS.get(chave)) return json({ ok: true, repetido: true });
        await env.CONVERSAS.put(chave, "1", { expirationTtl: 600 });
      }
      const texto = "🔔 Aluno passado para você no InfluenciMax" + (user ? " — @" + user : "") + (nome ? " (" + nome + ")" : "") + "."
        + (origem ? "\nAutomação: " + origem : "") + (msg ? "\nÚltima mensagem: " + msg.slice(0, 300) : "")
        + "\nResponda pelo direct do @auditor_discursivas" + (user ? ": https://ig.me/m/" + user : ".")
        + "\nFila: https://app.influencimax.com/app/?page=atendimento";
      const st = await telegramTexto(env, texto);
      await registrar(env, { t: agora(), tipo: "aviso_influencimax", user: user || undefined, status: st, campos: Object.keys(corpo).slice(0, 20) });
      return json({ ok: st === 200, telegram: st });
    }
    if (req.method === "GET" && p === "/log") {
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const log = (await env.CONVERSAS.get("meta:log", "json")) || [];
      return json(log);
    }
    return new Response("not found", { status: 404 });
  },
  // Cron (a cada 5 min): fim da pausa de 1 h → lê a conversa e responde o que ficou pendente.
  async scheduled(ev, env, ctx) { ctx.waitUntil(retomarPausadas(env)); },
};

// ---------- eventos ----------
async function processar(body, env, semSegredo) {
  if (body.object !== "instagram") {
    for (const entry of body.entry || []) for (const ch of entry.changes || []) await guardarEvento(env, { campo: body.object + ":" + ch.field, conta: String(entry.id || ""), de: ch.value?.from?.id || null, user: ch.value?.from?.name || null, texto: ch.value?.message || ch.value?.verb || "", media: ch.value?.post_id || null });
    await registrar(env, { t: agora(), tipo: "objeto_" + body.object }); return;
  }
  for (const entry of body.entry || []) {
    const contaId = String(entry.id || "");
    for (const ev of entry.messaging || []) await eventoMensagem(ev, contaId, env, semSegredo);
    for (const ev of entry.standby || []) await eventoMensagem({ ...ev, _standby: true }, contaId, env, semSegredo);
    for (const ch of entry.changes || []) {
      if (ch.field === "comments" && ch.value?.id) await eventoComentario(ch.value, env, semSegredo);
      else { await guardarEvento(env, { campo: ch.field, conta: contaId, de: ch.value?.from?.id || null, user: ch.value?.from?.username || null, texto: ch.value?.text || "", media: ch.value?.media?.id || null }); }
      if (!(ch.field === "comments" && ch.value?.id)) await registrar(env, { t: agora(), tipo: "change_" + ch.field, de: ch.value?.from?.id || null, media: ch.value?.media?.id || null, len: (ch.value?.text || "").length, sem_segredo: semSegredo || undefined });
    }
  }
}

async function eventoMensagem(ev, contaId, env, semSegredo) {
  const m = ev.message || {};
  const sender = String(ev.sender?.id || ""), recipient = String(ev.recipient?.id || "");
  const base = { t: agora(), conta: contaId, de: sender, para: recipient, standby: ev._standby || undefined, sem_segredo: semSegredo || undefined };

  if (ev.read || ev.reaction || ev.postback || ev.referral) {
    await registrar(env, { ...base, tipo: ev.read ? "lida" : ev.reaction ? "reacao" : ev.postback ? "postback" : "referral" });
    return;
  }

  // v5.8: mensagem apagada não é resposta do Samuel nem mensagem nova.
  if (m.is_deleted) { await registrar(env, { ...base, tipo: "apagada", eco: !!m.is_echo }); return; }

  if (m.is_echo) {
    // Mensagem que SAIU do @auditor_discursivas. Pode ser: o Samuel (app do Instagram), o próprio ia-meta ou outro app (InfluenciMax).
    const aluno = recipient;
    // v5.10: reconhece pelo TEXTO, gravado antes do envio. Ler "enviado:<mid>" antes de ele existir deixava o "não existe" em cache no KV e a IA se pausava sozinha.
    const nossa = m.text ? await env.CONVERSAS.get(await chaveSaida(aluno, m.text)) : null;
    await guardarEvento(env, { campo: "messages (echo)", conta: contaId, de: contaId, para: recipient, texto: m.text || "", mid: m.mid || null });
    const info = { ...base, tipo: "eco", mid: m.mid ? m.mid.slice(-12) : null, nossa: !!nossa, app_id: m.app_id ?? ev.app_id ?? null, chaves: Object.keys(m).join(","), len: (m.text || "").length, self: m.is_self || undefined };
    if (nossa || m.is_self) { await registrar(env, info); return; }
    // Espera curta: o eco pode chegar antes de o envio ser gravado.
    await dormir(4000);
    if (m.mid && await env.CONVERSAS.get("enviado:" + m.mid)) { info.nossa = true; await registrar(env, info); return; }
    const humano = await ehHumano(m, env);
    info.humano = humano;
    if (humano) {
      await env.CONVERSAS.put("pausa:" + aluno, JSON.stringify({ desde: agora(), motivo: "samuel" }), { expirationTtl: PAUSA_SEG });
      const user = await usernameDe(aluno, env);
      if (user) await env.CONVERSAS.put("pausa-user:" + user.toLowerCase(), JSON.stringify({ desde: agora(), motivo: "samuel" }), { expirationTtl: PAUSA_SEG });
      if (await podeResponder(aluno, env)) await env.CONVERSAS.put("retomar:" + aluno, JSON.stringify({ em: Date.now() + PAUSA_SEG * 1000 }), { expirationTtl: 6 * 3600 });
      info.pausou = true;
    }
    await registrar(env, info);
    return;
  }

  if (sender && sender !== contaId) {
    const pausa = await env.CONVERSAS.get("pausa:" + sender);
    await guardarEvento(env, { campo: "messages", conta: contaId, de: sender, user: await usernameDe(sender, env).catch(() => null), texto: m.text || (m.attachments ? "[" + m.attachments.map(a => a.type).join(",") + "]" : ""), mid: m.mid || null });
    const info = { ...base, tipo: "msg_aluno", len: (m.text || "").length, anexo: m.attachments ? m.attachments.map(a => a.type).join(",") : undefined, story: m.reply_to?.story ? true : undefined, pausada: !!pausa };
    await registrar(env, info);
    if (ev._standby || !(await podeResponder(sender, env))) return;
    if (pausa) { await env.CONVERSAS.put("pendente:" + sender, "1", { expirationTtl: 6 * 3600 }); return; }
    await responder(sender, m, env);
  }
}

// Eco de quem? Regra configurável na chave KV "meta:apps_automacao" (lista de app_id que NÃO são o Samuel, ex.: InfluenciMax).
// Sem app_id no eco = mensagem digitada no app do Instagram = Samuel.
async function ehHumano(m, env) {
  const appId = m.app_id ?? null;
  if (appId == null) return true;
  const lista = (await env.CONVERSAS.get("meta:apps_automacao", "json")) || [];
  return !lista.map(String).includes(String(appId));
}

// ---------- comentários ----------
// Campanhas no KV "meta:campanhas": [{ id, nome, palavras: [...], aula, publica, direct }]
const norm = t => String(t || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toUpperCase();
function acharCampanha(texto, campanhas) {
  const t = " " + norm(texto).replace(/[^A-Z0-9-]+/g, " ") + " ";
  for (const c of campanhas) for (const w of c.palavras || []) {
    const k = norm(w).replace(/[^A-Z0-9-]+/g, " ").trim();
    if (k && t.includes(" " + k + " ")) return c;
  }
  return null;
}
async function eventoComentario(v, env, semSegredo) {
  const auth = await env.CONVERSAS.get("meta:auth", "json");
  const autor = v.from?.id, user = v.from?.username || null;
  await guardarEvento(env, { campo: "comments", de: autor || null, user, texto: v.text || "", media: v.media?.id || null, comentario: v.id || null });
  if (auth?.ig_id && autor === auth.ig_id) { await registrar(env, { t: agora(), tipo: "comentario_proprio", media: v.media?.id || null }); return; }
  const campanhas = (await env.CONVERSAS.get("meta:campanhas", "json")) || [];
  const c = acharCampanha(v.text, campanhas);
  const modo = env.MODO_COMENTARIOS || "sombra";
  const info = { t: agora(), tipo: "comentario", user, media: v.media?.id || null, len: (v.text || "").length, campanha: c?.id || null, modo, sem_segredo: semSegredo || undefined };
  if (!c) { info.faria = "nada (sem palavra-chave)"; await registrar(env, info); return; }
  info.faria = "resposta pública + aula " + c.id + " no direct";
  if (modo === "responder" && auth?.page_token) {
    // ainda não usar sem aprovação da Meta (resposta privada exige acesso avançado às mensagens)
    const pub = await fetch(`${GRAPH}/${v.id}/replies`, { method: "POST", headers: { authorization: "Bearer " + auth.page_token, "content-type": "application/json" }, body: JSON.stringify({ message: c.publica || "Te mandei no direct! 📩" }) });
    const priv = await fetch(`${GRAPH}/${auth.ig_id}/messages`, { method: "POST", headers: { authorization: "Bearer " + auth.page_token, "content-type": "application/json" }, body: JSON.stringify({ recipient: { comment_id: v.id }, message: { text: (c.direct || "Aqui está a sua aula gratuita:") + "\n" + c.aula } }) });
    info.resultado = `publica ${pub.status} · direct ${priv.status}`;
  }
  await registrar(env, info);
}

// ---------- quem pode receber resposta ----------
const permitidos = env => String(env.PERMITIDOS || "").split(",").map(x => x.trim().replace(/^@/, "").toLowerCase()).filter(Boolean);
async function podeResponder(id, env) {
  const modo = env.MODO || "ouvir";
  if (modo === "responder") return true;
  if (modo !== "teste") return false;
  const l = permitidos(env);
  if (!l.length) return false;
  if (l.includes(String(id))) return true;
  const u = await usernameDe(id, env).catch(() => null);
  return !!u && l.includes(u.toLowerCase());
}

// ---------- resposta (cérebro = ia-pausa → ia-direct, o mesmo do atendimento atual) ----------
const TRIAGEM = "[CONTEXTO AUTOMÁTICO: TRIAGEM INTERNA. A sua resposta agora NÃO vai para a pessoa; é lida por um sistema. Ela mandou uma mensagem sem texto. Olhe no histórico o que chegou dela desde a última resposta nossa e responda com UMA palavra só, sem mais nada. SILENCIO: se o que chegou é apenas vídeo, reel ou post compartilhado que não é do perfil @auditor_discursivas e não trata de concurso, discursiva, redação ou recurso, ou cujo conteúdo não dá para saber. RESPONDER: se há foto, áudio, arquivo, post nosso, post sobre concurso ou alguma pergunta escrita dela ainda sem resposta.] Mensagem da pessoa: (sem texto)";
const RETOMADA = "[CONTEXTO AUTOMÁTICO: RETOMADA APÓS PAUSA. O Samuel (ou a Central, a pedido dele) conversou com esta pessoa e a IA ficou pausada por 1 hora. Leia o histórico com atenção. Se a pessoa deixou alguma pergunta ou pedido sem resposta, responda agora: com continuidade, sem se apresentar de novo, sem repetir o que o Samuel já disse e sem contrariar nada do que ele combinou. Se for algo que você não sabe, diga que o Samuel responde pessoalmente. Se não houver nada pendente, responda exatamente: SEM_PENDENCIA] (sem mensagem nova da pessoa)";

async function perguntar(username, mensagem, env) {
  if (!env.CEREBRO) return { st: 0 };
  try {
    const r = await env.CEREBRO.fetch("https://ia-pausa/ia", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ username, nome: username, mensagem, contexto: "porta" }) });
    const d = await r.json().catch(() => ({}));
    return { st: r.status, texto: String(d.resposta || "").trim(), humano: r.status === 409 && !!d.humano, pacote: d.pacote_liberado === "sim" };
  } catch (e) { return { st: -1, erro: String(e).slice(0, 150) }; }
}

async function responder(alunoId, m, env) {
  const t0 = Date.now(), marca = m.mid || String(t0);
  await env.CONVERSAS.put("ultima:" + alunoId, marca, { expirationTtl: 3600 }).catch(() => {});
  await dormir(ESPERA_MS);
  const superada = async () => { const u = await env.CONVERSAS.get("ultima:" + alunoId); return !!u && u !== marca; };
  if (await superada()) return;                         // chegou outra mensagem: a execução dela responde por todas
  const username = await usernameDe(alunoId, env).catch(() => null);
  const info = { t: agora(), tipo: "resposta", para: alunoId };
  if (!username) { await registrar(env, { ...info, fim: "sem_username" }); await falhou(alunoId, env, "não achei o @"); return; }
  const story = m.reply_to?.story ? "[respondeu a um story do perfil] " : "";
  if (!m.text) {
    const tri = await perguntar(username, TRIAGEM, env);
    if (tri.st === 200 && /SILENCIO/i.test(tri.texto)) { await registrar(env, { ...info, fim: "silencio" }); return; }
  }
  const r = await perguntar(username, story + (m.text || ""), env);
  info.status = r.st; info.ms = Date.now() - t0;
  // Outra mensagem ou pausa pode ter entrado enquanto o Claude pensava.
  if (await superada()) { await registrar(env, { ...info, fim: "superada" }); return; }
  if (await env.CONVERSAS.get("pausa:" + alunoId)) { await env.CONVERSAS.put("pendente:" + alunoId, "1", { expirationTtl: 6 * 3600 }); await registrar(env, { ...info, fim: "pausada" }); return; }
  if (r.st === 423) { await registrar(env, { ...info, fim: "pausada_ia_pausa" }); return; }
  if (r.humano) { await registrar(env, { ...info, fim: "humano" }); return passarParaSamuel(alunoId, env); }
  if (r.st !== 200 || !r.texto) { await registrar(env, { ...info, fim: "falha", erro: r.erro }); await falhou(alunoId, env, "o servidor devolveu " + r.st); return; }
  let ok = true;
  for (const parte of partes(r.texto, 990)) if (!(await enviar(alunoId, parte, env))) { ok = false; break; }
  if (r.pacote) await telegramTexto(env, "📦 Pacote liberado para @" + username + ", mas o arquivo não sai por este servidor. Mande pelo direct.");
  await registrar(env, { ...info, fim: ok ? "enviada" : "erro_envio", len: r.texto.length });
  if (!ok) await falhou(alunoId, env, "a Meta recusou o envio");
}

// Falha: não manda texto ao aluno; avisa o Samuel no Telegram.
async function falhou(alunoId, env, motivo) {
  const u = await usernameDe(alunoId, env).catch(() => null);
  await telegramTexto(env, "⚠️ A IA (servidor da Meta) não conseguiu responder" + (u ? " @" + u + ": https://ig.me/m/" + u : " um aluno") + ".\nMotivo: " + motivo + ".");
}

async function passarParaSamuel(alunoId, env) {
  await enviar(alunoId, "Combinado! 🙌 Já avisei o Samuel, e ele te responde pessoalmente aqui no direct assim que puder.", env);
  await env.CONVERSAS.put("pausa:" + alunoId, JSON.stringify({ desde: agora(), motivo: "pediu_samuel" }), { expirationTtl: PAUSA_SEG });
  await env.CONVERSAS.put("retomar:" + alunoId, JSON.stringify({ em: Date.now() + PAUSA_SEG * 1000 }), { expirationTtl: 6 * 3600 });
  await avisarSamuel(env, alunoId);
}

// Fim da pausa: só responde se a pessoa escreveu durante a pausa ("pendente:").
async function retomarPausadas(env) {
  const l = await env.CONVERSAS.list({ prefix: "retomar:" });
  for (const k of l.keys) {
    const id = k.name.slice("retomar:".length);
    const d = await env.CONVERSAS.get(k.name, "json");
    if (!d || d.em > Date.now()) continue;
    if (await env.CONVERSAS.get("pausa:" + id)) continue;
    const pend = await env.CONVERSAS.get("pendente:" + id);
    await env.CONVERSAS.delete(k.name); await env.CONVERSAS.delete("pendente:" + id);
    if (!pend || !(await podeResponder(id, env))) continue;
    const username = await usernameDe(id, env).catch(() => null);
    if (!username) continue;
    const r = await perguntar(username, RETOMADA, env);
    const vai = r.st === 200 && r.texto && !/SEM_PENDENCIA/.test(r.texto) && !(await env.CONVERSAS.get("pausa:" + id));
    if (vai) for (const parte of partes(r.texto, 990)) if (!(await enviar(id, parte, env))) break;
    await registrar(env, { t: agora(), tipo: "retomada", para: id, status: r.st, fim: vai ? "enviada" : "nada" });
  }
}

// Aviso no celular (ntfy). Registra o status no log; se o envio JSON falhar, tenta o formato simples.
async function avisarSamuel(env, alunoId) {
  await avisarTelegram(env, alunoId);
  if (!env.NTFY_TOPICO) return;
  let st1 = 0, st2 = 0, erro = null;
  try {
    const r = await fetch("https://ntfy.sh/", { method: "POST", headers: { "content-type": "application/json", "user-agent": "ia-meta-auditor/1.0", ...(env.NTFY_TOKEN ? { authorization: "Bearer " + env.NTFY_TOKEN } : {}) }, body: JSON.stringify({ topic: env.NTFY_TOPICO, title: "Aluno quer falar com voce", message: "Abra o direct do @auditor_discursivas.", priority: 5 }) });
    st1 = r.status;
    const b1 = await r.text().catch(() => "");
    console.log("ntfy json", st1, b1.slice(0, 300));
    if (!r.ok) {
      const r2 = await fetch("https://ntfy.sh/" + env.NTFY_TOPICO, { method: "POST", headers: { "Title": "Aluno quer falar com voce", "Priority": "5", "user-agent": "ia-meta-auditor/1.0", ...(env.NTFY_TOKEN ? { authorization: "Bearer " + env.NTFY_TOKEN } : {}) }, body: "Abra o direct do @auditor_discursivas." });
      st2 = r2.status;
      console.log("ntfy simples", st2, (await r2.text().catch(() => "")).slice(0, 300));
    }
  } catch (e) { erro = String(e).slice(0, 150); console.log("ntfy erro", erro); }
  await env.CONVERSAS.put("meta:ultimo_aviso", JSON.stringify({ t: agora(), para: alunoId, status: st1, status2: st2, erro }));
  await registrar(env, { t: agora(), tipo: "aviso_ntfy", para: alunoId, status: st1, status2: st2 || undefined, erro: erro || undefined });
}

// Aviso pelo Telegram (bot do Samuel). TG_TOKEN = token do @BotFather (SECRET). O chat é descoberto
// sozinho na 1ª vez (o Samuel manda /start ao bot) e guardado em meta:tg_chat; TG_CHAT força um chat fixo.
async function avisarTelegram(env, alunoId) {
  if (!env.TG_TOKEN) return;
  const base = "https://api.telegram.org/bot" + env.TG_TOKEN;
  let chat = env.TG_CHAT || (await env.CONVERSAS.get("meta:tg_chat"));
  let st = 0, erro = null;
  try {
    if (!chat) {
      const u = await (await fetch(base + "/getUpdates")).json();
      const ult = (u.result || []).reverse().find(x => x.message && x.message.chat);
      if (ult) { chat = String(ult.message.chat.id); await env.CONVERSAS.put("meta:tg_chat", chat); }
    }
    if (chat) {
      const user = await usernameDe(alunoId, env).catch(() => null);
      const r = await fetch(base + "/sendMessage", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ chat_id: chat, text: "🔔 Aluno quer falar com você" + (user ? " (@" + user + ")" : "") + ".\nAbra o direct do @auditor_discursivas." }) });
      st = r.status;
      console.log("telegram", st, (await r.text().catch(() => "")).slice(0, 200));
    } else erro = "sem chat: mande /start ao bot";
  } catch (e) { erro = String(e).slice(0, 150); }
  await env.CONVERSAS.put("meta:ultimo_telegram", JSON.stringify({ t: agora(), para: alunoId, status: st, erro }));
}

// Texto livre no Telegram do Samuel (usado pela rota /aviso). Devolve o status HTTP (0 = sem token/chat).
async function telegramTexto(env, texto) {
  if (!env.TG_TOKEN) return 0;
  const base = "https://api.telegram.org/bot" + env.TG_TOKEN;
  const chat = env.TG_CHAT || (await env.CONVERSAS.get("meta:tg_chat"));
  if (!chat) return 0;
  try {
    const r = await fetch(base + "/sendMessage", { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ chat_id: chat, text: texto, disable_web_page_preview: true }) });
    console.log("telegram aviso", r.status, (await r.text().catch(() => "")).slice(0, 200));
    await env.CONVERSAS.put("meta:ultimo_telegram", JSON.stringify({ t: agora(), origem: "influencimax", status: r.status }));
    return r.status;
  } catch (e) { console.log("telegram aviso erro", String(e).slice(0, 150)); return -1; }
}

// Procura um campo (em qualquer nível) num objeto vindo de webhook.
function buscar(o, c, prof = 0) {
  if (!o || typeof o !== "object" || prof > 4) return null;
  if (o[c] != null && typeof o[c] !== "object") return o[c];
  for (const v of Object.values(o)) { const x = buscar(v, c, prof + 1); if (x != null) return x; }
  return null;
}

async function chaveSaida(alunoId, texto) {
  const limpo = String(texto).normalize("NFC").replace(/\s+/g, " ").trim();
  const h = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(limpo));
  return "saida:" + alunoId + ":" + [...new Uint8Array(h)].slice(0, 12).map(b => b.toString(16).padStart(2, "0")).join("");
}

async function enviar(alunoId, texto, env) {
  const auth = await env.CONVERSAS.get("meta:auth", "json");
  if (!auth?.page_token) return null;
  await env.CONVERSAS.put(await chaveSaida(alunoId, texto), "1", { expirationTtl: 3600 });
  const r = await fetch(auth.envio === "ig" ? `${GRAPH}/${auth.ig_id}/messages` : `${GRAPH}/me/messages`, {
    method: "POST",
    headers: { authorization: "Bearer " + auth.page_token, "content-type": "application/json" },
    body: JSON.stringify({ recipient: { id: alunoId }, message: { text: texto } }),
  });
  const d = await r.json().catch(() => ({}));
  if (d.message_id) await env.CONVERSAS.put("enviado:" + d.message_id, "1", { expirationTtl: 3 * 86400 });
  else await registrar(env, { t: agora(), tipo: "erro_envio", status: r.status, erro: JSON.stringify(d.error || {}).slice(0, 200) });
  return d.message_id || null;
}

async function usernameDe(id, env) {
  const k = "user:" + id;
  const c = await env.CONVERSAS.get(k);
  if (c) return c;
  const auth = await env.CONVERSAS.get("meta:auth", "json");
  if (!auth?.page_token) return null;
  const { username } = await buscarUsername(id, auth);
  if (username) { await env.CONVERSAS.put(k, username, { expirationTtl: 30 * 86400 }); return username; }
  return null;
}
// Perfil direto; se a Meta recusar, procura o @ nos participantes da conversa.
async function buscarUsername(id, auth) {
  const h = { headers: { authorization: "Bearer " + auth.page_token } };
  const erros = [];
  const d = await (await fetch(`${GRAPH}/${id}?fields=username`, h)).json().catch(() => ({}));
  if (d.username) return { username: d.username, via: "perfil" };
  erros.push("perfil: " + String(d.error?.message || "sem username").slice(0, 160));
  if (auth.page_id) {
    const c = await (await fetch(`${GRAPH}/${auth.page_id}/conversations?platform=instagram&user_id=${id}&fields=participants`, h)).json().catch(() => ({}));
    const p = (c.data || []).flatMap(x => x.participants?.data || []).find(x => String(x.id) === String(id));
    if (p?.username) return { username: p.username, via: "conversa", erros };
    erros.push("conversa: " + String(c.error?.message || "não achada").slice(0, 160));
  }
  console.log("username falhou", id, erros.join(" | "));
  return { username: null, erros };
}
async function usarTokenDaPagina(env, testar) {
  const auth = (await env.CONVERSAS.get("meta:auth", "json")) || {};
  const info = async t => { const d = (await (await fetch(`${GRAPH}/debug_token?input_token=${encodeURIComponent(t)}`, { headers: { authorization: `Bearer ${APP_ID}|${env.IG_APP_SECRET}` } })).json().catch(() => ({}))).data || {}; return { tipo: d.type || null, valido: !!d.is_valid, expira: d.expires_at ? new Date(d.expires_at * 1000).toISOString() : "nunca", dados_ate: d.data_access_expires_at ? new Date(d.data_access_expires_at * 1000).toISOString() : null, escopos: d.scopes || [] }; };
  const out = { antes: { envio: auth.envio || "pagina", page_id: auth.page_id || null, ...(auth.page_token ? await info(auth.page_token) : {}) }, usuario: auth.user_token ? await info(auth.user_token) : null };
  const c = await (await fetch(`${GRAPH}/me/accounts?fields=id,name,access_token,instagram_business_account{id,username}&limit=50`, { headers: { authorization: "Bearer " + auth.user_token } })).json().catch(() => ({}));
  const pag = (c.data || []).find(x => x.instagram_business_account?.username?.toLowerCase() === "auditor_discursivas");
  if (!pag?.access_token) return { ...out, ok: false, erro: c.error?.message || "Página sem token" };
  const novo = { ...auth, page_id: pag.id, page_name: pag.name, page_token: pag.access_token, ig_id: pag.instagram_business_account.id, ig_username: pag.instagram_business_account.username };
  delete novo.envio;                                    // volta a enviar por /me/messages com o token da Página
  out.depois = await info(novo.page_token);
  if (!out.depois.valido) return { ...out, ok: false, erro: "token da Página inválido; nada foi trocado" };
  if (testar) { const u = await buscarUsername(testar, novo); out.teste = u; }
  if (!(await env.CONVERSAS.get("meta:auth:antes-v59"))) await env.CONVERSAS.put("meta:auth:antes-v59", JSON.stringify(auth), { expirationTtl: 7 * 86400 });
  await env.CONVERSAS.put("meta:auth", JSON.stringify(novo));
  await registrar(env, { t: agora(), tipo: "token_pagina", ok: true });
  return { ...out, ok: true };
}

// ---------- conexão com a Meta (login do Samuel) ----------
async function conectar(url, env) {
  const code = url.searchParams.get("code"), state = url.searchParams.get("state");
  if (url.searchParams.get("error") && !(url.searchParams.get("state") && (await env.CONVERSAS.get("meta:state:" + url.searchParams.get("state"))) === "app")) return pagina("Conexão cancelada", "A Meta devolveu: " + esc(url.searchParams.get("error_description") || url.searchParams.get("error")));
  const origemState = state ? await env.CONVERSAS.get("meta:state:" + state) : null;
  if (url.searchParams.get("error") && origemState === "app") return painelPagina("Login cancelled", "<p>Meta returned: " + esc(url.searchParams.get("error_description") || url.searchParams.get("error")) + "</p><p><a class='btn' href='/app'>Back</a></p>");
  if (!code || !state || !origemState) return pagina("Link expirado", "Abra de novo <a href='/conectar'>/conectar</a>.");
  await env.CONVERSAS.delete("meta:state:" + state);
  const tk = new URL(GRAPH + "/oauth/access_token");
  tk.searchParams.set("client_id", APP_ID); tk.searchParams.set("client_secret", env.IG_APP_SECRET);
  tk.searchParams.set("redirect_uri", url.origin + "/retorno"); tk.searchParams.set("code", code);
  const t = await (await fetch(tk)).json();
  if (!t.access_token) { await registrar(env, { t: agora(), tipo: "erro_conectar", etapa: "token", erro: JSON.stringify(t.error || t).slice(0, 300) }); return pagina("Erro ao obter o token", esc(JSON.stringify(t.error || t))); }
  let userToken = t.access_token;
  if (origemState === "app") return painelLogin(userToken, url, env);
  // Token de longa duração (60 dias); os tokens de Página tirados dele não expiram.
  const ll = new URL(GRAPH + "/oauth/access_token");
  ll.searchParams.set("grant_type", "fb_exchange_token"); ll.searchParams.set("client_id", APP_ID);
  ll.searchParams.set("client_secret", env.IG_APP_SECRET); ll.searchParams.set("fb_exchange_token", userToken);
  const lj = await (await fetch(ll)).json();
  if (lj.access_token) userToken = lj.access_token;
  const contas = await (await fetch(`${GRAPH}/me/accounts?fields=id,name,access_token,instagram_business_account{id,username}&limit=50`, { headers: { authorization: "Bearer " + userToken } })).json();
  const lista = (contas.data || []);
  const pag = lista.find(x => x.instagram_business_account?.username?.toLowerCase() === "auditor_discursivas") || lista.find(x => x.instagram_business_account);
  const resumo = lista.map(x => `${esc(x.name)} → ${esc(x.instagram_business_account?.username || "sem Instagram")}`).join("<br>");
  if (!pag) {
    const r = await configurarInstagram(userToken, env, { em: agora(), user_token: userToken });
    if (r.ig_id) return pagina("Conectado ✅", `Instagram: <b>@${esc(r.ig_username)}</b> (acesso direto, sem Página)<br>Assinatura dos webhooks: <b>${esc(r.assinatura)}</b><br><br>Pode fechar esta aba e voltar para a Central de Marketing.`);
    return pagina("Token obtido, mas sem conta do Instagram", "Detalhe: " + esc(JSON.stringify(r).slice(0, 600)));
  }
  const assin = await assinarPagina(pag.id, pag.access_token);
  const auth = { em: agora(), user_token: userToken, page_id: pag.id, page_name: pag.name, page_token: pag.access_token, ig_id: pag.instagram_business_account.id, ig_username: pag.instagram_business_account.username, assinatura: assin };
  await env.CONVERSAS.put("meta:auth", JSON.stringify(auth));
  await registrar(env, { t: agora(), tipo: "conectado", ig: auth.ig_username, pagina: auth.page_name, assinatura: auth.assinatura });
  return pagina("Conectado ✅", `Instagram: <b>@${esc(auth.ig_username)}</b><br>Página: <b>${esc(auth.page_name)}</b><br>Assinatura dos webhooks: <b>${esc(auth.assinatura)}</b><br><br>Pode fechar esta aba e voltar para a Central de Marketing.`);
}
// Login unificado (app novo): o token dá acesso direto à conta do Instagram, sem Página.
async function configurarInstagram(userToken, env, base) {
  const out = { ...base };
  const dbg = await (await fetch(`${GRAPH}/debug_token?input_token=${encodeURIComponent(userToken)}`, { headers: { authorization: `Bearer ${APP_ID}|${env.IG_APP_SECRET}` } })).json();
  const escopos = dbg.data?.granular_scopes || [];
  out.escopos = escopos.map(g => g.scope + ":" + (g.target_ids || []).length);
  out.tipo_token = dbg.data?.type || null;
  const ids = [...new Set(escopos.filter(g => /instagram/.test(g.scope)).flatMap(g => g.target_ids || []))];
  // Sem target_ids: procurar contas do Instagram por outros caminhos.
  if (!ids.length) {
    const tentativas = { me: "me?fields=id,name", me_ig: "me/instagram_accounts?fields=id,username", neg_ig: `${NEGOCIO}/instagram_accounts?fields=id,username`, neg_owned: `${NEGOCIO}/owned_instagram_accounts?fields=id,username`, neg_client: `${NEGOCIO}/client_instagram_accounts?fields=id,username`, me_contas: "me/accounts?fields=id,name,instagram_business_account{id,username}" };
    out.busca = {};
    for (const [k, path] of Object.entries(tentativas)) {
      const j = await (await fetch(`${GRAPH}/${path}`, { headers: { authorization: "Bearer " + userToken } })).json();
      out.busca[k] = j.error ? "erro: " + (j.error.message || "").slice(0, 120) : (j.data ? j.data.map(x => (x.username || x.name || "") + "#" + x.id).join(", ") || "vazio" : (j.name || "") + "#" + (j.id || ""));
      for (const x of (j.data || [])) if (x.username) ids.push(x.id);
    }
  }
  if (!ids.includes(IG_CONHECIDO)) ids.push(IG_CONHECIDO);
  for (const id of ids) {
    const u = await (await fetch(`${GRAPH}/${id}?fields=id,username`, { headers: { authorization: "Bearer " + userToken } })).json();
    if (u.username) { out.ig_id = u.id; out.ig_username = u.username; if (u.username.toLowerCase() === "auditor_discursivas") break; }
    else out["erro_" + id] = JSON.stringify(u.error || u).slice(0, 200);
  }
  if (out.ig_id) {
    const sub = await (await fetch(`${GRAPH}/${out.ig_id}/subscribed_apps?subscribed_fields=messages,messaging_postbacks,messaging_referral,comments`, { method: "POST", headers: { authorization: "Bearer " + userToken } })).json();
    out.assinatura = sub.success ? "ok" : JSON.stringify(sub.error || sub).slice(0, 300);
    out.page_token = userToken;   // token usado para enviar
    out.envio = "ig";             // envio por /{ig_id}/messages
    delete out.sem_pagina;
  }
  out.em = agora();
  await env.CONVERSAS.put("meta:auth", JSON.stringify(out));
  await registrar(env, { t: agora(), tipo: out.ig_id ? "conectado" : "erro_conectar", ig: out.ig_username || null, assinatura: out.assinatura || null, tipo_token: out.tipo_token, escopos: out.escopos });
  const { user_token, page_token, ...resumo } = out;
  return resumo;
}
// Assina a Página no app. Tenta conjuntos de campos do mais completo ao mínimo (a Meta recusa campo inválido).
async function assinarPagina(pageId, pageToken) {
  const conjuntos = ["messages,messaging_postbacks,message_echoes,messaging_referrals,messaging_handovers,standby", "messages,messaging_postbacks,message_echoes,standby", "messages,messaging_postbacks,message_echoes", "messages,messaging_postbacks", "messages", "feed"];
  let ultimo = "";
  for (const c of conjuntos) {
    const j = await (await fetch(`${GRAPH}/${pageId}/subscribed_apps?subscribed_fields=${c}`, { method: "POST", headers: { authorization: "Bearer " + pageToken } })).json();
    if (j.success) return "ok (" + c + ")";
    ultimo = (j.error?.message || JSON.stringify(j)).slice(0, 160);
  }
  return "falhou: " + ultimo;
}
function pagina(titulo, corpo) { return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${titulo}</title>${ESTILO}</head><body><h1>${titulo}</h1><p>${corpo}</p></body></html>`; }
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

// ---------- utilitários ----------
async function assinaturaOk(raw, header, segredo) {
  if (!header || !header.startsWith("sha256=")) return false;
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(segredo), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(raw));
  const hex = [...new Uint8Array(sig)].map(b => b.toString(16).padStart(2, "0")).join("");
  const rec = header.slice(7);
  if (hex.length !== rec.length) return false;
  let diff = 0; for (let i = 0; i < hex.length; i++) diff |= hex.charCodeAt(i) ^ rec.charCodeAt(i);
  return diff === 0;
}
async function registrar(env, item) {
  const log = (await env.CONVERSAS.get("meta:log", "json")) || [];
  log.unshift(item);
  await env.CONVERSAS.put("meta:log", JSON.stringify(log.slice(0, LOG_MAX)));
}
function partes(s, n) { const out = []; let x = s; while (new TextEncoder().encode(x).length > n) { let i = Math.min(x.length, n); while (new TextEncoder().encode(x.slice(0, i)).length > n) i--; const corte = x.lastIndexOf("\n", i) > i * 0.5 ? x.lastIndexOf("\n", i) : (x.lastIndexOf(" ", i) > i * 0.5 ? x.lastIndexOf(" ", i) : i); out.push(x.slice(0, corte).trim()); x = x.slice(corte).trim(); } if (x) out.push(x); return out; }
const agora = () => new Date().toISOString();
const dormir = ms => new Promise(r => setTimeout(r, ms));
const json = o => new Response(JSON.stringify(o, null, 2), { headers: { "content-type": "application/json; charset=utf-8" } });
const html = s => new Response(s, { headers: { "content-type": "text/html; charset=utf-8" } });

const ESTILO = `<style>body{font-family:system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 20px;color:#2A3544;line-height:1.6}h1{color:#2A3544}h2{color:#F04E23;font-size:1.1em}</style>`;
const PAG_PRIVACIDADE = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Política de privacidade — Auditor Discursivas</title>${ESTILO}</head><body>
<h1>Política de privacidade — Auditor Discursivas</h1><p>Atualizada em 02/11/2026. Responsável: Samuel Wolf (@auditor_discursivas, Instagram). Contato: pelo direct do @auditor_discursivas ou contato@auditordiscursivas.com.br.</p>
<h2>O que coletamos</h2><p>Quando você manda mensagem ou comenta no @auditor_discursivas, recebemos pelo Instagram o seu identificador na plataforma, o nome de usuário e o conteúdo das mensagens que você enviar ao perfil.</p>
<h2>Para que usamos</h2><p>Só para responder você no direct sobre o serviço de recursos contra notas de provas discursivas, entregar materiais gratuitos que você pedir e encaminhar a conversa ao Samuel quando necessário. As respostas automáticas são geradas por inteligência artificial (Claude, da Anthropic), que processa o texto da conversa para isso.</p>
<h2>Por quanto tempo</h2><p>O histórico da conversa usado pelo assistente é apagado automaticamente em até 14 dias. Não vendemos nem compartilhamos seus dados com terceiros para publicidade.</p>
<h2>Seus direitos (LGPD)</h2><p>Você pode pedir acesso, correção ou exclusão dos seus dados a qualquer momento pelo direct do @auditor_discursivas ou por e-mail. Veja também <a href="/exclusao-dados">como excluir seus dados</a>.</p></body></html>`;
const PAG_EXCLUSAO = `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Exclusão de dados — Auditor Discursivas</title>${ESTILO}</head><body>
<h1>Como excluir seus dados</h1><p>Para apagar os dados das suas conversas com o @auditor_discursivas, mande no direct do perfil a mensagem <b>"excluir meus dados"</b> ou escreva para contato@auditordiscursivas.com.br informando o seu @ do Instagram. A exclusão é feita em até 7 dias e confirmada para você. De qualquer forma, o histórico usado pelo assistente é apagado automaticamente em até 14 dias.</p></body></html>`;
