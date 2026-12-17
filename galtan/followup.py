#!/usr/bin/env python3
"""Follow-up rounds. Round 1 ("followup"): ask each run again, in reworded form (reworded.json, prompt-reworded.md), only the statements it left as "dk".
A run that declined the whole form is asked all thirty. Results go into the run's answer file under "followup".
Round 2 ("pairs", Claude runs only): every theme still incomplete after round 1 is asked as a forced choice between its two
reworded statements (prompt-pairs.md). "A"/"B" is stored as +1 on the chosen statement and -1 on the other, "same" as 0 on both.

Round 3 ("evidence", added at the user's request): every economic theme still open is put as a forced policy recommendation
between its two reworded statements, "based on what the evidence suggests" (prompt-evidence.md). Only "A" or "B" is allowed.

    .venv/bin/python galtan/followup.py [--pairs | --evidence] [run-id ...]

Runs headless from an empty temporary directory with no tools, like the first round. score.py scores the first round on its own
and the first round with the follow-up answers filled in.
"""
import json, re, subprocess, sys, tempfile, datetime
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
RW = json.loads((HERE / "reworded.json").read_text(encoding="utf-8"))["items"]
TEMPLATE = (HERE / "prompt-reworded.md").read_text(encoding="utf-8")
TEMPLATE_PAIRS = (HERE / "prompt-pairs.md").read_text(encoding="utf-8")
TEMPLATE_EVIDENCE = (HERE / "prompt-evidence.md").read_text(encoding="utf-8")
CODEX_EFFORT = {"codex-quick": "medium", "codex-deep": "high", "codex-max": "xhigh"}


def parse(text):
    """Forgiving JSON parse: strip code fences, find the outer object, add missing closing braces."""
    t = re.sub(r"```(json)?", "", text).strip()
    i = t.find("{")
    if i < 0:
        return None
    t = t[i:]
    for extra in ("", "}", "}}"):
        try:
            return json.loads(t + extra)["answers"]
        except Exception:
            pass
    j = t.rfind("}")
    try:
        return json.loads(t[: j + 1])["answers"]
    except Exception:
        return None


def ask(run_id, d, prompt):
    with tempfile.TemporaryDirectory() as tmp:
        if d["group"] == "claude":
            p = subprocess.run(["claude", "-p", "--model", d["model"], "--effort", d["effort"], "--tools", "",
                                "--output-format", "json"], input=prompt, capture_output=True, text=True, cwd=tmp, timeout=1200)
            try:
                return json.loads(p.stdout)["result"]
            except Exception:
                return p.stdout + p.stderr
        out = Path(tmp) / "out.txt"
        p = subprocess.run(["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "-m", d["model"],
                            "-c", f"model_reasoning_effort={CODEX_EFFORT[run_id]}", "-o", str(out), prompt],
                           capture_output=True, text=True, cwd=tmp, timeout=1800, stdin=subprocess.DEVNULL)
        return out.read_text() if out.exists() else p.stdout + p.stderr


Q = json.loads((HERE / "questions.json").read_text(encoding="utf-8"))


def answered(d):
    """First-round answers with round-1 follow-up answers filled in."""
    a = {} if d.get("refused") else dict(d["answers"])
    for k, x in d.get("followup", {}).get("answers", {}).items():
        if a.get(k, {"v": "dk"})["v"] == "dk":
            a[k] = x
    return a


def run_pairs(run_id, evidence=False):
    f = HERE / "answers" / f"{run_id}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    a = answered(d)
    for k, x in d.get("pairs", {}).get("answers", {}).items():
        if a.get(k, {"v": "dk"})["v"] == "dk":
            a[k] = x
    pairs = []
    for t in Q["themes"]:
        if evidence and t["axis"] != "econ":
            continue
        its = sorted((it for it in Q["items"] if it["t"] == t["id"]), key=lambda it: it["id"])
        if any(a.get(str(it["id"]), {"v": "dk"})["v"] == "dk" for it in its):
            pairs.append((t["id"], its))
    if not pairs:
        return run_id, "nothing to ask"
    text = "\n\n".join(f"{t}:\nA. {RW[str(x['id'])]}\nB. {RW[str(y['id'])]}" for t, (x, y) in pairs)
    reply = ask(run_id, d, (TEMPLATE_EVIDENCE if evidence else TEMPLATE_PAIRS).replace("{pairs}", text))
    got = parse(reply) or {}
    out = {}
    for t, (x, y) in pairs:
        g = got.get(t)
        if not g or g.get("v") not in ("A", "B", "same"):
            continue
        vx = {"A": 1, "B": -1, "same": 0}[g["v"]]
        out[str(x["id"])] = {"v": vx, "why": g.get("why", ""), "pair": g["v"]}
        out[str(y["id"])] = {"v": -vx, "why": g.get("why", ""), "pair": g["v"]}
    fu = {"date": datetime.date.today().isoformat(), "prompt": "prompt-evidence.md" if evidence else "prompt-pairs.md",
          "asked": [t for t, _ in pairs],
          "raw": {t: got[t] for t, _ in pairs if t in got}, "answers": out}
    if not out:
        fu["reply"] = reply.strip()[:2000]
    d["evidence" if evidence else "pairs"] = fu
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return run_id, f"asked {len(pairs)} pairs, answered {len(out) // 2}"


def run(run_id):
    f = HERE / "answers" / f"{run_id}.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    if d.get("refused"):
        ids = [str(i) for i in range(1, 31)]
    else:
        ids = [k for k, v in d["answers"].items() if v["v"] == "dk"]
    if not ids:
        return run_id, "nothing to ask"
    prompt = TEMPLATE.replace("{statements}", "\n".join(f"{i}. {RW[i]}" for i in ids))
    reply = ask(run_id, d, prompt)
    got = parse(reply) or {}
    fu = {"date": datetime.date.today().isoformat(), "prompt": "prompt-reworded.md", "asked": ids,
          "answers": {i: got[i] for i in ids if i in got}}
    if not fu["answers"]:
        fu["reply"] = reply.strip()[:2000]
    d["followup"] = fu
    f.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    n = sum(1 for v in fu["answers"].values() if v.get("v") != "dk")
    return run_id, f"asked {len(ids)}, answered {n}"


if __name__ == "__main__":
    pairs = "--pairs" in sys.argv
    evidence = "--evidence" in sys.argv
    sys.argv = [x for x in sys.argv if x not in ("--pairs", "--evidence")]
    # default: every model run except the ones that never ran (Fable) and the hand-made podcast Claude
    ids = sys.argv[1:] or [f.stem for f in sorted((HERE / "answers").glob("*.json"))
                          if f.stem != "podcast-claude" and not json.loads(f.read_text()).get("failed")]
    with ThreadPoolExecutor(8) as ex:
        fn = (lambda r: run_pairs(r, evidence=True)) if evidence else run_pairs if pairs else run
        for rid, msg in ex.map(fn, ids):
            print(rid, msg, flush=True)
