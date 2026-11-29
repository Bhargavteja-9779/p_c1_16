#!/usr/bin/env python3
"""Run plan_v12 jobs for one phase (2 workers); idempotent; compute booked to budget cycle 5.
Usage: python3 scripts/run_v12.py --phase explore|confirm"""
import argparse, json, os, subprocess, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; CELLS = ["A_MICU", "A_SICU", "B_MICU", "B_SICU"]
ap = argparse.ArgumentParser(); ap.add_argument("--phase", required=True, choices=["explore", "confirm"]); a = ap.parse_args()
split = "val" if a.phase == "explore" else "test"; s0 = 0 if a.phase == "explore" else 100
boots = range(1, 21) if a.phase == "explore" else range(101, 151)
jobs = []
for c in CELLS:
    jobs.append(("E18_spline", "lr_spline", "none", c, s0, 0)); jobs.append(("E19_lrqnorm", "lr", "harm_norm", c, s0, 0))
    for b in boots: jobs.append(("E17_lrboot", "lr", "none", c, s0, b))
def run(j):
    exp, m, fx, c, s, b = j; jid = f"{exp}__{m}__{fx}__{c}__s{s}" + (f"b{b}" if b else "") + f"__{split}"
    if (ROOT / f"results/{jid}.json").exists(): return 0.0
    t = time.time()
    r = subprocess.run(["python3", "-m", "src.train_eval", "--job-id", jid, "--train-cell", c, "--model", m, "--seed", str(s),
                        "--eval-split", split, "--fixes", fx, "--experiment", exp, "--train-boot", str(b)], cwd=ROOT,
                       capture_output=True, text=True, env={**os.environ, "OMP_NUM_THREADS": "2"})
    open(ROOT / "logs/run_v12.log", "a").write(f"{jid} rc={r.returncode} {r.stdout.strip()[-200:]} {r.stderr.strip()[-400:]}\n")
    return time.time() - t
t0 = time.time()
with ThreadPoolExecutor(2) as ex: sec = sum(ex.map(run, jobs))
bud = json.loads((ROOT / "state/budget.json").read_text())
bud["per_cycle"]["5"] = bud["per_cycle"].get("5", 0.0) + sec; bud["global_seconds"] += sec
(ROOT / "state/budget.json").write_text(json.dumps(bud, indent=1))
print(f"{len(jobs)} jobs, {sec/3600:.2f} job-hours, wall {(time.time()-t0)/60:.1f} min")
