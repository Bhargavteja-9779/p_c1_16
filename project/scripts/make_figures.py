#!/usr/bin/env python3
"""Figures for the manuscript, from result files only.
Fig 2: forest plot of the site excess D (test split) across all confirmatory contrasts, LightGBM vs LR.
Fig 1: design schematic (target cell, W/X/XX sources).
Writes figures/fig1_design.{png,pdf}, figures/fig2_forest.{png,pdf}, figures/fig2_forest_data.csv"""
import csv, json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parents[1]; A = R / "results/analysis"
ld = lambda f: json.loads((A / f).read_text()) if (A / f).exists() else None
C = {"LightGBM": "#257de0", "Logistic regression": "#f47230", "Spline-additive LR": "#00b894"}; INK, INK2, GRID = "#1f1f1f", "#6b6b6b", "#e3e3e3"
rows = []  # (group label, model, est, lo, hi, source)
E6 = ld("E6_confirm_test.json")
for k, m in (("lgbm_hour", "LightGBM"), ("lr_hour", "Logistic regression")):
    d = E6["H1"][k]["D"]; rows.append(("Hourly sepsis: ICU unit control (primary, H1)", m, d["estimate"], *d["ci95"], "E6_confirm_test.json", E6["holm"][f"H1_{k}"]["p_holm"]))
V3J = ld("v3_confirm.json"); V3 = V3J["tests"]
for lab, key in (("Hourly sepsis: age-band control (H4)", "H4_age"), ("Hourly sepsis: admission-route control (H4)", "H4_route"),
                 ("Hourly sepsis: size-matched training (H6)", "H6_matched")):
    for suf, m in (("lgbm", "LightGBM"), ("lr", "Logistic regression")):
        d = V3[f"{key}_{suf}"]; rows.append((lab, m, d["estimate"], *d["ci95"], "v3_confirm.json", V3J["holm"][f"{key}_{suf}"]))
V10 = ld("v10_confirm.json")
for suf, m in (("lgbm", "LightGBM"), ("lr", "Logistic regression")):
    d = V10["models"][suf]["contrasts"]["auroc_cens"]; rows.append(("Hourly sepsis: pre-onset hours only (H15)", m, d["estimate"], *d["ci95"], "v10_confirm.json", V10["holm"][f"H15_{suf}"]))
V11 = ld("v11_confirm.json")
if V11:
    d = V11["tests"]["H17"]["D"]; rows.append(("Hourly sepsis: LR with encoding repairs (H17)", "Logistic regression", d["estimate"], *d["ci95"], "v11_confirm.json", V11["holm"]["H17"]))
    for suf, m in (("lgbm", "LightGBM"), ("lr", "Logistic regression")):
        d = V11["tests"][f"H18_{suf}"]["D"]; rows.append(("Hourly sepsis: widened tuning grids (H18)", m, d["estimate"], *d["ci95"], "v11_confirm.json", V11["holm"][f"H18_{suf}"]))
V12 = ld("v12_confirm.json")
if V12:
    for k, lab in (("H19", "Hourly sepsis: LR, training-patient bootstrap (H19)"), ("H21", "Hourly sepsis: LR, per-hospital quantile scaling (H21)")):
        d = V12["tests"][k]; d = d.get("D", d); rows.append((lab, "Logistic regression", d["estimate"], *d["ci95"], "v12_confirm.json", V12["holm"][k]))
    d = V12["tests"]["H20"]["D"]; rows.append(("Hourly sepsis: spline-additive logistic model (H20)", "Spline-additive LR", d["estimate"], *d["ci95"], "v12_confirm.json", V12["holm"]["H20"]))
V4J = ld("v4_confirm.json"); V4 = V4J["tests"]
for lab, key in (("Static 12-h sepsis: unit control (H7)", "H7_unit"), ("Static 12-h sepsis: route control (H7)", "H7_route")):
    for suf, m in (("lgbm", "LightGBM"), ("enet_lr", "Logistic regression")):
        d = V4[f"{key}_{suf}"]; rows.append((lab, m, d["estimate"], *d["ci95"], "v4_confirm.json", V4J["holm"][f"{key}_{suf}"]))
V6 = ld("v6_confirm.json")["tests"]
for suf, m in (("lgbm_all", "LightGBM"), ("lr_all", "Logistic regression")):
    d = V6[f"H9_{suf}"]; rows.append(("Hypotension, 3 databases: unit control (H9)", m, d["est"], d["lo"], d["hi"], "v6_confirm.json", d["p_holm"]))
