#!/usr/bin/env python3
"""plan_v12 analysis. H19 LR train+test double bootstrap; H20 spline LR; H21 quantile-scaled LR; H22 fixed-alert-rate
sensitivity W - X; descriptive hospital x unit interaction. Reuses frozen analyze_transport functions.
Usage: python3 scripts/analyze_v12.py --phase explore|confirm -> results/analysis/v12_<phase>.json, tables/v12_<phase>.md"""
import argparse, glob, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_transport import CELLS, src_of, load_preds, analyse, summarise, prep_auc, auc_w  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]
ap = argparse.ArgumentParser(); ap.add_argument("--phase", required=True, choices=["explore", "confirm"]); a = ap.parse_args()
split, nb, base = ("val", 500, "E1_explore") if a.phase == "explore" else ("test", 2000, "E6_confirm")
rng = np.random.default_rng(1212); out = {"phase": a.phase, "split": split, "nboot": nb, "tests": {}, "descriptive": {}}
def tail_p(b):
    b = np.asarray(b); return float(max(min(1.0, 2 * min((b <= 0).mean(), (b >= 0).mean())), 1 / len(b)))
# H19
boots = {}
for f in glob.glob(str(ROOT / f"results/preds/E17_lrboot__lr__none__*__{split}.npz")):
    parts = Path(f).stem.split("__"); cell = parts[3]; b = int(parts[4].split("b")[1])
    boots.setdefault(b, {})[cell] = dict(np.load(f, allow_pickle=True))
boots = {b: v for b, v in boots.items() if len(v) == 4}
ref = next(iter(boots.values()))
D_pt, D_b = [], []
for b, P in sorted(boots.items()):
    d0, d1 = [], []
    for t in CELLS:
        pid, y = P[t][f"{t}__pid"], P[t][f"{t}__y"].astype(int); r = src_of(t)
        upid, inv = np.unique(pid, return_inverse=True)
        pu, ps = prep_auc(y, P[r["unit"]][f"{t}__p"]), prep_auc(y, P[r["site"]][f"{t}__p"])
        d0.append(auc_w(pu, np.ones(len(y))) - auc_w(ps, np.ones(len(y))))
        while True:
            w = np.bincount(rng.integers(0, len(upid), len(upid)), minlength=len(upid))[inv].astype(float)
            if 0 < w[y == 1].sum() < w.sum(): break
        d1.append(auc_w(pu, w) - auc_w(ps, w))
    D_pt.append(np.mean(d0)); D_b.append(np.mean(d1))
out["tests"]["H19"] = dict(estimate=float(np.mean(D_pt)), ci95=[float(x) for x in np.percentile(D_b, [2.5, 97.5])], p_boot=tail_p(D_b),
                           n_train_boot=len(boots), ci95_train_only=[float(x) for x in np.percentile(D_pt, [2.5, 97.5])])
# H20, H21
for k, (exp, m, fx) in {"H20": ("E18_spline", "lr_spline", "none"), "H21": ("E19_lrqnorm", "lr", "harm_norm")}.items():
    P = load_preds(exp, m, fx, split); point, bs = analyse(P, "hour", nb, rng)
    out["tests"][k] = {q: summarise(point, bs, q) for q in ("D", "gap_site", "gap_unit")}
