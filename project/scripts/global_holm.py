#!/usr/bin/env python3
"""Sensitivity analysis (added after all confirmations, in response to the blind reviewer, D43):
one Holm correction across ALL pre-registered confirmatory tests of plans v2-v9 that were inside a
Holm family in their own plan. Uses the raw bootstrap p-values exactly as stored in the frozen analyses'
result files; no re-analysis, no selection. Descriptive tests (H10, H14, H9c, D9 extras) are excluded,
as they were in the plans. Revision 2 (D44, after reviewer R1): (a) stored p-values are two-sided (2*min tail);
each is converted to a ONE-SIDED p in the pre-registered direction (p/2 if the estimate is in that direction,
else 1 - p/2), so a significant result in the wrong direction no longer "survives"; (b) only the H8 primary
specification is kept (its three sensitivity specifications were never a Holm family); (c) the four plan_v10 tests
and the three plan_v11 and five plan_v12 tests are added. H2 (a ratio with no sign hypothesis on the estimate stored here) keeps its stored p.
Writes results/analysis/global_holm.json and tables/global_holm.md."""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
ld = lambda f: json.loads((R / "results/analysis" / f).read_text())
rows = []  # (test, plan, estimate, raw p)
E6 = ld("E6_confirm_test.json")
for k, v in E6["holm"].items():
    est = E6["H1"][k.split("_", 1)[1].replace("_hour", "_hour")]["D"]["estimate"] if k.startswith("H1") and k.split("_", 1)[1] in E6["H1"] else None
    rows.append((k, "v2 (E6)", est, v["p"]))
for f, plan in (("v3_confirm.json", "v3"), ("v4_confirm.json", "v4")):
    d = ld(f)
    for k in d["holm"]:
        rows.append((k, plan, d["tests"][k].get("estimate"), d["tests"][k]["p_boot"]))
d = ld("v5_confirm.json")
for k in ("H8_kl_ols",):
    rows.append((k, "v5 (plan_v8)", d[k]["estimate"], d[k]["p_boot"]))
for f, plan in (("v6_confirm.json", "v6 (plan_v8)"), ("v7_confirm.json", "v7 (plan_v9)")):
    d = ld(f)["tests"]
    for k, v in d.items():
        if "p_holm" in v:
            rows.append((k, plan, v.get("est", v.get("estimate")), v["p"]))
d = json.loads((R / "results/analysis/v10_confirm.json").read_text())
for mdl in ("lgbm", "lr"):
    for h, key in (("H15", "auroc_cens"), ("H16", "sens")):
        c = d["models"][mdl]["contrasts"][key]; rows.append((f"{h}_{mdl}", "v10", c["estimate"], c["p_boot"]))
v11 = R / "results/analysis/v11_confirm.json"
if v11.exists():
    for k, v in json.loads(v11.read_text())["tests"].items():
        rows.append((k, "v11", v["D"]["estimate"], v["D"]["p_boot"]))
v12 = R / "results/analysis/v12_confirm.json"
if v12.exists():
    for k, v in json.loads(v12.read_text())["tests"].items():
        d = v["D"] if "D" in v else v; rows.append((k, "v12", d["estimate"], d["p_boot"]))
def one_sided(e, p):
    if e is None: return p
    return p / 2 if e > 0 else 1 - p / 2
rows = [(t, pl, e, one_sided(e, p)) for t, pl, e, p in rows]
m = len(rows)
order = sorted(range(m), key=lambda i: rows[i][3])
adj, run = [None] * m, 0.0
for r, i in enumerate(order):
    run = max(run, min(1.0, (m - r) * rows[i][3])); adj[i] = run
out = [dict(test=t, plan=p, estimate=e, p_raw=pr, p_holm_global=adj[i]) for i, (t, p, e, pr) in enumerate(rows)]
(R / "results/analysis/global_holm.json").write_text(json.dumps({"m": m, "tests": out}, indent=1))
L = [f"# Global Holm across all pre-registered confirmatory tests (m = {m}; sensitivity analysis, D43; revised D44: one-sided p in the pre-registered direction)\n",
     "| test | plan | estimate | p (one-sided, raw) | p (Holm, global) | survives 0.05 |", "|---|---|---|---|---|---|"]
for o in out:
    e = "n/a" if o["estimate"] is None else f"{o['estimate']:.4f}"
    L.append(f"| {o['test']} | {o['plan']} | {e} | {o['p_raw']:.4f} | {o['p_holm_global']:.4f} | {'yes' if o['p_holm_global'] < 0.05 else 'no'} |")
(R / "tables/global_holm.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
