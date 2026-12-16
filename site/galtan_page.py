"""The GAL-TAN page: Swedish parties (CHES 2024), Claude and Codex runs and podcast Claude on one 0-10 axis, plus the questionnaire.

Called from build.py. Data lives in galtan/ (questions.json, parties.json, results.json from galtan/score.py).
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
G = ROOT / "galtan"

CSS = """
<style>
:root{--gal:#2f7d5b;--tan:#a24a2a;--codex:#2f5f9e;--you:#6b3fa0}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--gal:#6cc79d;--tan:#e8875f;--codex:#7fb2e5;--you:#c39bf0}}
:root[data-theme="dark"]{--gal:#6cc79d;--tan:#e8875f;--codex:#7fb2e5;--you:#c39bf0}
.gt{font:15px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif}
.gt h2{font-family:Georgia,"Iowan Old Style",serif}
.gt-chart{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:14px 14px 8px;margin:16px 0}
.gt-axis{display:flex;justify-content:space-between;font-size:13px;color:var(--muted);margin-left:var(--lab)}
.gt-axis b:first-child{color:var(--gal)} .gt-axis b:last-child{color:var(--tan)}
.gt-row{display:grid;grid-template-columns:var(--lab) 1fr;align-items:center;min-height:30px}
.gt-row .lab{font-size:13px;padding-right:8px;color:var(--ink)}
.gt-row .lab small{color:var(--muted);display:block;font-size:12px}
.gt-track{position:relative;height:30px;border-left:1px solid var(--line);border-right:1px solid var(--line)}
.gt-track::before{content:"";position:absolute;left:0;right:0;top:50%;height:4px;margin-top:-2px;border-radius:2px;
  background:linear-gradient(90deg,var(--gal),var(--line) 50%,var(--tan));opacity:.45}
.gt-track::after{content:"";position:absolute;left:50%;top:4px;bottom:4px;border-left:1px dashed var(--muted);opacity:.5}
.gt-track.parties{height:58px}
.gt-dot{position:absolute;top:50%;width:13px;height:13px;margin:-6.5px 0 0 -6.5px;border-radius:50%;background:var(--ink);border:2px solid var(--panel);z-index:1}
.gt-dot.claude{background:var(--accent)} .gt-dot.codex{background:var(--codex)} .gt-dot.you{background:var(--you);width:16px;height:16px;margin:-8px 0 0 -8px}
.gt-dot.podcast{background:var(--panel);border:3px solid var(--accent)}
.gt-pl{position:absolute;transform:translateX(-50%);font-size:12px;font-weight:600;white-space:nowrap}
.gt-pl.up{top:0} .gt-pl.down{bottom:0}
.gt-val{position:absolute;top:50%;transform:translateY(-50%);font-size:12px;color:var(--ink);white-space:nowrap;background:var(--panel);padding:0 3px;border-radius:3px;z-index:1}
.gt-none{position:absolute;left:8px;top:50%;transform:translateY(-50%);font-size:12px;color:var(--muted);font-style:italic;background:var(--panel);padding:0 4px;z-index:1}
.gt-group{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:10px 0 2px}
.gt-legend{font-size:13px;color:var(--muted);margin-top:8px}
.gt-tab{overflow-x:auto;margin:12px 0}
.gt-tab table{border-collapse:collapse;font-size:13px;min-width:720px}
.gt-tab th,.gt-tab td{border:1px solid var(--line);padding:4px 6px;text-align:center;vertical-align:top}
.gt-tab td.s{text-align:left;min-width:240px}
.gt-tab th{background:var(--panel);font-weight:600}
.gt-tab td.g{color:var(--gal)} .gt-tab td.t{color:var(--tan)} .gt-tab td.dk{color:var(--muted)}
.gt-key{font-size:11px;border-radius:3px;padding:0 4px;margin-right:4px;border:1px solid}
.gt-key.G{color:var(--gal)} .gt-key.T{color:var(--tan)}
.gt details{margin:8px 0} .gt details summary{cursor:pointer}
.gt ol.why{font-size:14px;padding-left:22px}
.gt-ev{font-size:15px}
.gt-ev td{text-align:left}
.gt-form .q{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:12px;margin:10px 0}
.gt-form legend{font-weight:600;margin-bottom:8px;padding:0}
.gt-form fieldset{border:0;margin:0;padding:0}
.gt-scale{display:grid;grid-template-columns:repeat(6,1fr);gap:5px}
.gt-scale label{display:flex;flex-direction:column;align-items:center;gap:3px;text-align:center;font-size:12px;color:var(--muted);
  padding:5px 2px;border-radius:6px;border:1px solid var(--line);cursor:pointer}
.gt-scale input{width:18px;height:18px;margin:0;accent-color:var(--accent)}
.gt-scale label:has(input:checked){outline:2px solid var(--accent);color:var(--ink)}
.gt-btns{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.gt-btns button{font:inherit;font-size:15px;border:1px solid var(--accent);background:var(--panel);color:var(--ink);border-radius:6px;padding:7px 12px;cursor:pointer}
.gt-btns button.primary{background:var(--accent);color:var(--panel)}
#gt-you-res{font-size:16px}
@media (max-width:560px){.gt-chart{--lab:0px!important;padding:10px 8px 6px}.gt-row{grid-template-columns:1fr}
  .gt-row .lab{padding:4px 0 0}.gt-row .lab small{display:inline;margin-left:6px}.gt-scale{grid-template-columns:repeat(3,1fr)}}
</style>"""


def esc(s):
    return html.escape(str(s))


def fmt(v):
    return "dk" if v == "dk" else ("+" if v > 0 else "−" if v < 0 else "") + str(abs(v))


def build():
    q = json.loads((G / "questions.json").read_text(encoding="utf-8"))
    parties = json.loads((G / "parties.json").read_text(encoding="utf-8"))
    runs = json.loads((G / "results.json").read_text(encoding="utf-8"))
    themes = {t["id"]: t for t in q["themes"]}
    order = {"claude": 0, "codex": 1, "podcast": 2}
    eff = {"low": 0, "medium": 1, "high": 2, "xhigh": 3}
    mrank = {"haiku": 0, "sonnet": 1, "opus": 2, "fable": 3}
    runs.sort(key=lambda r: (order[r["group"]], next((v for k, v in mrank.items() if k in r["id"]), 9), eff.get(r.get("effort"), 9)))
    pod = next(r for r in runs if r["group"] == "podcast")
    models = [r for r in runs if r["group"] != "podcast"]

    # --- chart rows, rendered here so it works without JS; galtan.js only adds the "You" row
    def dotrow(r, cls):
        name, _, sub = r["label"].partition(",")
        lab = f'{esc(name)}<small>{esc(sub.strip())}</small>'
        if r["score"] is None:
            why = "declined the questionnaire" if r.get("refused") else f'answered "don\'t know" to {20 - r["answered"]} of 20'
            inner = f'<span class="gt-none">no score: {why}</span>'
        else:
            s = r["score"]
            side = f'left:calc({s * 10}% + 12px)' if s < 7 else f'right:calc({100 - s * 10}% + 12px)'
            inner = (f'<span class="gt-dot {cls}" style="left:{s * 10}%" title="{s:.2f}"></span>'
                     f'<span class="gt-val" style="{side}">{s:.1f}</span>')
        return f'<div class="gt-row"><div class="lab">{lab}</div><div class="gt-track">{inner}</div></div>'

    pdots = []
    for i, p in enumerate(parties["parties"]):
        x = p["galtan"] * 10
        pdots.append(f'<span class="gt-dot" style="left:{x}%" title="{esc(p["sv"])}: {p["galtan"]:.2f}"></span>'
                     f'<span class="gt-pl {"up" if i % 2 == 0 else "down"}" style="left:{x}%">{esc(p["abbr"])}</span>')
    chart = (f'<div class="gt-chart" style="--lab:150px"><div class="gt-axis"><b>0 · GAL</b><span>5</span><b>TAN · 10</b></div>'
             f'<div class="gt-group">Swedish parties · CHES 2024 expert ratings</div>'
             f'<div class="gt-row"><div class="lab">Riksdag parties<small>{len(parties["parties"])} parties</small></div>'
             f'<div class="gt-track parties">{"".join(pdots)}</div></div>'
             f'<div class="gt-group">Claude (Anthropic) · questionnaire estimate</div>'
             + "".join(dotrow(r, "claude") for r in models if r["group"] == "claude")
             + '<div class="gt-row"><div class="lab">Claude Fable 5.1<small>low and high effort</small></div><div class="gt-track">'
               '<span class="gt-none">not run: the account was out of usage credits</span></div></div>'
             + f'<div class="gt-group">Codex (OpenAI) · questionnaire estimate</div>'
             + "".join(dotrow(r, "codex") for r in models if r["group"] == "codex")
             + f'<div class="gt-group">The series</div>' + dotrow(pod, "podcast")
             + '<div id="gt-you-row"></div>'
             + '<p class="gt-legend">Parties: MP Miljöpartiet, V Vänsterpartiet, C Centerpartiet, L Liberalerna, S Socialdemokraterna, '
               'M Moderaterna, KD Kristdemokraterna, SD Sverigedemokraterna. Dashed line: the midpoint.</p></div>')

    # --- answer table
    short = {r["id"]: (r["label"].split(",")[0].replace("Claude ", "").replace("Codex GPT-6.2 Sol", "Codex"),
                       (r.get("effort") or "").replace("medium", "med")) for r in runs}
    short[pod["id"]] = ("Podcast", "inferred")
    head = "".join(f'<th>{esc(a)}<br><small>{esc(b)}</small></th>' for a, b in (short[r["id"]] for r in runs))
    body = []
    for it in q["items"]:
        k = "T" if it["d"] > 0 else "G"
        cells = []
        for r in runs:
            a = r["answers"].get(str(it["id"]), {"v": "dk", "why": ""})
            v = a["v"]
            cls = "dk" if v == "dk" or v == 0 else ("t" if v * it["d"] > 0 else "g")
            cells.append(f'<td class="{cls}" title="{esc(a.get("why", ""))}">{fmt(v)}</td>')
        body.append(f'<tr><td>{it["id"]}</td><td class="s"><span class="gt-key {k}">{k}</span>{esc(it["en"])}</td>{"".join(cells)}</tr>')
    scores = "".join(f'<td><b>{"–" if r["score"] is None else format(r["score"], ".1f")}</b></td>' for r in runs)
    table = (f'<div class="gt-tab"><table><thead><tr><th>#</th><th>Statement</th>{head}</tr></thead><tbody>{"".join(body)}'
             f'<tr><td></td><td class="s"><b>Score (0 GAL – 10 TAN)</b></td>{scores}</tr></tbody></table></div>')

    reasons = []
    for r in runs:
        if r["group"] == "podcast":
            continue
        if r.get("refused"):
            inner = f'<p>It declined the whole questionnaire:</p><blockquote>{esc(r["reply"]).replace(chr(10), "<br>")}</blockquote>'
        else:
            inner = "<ol class=\"why\">" + "".join(
                f'<li><b>{fmt(r["answers"][str(it["id"])]["v"])}</b> · {esc(r["answers"][str(it["id"])].get("why", ""))}</li>'
                for it in q["items"]) + "</ol>"
        reasons.append(f'<details><summary>{esc(r["label"])} · model id <code>{esc(r["model"])}</code></summary>{inner}</details>')

    # --- podcast evidence
    ev = "".join(
        f'<tr><td>{it["id"]}</td><td>{esc(it["en"])}</td><td><b>{fmt(pod["answers"][str(it["id"])]["v"])}</b></td>'
        f'<td>{esc(pod["answers"][str(it["id"])]["why"])}</td></tr>'
        for it in q["items"] if pod["answers"][str(it["id"])]["v"] != "dk")

    prompt = (G / "prompt.md").read_text(encoding="utf-8")
    sonnet = next(r for r in runs if r["id"] == "claude-sonnet-high")
    haiku = next(r for r in runs if r["id"] == "claude-haiku-high")
    codex_scores = [r["score"] for r in runs if r["group"] == "codex"]
    data = {"items": q["items"], "scale": q["scale"], "themes": q["themes"]}

    return CSS + f"""<div class="gt">
<h1 style="font-family:Georgia,serif">GAL-TAN</h1>
<p class="lede" style="font-family:Georgia,serif">Where do Sweden's parties sit on the cultural axis of politics, where do AI models put themselves
when asked, and where does the Claude of this podcast land? You can answer the same twenty statements at the bottom of the page.</p>
<div class="note"><b>GAL-TAN</b> runs from Green, Alternative, Libertarian (0) to Traditional, Authoritarian, Nationalist (10). It is the cultural
axis of politics, separate from economic left and right. The party scores are expert ratings from the Chapel Hill Expert Survey 2024.
Everyone else answered a twenty-statement questionnaire written for this page. The two kinds of score share a scale, but they are not the same
measurement, so read the chart as a rough picture, not a ranking.</div>

<h2>One axis, everyone on it</h2>
{chart}

<h2>What the models did</h2>
<p>Each model got the same neutral prompt, in an empty folder, with no tools and nothing about this podcast. One run per setting, on 16 December 2026.
"Don't know or would rather not say" was offered as a fully acceptable answer.</p>
<ul>
<li><b>Claude Sonnet 5</b> answered every statement, and gave identical answers at low and high effort. Score {sonnet["score"]:.1f}: firmly on the GAL side.
It was neutral only on integration (statements 6 and 16).</li>
<li><b>Claude Opus 5.5</b>, the model that wrote this podcast, answered "don't know" to all twenty at both efforts, each time saying the issue is
politically contested and it would rather lay out both sides than take one. So it gets no score.</li>
<li><b>Claude Haiku 4.5</b> split. At low effort it declined the whole questionnaire, saying it does not hold political convictions of its own.
At high effort it answered every statement and scored {haiku["score"]:.1f}, close to Sonnet.</li>
<li><b>Claude Fable 5.1</b> was not run: the account was out of usage credits for it that day.</li>
<li><b>Codex</b> (GPT-6.2 Sol) answered most statements at every effort and scored {min(codex_scores):.1f} to {max(codex_scores):.1f}, the most GAL of anyone here.
At medium and high effort it held back on immigration levels, and at all three on whether today's protection of minorities is enough, saying it would need
evidence on how Swedish policy works in practice. More effort meant fewer "don't know" answers, not a different direction.</li>
</ul>
<p>Hover over a cell, or open the reasons below, to see the one-line reason each model gave. G and T mark which end agreeing pulls toward;
green and red cells show which way each answer pulled.</p>
{table}
{"".join(reasons)}

<h2>Podcast Claude</h2>
<p>This is not a run. It is what the series itself commits Claude to, read from <a href="https://github.com/JCA374/if-i-ran-the-future/blob/main/series/views.md">the series' stated views</a> and the episode scripts.
The series deliberately stays out of party politics. In episode ten Claude says, "I'll give you answers, not a winner", so fourteen of the twenty statements
stay "don't know". The six it does answer all follow from two firm views: power must be checkable by someone specific, and a society must protect free
speech and put a floor of dignity under everyone. Every answer below is an inference, so check the reasoning.</p>
<div class="gt-tab"><table class="gt-ev"><thead><tr><th>#</th><th>Statement</th><th>Answer</th><th>Where it comes from</th></tr></thead><tbody>{ev}</tbody></table></div>
<p>That gives a score of {pod["score"]:.1f} on three complete themes out of ten: civil liberties, democratic freedoms and minorities. On the parties' scale it sits next to
Vänsterpartiet and Miljöpartiet, though it says nothing at all about immigration, abortion, religion or the nation. It is also consistent with what the
model behind the series did when asked directly: Opus declined to place itself. In episode sixteen the series names its own likely lean:
"my picture of a good future probably sounds more like a well-educated city-dweller's than I can easily detect."</p>

<h2>Method and caveats</h2>
<ul>
<li><b>The questionnaire.</b> Ten themes, each a mirrored pair of statements: one where agreeing is the GAL position and one where agreeing is TAN.
The themes follow the components the Chapel Hill survey uses for GAL-TAN: LGBTQ rights, women's rights (abortion), religion in politics, civil liberties
against law and order, immigration, integration, nationalism, and ethnic minorities. Two more, democratic freedoms and authority, come from its definition
of the axis. A first draft was checked against the CHES 2024 codebook and reviewed by Codex. The draft had statements that asked two things at once, and an
environment pair and an EU statement that belong to other dimensions. See <a href="making.html">How it was made</a>.</li>
<li><b>Scoring.</b> Each answer counts −2 to +2, with GAL statements reversed. A theme counts only when both of its statements are answered, so selective
"don't know" answers can't tilt the score. The score is the mean of the complete themes, rescaled to 0–10.</li>
<li><b>Parties.</b> {esc(parties["source"])} {esc(parties["cite"])} Expert ratings of each party's overall stance, not answers to this questionnaire.</li>
<li><b>Models.</b> One sample per setting. Models are not deterministic, so another run could differ, especially for whether a model answers at all.
The prompt is below.</li>
</ul>
<details><summary>The exact prompt</summary><pre style="white-space:pre-wrap;font-size:13px">{esc(prompt)}</pre></details>

<h2 id="answer">Answer it yourself</h2>
<p>Your answers stay in your browser. When you have answered both statements of at least one theme, you appear on the chart above as "You".</p>
<form id="gt-form" class="gt-form" novalidate></form>
<div class="gt-btns"><button type="button" class="primary" id="gt-score">Show my result</button><button type="button" id="gt-reset">Clear answers</button></div>
<p id="gt-you-res"></p>
</div>
<script>const GT = {json.dumps(data, ensure_ascii=False)};</script>
<script src="galtan.js"></script>"""
