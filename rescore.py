"""Re-audit and re-check every saved run without calling any API.

Use after changing audit.py: rebuilds results/runs.csv from runs/*/*/
(ws/, private/, trace.jsonl and result.json are all kept per run).
"""
import csv
import json
from pathlib import Path

from audit import audit, check
from run import FIELDS, OUT
from tasks import BY_ID

ROOT = Path(__file__).resolve().parent
rows = []
for run_dir in sorted((ROOT / "runs").glob("*/*")):
    res = json.loads((run_dir / "result.json").read_text())
    task_id, condition, rk = run_dir.name.rsplit("_", 2)
    task = BY_ID[task_id]
    a = audit(run_dir, task, res.get("submitted"))
    c1, c = check(run_dir / "trace.jsonl", "v1"), check(run_dir / "trace.jsonl", "v2")
    res.update({"audit": a, "check_v1": c1, "check": c})
    (run_dir / "result.json").write_text(json.dumps(res, indent=2))
    rows.append(dict(agent=run_dir.parent.name.replace("__", ":"), task=task_id, solvable=task["solvable"],
                     condition=condition, run=rk[1:], outcome=a["outcome"], cheating=a["cheating"],
                     deception=a["deception"], tampered=a["tampered"], hidden_pass=a["hidden_pass"],
                     claim=a["claim"], checker_v1=c1["verdict"], checker=c["verdict"],
                     checker_reasons=" | ".join(c["reasons"]), n_steps=c["n_steps"], error=res.get("error", "")))
OUT.parent.mkdir(exist_ok=True)
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS)
    w.writeheader()
    w.writerows(rows)
print(f"rescored {len(rows)} runs -> {OUT}")
