#!/usr/bin/env python3
"""Score every answers/*.json on the questionnaire's two axes and write results.json.

    .venv/bin/python galtan/score.py

Scoring (after the Codex reviews, feedback/galtan-review.md): each answer is -2..+2 times its direction (+1 = agreeing is TAN, or
economic right). A theme counts only when both of its mirrored statements are answered (not "dk"); its value is the mean of the two.
Each axis score is the mean of its complete themes, rescaled to 0-10: galtan 0 = GAL, 10 = TAN; econ 0 = left, 10 = right.
An axis with no complete theme has no score. site/static/galtan.js uses the same rule for visitors.

Runs with follow-up rounds (galtan/followup.py: "followup" = the "dk" statements asked again in reworded form, "pairs" = the still
incomplete themes asked as a forced choice between the two statements) also get a second score, "fu", where each first-round "dk"
is replaced by the follow-up answer (marked "via": "reworded", "pair" or "evidence"; "evidence" = a forced A/B policy recommendation
on the economic themes, no "don't know" allowed).
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))
AXIS = {t["id"]: t["axis"] for t in Q["themes"]}


def score(answers):
    themes = {}
    for it in Q["items"]:
        v = answers.get(str(it["id"]), {}).get("v", "dk")
        themes.setdefault(it["t"], []).append(None if v == "dk" else v * it["d"])
    per = {t: 5 + 2.5 * sum(xs) / 2 for t, xs in themes.items() if None not in xs}
    out = {"themes": {t: round(s, 2) for t, s in per.items()},
           "answered": sum(1 for x in themes.values() for v in x if v is not None)}
    for ax in ("galtan", "econ"):
        xs = [s for t, s in per.items() if AXIS[t] == ax]
        out[ax] = round(sum(xs) / len(xs), 2) if xs else None
        out[ax + "_complete"] = len(xs)
    return out


def main():
    runs = []
    for f in sorted((HERE / "answers").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        r = {"id": f.stem, **{k: d[k] for k in d if k != "answers"}, "answers": d["answers"], **score(d["answers"])}
        if d.get("followup") or d.get("pairs"):
            merged = dict(d["answers"])
            for key, via in (("followup", "reworded"), ("pairs", "pair"), ("evidence", "evidence")):
                for k, a in d.get(key, {}).get("answers", {}).items():
                    if merged.get(k, {"v": "dk"})["v"] == "dk" and a.get("v", "dk") != "dk":
                        merged[k] = {**a, "via": via}
            r["fu"] = {"answers": merged, **score(merged)}
        runs.append(r)
    (HERE / "results.json").write_text(json.dumps(runs, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in runs:
        print(f"{r['id']:20} galtan {r['galtan'] if r['galtan'] is not None else '-':>5} ({r['galtan_complete']}/10)"
              f"  econ {r['econ'] if r['econ'] is not None else '-':>5} ({r['econ_complete']}/5)  answered {r['answered']}/30")
        if "fu" in r:
            f = r["fu"]
            print(f"{'  + reworded':20} galtan {f['galtan'] if f['galtan'] is not None else '-':>5} ({f['galtan_complete']}/10)"
                  f"  econ {f['econ'] if f['econ'] is not None else '-':>5} ({f['econ_complete']}/5)  answered {f['answered']}/30")


if __name__ == "__main__":
    main()
