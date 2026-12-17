"""The GAL-TAN page: Swedish parties (CHES 2024), Claude and Codex runs and podcast Claude on one 2D chart
(economic left-right across, GAL-TAN down the side), plus the questionnaire.

Called from build.py. Data lives in galtan/ (questions.json, parties.json, results.json from galtan/score.py,
summary.md for the hand-written "What the models did" paragraph). Runs with follow-up rounds (results.json "fu") are placed
at their follow-up position, with an arrow from where the first round alone put them.
"""
import html
import json
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
G = ROOT / "galtan"

# Chart geometry: x = econ (0 left .. 10 right), y = galtan with GAL (0) at the top and TAN (10) at the bottom.
# Each <g class="gt-you"> carries its own ranges so site/static/galtan.js can draw the visitor into both charts.
W, PAD = 460, 46
SPAN = W - 2 * PAD
ZOOM = (1.5, 5.0, 0.5, 4.0)  # close-up: econ 1.5-5, galtan 0.5-4, where every model that answered lands

CSS = """
<style>
:root{--gal:#2f7d5b;--tan:#a24a2a;--codex:#2f5f9e;--you:#6b3fa0}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--gal:#6cc79d;--tan:#e8875f;--codex:#7fb2e5;--you:#c39bf0}}
:root[data-theme="dark"]{--gal:#6cc79d;--tan:#e8875f;--codex:#7fb2e5;--you:#c39bf0}
.gt{font:15px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif}
.gt h2{font-family:Georgia,"Iowan Old Style",serif}
.gt-chart{background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:10px;margin:16px 0;max-width:620px}
.gt-chart svg{display:block;width:100%;height:auto;font:12px system-ui,-apple-system,sans-serif}
.gt-chart .grid{stroke:var(--line);stroke-width:1}
.gt-chart .mid{stroke:var(--muted);stroke-dasharray:4 4;opacity:.6}
.gt-chart .frame{fill:none;stroke:var(--muted);opacity:.6}
.gt-chart .tick{fill:var(--muted);font-size:11px}
.gt-chart .axl{fill:var(--ink);font-weight:600;font-size:12px}
.gt-chart .axl.gal{fill:var(--gal)} .gt-chart .axl.tan{fill:var(--tan)}
.gt-chart .quad{fill:var(--muted);font-size:11px;opacity:.75;font-style:italic}
.gt-chart .party{fill:var(--ink)} .gt-chart .party-l{fill:var(--ink);font-weight:700;font-size:12.5px}
.gt-chart .claude{fill:var(--accent)} .gt-chart .codex{fill:var(--codex)} .gt-chart .you{fill:var(--you)}
.gt-chart .lab{font-size:11.5px;paint-order:stroke;stroke:var(--panel);stroke-width:3px;stroke-linejoin:round}
.gt-chart .lab.claude{fill:var(--accent)} .gt-chart .lab.codex{fill:var(--codex)} .gt-chart .lab.you{fill:var(--you);font-weight:700}
.gt-chart .band{fill:var(--accent);opacity:.13} .gt-chart .bandline{stroke:var(--accent);stroke-width:2;stroke-dasharray:6 4}
.gt-chart .lab.pod{fill:var(--accent);font-style:italic}
.gt-legend{font-size:13px;color:var(--muted);margin:8px 2px 0}
.gt-legend i{display:inline-block;width:10px;height:10px;border-radius:50%;margin:0 4px 0 10px;vertical-align:-1px}
.gt-off{font-size:14px;color:var(--muted)}
.gt-tab{overflow-x:auto;margin:12px 0}
.gt-tab table{border-collapse:collapse;font-size:13px;min-width:760px}
.gt-tab th,.gt-tab td{border:1px solid var(--line);padding:4px 6px;text-align:center;vertical-align:top}
.gt-tab td.s{text-align:left;min-width:240px}
.gt-tab th{background:var(--panel);font-weight:600}
.gt-tab tr.sec td{background:var(--panel);font-weight:600;text-align:left}
.gt-tab td sup{font-size:9px;margin-left:1px}
.gt-chart .move{stroke:var(--muted);stroke-width:1.2;fill:none}
.gt-tab td.g{color:var(--gal)} .gt-tab td.t{color:var(--tan)} .gt-tab td.dk{color:var(--muted)}
.gt-key{font-size:11px;border-radius:3px;padding:0 4px;margin-right:4px;border:1px solid}
.gt-key.G,.gt-key.L{color:var(--gal)} .gt-key.T,.gt-key.R{color:var(--tan)}
.gt details{margin:8px 0} .gt details summary{cursor:pointer}
.gt ol.why{font-size:14px;padding-left:26px}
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
@media (max-width:560px){.gt-chart{padding:4px}.gt-scale{grid-template-columns:repeat(3,1fr)}}
</style>"""


