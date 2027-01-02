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

import { WorkerEntrypoint } from "cloudflare:workers";
import { Conversa, telegram, lerRegras, norm } from "./conversa.js";
import { painel, painelLogin, painelPagina, guardarEvento, setDeps } from "./painel.js";

const VERSAO = "ia-meta v6.7 (02/01/2027)";
const GRAPH = "https://graph.facebook.com/v24.0";
const APP_ID = "2312368952948712";      // app "Auditor Discursivas IA" na Meta
const CONFIG_ID = "1433066778420394";   // configuração "Pagina + Instagram (usuario)" (token de usuário → token da Página)
// (a 1313923144139531, "API do Instagram (login unificado)", deu token de sistema sem a conta — não usar)
const NEGOCIO = "1530179278566154";     // portfólio "Samuel Wolf | Recursos Profissionais"
const IG_CONHECIDO = "17841472070663168"; // @auditor_discursivas (Configurações do negócio → Contas do Instagram)
const PAUSA_SEG = 60 * 60;             // v5.8: 1 h (regra do Samuel de 29/11/2026)
const ESPERA_MS = 3000;                // junta mensagens mandadas em sequência
const LOG_MAX = 80;

export { Conversa };
// v6.0: cada pessoa tem uma ficha (Durable Object CONVERSA). MODO=ouvir só registra; teste = PERMITIDOS; responder = todos.
const ficha = (env, id, rota, corpo) => env.CONVERSA.get(env.CONVERSA.idFromName(String(id))).fetch("https://c" + rota, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ ...corpo, id: String(id) }) }).then(r => r.json());
const idDe = async (env, u) => /^\d{8,}$/.test(u) ? u : env.CONVERSAS.get("id:" + String(u || "").replace(/^@/, "").toLowerCase());

// Entrada PRIVADA (só por service binding, entrypoint "Historico"): responde ao ia-direct no formato da API do Inrō.
export class Historico extends WorkerEntrypoint {
  async fetch(req) {
    const u = new URL(req.url), env = this.env, m = u.pathname.match(/\/contacts\/(\d+)\/messages$/);
    if (/\/contacts\/search$/.test(u.pathname)) {
      const user = (u.searchParams.get("query") || "").replace(/^@/, "").toLowerCase(), id = user && await idDe(env, user);
      if (!id) return new Response("{}", { status: 404 });
      const h = await ficha(env, id, "/historico", {});
      if (!h.ativo || !h.hist.length) return new Response("{}", { status: 404 });
      return Response.json({ contacts: [{ id: Number(id) > Number.MAX_SAFE_INTEGER ? id : Number(id), username: h.user || user, name: h.user || user }], pagination: { total_count: 1 } });
    }
    if (m) {
      const h = await ficha(env, m[1], "/historico", {});
      const msgs = h.hist.map((x, i) => ({ id: i + 1, content: x.de === "pessoa" && x.tipo && !["text", "story"].includes(x.tipo) ? null : x.x, message_type: x.de === "pessoa" ? (x.tipo === "ig_reel" || x.tipo === "ig_post" ? "share" : x.tipo || "text") : "text", attachment_text: x.leg || undefined, share_url: x.url || undefined, received: x.de === "pessoa", sent_from: x.de === "ia" ? "automation" : "instagram", automated: x.de === "ia", received_at: new Date(x.t).toISOString() }));
      return Response.json({ messages: msgs.slice(-40).reverse(), pagination: { total_count: msgs.length } });
    }
    return new Response("{}", { status: 404 });
  }
}

