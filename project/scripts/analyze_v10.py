#!/usr/bin/env python3
"""plan_v10 (analysis only): H15 label-censoring sensitivity of D, H16 clinical operating metrics at a source-fixed threshold.
Usage: python3 scripts/analyze_v10.py --phase explore|confirm [--nboot N]
Writes results/analysis/v10_<phase>.json and tables/v10_<phase>.md."""
import argparse, json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyze_transport import CELLS, src_of, load_preds, prep_auc, auc_w  # noqa: E402
ROOT = Path(__file__).resolve().parents[1]
PH = {"explore": ("E1_explore", "val", 500), "confirm": ("E6_confirm", "test", 2000)}
SENS = 0.80; KEEP_POS = 6
ROLES = ("unit", "site")


def censor_mask(pid, y):
    """keep all negative rows and the first KEEP_POS positive rows of each patient (rows are in hour order)."""
    df = pd.DataFrame({"pid": pid, "y": y})
    cpos = df.groupby("pid", sort=False).y.cumsum().values
    return (y == 0) | (cpos <= KEEP_POS)


def calib_slope(y, p):
    import statsmodels.api as sm
    p = np.clip(p, 1e-6, 1 - 1e-6); x = np.log(p / (1 - p))
    try:
        return float(sm.GLM(y, sm.add_constant(x), family=sm.families.Binomial()).fit().params[1])
    except Exception:
        return float("nan")


def build(P):
    seeds = sorted(P); C = {}
    for t in CELLS:
        z0 = P[seeds[0]][t]; pid, y = z0[f"{t}__pid"], z0[f"{t}__y"].astype(int)
        upid, inv = np.unique(pid, return_inverse=True)
        roles = src_of(t); S, thr = {}, {}
        for r in ROLES:
            c = roles[r]; S[r], thr[r] = [], []
            for s in seeds:
                z = P[s][c]; assert (z[f"{t}__pid"] == pid).all(); S[r].append(z[f"{t}__p"].astype(float))
                own_y, own_p = P[s][c][f"{c}__y"].astype(int), P[s][c][f"{c}__p"].astype(float)
                thr[r].append(float(np.quantile(own_p[own_y == 1], 1 - SENS)))
        m = censor_mask(pid, y)
        C[t] = dict(y=y, inv=inv, npat=len(upid), S=S, thr=thr, mask=m,
                    prep_c={r: [prep_auc(y[m], v[m]) for v in S[r]] for r in ROLES},
                    prep={r: [prep_auc(y, v) for v in S[r]] for r in ROLES},
                    removed=dict(rows=int((~m).sum()), pos_rows=int(((~m) & (y == 1)).sum()), pos_rows_total=int(y.sum())))
    return C


def stats(c, w):
    y = c["y"]; m = c["mask"]; out = {}
    for r in ROLES:
        a_full = np.mean([auc_w(pp, w) for pp in c["prep"][r]])
        a_cen = np.mean([auc_w(pp, w[m]) for pp in c["prep_c"][r]])
        sens, ppv, alr, bri, citl = [], [], [], [], []
        for v, th in zip(c["S"][r], c["thr"][r]):
            a = v >= th; wy = w * y; wa = w * a
            sens.append((wy * a).sum() / wy.sum()); ppv.append((wy * a).sum() / max(wa.sum(), 1e-12))
            alr.append(100 * wa.sum() / w.sum()); bri.append((w * (v - y) ** 2).sum() / w.sum()); citl.append((w * (v - y)).sum() / w.sum())
        out[r] = dict(auroc=a_full, auroc_cens=a_cen, sens=np.mean(sens), ppv=np.mean(ppv), alerts_per_100h=np.mean(alr),
                      brier=np.mean(bri), citl=np.mean(citl))
    return out


KEYS = ["auroc", "auroc_cens", "sens", "ppv", "alerts_per_100h", "brier", "citl"]