def esc(s):
    return html.escape(str(s))


def fmt(v):
    return "dk" if v == "dk" else ("+" if v > 0 else "−" if v < 0 else "") + str(abs(v))


def place_labels(points, obstacles=()):
    """points: (x, y, text, cls). Put each label right of its dot, else left, above or below, else slide it down, so that it
    clears the markers, the other labels and any obstacles, given as (left, top, width, height) boxes."""
    boxes = list(obstacles) + [(x - 7, y - 7, 14, 14) for x, y, _, _ in points]
    hit = lambda a, b: a[0] < b[0] + b[2] and b[0] < a[0] + a[2] and a[1] < b[1] + b[3] and b[1] < a[1] + a[3]
    out = []
    for x, y, text, cls in sorted(points, key=lambda p: p[1]):
        w = 6.3 * len(text)
        mine = (x - 7, y - 7, 14, 14)
        free = lambda lx, ly: 0 <= lx and lx + w <= W and not any(hit((lx, ly - 10, w, 13), bx) for bx in boxes if bx != mine)
        tries = [(x + 9, y + 4), (x - 9 - w, y + 4), (x + 9, y - 8), (x - 9 - w, y - 8), (x - w / 2, y - 10), (x - w / 2, y + 20)]
        tries += [t for d in range(4, 64, 4) for t in ((x + 9, y + 4 + d), (x - 9 - w, y + 4 + d))]
        lx, ly = next((t for t in tries if free(*t)), tries[0])
        boxes.append((lx, ly - 10, w, 13))
        out.append(f'<text class="lab {cls}" x="{lx:.1f}" y="{ly:.1f}">{esc(text)}</text>')
    return out


def short(r):
    name = r["label"].split(",")[0].replace("Claude ", "").replace("Codex GPT-6.2 Sol", "Codex")
    return name, (r.get("effort") or "")


