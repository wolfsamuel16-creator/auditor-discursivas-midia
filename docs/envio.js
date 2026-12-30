// Envio de documentos do recurso: usado por /recurso e /enviar (30/12/2026). O endereço deixou de ser pedido aqui:
// ele é obrigatório no pagamento do Asaas, que é de onde sai a nota fiscal.
const API_ENVIO = "https://script.google.com/macros/s/AKfycby5eTepsW3qcabiE32FkJiHMtSOH-DJxRZaQLqCzHqXNm8uULbsh8mPaZcYz8IRXHqnHA/exec";
const $ = id => document.getElementById(id);
// Link do direct (Inrō) traz inro_id: esse aluno já escreveu e não precisa do botão "Mandar um oi" (23/12/2026).
if (!/[?&]inro_id=\d/.test(location.search)) $("oi").classList.remove("oculto");
$("mais").href = "/enviar/" + location.search;
let enviando = false;
addEventListener("beforeunload", ev => { if (enviando) { ev.preventDefault(); ev.returnValue = ""; } });
const m = $("m"), bt = $("bt"), prog = $("prog");
function msg(tipo, t){ m.className = "msg " + tipo; m.textContent = t; }
function novoId(){ const a = "abcdefghijklmnopqrstuvwxyz0123456789"; let s = ""; const r = crypto.getRandomValues(new Uint8Array(24)); r.forEach(x => s += a[x % 36]); return s; }
function lerB64(blob){ return new Promise((ok, erro) => { const fr = new FileReader(); fr.onload = () => ok(String(fr.result).split(",")[1] || ""); fr.onerror = erro; fr.readAsDataURL(blob); }); }

// Foto grande: reduz para no máximo 2400 px (JPEG 0,88). Legível e bem mais leve para enviar.
async function prepara(file){
  if (!/^image\//.test(file.type) || /gif|svg/.test(file.type) || file.size < 1200000) return { blob: file, nome: file.name, mime: file.type || "application/octet-stream" };
  try {
    const bmp = await createImageBitmap(file);
    const k = Math.min(1, 2400 / Math.max(bmp.width, bmp.height));
    const c = document.createElement("canvas"); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
    c.getContext("2d").drawImage(bmp, 0, 0, c.width, c.height);
    const blob = await new Promise(ok => c.toBlob(ok, "image/jpeg", 0.88));
    if (!blob || blob.size >= file.size) return { blob: file, nome: file.name, mime: file.type };
    return { blob, nome: file.name.replace(/\.[^.]+$/, "") + ".jpg", mime: "image/jpeg" };
  } catch (e) { return { blob: file, nome: file.name, mime: file.type || "application/octet-stream" }; }
}

async function post(dados){
  const r = await fetch(API_ENVIO, { method: "POST", credentials: "omit", headers: { "Content-Type": "text/plain;charset=utf-8" }, body: JSON.stringify(dados) });
  return r.json();
}
async function postComRetry(dados){
  let ult;
  for (let i = 0; i < 3; i++) {
    try { const r = await post(dados); if (r.ok) return r; ult = r; if (r.erro && !/servidor/.test(r.erro)) break; }
    catch (e) { ult = { ok: false, erro: "Falha de conexão." }; }
    await new Promise(ok => setTimeout(ok, 1500 * (i + 1)));
  }
  return ult;
}

$("f").addEventListener("submit", async ev => {
  ev.preventDefault();
  const f = ev.target, d = Object.fromEntries(new FormData(f));
  d.autoriza = f.autoriza.checked;
  if (!d.nome || !d.insta || !d.concurso || !d.banca) return msg("erro", "Preencha nome, @ do Instagram, concurso e banca.");
  const arquivos = [];
  f.querySelectorAll("input[type=file]").forEach(inp => [...inp.files].forEach(file => arquivos.push({ campo: inp.dataset.campo, file })));
  if (!arquivos.some(a => a.campo === "prova")) return msg("erro", "Anexe a folha de resposta (foto ou PDF).");
  if (!d.autoriza) return msg("erro", "Marque a autorização de uso dos documentos.");
  const grande = arquivos.find(a => !/^image\//.test(a.file.type) && a.file.size > 35 * 1024 * 1024);
  if (grande) return msg("erro", "O arquivo \"" + grande.file.name + "\" passa de 35 MB. Mande uma versão menor ou fotos das páginas.");

  const envio = novoId();
  // Dados do formulário vão junto com cada arquivo: se a página fechar antes do "finalizar", o servidor finaliza sozinho (16/12/2026).
  const meta = { nome: d.nome, insta: d.insta, contato: d.contato, concurso: d.concurso, banca: d.banca, opiniao: d.opiniao, obs: d.obs };
  enviando = true;
  bt.disabled = true; prog.style.display = "block"; f.querySelectorAll("input,select,textarea").forEach(x => x.readOnly = true);
  try {
    for (let i = 0; i < arquivos.length; i++) {
      const a = arquivos[i];
      msg("info", "Enviando arquivo " + (i + 1) + " de " + arquivos.length + "… não feche esta página.");
      prog.firstElementChild.style.width = Math.round(100 * i / (arquivos.length + 1)) + "%";
      const p = await prepara(a.file);
      const r = await postComRetry({ acao: "arquivo", envio, campo: a.campo, nome: p.nome, mime: p.mime, b64: await lerB64(p.blob), meta });
      if (!r || !r.ok) throw new Error((r && r.erro ? r.erro : "Não deu certo.") + " (arquivo: " + a.file.name + ")");
    }
    msg("info", "Finalizando…");
    const r = await postComRetry({ acao: "finalizar", envio, nome: d.nome, insta: d.insta, contato: d.contato, concurso: d.concurso, banca: d.banca, opiniao: d.opiniao, obs: d.obs, autoriza: true });
    if (!r || !r.ok) throw new Error(r && r.erro ? r.erro : "Não deu certo.");
    enviando = false;
    prog.firstElementChild.style.width = "100%";
    $("envio").classList.add("oculto"); $("feito").classList.remove("oculto"); $("enviar").scrollIntoView();
  } catch (e) {
    enviando = false;
    msg("erro", (e.message || "Não deu certo.") + " Tente de novo. Se continuar, mande uma mensagem no direct do @auditor_discursivas.");
    bt.disabled = false; f.querySelectorAll("input,select,textarea").forEach(x => x.readOnly = false);
  }
});