# H22 + interaction on base predictions
for model in ("lgbm", "lr"):
    P = load_preds(base, model, "none", split); seeds = sorted(P)
    pre = {}
    for t in CELLS:
        z0 = P[seeds[0]][t]; pid, y = z0[f"{t}__pid"], z0[f"{t}__y"].astype(int); upid, inv = np.unique(pid, return_inverse=True)
        roles = src_of(t); S = {}
        for r in ("unit", "site"):
            c = roles[r]; S[r] = [(P[s][c][f"{t}__p"].astype(float), float(np.quantile(P[s][c][f"{c}__p"], 0.95))) for s in seeds]
        pre[t] = (y, inv, len(upid), S)
    def op(t, w):
        y, inv, n, S = pre[t]; res = {}
        for r in ("unit", "site"):
            se, pp, al = [], [], []
            for v, th in S[r]:
                al_ = v >= th; wy = w * y; se.append((wy * al_).sum() / wy.sum()); pp.append((wy * al_).sum() / max((w * al_).sum(), 1e-12)); al.append(100 * (w * al_).sum() / w.sum())
            res[r] = (np.mean(se), np.mean(pp), np.mean(al))
        return res
    pt = {t: op(t, np.ones(len(pre[t][0]))) for t in CELLS}; bl = []
    for _ in range(nb):
        rec = {}
        for t in CELLS:
            y, inv, n, _ = pre[t]
            while True:
                w = np.bincount(rng.integers(0, n, n), minlength=n)[inv].astype(float)
                if 0 < w[y == 1].sum() < w.sum(): break
            rec[t] = op(t, w)
        bl.append(rec)
    for j, name in enumerate(("sens", "ppv", "alerts_per_100h")):
        f = lambda R: np.mean([R[t]["unit"][j] - R[t]["site"][j] for t in CELLS])
        bb = [f(r) for r in bl]
        d = dict(estimate=float(f(pt)), ci95=[float(x) for x in np.percentile(bb, [2.5, 97.5])], p_boot=tail_p(bb),
                 W=float(np.mean([pt[t]["unit"][j] for t in CELLS])), X=float(np.mean([pt[t]["site"][j] for t in CELLS])))
        if name == "sens": out["tests"][f"H22_{model}"] = d
        else: out["descriptive"][f"{name}_{model}"] = d
    point, bs = analyse(P, "hour", nb, rng)
    I = lambda R: np.mean([R[t]["auroc"]["both"] - R[t]["auroc"]["site"] - R[t]["auroc"]["unit"] + R[t]["auroc"]["local"] for t in CELLS])
    ib = [I(r) for r in bs if len(r) == 4]
    out["descriptive"][f"interaction_{model}"] = dict(estimate=float(I(point)), ci95=[float(x) for x in np.percentile(ib, [2.5, 97.5])], p_boot=tail_p(ib))
ps = {k: (v["D"]["p_boot"] if "D" in v else v["p_boot"]) for k, v in out["tests"].items()}
ks = sorted(ps, key=ps.get); run = 0.0; holm = {}
for i, k in enumerate(ks):
    run = max(run, min(1.0, (len(ks) - i) * ps[k])); holm[k] = run
out["holm"] = holm
(ROOT / f"results/analysis/v12_{a.phase}.json").write_text(json.dumps(out, indent=1))
g = lambda v: v["D"] if "D" in v else v
L = [f"# plan_v12 {a.phase} ({split}, nboot {nb})\n", "| test | estimate [95% CI] | p (boot) | p (Holm) | note |", "|---|---|---|---|---|"]
notes = {"H19": f"LR, train+test double bootstrap ({len(boots)} training resamples)", "H20": "spline-additive logistic model", "H21": "LR, per-hospital quantile-scaled features",
         "H22_lgbm": "sensitivity W − X at 5% alert rate, LightGBM", "H22_lr": "sensitivity W − X at 5% alert rate, LR"}
for k, v in out["tests"].items():
    d = g(v); extra = f"; W {d['W']:.4f}, X {d['X']:.4f}" if "W" in d else ""
    L.append(f"| {k} | {d['estimate']:.4f} [{d['ci95'][0]:.4f}, {d['ci95'][1]:.4f}] | {d['p_boot']:.4f} | {holm[k]:.4f} | {notes[k]}{extra} |")
L += ["", "Descriptive:", "", "| quantity | estimate [95% CI] | W | X |", "|---|---|---|---|"]
for k, d in out["descriptive"].items():
    L.append(f"| {k} | {d['estimate']:.4f} [{d['ci95'][0]:.4f}, {d['ci95'][1]:.4f}] | {d.get('W', float('nan')):.4f} | {d.get('X', float('nan')):.4f} |")
L.append(f"\nH19 CI from training resampling only (no test resampling): [{out['tests']['H19']['ci95_train_only'][0]:.4f}, {out['tests']['H19']['ci95_train_only'][1]:.4f}]")
(ROOT / f"tables/v12_{a.phase}.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
