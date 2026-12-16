// GAL-TAN questionnaire for visitors. Same scoring as galtan/score.py: a theme counts only when both of its mirrored
// statements are answered; each axis = 5 + 2.5 * mean over its complete themes of the mean signed answer
// (galtan: 0 = GAL, 10 = TAN; econ: 0 = left, 10 = right). The "You" marker is drawn into each chart's <g class="gt-you">.
(function () {
  const KEY = "gt-answers";
  const store = {
    get() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } },
    set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch {} },
    del() { try { localStorage.removeItem(KEY); } catch {} },
  };
  let answers = store.get();
  const form = document.getElementById("gt-form");

  function render() {
    form.innerHTML = GT.items.map(it => `<fieldset class="q"><legend>${it.id}. ${it.en}</legend><div class="gt-scale">` +
      GT.scale.map(s => `<label><input type="radio" name="q${it.id}" value="${s.v}"${String(answers[it.id]) === String(s.v) ? " checked" : ""}>${s.en}</label>`).join("") +
      `</div></fieldset>`).join("");
  }

  const AXIS = Object.fromEntries(GT.themes.map(t => [t.id, t.axis]));

  function score() {
    const per = {};
    for (const it of GT.items) {
      const v = answers[it.id];
      (per[it.t] ||= []).push(v === undefined || v === "dk" ? null : v * it.d);
    }
    const out = {};
    for (const ax of ["galtan", "econ"]) {
      const done = Object.entries(per).filter(([t, xs]) => AXIS[t] === ax && !xs.includes(null)).map(([, xs]) => 5 + 2.5 * (xs[0] + xs[1]) / 2);
      out[ax] = done.length ? done.reduce((a, b) => a + b, 0) / done.length : null;
      out[ax + "N"] = done.length;
    }
    return out;
  }

  function draw(g, r) {
    // g carries its chart's ranges: data-r="econ min,econ max,galtan min,galtan max"
    const [x0, x1, y0, y1] = g.dataset.r.split(",").map(Number), span = GT.W - 2 * GT.PAD;
    const X = e => GT.PAD + (e - x0) / (x1 - x0) * span, Y = v => GT.PAD + (v - y0) / (y1 - y0) * span;
    const inX = e => e >= x0 && e <= x1, inY = v => v >= y0 && v <= y1;
    const lo = GT.PAD, hi = GT.W - GT.PAD;
    const el = (tag, attrs, text) => { const e = document.createElementNS("http://www.w3.org/2000/svg", tag); for (const k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; g.appendChild(e); };
    g.innerHTML = "";
    if (r.galtan !== null && r.econ !== null) {
      if (!inX(r.econ) || !inY(r.galtan)) return;
      const x = X(r.econ), y = Y(r.galtan);
      el("circle", { class: "you", cx: x, cy: y, r: 7, stroke: "var(--panel)", "stroke-width": 2 });
      el("text", { class: "lab you", x: x + 10 > hi - 30 ? x - 32 : x + 10, y: y - 8 }, "You");
    } else if (r.galtan !== null && inY(r.galtan)) {
      el("line", { x1: lo, x2: hi, y1: Y(r.galtan), y2: Y(r.galtan), stroke: "var(--you)", "stroke-width": 2, "stroke-dasharray": "6 4" });
      el("text", { class: "lab you", x: lo + 4, y: Y(r.galtan) - 6 }, "You: GAL-TAN only");
    } else if (r.econ !== null && inX(r.econ)) {
      el("line", { y1: lo, y2: hi, x1: X(r.econ), x2: X(r.econ), stroke: "var(--you)", "stroke-width": 2, "stroke-dasharray": "6 4" });
      el("text", { class: "lab you", x: X(r.econ) + 4, y: lo + 14 }, "You: economic only");
    }
  }

  function clear() { document.querySelectorAll(".gt-you").forEach(g => { g.innerHTML = ""; }); }

  function show() {
    const r = score(), res = document.getElementById("gt-you-res");
    clear();
    if (r.galtan === null && r.econ === null) {
      res.textContent = "Answer both statements of at least one theme on each axis to get on the map.";
      return;
    }
    document.querySelectorAll(".gt-you").forEach(g => draw(g, r));
    const f = (v, n, of) => v === null ? "no score yet" : `<b>${v.toFixed(1)}</b> (from ${n} of ${of} themes)`;
    res.innerHTML = `Economic left–right: ${f(r.econ, r.econN, 5)}. GAL-TAN: ${f(r.galtan, r.galtanN, 10)}. ` +
      `<a href="#" onclick="document.querySelector('.gt-chart').scrollIntoView({behavior:'smooth'});return false">See yourself on the map</a>.`;
  }

  form.addEventListener("change", e => {
    const id = Number(e.target.name.slice(1));
    answers[id] = e.target.value === "dk" ? "dk" : Number(e.target.value);
    store.set(answers);
    if (document.getElementById("gt-you-res").textContent) show();
  });
  document.getElementById("gt-score").addEventListener("click", show);
  document.getElementById("gt-reset").addEventListener("click", () => {
    answers = {}; store.del(); render();
    clear(); document.getElementById("gt-you-res").textContent = "";
  });
  render();
  const r0 = score(); if (r0.galtan !== null || r0.econ !== null) show();
})();