with open(R / "figures/fig2_forest_data.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["contrast", "model", "D", "ci_lo", "ci_hi", "source_file", "p_holm_within_plan"]); w.writerows(rows)
groups = list(dict.fromkeys(r[0] for r in rows))
fig, ax = plt.subplots(figsize=(8, 0.62 * len(groups) + 1.6))
y = 0; yt, yl = [], []
for g in groups:
    ms_ = [m for m in C if any(r[0] == g and r[1] == m for r in rows)]
    for i, m in enumerate(ms_):
        rr = [r for r in rows if r[0] == g and r[1] == m]
        _, _, e, lo, hi, _, ph = rr[0]; yy = y + (0 if len(ms_) == 1 else -0.18 + 0.36 * i)
        ax.plot([lo, hi], [yy, yy], color=C[m], lw=2, solid_capstyle="round", zorder=2)
        conf = ph < 0.05
        ax.plot([e], [yy], "o", ms=7, color=C[m] if conf else "white", mec=C[m] if not conf else "white", mew=1.5 if conf else 2, zorder=3)
    yt.append(y); yl.append(g); y -= 1
ax.axvline(0, color=INK2, lw=1, zorder=1)
ax.set_yticks(yt); ax.set_yticklabels(yl, fontsize=8.5, color=INK)
ax.set_xlabel("Site excess D = AUROC(source from the same hospital, other level of the control factor)\n− AUROC(source from the other hospital, same level)\n(test split; estimate and 95% bootstrap CI)", fontsize=8.5, color=INK)
ax.tick_params(axis="x", labelsize=8, colors=INK2); ax.tick_params(axis="y", length=0)
ax.grid(axis="x", color=GRID, lw=0.8); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([], [], color=C[m], marker="o", lw=2, label=m) for m in C] +
          [Line2D([], [], color="#6b6b6b", marker="o", lw=0, label="filled: significant within plan (Holm < 0.05)"),
           Line2D([], [], color="#6b6b6b", marker="o", mfc="white", lw=0, label="open: not significant")], loc="upper center", bbox_to_anchor=(0.35, -0.16), ncol=3, fontsize=7.5, frameon=False)
fig.savefig(R / "figures/fig2_forest.png", dpi=200, bbox_inches="tight"); fig.savefig(R / "figures/fig2_forest.pdf", bbox_inches="tight")
# Fig 1 design schematic
fig, ax = plt.subplots(figsize=(6.2, 3.4)); ax.axis("off")
box = lambda x, yv, t, fc: ax.text(x, yv, t, ha="center", va="center", fontsize=9, color=INK,
                                    bbox=dict(boxstyle="round,pad=0.6", fc=fc, ec="#9c9c9c", lw=1))
ax.text(0.30, 0.95, "Hospital A", ha="center", fontsize=10, weight="bold", color=INK); ax.text(0.75, 0.95, "Hospital B", ha="center", fontsize=10, weight="bold", color=INK)
ax.text(0.03, 0.70, "MICU", ha="left", fontsize=10, weight="bold", color=INK); ax.text(0.03, 0.28, "SICU", ha="left", fontsize=10, weight="bold", color=INK)
box(0.30, 0.70, "target cell t\n(local model)", "#fde3d3"); box(0.30, 0.28, "W source:\nsame hospital,\nother unit", "#e6f0fc")
box(0.75, 0.70, "X source:\nother hospital,\nsame unit", "#e6f0fc"); box(0.75, 0.28, "XX source:\nother hospital,\nother unit", "#f2f2f2")
for (x1, y1, x2, y2) in ((0.30, 0.42, 0.30, 0.58), (0.62, 0.70, 0.43, 0.70)):
    ax.annotate("", (x2, y2), (x1, y1), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.5))
ax.text(0.5, 0.02, "D(t) = AUROC_t(W source) − AUROC_t(X source); averaged over the 4 target cells", ha="center", fontsize=8.5, color=INK2)
ax.set_xlim(0, 1); ax.set_ylim(0, 1)
fig.tight_layout(); fig.savefig(R / "figures/fig1_design.png", dpi=200); fig.savefig(R / "figures/fig1_design.pdf")
print(len(rows), "rows")
