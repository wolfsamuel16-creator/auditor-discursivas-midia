
// Entrada PRIVADA (só por service binding, entrypoint "Financeiro"): consulta o Asaas. SÓ LEITURA: apenas GET, em 3 caminhos fixos.
export class Financeiro extends WorkerEntrypoint {
  async fetch(req) {
    const u = new URL(req.url), J = (o, status = 200) => Response.json(o, { status });
    if (req.method !== "GET") return J({ ok: false, motivo: "só leitura" }, 405);
    if (!this.env.ASAAS_API_KEY) return J({ ok: false, motivo: "sem chave do Asaas" });
    const ler = async (caminho, q = {}) => {
      const r = await fetch("https://api.asaas.com/v3/" + caminho + "?" + new URLSearchParams(q), { method: "GET", headers: { access_token: this.env.ASAAS_API_KEY, "user-agent": "auditor-discursivas", accept: "application/json" } });
      if (!r.ok) throw new Error("o Asaas devolveu " + r.status + " em " + caminho);
      return r.json();
    };
    const todos = async (caminho, q) => {
      const out = []; let mais = true;
      for (let n = 0; mais && n < 10; n++) { const d = await ler(caminho, { ...q, limit: 100, offset: n * 100 }); out.push(...(d.data || [])); mais = !!d.hasMore; }
      return { itens: out, incompleto: mais };
    };
    const c2 = v => Math.round(v * 100) / 100;
    try {
      if (u.pathname === "/saldo") {
        const [s, p] = await Promise.all([ler("finance/balance"), todos("payments", { status: "CONFIRMED", anticipated: "false" })]);
        return J({ ok: true, saldo: s.balance, a_receber: c2(p.itens.reduce((t, x) => t + (x.netValue || 0), 0)), cobrancas_a_receber: p.itens.length, incompleto: p.incompleto, previsao: p.itens.map(x => ({ valor_liquido: x.netValue, credito_em: x.estimatedCreditDate || x.creditDate || null })), em: new Date().toISOString() });
      }
      if (u.pathname === "/extrato") {
        const inicio = u.searchParams.get("inicio") || "", fim = u.searchParams.get("fim") || "", D = /^\d{4}-\d{2}-\d{2}$/;
        if (!D.test(inicio) || !D.test(fim) || inicio > fim) return J({ ok: false, motivo: "informe inicio e fim em AAAA-MM-DD" });
        const t = await todos("financialTransactions", { startDate: inicio, finishDate: fim, order: "asc" }), L = t.itens;
        return J({ ok: true, inicio, fim, total: L.length, incompleto: t.incompleto, entradas: c2(L.filter(x => x.value > 0).reduce((a, x) => a + x.value, 0)), saidas: c2(L.filter(x => x.value < 0).reduce((a, x) => a + x.value, 0)), lancamentos: L.map(x => ({ data: x.date, valor: x.value, saldo: x.balance, tipo: x.type, descricao: x.description })) });
      }
      return J({ ok: false, motivo: "caminho desconhecido" }, 404);
    } catch (e) { return J({ ok: false, motivo: String(e.message || e).slice(0, 160) }); }
  }
}
