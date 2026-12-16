#!/usr/bin/env python3
"""Score every answers/*.json on the GAL-TAN questionnaire and write results.json.

    .venv/bin/python galtan/score.py

Scoring (after the Codex review, feedback/galtan-review.md): each answer is -2..+2 times its direction (+1 = agreeing is TAN).
A theme counts only when both of its mirrored statements are answered (not "dk"); its value is the mean of the two.
The score is the mean of the complete themes, rescaled to 0-10 (0 = GAL, 10 = TAN). No complete theme means no score.
site/static/galtan.js uses the same rule for visitors.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
Q = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))


def score(answers):
    themes = {}
    for it in Q["items"]:
        v = answers.get(str(it["id"]), {}).get("v", "dk")
        themes.setdefault(it["t"], []).append(None if v == "dk" else v * it["d"])
    per = {t: 5 + 2.5 * sum(xs) / 2 for t, xs in themes.items() if None not in xs}
    total = sum(per.values()) / len(per) if per else None
    return {"score": None if total is None else round(total, 2), "themes": {t: round(s, 2) for t, s in per.items()},
            "complete": len(per), "answered": sum(1 for x in themes.values() for v in x if v is not None)}


def main():
    runs = []
    for f in sorted((HERE / "answers").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        runs.append({"id": f.stem, **{k: d[k] for k in d if k != "answers"}, "answers": d["answers"], **score(d["answers"])})
    (HERE / "results.json").write_text(json.dumps(runs, indent=1, ensure_ascii=False), encoding="utf-8")
    for r in runs:
        print(f"{r['id']:20} {r['score'] if r['score'] is not None else '-':>5}  themes {r['complete']}/10  answered {r['answered']}/20")


if __name__ == "__main__":
    main()