def summarise(pt, bs, key):
    """contrast unit - site for key, mean over cells"""
    f = lambda rec: np.mean([rec[t]["unit"][key] - rec[t]["site"][key] for t in CELLS])
    est = f(pt); b = np.array([f(r) for r in bs])
    lo, hi = np.percentile(b, [2.5, 97.5]); p = min(1.0, 2 * min((b <= 0).mean(), (b >= 0).mean()))
    return dict(estimate=float(est), ci95=[float(lo), float(hi)], p_boot=float(max(p, 1 / len(b))),
                unit=float(np.mean([pt[t]["unit"][key] for t in CELLS])), site=float(np.mean([pt[t]["site"][key] for t in CELLS])))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--phase", required=True, choices=PH); ap.add_argument("--nboot", type=int)
    a = ap.parse_args(); exp, split, nb = PH[a.phase]; nb = a.nboot or nb
    rng = np.random.default_rng(20261129); out = {"phase": a.phase, "experiment": exp, "split": split, "nboot": nb, "models": {}}
    for model in ("lgbm", "lr"):
        P = load_preds(exp, model, "none", split); C = build(P)
        pt = {t: stats(C[t], np.ones(len(C[t]["y"]))) for t in CELLS}
        bs = []
        for _ in range(nb):
            rec = {}
            for t in CELLS:
                c = C[t]; w = np.bincount(rng.integers(0, c["npat"], c["npat"]), minlength=c["npat"])[c["inv"]].astype(float)
                if not (0 < w[c["y"] == 1].sum() < w.sum() and 0 < w[c["mask"] & (c["y"] == 1)].sum()): break
                rec[t] = stats(c, w)
            if len(rec) == 4: bs.append(rec)
        slopes = {r: float(np.mean([np.mean([calib_slope(C[t]["y"], v) for v in C[t]["S"][r]]) for t in CELLS])) for r in ROLES}
        out["models"][model] = dict(seeds=sorted(P), n_boot_valid=len(bs), contrasts={k: summarise(pt, bs, k) for k in KEYS},
                                    calib_slope_point=slopes, censoring={t: C[t]["removed"] for t in CELLS})
    fam = {f"H15_{m}": out["models"][m]["contrasts"]["auroc_cens"]["p_boot"] for m in ("lgbm", "lr")}
    fam.update({f"H16_{m}": out["models"][m]["contrasts"]["sens"]["p_boot"] for m in ("lgbm", "lr")})
    ks = sorted(fam, key=fam.get); run = 0.0; holm = {}
    for i, k in enumerate(ks):
        run = max(run, min(1.0, (len(ks) - i) * fam[k])); holm[k] = run
    out["holm"] = holm
    (ROOT / f"results/analysis/v10_{a.phase}.json").write_text(json.dumps(out, indent=1))
    L = [f"# plan_v10 {a.phase} ({exp}, {split}, nboot {nb}) — contrasts are unit source − site source (W − X), mean over 4 target cells\n",
         "| model | metric | W (unit source) | X (site source) | W − X [95% CI] | p (boot) | p (Holm) |", "|---|---|---|---|---|---|---|"]
    for m in ("lgbm", "lr"):
        for k in KEYS:
            c = out["models"][m]["contrasts"][k]; hk = {"auroc_cens": f"H15_{m}", "sens": f"H16_{m}"}.get(k)
            L.append(f"| {m} | {k} | {c['unit']:.4f} | {c['site']:.4f} | {c['estimate']:.4f} [{c['ci95'][0]:.4f}, {c['ci95'][1]:.4f}] | "
                     f"{c['p_boot']:.4f} | {holm[hk]:.4f} |" if hk else
                     f"| {m} | {k} | {c['unit']:.4f} | {c['site']:.4f} | {c['estimate']:.4f} [{c['ci95'][0]:.4f}, {c['ci95'][1]:.4f}] | {c['p_boot']:.4f} | — |")
        s = out["models"][m]["calib_slope_point"]; L.append(f"| {m} | calib_slope (point) | {s['unit']:.3f} | {s['site']:.3f} | {s['unit']-s['site']:.3f} | — | — |")
    L += ["", "Censoring (rows removed / positive rows removed / positive rows total), per target cell, first seed's rows:", ""]
    for m in ("lgbm",):
        for t, v in out["models"][m]["censoring"].items():
            L.append(f"- {t}: {v['rows']} / {v['pos_rows']} / {v['pos_rows_total']}")
    (ROOT / f"tables/v10_{a.phase}.md").write_text("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
