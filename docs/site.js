// Auditor Discursivas · comportamento das páginas novas (30/12/2026).
// 1) Início: a lista de treinos sai do catálogo TREINOS (treinos.js). Treino novo no catálogo aparece sozinho; prova que passou sai sozinha.
// 2) /gratis e início: PDFs saem de gratis.js (RODADAS e AULAS).
// 3) Página de treino: transforma as páginas do exemplo de devolutiva (.amostra .fitas) em abas.
(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var limpo = function (s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); };
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }

  // ---------- treinos ----------
  function provas(T) {
    if (T.provas) return T.provas;
    var m = /prova (\d\d)\/(\d\d)\/(\d{4})/.exec(T.sub || "");
    return m ? [m[3] + "-" + m[2] + "-" + m[1]] : [];
  }
  function preco(T) { return T.preco || (new Date() >= new Date(T.preAte + "T23:59:59-03:00") ? 147 : 67); }
  function area(T) {
    if (T.area) return T.area;
    var s = limpo(T.titulo + " " + T.sub);
    if (/\b(pm|pc|cbm|gcm|prf|pf|policia|soldado|bombeiro|delegado|escrivao|penal)\b/.test(s)) return "Policial";
    if (/\b(trt|tre|trf|tj|tribunal regional|judiciari)/.test(s)) return "Tribunais";
    if (/\b(tce|tcu|tcm|tcdf|cgu|cge|controle)\b/.test(s)) return "Controle";
    if (/\b(sefaz|sefin|iss|receita|fiscal)\b/.test(s)) return "Fiscal";
    return "Outros";
  }
  function iniciaTreinos() {
    var ul = $("listaTreinos"); if (!ul || typeof TREINOS === "undefined") return;
    var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
    var dias = function (d) { return Math.round((new Date(d + "T00:00:00") - hoje) / 864e5); };
    var lista = Object.keys(TREINOS).filter(function (k) { return !TREINOS[k].oculto; }).map(function (k) {
      var T = TREINOS[k], ps = provas(T), prox = ps.filter(function (d) { return dias(d) >= 0; })[0];
      if (ps.length && !prox && !T.permanente) return null;
      var outras = ps.filter(function (d) { return prox && d > prox; }).map(function (d) { return d.slice(8) + "/" + d.slice(5, 7); });
      var n = T.nTemas || (T.temas || []).length, partes = (T.sub || "").split(" · ");
      return { T: T, d: prox || "", dias: prox ? dias(prox) : 99999, nome: T.nome || T.curto, cargo: T.cargo || partes[0], area: area(T),
        conteudo: (T.conteudo || (n + " temas, com correção e reescrita")) + (outras.length ? ". Outra prova em " + outras.join(" e ") : ""), preco: preco(T), k: limpo([k, T.titulo, T.nome, T.sub, T.cargo, T.banca, T.busca, area(T)].join(" ")) };
    }).filter(Boolean).sort(function (a, b) { return a.dias - b.dias; });
    var areas = ["Todos"]; ["Fiscal", "Controle", "Tribunais", "Legislativo", "Policial", "Outros"].forEach(function (a) { if (lista.some(function (t) { return t.area === a; })) areas.push(a); });
    var atual = "Todos", q = $("busca");
    function desenha() {
      var termo = limpo(q.value.trim()); ul.textContent = "";
      var v = lista.filter(function (t) { return (atual === "Todos" || t.area === atual) && termo.split(/\s+/).every(function (p) { return t.k.indexOf(p) >= 0; }); });
      v.forEach(function (t) {
        var li = el("li"), a = el("div", "tr-a"), d = el("div", "tr-data" + (t.dias <= 21 ? " perto" : "")), x = el("div", "tr-txt"), b = el("div", "tr-b"), p = el("div");
        d.appendChild(el("b", "", t.d ? t.d.slice(8) + "/" + t.d.slice(5, 7) : "Sempre"));
        d.appendChild(document.createTextNode(t.d ? (t.dias === 0 ? "é hoje" : t.dias === 1 ? "amanhã" : "em " + t.dias + " dias") : "o ano todo"));
        x.appendChild(el("h3", "", t.nome)); x.appendChild(document.createTextNode(t.cargo + " · " + t.T.banca)); x.appendChild(el("br")); x.appendChild(document.createTextNode(t.conteudo));
        a.appendChild(d); a.appendChild(x);
        p.appendChild(el("b", "", "R$ " + t.preco));
        var promo = t.T.promoAte && t.T.precoCheio && t.preco < t.T.precoCheio;
        p.appendChild(document.createTextNode(promo ? "até " + t.T.promoAte.slice(8, 10) + "/" + t.T.promoAte.slice(5, 7) + ", depois R$ " + t.T.precoCheio : "Pix ou até 12x"));
        var ir = el("a", "btn", "Ver o treino"); ir.href = "/" + t.T.vitrine + "/"; ir.setAttribute("aria-label", "Ver o treino " + t.nome);
        b.appendChild(p); b.appendChild(ir); li.appendChild(a); li.appendChild(b); ul.appendChild(li);
      });
      $("semTreino").hidden = v.length > 0;
    }
    areas.forEach(function (n) {
      var b = el("button", "", n); b.type = "button"; b.setAttribute("aria-pressed", String(n === atual));
      b.addEventListener("click", function () { atual = n; [].forEach.call($("filtroTreinos").children, function (c) { c.setAttribute("aria-pressed", String(c.textContent === n)); }); desenha(); });
      $("filtroTreinos").appendChild(b);
    });
    q.addEventListener("input", desenha); desenha();
  }

  // ---------- PDFs gratuitos ----------
  function pdf(i) {
    var li = el("li"), a = el("a"); a.href = i.pdf; a.target = "_blank"; a.rel = "noopener";
    a.appendChild(el("strong", "", i.titulo)); a.appendChild(el("span", "", i.texto)); a.appendChild(el("em", "", "Abrir o PDF")); li.appendChild(a); return li;
  }
  function iniciaGratis() {
    if (typeof RODADAS === "undefined") return;
    var ini = $("rodadasInicio"), vistas = {};
    if (ini) RODADAS.forEach(function (r) { if (!vistas[r.area]) { vistas[r.area] = 1; ini.appendChild(pdf(r)); } });
    var lr = $("listaRodadas"), la = $("listaAulas"), f = $("filtroGratis"); if (!lr) return;
    var atual = "Todas";
    function desenha() {
      [[lr, RODADAS], [la, AULAS]].forEach(function (p) {
        p[0].textContent = ""; p[1].filter(function (i) { return atual === "Todas" || i.area === atual; }).forEach(function (i) { p[0].appendChild(pdf(i)); });
        p[0].parentNode.hidden = !p[0].children.length;
      });
    }
    ["Todas", "Fiscal", "Controle", "Tribunais", "Legislativo", "Policial"].forEach(function (n) {
      var b = el("button", "", n); b.type = "button"; b.setAttribute("aria-pressed", String(n === atual));
      b.addEventListener("click", function () { atual = n; [].forEach.call(f.children, function (c) { c.setAttribute("aria-pressed", String(c.textContent === n)); }); desenha(); });
      f.appendChild(b);
    });
    desenha();
  }

  // ---------- resultados e depoimentos (depoimentos.js) ----------
  function fala(f, r, comConcurso) {
    var fg = el("figure", "fala"); if (f.g) fg.appendChild(el("p", "ganho", f.g));
    fg.appendChild(el("blockquote", "", "“" + f.t + "”"));
    var leg = f.nota || (comConcurso ? "Recurso " + r.concurso + ", " + r.banca : ""); if (leg) fg.appendChild(el("figcaption", "nota", leg));
    return fg;
  }
  function iniciaResultados() {
    if (typeof RESULTADOS === "undefined") return;
    [["falasInicio", "inicio"], ["falasRecurso", "recurso"], ["falasTreino", "inicio"]].forEach(function (p) {
      var c = $(p[0]); if (c) RESULTADOS.forEach(function (r) { r.falas.forEach(function (f) { if (f[p[1]]) c.appendChild(fala(f, r, true)); }); });
    });
    var l = $("listaResultados"); if (!l) return;
    RESULTADOS.forEach(function (r) {
      var s = el("section", "caso"), a = el("div", "caso-n"), b = el("div", "caso-f");
      s.id = limpo(r.concurso).replace(/[^a-z0-9]+/g, "-");
      a.appendChild(el("h2", "", r.concurso)); a.appendChild(el("p", "nota", r.banca + ", " + r.quando)); a.appendChild(el("p", "n", r.numero));
      a.appendChild(el("p", "", r.resumo)); a.appendChild(el("p", "nota", r.fonte));
      r.falas.forEach(function (f) { b.appendChild(fala(f, r)); });
      s.appendChild(a); s.appendChild(b); l.appendChild(s);
    });
  }

  // ---------- exemplo de devolutiva em abas ----------
  function iniciaAmostra() {
    var fitas = document.querySelector(".amostra .fitas"); if (!fitas) return;
    var figs = [].slice.call(fitas.querySelectorAll("figure")); if (!figs.length) return;
    var visor = el("div", "visor"), abas = el("div", "abas"), tela = el("div", "tela"), img = el("img");
    tela.tabIndex = 0; tela.setAttribute("role", "region"); tela.setAttribute("aria-label", "Página da devolutiva"); tela.appendChild(img);
    figs.forEach(function (fg, n) {
      var o = fg.querySelector("img"), b = el("button", "", fg.querySelector("figcaption").textContent); b.type = "button";
      function abre() { img.width = o.getAttribute("width"); img.height = o.getAttribute("height"); img.alt = o.alt; img.src = o.getAttribute("src"); tela.scrollTop = 0; [].forEach.call(abas.children, function (c) { c.setAttribute("aria-pressed", String(c === b)); }); }
      b.addEventListener("click", abre); abas.appendChild(b); if (!n) abre();
    });
    visor.appendChild(abas); visor.appendChild(tela); fitas.parentNode.replaceChild(visor, fitas);
    var leg = document.querySelector(".amostra .leg"); if (leg) leg.textContent = "Correção de demonstração: o aluno é fictício e os erros foram plantados, mas o formato é o mesmo que chega para você.";
    var h = document.querySelector(".amostra h3"); if (h) h.textContent = "Abra uma correção por dentro";
  }
  if (matchMedia("(min-width:760px)").matches) [].forEach.call(document.querySelectorAll(".sumario details.lista"), function (d) { d.open = true; });
  (function () { // abertura do treino: dias até a prova
    var f = $("faltam"), t = document.querySelector(".t-topo .fatos"), m = f && t && /Prova[^:]*:\s*(\d\d)\/(\d\d)\/(\d{4})/.exec(t.textContent); if (!m) return;
    var h = new Date(); h.setHours(0, 0, 0, 0); var d = Math.round((new Date(+m[3], m[2] - 1, +m[1]) - h) / 864e5);
    if (d > 0) { f.textContent = d === 1 ? "A prova é amanhã" : "Faltam " + d + " dias para a prova"; f.hidden = false; }
  })();
  if ($("fixo")) document.body.classList.add("com-fixo");
  iniciaTreinos(); iniciaGratis(); iniciaResultados(); iniciaAmostra();
})();
