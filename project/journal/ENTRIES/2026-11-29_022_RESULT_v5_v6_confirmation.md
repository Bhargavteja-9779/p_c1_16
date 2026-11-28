# 2026-11-29 — RESULT (confirmation, test, seeds 100–104): v6 and v5 confirm the exploration picture

Frozen scripts, unchanged since they were written (analyze_v6.py db67fa0, analyze_v5.py), nboot 2000. Files: tables/v6_confirm.md, results/analysis/v6_confirm.json, tables/v5_confirm.md, results/analysis/v5_confirm.json.

**v6: hypotension early warning, 3 databases × 2 units**
- H9, LightGBM: D9 = −0.0007 [−0.0034, 0.0020], Holm p 0.59. **Not confirmed.** For hypotension, LightGBM loses about 0.005 AUROC whichever way it moves (mean gaps W 0.0053, X 0.0045, XX 0.0067).
- H9, LR: D9 = +0.0159 [0.0111, 0.0207], Holm p 0.001. **Confirmed.**
  - H9b for LR is confirmed for the A–B pair (+0.0127, Holm 0.030) and the B–M pair (+0.0296, Holm 0.003), not for A–M (+0.0055, Holm 0.36).
  - None of the H9b pairs is confirmed for LightGBM.
- H9c, mechanism: +0.0003 [−0.0007, 0.0012]. Null, as expected when D9 ≈ 0.
- H10, descriptive: LR gaps are smaller for A↔M than for B↔M (−0.019). This is consistent with, but no proof of, MIMIC-II and A being the same hospital (unverified).

**v5: dose–response control (H8)**
- Primary (KL, OLS): residual −0.152 [−1.621, −0.051], p 0.006. **H8 is not supported.** The hypothesis was a positive residual, and the estimate is significantly *negative*. Cross-hospital gaps lie below the line extrapolated from within-hospital partitions.
- This is an extrapolation artefact. Within-hospital KL reaches at most 8.4, against 20–23 across hospitals. The line's slope comes mostly from the LOS partition, whose within-hospital gap is 0.198.
- The sensitivity specifications (domain AUC; isotonic fits) are all null. H8b fails again: the LOS within gap 0.198 is larger than the site gap 0.062.

**What the confirmed evidence now supports:**
1. For hourly sepsis early warning (PhysioNet 2019), the site component exceeds the unit component. This is confirmed for both model classes (journal 012) and holds against age and admission-route controls (journal 015).
2. The excess is **model- and task-dependent**. For hypotension across three databases it appears for LR but not for LightGBM. LightGBM transports hypotension almost losslessly.
3. A shift-size control cannot settle the reviewer's alternative explanation, that the site gap is just a large shift. Cross-hospital shift does not overlap the within-hospital range. Within the observed range, one non-covariate partition (LOS) produces a larger gap than the site.

The claim must therefore be narrowed to "on a practice-dependent task (sepsis), a crossed design shows a site component larger than the unit component". It must not be generalised to ICU early warning.