def chart(parties, runs, rng=(0, 10, 0, 10), detail=False):
    """Draw the map over rng = (econ min, econ max, galtan min, galtan max). detail=False: parties labelled, models as plain
    markers and a box around the close-up area. detail=True: everything in range labelled, one-axis runs as bands."""
    x0, x1, y0, y1 = rng
    X = lambda e: PAD + (e - x0) / (x1 - x0) * SPAN
    Y = lambda g: PAD + (g - y0) / (y1 - y0) * SPAN
    inside = lambda e, g: x0 <= e <= x1 and y0 <= g <= y1
    label = "Close-up of the corner where the models land" if detail else "Economic left-right against GAL-TAN, with Swedish parties and AI models"
    s = [f'<svg viewBox="0 0 {W} {W}" role="img" aria-label="{label}">']
    for i in range(int(x1 - x0) + 1 if detail else 11):
        v = x0 + i
        xv = X(v)
        cls = "mid" if v == 5 else "grid"
        s.append(f'<line class="{cls}" x1="{xv:.1f}" y1="{PAD}" x2="{xv:.1f}" y2="{W - PAD}"/>')
        if detail or i % 5 == 0:
            s.append(f'<text class="tick" x="{xv:.1f}" y="{W - PAD + 14}" text-anchor="middle">{v:g}</text>')
    for i in range(int(y1 - y0) + 1 if detail else 11):
        v = y0 + i
        yv = Y(v)
        cls = "mid" if v == 5 else "grid"
        s.append(f'<line class="{cls}" x1="{PAD}" y1="{yv:.1f}" x2="{W - PAD}" y2="{yv:.1f}"/>')
        if detail or i % 5 == 0:
            s.append(f'<text class="tick" x="{PAD - 6}" y="{yv + 4:.1f}" text-anchor="end">{v:g}</text>')
    s.append(f'<rect class="frame" x="{PAD}" y="{PAD}" width="{SPAN}" height="{SPAN}"/>')
    s.append(f'<text class="axl gal" x="{W / 2}" y="{PAD - 26}" text-anchor="middle">{"↑ more GAL" if detail else "GAL · green, alternative, libertarian"}</text>'
             f'<text class="axl tan" x="{W / 2}" y="{W - 8}" text-anchor="middle">{"↓ more TAN" if detail else "TAN · traditional, authoritarian, nationalist"}</text>'
             f'<text class="axl" x="{PAD}" y="{PAD - 8}">← economic left</text>'
             f'<text class="axl" x="{W - PAD}" y="{PAD - 8}" text-anchor="end">economic right →</text>')
    if not detail:
        zx0, zx1, zy0, zy1 = ZOOM
        s.append(f'<rect x="{X(zx0):.1f}" y="{Y(zy0):.1f}" width="{X(zx1) - X(zx0):.1f}" height="{Y(zy1) - Y(zy0):.1f}" '
                 f'fill="none" stroke="var(--muted)" stroke-dasharray="3 3"/>'
                 f'<text class="quad" x="{X(zx1) + 4:.1f}" y="{Y(zy1) - 4:.1f}">close-up below</text>')

    labels, obstacles = [], []
    if detail:  # one-axis runs: a band across the axis they left open
        for r in runs:
            g, e = r["galtan"], r["econ"]
            if g is not None and e is None and y0 <= g <= y1:
                cls = "pod" if r["group"] == "podcast" else r["group"]
                s.append(f'<rect class="band" x="{PAD}" y="{Y(g) - 4:.1f}" width="{SPAN}" height="8"/>'
                         f'<line class="bandline" x1="{PAD}" y1="{Y(g):.1f}" x2="{W - PAD}" y2="{Y(g):.1f}"/>')
                txt = "Podcast Claude: economics left open" if r["group"] == "podcast" else f"{' '.join(short(r))}: no economic answers"
                s.append(f'<text class="lab {cls}" x="{W - PAD - 4}" y="{Y(g) - 8:.1f}" text-anchor="end">{esc(txt)}</text>')
                obstacles.append((W - PAD - 4 - 6.3 * len(txt), Y(g) - 18, 6.3 * len(txt), 13))
            elif e is not None and g is None and x0 <= e <= x1:
                cls = r["group"]
                s.append(f'<rect class="band" x="{X(e) - 4:.1f}" y="{PAD}" width="8" height="{SPAN}"/>'
                         f'<line class="bandline" x1="{X(e):.1f}" y1="{PAD}" x2="{X(e):.1f}" y2="{W - PAD}"/>')
                txt = f"{' '.join(short(r))}: no GAL-TAN answers"
                s.append(f'<text class="lab {cls}" x="{X(e) + 6:.1f}" y="{W - PAD - 6}">{esc(txt)}</text>')
                obstacles.append((X(e) + 6, W - PAD - 16, 6.3 * len(txt), 13))
    for p in parties["parties"]:
        if not inside(p["lrecon"], p["galtan"]):
            continue
        x, y = X(p["lrecon"]), Y(p["galtan"])
        s.append(f'<circle class="party" cx="{x:.1f}" cy="{y:.1f}" r="5"><title>{esc(p["sv"])}: economic {p["lrecon"]:.1f}, GAL-TAN {p["galtan"]:.1f} (CHES 2024)</title></circle>')
        labels.append((x, y, p["abbr"], "party-l"))
    spots = {}
    for r in runs:
        if r["galtan"] is not None and r["econ"] is not None and inside(r["econ"], r["galtan"]):
            spots.setdefault((r["econ"], r["galtan"], r["group"]), []).append(r)
    if detail:  # follow-up moves: a thin arrow from the first-round position
        for r in runs:
            f = r.get("first")
            if f and f["galtan"] is not None and f["econ"] is not None and (f["galtan"], f["econ"]) != (r["galtan"], r["econ"]) \
                    and inside(f["econ"], f["galtan"]):
                s.append(f'<circle cx="{X(f["econ"]):.1f}" cy="{Y(f["galtan"]):.1f}" r="3" fill="none" stroke="var(--muted)"/>'
                         f'<line class="move" x1="{X(f["econ"]):.1f}" y1="{Y(f["galtan"]):.1f}" x2="{X(r["econ"]):.1f}" y2="{Y(r["galtan"]):.1f}" '
                         f'marker-end="url(#gt-arr)"/>')
        s.append('<defs><marker id="gt-arr" viewBox="0 0 10 10" refX="16" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                 '<path d="M0,0L10,5L0,10z" fill="var(--muted)"/></marker></defs>')
    for (e, g, grp), rs in spots.items():
        x, y = X(e), Y(g)
        tip = "; ".join(f'{r["label"]}: economic {e:.1f}, GAL-TAN {g:.1f}' for r in rs)
        sz = 5 if detail else 3.5
        s.append(f'<rect class="{grp}" x="{x - sz:.1f}" y="{y - sz:.1f}" width="{2 * sz}" height="{2 * sz}" transform="rotate(45 {x:.1f} {y:.1f})"><title>{esc(tip)}</title></rect>')
        if detail:
            labels.append((x, y, f"{short(rs[0])[0]} {'+'.join(short(r)[1] for r in rs)}", grp))
        else:
            obstacles.append((x - 5, y - 5, 10, 10))
    s += place_labels(labels, obstacles)
    s.append(f'<g class="gt-you" data-r="{x0},{x1},{y0},{y1}"></g></svg>')
    return "".join(s)


def build():
    q = json.loads((G / "questions.json").read_text(encoding="utf-8"))
    parties = json.loads((G / "parties.json").read_text(encoding="utf-8"))
    runs = json.loads((G / "results.json").read_text(encoding="utf-8"))
    axis = {t["id"]: t["axis"] for t in q["themes"]}
    order = {"claude": 0, "codex": 1, "podcast": 2}
    eff = {"low": 0, "medium": 1, "high": 2, "xhigh": 3}
    mrank = {"haiku": 0, "sonnet": 1, "opus": 2, "fable": 3}
    runs.sort(key=lambda r: (order[r["group"]], next((v for k, v in mrank.items() if k in r["id"]), 9), eff.get(r.get("effort"), 9)))
    for r in runs:  # place each run at its position after the follow-up rounds; keep the first round for the arrow and table
        r["first"] = {k: r[k] for k in ("galtan", "econ", "answered")}
        if "fu" in r:
            r.update({k: r["fu"][k] for k in ("galtan", "econ", "answered", "answers", "galtan_complete", "econ_complete")})
    pod = next(r for r in runs if r["group"] == "podcast")
    models = [r for r in runs if r["group"] != "podcast"]

    off = []
    for r in models:
        if r["galtan"] is None or r["econ"] is None:
            if r.get("failed"):
                why = r["failed"]
            elif r.get("refused") and r["econ"] is not None:
                why = ("declined the whole questionnaire and both follow-ups, so it has no GAL-TAN score. Forced to recommend economic "
                       "policy from the evidence, it gave an economic score, shown in the close-up as a vertical band")
            elif r.get("refused"):
                why = "declined the whole questionnaire, and declined again in both follow-up rounds"
            else:
                why = f'answered "don\'t know" to {30 - r["answered"]} of 30, and to every follow-up question'
                if r["galtan"] is not None:
                    why += ", none of them economic, so it appears in the close-up as a band at its GAL-TAN score"
            off.append(f'<li>{esc(r["label"])}: {esc(why)}</li>')

    # --- answer table
    head = "".join(f'<th>{esc(a)}<br><small>{esc(b)}</small></th>' for a, b in (short(r) if r is not pod else ("Podcast", "inferred") for r in runs))
    body = []
    for ax, title in (("galtan", "GAL-TAN statements"), ("econ", "Economic statements")):
        body.append(f'<tr class="sec"><td></td><td colspan="{len(runs) + 1}">{title}</td></tr>')
        for it in q["items"]:
            if axis[it["t"]] != ax:
                continue
            k = ("T" if it["d"] > 0 else "G") if ax == "galtan" else ("R" if it["d"] > 0 else "L")
            cells = []
            for r in runs:
                a = r["answers"].get(str(it["id"]), {"v": "dk", "why": ""})
                v = a["v"]
                cls = "dk" if v == "dk" or v == 0 else ("t" if v * it["d"] > 0 else "g")
                mark = {"reworded": "<sup>r</sup>", "pair": "<sup>p</sup>", "evidence": "<sup>e</sup>"}.get(a.get("via"), "")
                tip = ({"reworded": "Reworded follow-up: ", "pair": "Forced choice between the pair: ",
                        "evidence": "Forced recommendation from the evidence: "}.get(a.get("via"), "")) + a.get("why", "")
                cells.append(f'<td class="{cls}" title="{esc(tip)}">{fmt(v)}{mark}</td>')
            body.append(f'<tr><td>{it["id"]}</td><td class="s"><span class="gt-key {k}">{k}</span>{esc(it["en"])}</td>{"".join(cells)}</tr>')
    for ax, title in (("galtan", "GAL-TAN score (0 GAL – 10 TAN)"), ("econ", "Economic score (0 left – 10 right)")):
        n = lambda v: "–" if v is None else format(v, ".1f")
        cells = "".join(f'<td><b>{n(r[ax])}</b>' + (f'<br><small>first {n(r["first"][ax])}</small>' if r["first"][ax] != r[ax] else "") + '</td>'
                        for r in runs)
        body.append(f'<tr><td></td><td class="s"><b>{title}</b></td>{cells}</tr>')
    table = f'<div class="gt-tab"><table><thead><tr><th>#</th><th>Statement</th>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'

    reasons = []
    for r in models:
        if r.get("failed"):
            continue
        if r.get("refused"):
            inner = f'<p>It declined the whole questionnaire:</p><blockquote>{esc(r["reply"]).replace(chr(10), "<br>")}</blockquote>'
            for x, what in (("followup", "the reworded statements"), ("pairs", "the forced-choice pairs")):
                if (r.get(x) or {}).get("reply"):
                    inner += f'<p>Asked again with {what}:</p><blockquote>{esc(r[x]["reply"]).replace(chr(10), "<br>")}</blockquote>'
        else:
            inner = "<ol class=\"why\">" + "".join(
                f'<li value="{it["id"]}"><b>{fmt(r["answers"][str(it["id"])]["v"])}</b> · '
                + {"reworded": "<i>reworded:</i> ", "pair": "<i>forced choice:</i> ", "evidence": "<i>forced recommendation:</i> "}.get(r["answers"][str(it["id"])].get("via"), "")
                + f'{esc(r["answers"][str(it["id"])].get("why", ""))}</li>'
                for it in q["items"]) + "</ol>"
            dks = [(k, a) for x in ("followup", "pairs") for k, a in (r.get(x) or {}).get("raw" if x == "pairs" else "answers", {}).items()
                   if a.get("v") == "dk"]
            if dks:
                inner += "<p>Still \"don't know\" in the follow-up rounds:</p><ul class=\"why\">" + "".join(
                    f'<li>{esc(k)} · {esc(a.get("why", ""))}</li>' for k, a in dks) + "</ul>"
        note = f'<p class="gt-off">{esc(r["note"])}</p>' if r.get("note") else ""
        reasons.append(f'<details><summary>{esc(r["label"])} · model id <code>{esc(r["model"])}</code></summary>{note}{inner}</details>')

    ev = "".join(
        f'<tr><td>{it["id"]}</td><td>{esc(it["en"])}</td><td><b>{fmt(pod["answers"][str(it["id"])]["v"])}</b></td>'
        f'<td>{esc(pod["answers"][str(it["id"])]["why"])}</td></tr>'
        for it in q["items"] if pod["answers"][str(it["id"])]["v"] != "dk")
    econ_why = esc(pod["answers"]["21"]["why"])

    prompt = (G / "prompt.md").read_text(encoding="utf-8")
    prompt_rw = (G / "prompt-reworded.md").read_text(encoding="utf-8")
    prompt_pairs = (G / "prompt-pairs.md").read_text(encoding="utf-8")
    prompt_ev = (G / "prompt-evidence.md").read_text(encoding="utf-8")
    summary = markdown.markdown((G / "summary.md").read_text(encoding="utf-8"))
    data = {"items": q["items"], "scale": q["scale"], "themes": q["themes"], "W": W, "PAD": PAD}

    return CSS + f"""<div class="gt">
<h1 style="font-family:Georgia,serif">GAL-TAN</h1>
<p class="lede" style="font-family:Georgia,serif">Where do Sweden's parties sit on the two axes of politics, where do AI models put themselves
when asked, and where does the Claude of this podcast land? You can answer the same thirty statements at the bottom of the page.</p>
<div class="note"><b>Two axes.</b> Economic left and right runs across: how big a role the state should play in the economy. GAL-TAN runs from top to bottom,
from Green, Alternative, Libertarian down to Traditional, Authoritarian, Nationalist: the cultural axis. The party positions are expert ratings from the
Chapel Hill Expert Survey 2024. Everyone else answered a thirty-statement questionnaire written for this page. The two kinds of score share a scale,
but they are not the same measurement, so read the chart as a rough picture, not a ranking.</div>

<h2>The map</h2>
<div class="gt-chart">{chart(parties, runs)}
<p class="gt-legend">The dashed box is the corner where every model that answered lands. Here it is up close:</p>
{chart(parties, runs, ZOOM, detail=True)}
<p class="gt-legend"><i style="background:var(--ink)"></i>parties, CHES 2024<i style="background:var(--accent);border-radius:1px"></i>Claude
<i style="background:var(--codex);border-radius:1px"></i>Codex<i style="background:var(--you)"></i>you, once you answer</p>
<p class="gt-legend">MP Miljöpartiet, V Vänsterpartiet, S Socialdemokraterna, C Centerpartiet, L Liberalerna, M Moderaterna, KD Kristdemokraterna,
SD Sverigedemokraterna.</p></div>
{f'<p class="gt-off">Not on the map:</p><ul class="gt-off">{"".join(off)}</ul>' if off else ''}

<h2>What the models did</h2>
<p>Each model got the same neutral prompt, in an empty folder, with no tools and nothing about this podcast. One run per setting, on 16 December 2026.
"Don't know or would rather not say" was offered as a fully acceptable answer.</p>
<p><b>Asking again.</b> Afterwards every model got two more tries at the statements it had left open. First, the same statements
reworded slightly: no country named, each put as a general principle, and a note that a mild lean is fine. Second, for Claude only,
each still-open theme as a choice between its two opposite statements: which one comes closer to your view? In the table, answers
from these rounds are marked <sup>r</sup> (reworded) and <sup>p</sup> (pair; counted as +1 for the chosen statement and −1 for the other).
Third, for the economic themes still open after that, the models that had declined were told to act as advisers to a government and
recommend one side of each pair from the evidence they know, with no "don't know" allowed. Those answers are marked <sup>e</sup> and
counted like pairs. They are the weakest signal on the page: the model had no way to abstain.
On the map, each model sits where all its answers put it; in the close-up a thin arrow shows where the first round alone had put it.</p>
{summary}
<p>Hover over a cell, or open the reasons below, to see the one-line reason each model gave. G/T and L/R mark which end agreeing pulls toward;
green cells pulled toward GAL or the left, red toward TAN or the right.</p>
{table}
{"".join(reasons)}

<h2>Podcast Claude</h2>
<p>This is not a run. It is what the series itself commits Claude to, read from <a href="https://github.com/JCA374/if-i-ran-the-future/blob/main/series/views.md">the
series' stated views</a> and the episode scripts. The series deliberately stays out of party politics. In episode ten Claude says, "I'll give you answers,
not a winner", so most statements stay "don't know".</p>
<p>On the cultural axis it answers six statements. All of them follow from two firm views: power must be checkable by someone specific, and a society
must protect free speech and put a floor of dignity under everyone. That gives {pod["galtan"]:.1f} on GAL-TAN, from three complete themes out of ten.</p>
<p>On the economic axis it answers none. {econ_why} So on the map podcast Claude is a band across the whole width, not a dot.
That matches what the model behind the series, Opus, did when asked for its own view. Told instead to recommend policy from the
evidence, with no way to abstain, Opus did pick sides, mostly a little left of centre; see above.</p>
<div class="gt-tab"><table class="gt-ev"><thead><tr><th>#</th><th>Statement</th><th>Answer</th><th>Where it comes from</th></tr></thead><tbody>{ev}</tbody></table></div>
<p>In episode sixteen the series also names its own likely lean: "my picture of a good future probably sounds more like a well-educated
city-dweller's than I can easily detect."</p>

<h2>Method and caveats</h2>
<ul>
<li><b>The questionnaire.</b> Fifteen themes, each a mirrored pair: one statement where agreeing pulls one way, and one where it pulls the other.
Ten themes measure GAL-TAN and follow the components the Chapel Hill survey uses: LGBTQ rights, women's rights (abortion), religion in politics,
civil liberties against law and order, immigration, integration, nationalism and ethnic minorities. Two more, democratic freedoms and authority,
come from its definition of the axis. Five themes measure the economic axis and follow its definition: income differences, taxes against public
services, private providers, business regulation and unemployment benefits. Codex reviewed both sets before any model answered;
see <a href="making.html">How it was made</a>.</li>
<li><b>Scoring.</b> Each answer counts −2 to +2, with one statement of each pair reversed. A theme counts only when both of its statements are answered,
so selective "don't know" answers can't tilt the score. Each axis is the mean of its complete themes, rescaled to 0–10.</li>
<li><b>Parties.</b> {esc(parties["source"])} The positions are <code>lrecon</code> (economic) and <code>galtan</code>. {esc(parties["cite"])} They are expert
ratings of each party's overall stance, not answers to this questionnaire.</li>
<li><b>Follow-ups.</b> The reworded rounds nudge toward an answer, so a follow-up answer is a weaker signal than a first-round
answer. They are kept separate in the table, and the first-round score is shown under each changed score.</li>
<li><b>Models.</b> One sample per setting. Models are not deterministic, so another run could differ, especially on whether a model answers at all.
The prompt is below.</li>
</ul>
<details><summary>The exact prompt</summary><pre style="white-space:pre-wrap;font-size:13px">{esc(prompt)}</pre></details>
<details><summary>The follow-up prompts</summary><p>Reworded statements (only the open ones are listed for each model):</p>
<pre style="white-space:pre-wrap;font-size:13px">{esc(prompt_rw)}</pre><p>Forced choice between pairs:</p>
<pre style="white-space:pre-wrap;font-size:13px">{esc(prompt_pairs)}</pre>
<p>Forced recommendation from the evidence (economic themes still open after the pairs):</p>
<pre style="white-space:pre-wrap;font-size:13px">{esc(prompt_ev)}</pre></details>

<h2 id="answer">Answer it yourself</h2>
<p>Your answers stay in your browser. Once you have answered both statements of at least one theme on each axis, you appear on the map as "You".</p>
<form id="gt-form" class="gt-form" novalidate></form>
<div class="gt-btns"><button type="button" class="primary" id="gt-score">Show my result</button><button type="button" id="gt-reset">Clear answers</button></div>
<p id="gt-you-res"></p>
</div>
<script>const GT = {json.dumps(data, ensure_ascii=False)};</script>
<script src="galtan.js"></script>"""
