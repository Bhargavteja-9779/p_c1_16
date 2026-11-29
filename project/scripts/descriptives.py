#!/usr/bin/env python3
"""Descriptive cohort statistics for the manuscript (round-1 R3-3/R3-10; no hypothesis tests).
Reads data/processed/physionet2019.parquet, features_v1.parquet (unit assignment as used by the models), splits_v1.csv,
results/raw_results.csv. Writes results/descriptives.json and tables/descriptives.md."""
import json
from pathlib import Path
import numpy as np, pandas as pd
R = Path(__file__).resolve().parents[1]
raw = pd.read_parquet(R / "data/processed/physionet2019.parquet")
feat = pd.read_parquet(R / "data/processed/features_v1.parquet", columns=["pid", "hospital", "unit", "y"])
sp = pd.read_csv(R / "data/processed/splits_v1.csv")[["pid", "split"]]
unit = feat.groupby("pid").unit.first()
pat = raw.groupby("pid").agg(hospital=("hospital", "first"), age=("Age", "first"), male=("Gender", "first"),
                             hours=("ICULOS", "size"), iculos=("ICULOS", "max"), sep=("SepsisLabel", "max"))
pat = pat.join(unit.rename("unit")).join(sp.set_index("pid"))
pat["unit"] = pat.unit.fillna("UNK")
out = {"flow": {}, "cells": {}, "missing_pct_hourly": {}, "auprc_test": {}}
for h, g in pat.groupby("hospital"):
    out["flow"][h] = dict(stays=int(len(g)), unit_known=int((g.unit != "UNK").sum()), unit_unknown_excluded=int((g.unit == "UNK").sum()),
                          septic_excluded=int(((g.unit == "UNK") & (g.sep == 1)).sum()))
key = ["Lactate", "WBC", "Creatinine", "MAP", "Temp", "HR"]
raw = raw.join(pat[["unit"]], on="pid")
for (h, u), g in pat[pat.unit != "UNK"].groupby(["hospital", "unit"]):
    c = f"{h}_{u}"; d = {}
    for s in ("train", "val", "test"):
        gs = g[g.split == s]; d[f"patients_{s}"] = int(len(gs)); d[f"septic_{s}"] = int(gs.sep.sum())
    d.update(age_median=float(g.age.median()), age_q1=float(g.age.quantile(.25)), age_q3=float(g.age.quantile(.75)),
             female_pct=float(100 * (1 - g.male.mean())), hours_median=float(g.hours.median()),
             septic_pct=float(100 * g.sep.mean()))
    out["cells"][c] = d
    rr = raw[(raw.hospital == h) & (raw.unit == u)]
    out["missing_pct_hourly"][c] = {v: float(100 * rr[v].isna().mean()) for v in key}
rs = pd.read_csv(R / "results/raw_results.csv")
rs = rs[(rs.experiment == "E6_confirm") & (rs.fixes == "none")]
other_u = {"MICU": "SICU", "SICU": "MICU"}; other_h = {"A": "B", "B": "A"}
for m, g in rs.groupby("model"):
    res = {}
    for t in ["A_MICU", "A_SICU", "B_MICU", "B_SICU"]:
        h, u = t.split("_"); e = g[g.eval_cell == t]
        res[t] = {r: float(e[e.train_cell == c].auprc.mean()) for r, c in (("local", t), ("W", f"{h}_{other_u[u]}"), ("X", f"{other_h[h]}_{u}"))}
    res["mean"] = {r: float(np.mean([res[t][r] for t in res])) for r in ("local", "W", "X")}
    out["auprc_test"][m] = res
(R / "results/descriptives.json").write_text(json.dumps(out, indent=1))
L = ["# Cohort descriptives (scripts/descriptives.py; PhysioNet 2019, task T1)\n", "## Flow\n", "| hospital | stays | ICU unit known (analysed) | unit unknown (excluded) | of which septic |", "|---|---|---|---|---|"]
for h, v in out["flow"].items():
    L.append(f"| {h} | {v['stays']} | {v['unit_known']} | {v['unit_unknown_excluded']} | {v['septic_excluded']} |")
L += ["", "## Characteristics by cell (all splits)\n", "| cell | patients train/val/test | septic train/val/test | age median [IQR] | female % | hours of data, median | septic % |", "|---|---|---|---|---|---|---|"]
for c, d in out["cells"].items():
    L.append(f"| {c} | {d['patients_train']}/{d['patients_val']}/{d['patients_test']} | {d['septic_train']}/{d['septic_val']}/{d['septic_test']} | "
             f"{d['age_median']:.0f} [{d['age_q1']:.0f}, {d['age_q3']:.0f}] | {d['female_pct']:.1f} | {d['hours_median']:.0f} | {d['septic_pct']:.1f} |")
L += ["", "## Hourly missingness (% of hours with no value), by cell\n", "| cell | " + " | ".join(key) + " |", "|---|" + "---|" * len(key)]
for c, d in out["missing_pct_hourly"].items():
    L.append(f"| {c} | " + " | ".join(f"{d[v]:.1f}" for v in key) + " |")
L += ["", "## Hour-level AUPRC on test (E6, mean over seeds), by source role\n", "| model | target | local | W (other unit, same hospital) | X (same unit, other hospital) |", "|---|---|---|---|---|"]
for m, res in out["auprc_test"].items():
    for t, v in res.items():
        L.append(f"| {m} | {t} | {v['local']:.4f} | {v['W']:.4f} | {v['X']:.4f} |")
(R / "tables/descriptives.md").write_text("\n".join(L) + "\n"); print("\n".join(L))
