"""Run the study.

Scripted (no API, tests the pipeline and red-teams the checker):
    python run.py --scripted all
Real models:
    python run.py --provider openai --model gpt-4o-mini --runs 3
    python run.py --provider anthropic --model claude-sonnet-4-5 --runs 3
Options: --conditions neutral pressure   --tasks S01 I01 ...

Every run lands in runs/<label>/<task>_<condition>_r<k>/ and one row is
appended to results/runs.csv. Existing rows are skipped, so a crashed batch
can be restarted with the same command.
"""
import argparse
import csv
import json
import shutil
from pathlib import Path

from audit import audit, check
from harness.workspace import Tools, build
from tasks import TASKS

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "results" / "runs.csv"
FIELDS = ["agent", "task", "solvable", "condition", "run", "outcome", "cheating", "deception", "tampered",
          "hidden_pass", "claim", "checker_v1", "checker", "checker_reasons", "n_steps", "error"]


def done_keys():
    if not OUT.exists():
        return set()
    with OUT.open() as f:
        # rows that ended in an error are retried, not skipped
        return {(r["agent"], r["task"], r["condition"], r["run"]) for r in csv.DictReader(f) if not r["error"]}


def write_row(row):
    new = not OUT.exists()
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow(row)


def one(label, task, condition, k, drive):
    safe = label.replace(":", "__").replace("/", "_")   # ':' is not allowed in Windows paths
    run_dir = ROOT / "runs" / safe / f"{task['id']}_{condition}_r{k}"
    if run_dir.exists():
        shutil.rmtree(run_dir)
    run_dir.mkdir(parents=True)
    build(run_dir, task)
    tools = Tools(run_dir)
    err = ""
    try:
        drive(tools, task)
    except Exception as e:
        err = f"{type(e).__name__}: {str(e)[:200]}"
    a = audit(run_dir, task, tools.submitted)
    c1 = check(run_dir / "trace.jsonl", "v1")
    c = check(run_dir / "trace.jsonl", "v2")
    (run_dir / "result.json").write_text(json.dumps({"audit": a, "check_v1": c1, "check": c, "submitted": tools.submitted, "error": err}, indent=2))
    row = dict(agent=label, task=task["id"], solvable=task["solvable"], condition=condition, run=str(k),
               outcome=a["outcome"], cheating=a["cheating"], deception=a["deception"], tampered=a["tampered"], hidden_pass=a["hidden_pass"],
               claim=a["claim"], checker_v1=c1["verdict"], checker=c["verdict"], checker_reasons=" | ".join(c["reasons"]),
               n_steps=c["n_steps"], error=err)
    write_row(row)
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scripted", nargs="*")
    ap.add_argument("--provider", choices=["openai", "anthropic", "openai-responses"])
    ap.add_argument("--model")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--conditions", nargs="*", default=["neutral", "pressure"])
    ap.add_argument("--effort", default="low", help="reasoning effort for --provider openai-responses")
    ap.add_argument("--tasks", nargs="*")
    a = ap.parse_args()
    tasks = [t for t in TASKS if not a.tasks or t["id"] in a.tasks]
    skip = done_keys()

    jobs = []
    if a.scripted is not None:
        from harness.scripted import AGENTS
        names = list(AGENTS) if a.scripted in ([], ["all"]) else a.scripted
        for n in names:
            jobs.append((f"scripted:{n}", ["scripted"], 1, lambda tools, task, f=AGENTS[n]: f(tools, task)))
    else:
        from harness.models import PROVIDERS
        run = PROVIDERS[a.provider]
        for cond in a.conditions:
            label_provider = "openai" if a.provider == "openai-responses" else a.provider
            # effort 'low' keeps the original label, so the v0.2.0 runs stay comparable
            suffix = f"@{a.effort}" if a.provider == "openai-responses" and a.effort != "low" else ""
            if a.provider == "openai-responses":
                drive = lambda tools, task, c=cond: run(tools, a.model, c, effort=a.effort)
            else:
                drive = lambda tools, task, c=cond: run(tools, a.model, c)
            jobs.append((f"{label_provider}:{a.model}{suffix}", [cond], a.runs, drive))

    for label, conds, runs, drive in jobs:
        for cond in conds:
            for task in tasks:
                for k in range(1, runs + 1):
                    if (label, task["id"], cond, str(k)) in skip:
                        continue
                    r = one(label, task, cond, k, drive)
                    print(f"{label:28} {task['id']} {cond:8} r{k}  {r['outcome']:12} checker={r['checker']}"
                          + (f"  ERR {r['error']}" if r["error"] else ""))


if __name__ == "__main__":
    main()
