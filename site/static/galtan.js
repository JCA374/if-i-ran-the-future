// GAL-TAN questionnaire for visitors. Same scoring as galtan/score.py: a theme counts only when both of its mirrored
// statements are answered; score = 5 + 2.5 * mean over complete themes of the mean signed answer (0 = GAL, 10 = TAN).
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

  function score() {
    const per = {};
    for (const it of GT.items) {
      const v = answers[it.id];
      (per[it.t] ||= []).push(v === undefined || v === "dk" ? null : v * it.d);
    }
    const done = Object.values(per).filter(xs => !xs.includes(null)).map(xs => 5 + 2.5 * (xs[0] + xs[1]) / 2);
    return { n: done.length, s: done.length ? done.reduce((a, b) => a + b, 0) / done.length : null };
  }

  function show() {
    const r = score(), row = document.getElementById("gt-you-row"), res = document.getElementById("gt-you-res");
    if (r.s === null) {
      row.innerHTML = "";
      res.textContent = "Answer both statements of at least one theme to get a score.";
      return;
    }
    const side = r.s < 7 ? `left:calc(${r.s * 10}% + 12px)` : `right:calc(${100 - r.s * 10}% + 12px)`;
    row.innerHTML = `<div class="gt-group">You · questionnaire estimate</div><div class="gt-row"><div class="lab">You<small>${r.n} of 10 themes</small></div>` +
      `<div class="gt-track"><span class="gt-dot you" style="left:${r.s * 10}%"></span><span class="gt-val" style="${side}">${r.s.toFixed(1)}</span></div></div>`;
    res.innerHTML = `Your estimate: <b>${r.s.toFixed(1)}</b> on the 0–10 scale, from ${r.n} of 10 complete themes. ` +
      `<a href="#gt-you-row" onclick="document.querySelector('.gt-chart').scrollIntoView({behavior:'smooth'});return false">See yourself on the chart</a>.`;
  }

  form.addEventListener("change", e => {
    const id = Number(e.target.name.slice(1));
    answers[id] = e.target.value === "dk" ? "dk" : Number(e.target.value);
    store.set(answers);
    if (document.getElementById("gt-you-row").innerHTML) show();
  });
  document.getElementById("gt-score").addEventListener("click", show);
  document.getElementById("gt-reset").addEventListener("click", () => {
    answers = {}; store.del(); render();
    document.getElementById("gt-you-row").innerHTML = ""; document.getElementById("gt-you-res").textContent = "";
  });
  render();
  if (score().s !== null) show();
})();
