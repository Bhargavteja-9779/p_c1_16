#!/usr/bin/env python3
"""Run plan_v11 jobs (2 parallel workers) for one phase; idempotent; adds wall-clock x workers to budget cycle 4.
Usage: python3 scripts/run_v11.py --phase explore|confirm"""
import argparse, json, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CELLS = ["A_MICU", "A_SICU", "B_MICU", "B_SICU"]
SEEDS = {"explore": {"lgbm": [0, 1, 2], "lr": [0]}, "confirm": {"lgbm": [100, 101, 102, 103, 104], "lr": [100]}}
ap = argparse.ArgumentParser(); ap.add_argument("--phase", required=True, choices=SEEDS); a = ap.parse_args()
split = "val" if a.phase == "explore" else "test"
jobs = []
for c in CELLS:
    for s in SEEDS[a.phase]["lr"]:
        jobs.append(("E15_lrharm", "lr", "harm", "std", c, s))
    for m in ("lgbm", "lr"):
        for s in SEEDS[a.phase][m]:
            jobs.append(("E16_grid", m, "none", "ext", c, s))
def run(j):
    exp, m, fx, g, c, s = j; jid = f"{exp}__{m}__{fx}__{c}__s{s}__{split}"
    if (ROOT / f"results/{jid}.json").exists(): return jid, 0.0
    t = time.time()
    r = subprocess.run(["python3", "-m", "src.train_eval", "--job-id", jid, "--train-cell", c, "--model", m, "--seed", str(s),
                        "--eval-split", split, "--fixes", fx, "--experiment", exp, "--grid", g], cwd=ROOT, capture_output=True, text=True,
                       env={**__import__("os").environ, "OMP_NUM_THREADS": "2"})
    open(ROOT / "logs/run_v11.log", "a").write(f"{jid} rc={r.returncode} {r.stdout.strip()[-300:]} {r.stderr.strip()[-500:]}\n")
    return jid, time.time() - t
t0 = time.time()
with ThreadPoolExecutor(2) as ex:
    res = list(ex.map(run, jobs))
sec = sum(x for _, x in res) * 1.0
b = json.loads((ROOT / "state/budget.json").read_text())
b["per_cycle"]["4"] = b["per_cycle"].get("4", 0.0) + sec; b["global_seconds"] += sec
(ROOT / "state/budget.json").write_text(json.dumps(b, indent=1))
print(f"{len(jobs)} jobs, {sec/3600:.2f} job-hours, wall {(time.time()-t0)/60:.1f} min")
