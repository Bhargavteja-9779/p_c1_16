#!/usr/bin/env python3
"""plan_v11 analysis: H17 (LR, fixes=harm) and H18 (widened grids) site excess D, reusing the frozen
scripts/analyze_transport.py functions (same patient-cluster bootstrap, hour level).
Usage: python3 scripts/analyze_v11.py --phase explore|confirm   -> results/analysis/v11_<phase>.json, tables/v11_<phase>.md"""
import argparse, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_transport import load_preds, analyse, summarise  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(); ap.add_argument("--phase", required=True, choices=["explore", "confirm"]); a = ap.parse_args()
split, nb = ("val", 500) if a.phase == "explore" else ("test", 2000)
rng = np.random.default_rng(1111)
SETS = {"H17": ("E15_lrharm", "lr", "harm"), "H18_lgbm": ("E16_grid", "lgbm", "none"), "H18_lr": ("E16_grid", "lr", "none")}
out = {"phase": a.phase, "split": split, "nboot": nb, "tests": {}, "selection": {}}
for k, (exp, m, fx) in SETS.items():
    P = load_preds(exp, m, fx, split)
    point, boots = analyse(P, "hour", nb, rng)
    out["tests"][k] = {q: summarise(point, boots, q) for q in ("D", "gap_site", "gap_unit")}
    out["tests"][k]["seeds"] = sorted(P)
    sel = [json.loads(f.read_text())["selection"] for f in (ROOT / "results").glob(f"{exp}__{m}__{fx}__*__{split}.json")]
    out["selection"][k] = sel
ps = {k: v["D"]["p_boot"] for k, v in out["tests"].items()}
ks = sorted(ps, key=ps.get); run = 0.0; holm = {}
for i, k in enumerate(ks):
    run = max(run, min(1.0, (len(ks) - i) * ps[k])); holm[k] = run
out["holm"] = holm
(ROOT / f"results/analysis/v11_{a.phase}.json").write_text(json.dumps(out, indent=1))
L = [f"# plan_v11 {a.phase} ({split}, nboot {nb}) — hour-level AUROC, mean over 4 target cells\n",
     "| test | seeds | gap_unit [95% CI] | gap_site [95% CI] | D = site − unit [95% CI] | p (boot) | p (Holm) |", "|---|---|---|---|---|---|---|"]
f3 = lambda d: f"{d['estimate']:.4f} [{d['ci95'][0]:.4f}, {d['ci95'][1]:.4f}]"
for k, v in out["tests"].items():
    L.append(f"| {k} | {len(v['seeds'])} | {f3(v['gap_unit'])} | {f3(v['gap_site'])} | {f3(v['D'])} | {v['D']['p_boot']:.4f} | {holm[k]:.4f} |")
L += ["", "Chosen hyper-parameters (per training cell × seed):", ""]
for k, sel in out["selection"].items():
    key = "num_leaves" if "lgbm" in k else "C"
    vals = sorted(str(s.get(key)) for s in sel); L.append(f"- {k}: " + ", ".join(vals))
(ROOT / f"tables/v11_{a.phase}.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