// ---------- pedidos das rotinas (envio da análise etc.) ----------
// v6.5: quem ainda não passou por este servidor é achado na lista de conversas da própria conta (Graph).
async function lerGraph(env, q) {
  const a = await env.CONVERSAS.get("meta:auth", "json"); if (!a?.page_token) return {};
  return (await fetch(q.startsWith("https://graph.facebook.com/") ? q : `${GRAPH}/${q.replace("{pg}", a.page_id)}`, { headers: { authorization: "Bearer " + a.page_token } })).json().catch(() => ({}));
}
async function* conversas(env, max) {
  const a = await env.CONVERSAS.get("meta:auth", "json"); let q = "{pg}/conversations?platform=instagram&fields=participants,updated_time&limit=50";
  for (let i = 0; q && i < max; i++) { const d = await lerGraph(env, q); if (d.error) throw new Error(String(d.error.message).slice(0, 160)); for (const c of d.data || []) { const p = (c.participants?.data || []).find(x => x.id !== a.ig_id && x.id !== a.page_id && x.username !== a.ig_username); if (p) yield { ...p, em: c.updated_time }; } q = d.paging?.next; }
}
async function acharId(env, u) {
  const id = await idDe(env, u); if (id) return id;
  const alvo = String(u || "").trim().replace(/^@/, "").toLowerCase(); if (!alvo) return null;
  for await (const p of conversas(env, 12)) if (p.username?.toLowerCase() === alvo) { await env.CONVERSAS.put("id:" + alvo, p.id); return p.id; }
  return null;
}
async function mensagensDe(env, id, n = 30) {
  const a = await env.CONVERSAS.get("meta:auth", "json"), d = await lerGraph(env, `{pg}/conversations?platform=instagram&user_id=${id}&fields=messages.limit(${n}){id,created_time,from,message,attachments}`);
  if (d.error) return { erro: String(d.error.message).slice(0, 160) };
  const l = (d.data?.[0]?.messages?.data || []).map(m => ({ mid: m.id, em: new Date(m.created_time).toISOString(), de: m.from?.id === String(id) ? "pessoa" : "conta", texto: m.message || "", anexos: (m.attachments?.data || []).map(x => ({ tipo: x.mime_type || (x.image_data ? "image" : x.video_data ? "video" : "arquivo"), nome: x.name, url: x.image_data?.url || x.video_data?.url || x.file_url })) })).reverse();
  const ult = l.findLast(m => m.de === "pessoa");
  return { mensagens: l, ultima_da_pessoa: ult?.em || null, janela_ate: ult ? new Date(Date.parse(ult.em) + 24 * 3600e3).toISOString() : null };
}
async function lerPessoa(env, u) {
  const id = await acharId(env, u); if (!id) return { ok: false, motivo: "pessoa não encontrada nas conversas", dica: 'para procurar por nome ou parte do @: direct_buscar, ou direct_ler com username "buscar:<texto>"' };
  const f = await ficha(env, id, "/ficha", {}), g = await mensagensDe(env, id).catch(e => ({ erro: String(e).slice(0, 120) }));
  const { log, vistos, saidas, mids, bots, ...est } = f;
  if (!g.mensagens?.length) g.mensagens = (await ficha(env, id, "/historico", {})).hist.slice(-30).map(h => ({ em: new Date(h.t).toISOString(), de: h.de, texto: h.x }));
  const x = g.mensagens.findLast(m => m.de === "pessoa" && m.anexos?.some(a => a.url));
  return { ok: true, ...est, ...g, ...(x ? { dica: 'para abrir um anexo: direct_anexo, ou direct_ler com username "anexo:<@>:<mid>"' } : {}) };
}
async function anexo(env, a) {
  const id = await acharId(env, a.username); if (!id) return { ok: false, motivo: "pessoa não encontrada" };
  const m = (await mensagensDe(env, id, 50)).mensagens?.find(x => x.mid === a.mid), x = m?.anexos?.[a.indice || 0]; if (!x?.url) return { ok: false, motivo: "anexo não encontrado" };
  const r = await fetch(x.url); if (!r.ok) return { ok: false, motivo: "a Meta devolveu " + r.status };
  const tipo = (r.headers.get("content-type") || x.tipo).split(";")[0], b = new Uint8Array(await r.arrayBuffer()); if (b.length > 6e6) return { ok: false, motivo: "arquivo maior que 6 MB", url: x.url };
  let s = ""; for (let i = 0; i < b.length; i += 32768) s += String.fromCharCode(...b.subarray(i, i + 32768));
  return { ok: true, tipo, nome: x.nome || "anexo", base64: btoa(s) };
}
async function buscarPessoas(env, texto) {
  const t = norm(texto), out = []; if (t.length < 3) return { ok: false, motivo: "texto curto demais" };
  for await (const p of conversas(env, 12)) if (norm(p.username).replace(/ /g, "").includes(t.replace(/ /g, "")) || norm(p.name).includes(t)) { out.push({ username: p.username, nome: p.name, ultima_conversa: p.em }); if (out.length > 9) break; }
  return { ok: true, pessoas: out };
}
async function enviarPedido(env, b) {
  const id = await acharId(env, b.id || b.username);
  if (!id) return { ok: false, motivo: "pessoa não encontrada nas conversas do direct" };
  const { id: _i, username: _u, ...corpo } = b;
  return ficha(env, id, "/envio", corpo);
}
// v6.6: bloqueio no Instagram (Moderate Conversations API). A pessoa bloqueada não escreve nem encontra o perfil; dá para desfazer.
async function bloquear(env, a) {
  const id = await acharId(env, a.username); if (!id) return { ok: false, user: a.username, motivo: "pessoa não encontrada nas conversas" };
  return ficha(env, id, "/bloquear", { desfazer: a.acao === "desbloquear", motivo: a.motivo, user: String(a.username).replace(/^@/, "") });
}
async function listaBloqueados(env) {
  const ks = (await env.CONVERSAS.list({ prefix: "bloqueio:", limit: 1000 })).keys, l = (await Promise.all(ks.map(k => env.CONVERSAS.get(k.name, "json")))).filter(Boolean).sort((a, b) => b.em.localeCompare(a.em));
  return { ok: true, total: l.filter(x => x.estado === "bloqueado").length, pessoas: l };
}
// Fila de pedidos: KV "pedido-bloqueio:<@>" = bloquear | desbloquear, gravado só pelo painel da Cloudflare. POST /bloqueios executa o que estiver lá.
// A rota não recebe nomes nem os devolve; o resultado de cada um fica no KV "resultado-bloqueio:<@>".
async function executarPedidos(env) {
  const ks = (await env.CONVERSAS.list({ prefix: "pedido-bloqueio:", limit: 5 })).keys; let ok = 0, falhou = 0;
  for (const { name } of ks) {
    const u = name.slice(16), acao = await env.CONVERSAS.get(name); await env.CONVERSAS.delete(name); if (!["bloquear", "desbloquear"].includes(acao)) continue;
    const r = await bloquear(env, { username: u, acao }).catch(e => ({ ok: false, motivo: String(e).slice(0, 160) })); r.ok ? ok++ : falhou++;
    await env.CONVERSAS.put("resultado-bloqueio:" + u, JSON.stringify({ ...r, acao, em: agora() }), { expirationTtl: 30 * 86400 });
  }
  return { feitos: ok, falharam: falhou };
}
// v6.7: saldo e extrato do Asaas, SÓ LEITURA (binding FINANCEIRO → ia-direct, entrada privada "Financeiro"; a chave fica lá).
async function asaas(env, rota, q = {}) {
  if (!env.FINANCEIRO) return { ok: false, motivo: "consulta do Asaas não configurada" };
  return (await env.FINANCEIRO.fetch("https://f" + rota + "?" + new URLSearchParams(q))).json();
}
const FERRAMENTAS = [
  { name: "asaas_saldo", description: "Saldo atual da conta Asaas da empresa e o que ainda falta cair. Só leitura.", inputSchema: { type: "object", properties: {} }, annotations: { readOnlyHint: true } },
  { name: "asaas_extrato", description: "Extrato da conta Asaas da empresa entre duas datas (AAAA-MM-DD), com entradas, saídas e saldo. Só leitura.", inputSchema: { type: "object", properties: { inicio: { type: "string" }, fim: { type: "string" } }, required: ["inicio", "fim"] }, annotations: { readOnlyHint: true } },
  { name: "direct_bloquear", description: "Bloqueia ou desbloqueia UMA pessoa no Instagram do @auditor_discursivas. Só a pedido do Samuel. Recusa quem é aluno ou recebeu análise.", inputSchema: { type: "object", properties: { username: { type: "string" }, acao: { type: "string", enum: ["bloquear", "desbloquear"] }, motivo: { type: "string" } }, required: ["username", "acao"] }, annotations: { destructiveHint: true } },
  { name: "direct_bloqueados", description: "Lista quem foi bloqueado pelo servidor (a pedido ou automaticamente), com data e motivo.", inputSchema: { type: "object", properties: {} }, annotations: { readOnlyHint: true } },
  { name: "direct_enviar", description: "Envia mensagem no direct do @auditor_discursivas. tipo: recebi | analise | faltam | pago | avulso | dados. Só entrega se a pessoa escreveu nas últimas 24 h. ok=false traz o motivo. chave evita envio repetido.", inputSchema: { type: "object", properties: { username: { type: "string" }, tipo: { type: "string", enum: ["recebi", "analise", "faltam", "pago", "avulso", "dados"] }, nome: { type: "string" }, link: { type: "string" }, caso: { type: "string" }, texto: { type: "string" }, chave: { type: "string" }, dados: { type: "object", properties: { concurso: { type: "string" }, cargo: { type: "string" }, caso: { type: "string" } } } }, required: ["username", "tipo"] } },
  { name: "direct_anexo", description: "Abre a imagem ou o arquivo que a pessoa mandou no direct (ex.: comprovante). mid vem de direct_ler.", inputSchema: { type: "object", properties: { username: { type: "string" }, mid: { type: "string" }, indice: { type: "integer" } }, required: ["username", "mid"] }, annotations: { readOnlyHint: true } },
  { name: "direct_buscar", description: "Procura pessoas do direct por parte do @ ou do nome.", inputSchema: { type: "object", properties: { texto: { type: "string" } }, required: ["texto"] }, annotations: { readOnlyHint: true } },
  { name: "direct_ler", description: "Lê as últimas mensagens da conversa (de: pessoa | conta, com anexos), até quando dá para enviar (janela_ate) e o estado (pausa, análise enviada, dados do recurso) de uma pessoa.", inputSchema: { type: "object", properties: { username: { type: "string" } }, required: ["username"] }, annotations: { readOnlyHint: true } },
];
async function mcp(req, env) {
  if (req.method !== "POST") return new Response(null, { status: 405 });
  const m = await req.json().catch(() => null); if (!m) return new Response("bad json", { status: 400 });
  if (m.id === undefined) return new Response(null, { status: 202 });
  const ok = result => Response.json({ jsonrpc: "2.0", id: m.id, result });
  if (m.method === "initialize") return ok({ protocolVersion: m.params?.protocolVersion || "2025-06-18", capabilities: { tools: {} }, serverInfo: { name: "direct-auditor", version: "6.7" } });
  if (m.method === "ping") return ok({});
  if (m.method === "tools/list") return ok({ tools: FERRAMENTAS });
  if (m.method === "tools/call") {
    const a = m.params?.arguments || {}, erro = e => ({ ok: false, motivo: String(e).slice(0, 200) }); let r;
    let nome = m.params?.name; const at = /^(buscar|anexo):(.+)$/s.exec(nome === "direct_ler" ? String(a.username || "").trim() : "");
    if (at?.[1] === "buscar") { nome = "direct_buscar"; a.texto = at[2].trim(); }
    if (at?.[1] === "anexo") { nome = "direct_anexo"; const i = at[2].indexOf(":"); a.username = at[2].slice(0, i).trim(); a.mid = at[2].slice(i + 1).trim(); }
    const fin = /^asaas:(saldo|extrato:([\d-]+):([\d-]+))$/.exec(nome === "direct_ler" ? String(a.username || "").trim() : "");
    if (fin) { nome = fin[2] ? "asaas_extrato" : "asaas_saldo"; a.inicio = fin[2]; a.fim = fin[3]; }
    if (nome === "asaas_saldo") r = await asaas(env, "/saldo").catch(erro);
    else if (nome === "asaas_extrato") r = await asaas(env, "/extrato", { inicio: a.inicio || "", fim: a.fim || "" }).catch(erro);
    else if (nome === "direct_enviar") r = await enviarPedido(env, a).catch(erro);
    else if (nome === "direct_ler") r = await lerPessoa(env, a.username).catch(erro);
    else if (nome === "direct_bloquear") r = ["bloquear", "desbloquear"].includes(a.acao) ? await bloquear(env, a).catch(erro) : { ok: false, motivo: "acao deve ser bloquear ou desbloquear" };
    else if (nome === "direct_bloqueados") r = await listaBloqueados(env).catch(erro);
    else if (nome === "direct_buscar") r = await buscarPessoas(env, a.texto).catch(erro);
    else if (nome === "direct_anexo") {
      r = await anexo(env, a).catch(erro);
      if (r.ok) return ok({ content: [/^image\//.test(r.tipo) ? { type: "image", data: r.base64, mimeType: r.tipo } : { type: "resource", resource: { uri: "direct://anexo/" + encodeURIComponent(r.nome), mimeType: r.tipo, blob: r.base64 } }] });
    }
    else return Response.json({ jsonrpc: "2.0", id: m.id, error: { code: -32602, message: "ferramenta desconhecida" } });
    return ok({ content: [{ type: "text", text: JSON.stringify(r) }], isError: r.ok === false });
  }
  return Response.json({ jsonrpc: "2.0", id: m.id, error: { code: -32601, message: "método desconhecido" } });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, "") || "/";

    setDeps({ registrar, assinarPagina });
    if (p.startsWith("/mcp/")) return env.CHAVE_ENVIO && p.slice(5) === env.CHAVE_ENVIO ? mcp(req, env) : new Response("not found", { status: 404 });
    if (p === "/envio" && req.method === "POST") return env.CHAVE_ENVIO && req.headers.get("x-chave") === env.CHAVE_ENVIO ? json(await enviarPedido(env, await req.json())) : new Response("forbidden", { status: 403 });
    if (req.method === "GET" && p === "/aulas") {
      // Pública: relê fontes/ia-meta/aulas.json e diz o que entrou, o que tem erro e o que cada palavra responde. Sem dado de aluno.
      try {
        const c = await lerRegras(env, true), out = { lido: true, no_ar: c.ok, com_erro: c.erros, desligadas: c.off, total_regras: Object.keys(c.R.regras).length }, q = norm(url.searchParams.get("p") || "");
        if (q) out.palavra = Object.entries(c.R.regras).filter(([, r]) => r.g.some(g => g.p?.includes(q))).map(([id, r]) => ({ id, nome: r.n, gatilho: r.g.map(g => g.t), envia: Object.values(r.p).map(n => n.txt || n.url).filter(Boolean) }));
        return json(out);
      } catch (e) { return json({ lido: false, erro: "não consegui ler aulas.json: " + String(e).slice(0, 120) }); }
    }
    if (req.method === "POST" && p === "/bloqueios") return json(await executarPedidos(env));
    if (req.method === "GET" && p === "/ficha") {
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const id = await idDe(env, url.searchParams.get("u") || ""); return json(id ? await ficha(env, id, "/ficha", {}) : { erro: "não encontrada" });
    }
    if (req.method === "GET" && p === "/rota") {
      // Quem controla a conversa na Meta. &acao=assumir|soltar só vale para quem está ativo no modo atual; não envia mensagem.
      if (!env.META_VERIFY || url.searchParams.get("k") !== env.META_VERIFY) return new Response("forbidden", { status: 403 });
      const id = await idDe(env, url.searchParams.get("u") || ""); if (!id) return json({ erro: "não encontrada" });
      const auth = await env.CONVERSAS.get("meta:auth", "json"), h = { headers: { authorization: "Bearer " + auth.page_token } }, ler = async q => (await fetch(`${GRAPH}/${q}`, h)).json().catch(() => ({}));
      const dono = () => ler(`${auth.page_id}/thread_owner?recipient=${id}`), out = { recursos: await ler("me?fields=messaging_feature_status"), antes: await dono() };
      const ac = url.searchParams.get("acao"); if (["assumir", "soltar", "liberar"].includes(ac)) { out[ac] = await ficha(env, id, "/" + ac, {}); out.depois = await dono(); }
      return json(out);
    }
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
  const m = ev.message || {}, pb = ev.postback;
  const sender = String(ev.sender?.id || ""), recipient = String(ev.recipient?.id || "");
  const base = { t: agora(), de: sender, para: recipient, standby: ev._standby || undefined };
  if (ev.read || ev.reaction) return;
  if (m.is_deleted) { await registrar(env, { ...base, tipo: "apagada", eco: !!m.is_echo }); return; }
  const at = (m.attachments || [])[0], pl = at?.payload || {};
  if (m.is_echo) {
    if (m.is_self) return;
    await ficha(env, recipient, "/eco", { mid: m.mid, texto: m.text || "", anexo: at?.type || null });
    await registrar(env, { ...base, tipo: "eco", len: (m.text || "").length });
    return;
  }
  if (!sender || sender === contaId) return;   // v6.2: standby também entra (outro app controla a conversa); a ficha assume na hora de responder
  const rf = ev.referral || m.referral || pb?.referral;
  const ad = rf?.ad_id ? { id: rf.ad_id, ti: rf.ads_context_data?.ad_title || "" } : null;
  await ficha(env, sender, "/mensagem", { mid: m.mid || pb?.mid || null, texto: m.text || "", anexo: at?.type || (m.is_unsupported ? "unsupported" : null), legenda: pl.title || "", url: pl.url || "", story: !!m.reply_to?.story, payload: pb?.payload || m.quick_reply?.payload || null, titulo: pb?.title || "", ad, so_ad: !!ad && !m.mid && !pb });
  await guardarEvento(env, { campo: pb ? "messaging_postbacks" : "messages", conta: contaId, de: sender, texto: m.text || (at ? "[" + at.type + "]" : ""), mid: m.mid || null });
  await registrar(env, { ...base, tipo: pb ? "botao" : ad && !m.mid ? "anuncio" : "msg_aluno", len: (m.text || "").length, anexo: at?.type, ad: ad?.id });
}

// ---------- comentários ----------
async function eventoComentario(v, env) {
  const auth = await env.CONVERSAS.get("meta:auth", "json"), autor = v.from?.id, user = v.from?.username || null;
  await guardarEvento(env, { campo: "comments", de: autor || null, user, texto: v.text || "", media: v.media?.id || null, comentario: v.id || null });
  if (!autor || autor === auth?.ig_id || v.parent_id) return;           // comentário próprio ou resposta a comentário
  await ficha(env, autor, "/comentario", { cid: v.id, texto: v.text || "", user });
  await registrar(env, { t: agora(), tipo: "comentario", de: autor, user, len: (v.text || "").length });
}

const permitidos = env => String(env.PERMITIDOS || "").split(",").map(x => x.trim()).filter(Boolean);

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
