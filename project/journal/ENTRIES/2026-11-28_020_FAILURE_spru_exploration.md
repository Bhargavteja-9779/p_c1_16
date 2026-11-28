# 2026-11-28 — FAILURE (exploration, val): SPRU does not beat the best baseline

Source: logs/analyze_v7_explore.log, results/analysis/v7_best_baseline.json (scripts/analyze_v7.py, nboot 500; T1 36 jobs, T2 90 jobs, seeds 0–2).

The idea (plan_v7) was that the site component lives in measurement practice. A hospital could then repair an imported model with few labels by updating only the process and context features, anchored on the source logit.

What happened at the primary point (n = 100 local patients, other-site same-unit transfers):
- **T1 sepsis.** The best baseline, fixed from exploration, is *pooled* (source + local rows): 0.750. SPRU gets 0.738, so H12 = −0.012 [−0.026, 0.002]. Pooled is the best method at every n ≥ 100. SPRU beats the source model only at n ≥ 200, and never beats pooled.
- **T2 hypotension.** The best baseline is the *unchanged source model*: 0.806. Every updating method loses 0.006–0.03 at n ≤ 100 and only catches up at n = 400. H12 = −0.008 [−0.010, −0.006]. SPRU is significantly worse than doing nothing. This fits journal 018: for hypotension there is no site component to repair, so any update spends variance for no bias reduction.

What partly held, for T1 only:
- **H13-phys:** SPRU − physiology-restricted = +0.013 [0.003, 0.023], Holm 0.032. Restricting the update to practice features is better than restricting it to physiology. Against a random subset of the same size the difference is +0.006 [−0.001, 0.014], so it is not shown that practice features are special compared with any restriction.
- **H14:** SPRU's gain over the source model is larger on cross-site than on within-site transfers (+0.013 [0.001, 0.024]). This is consistent with a site-specific, practice-linked component, but it is a weak mechanistic signal, not a useful method.

Conclusion: SPRU as a method fails G5 in exploration. The proposed restriction does not beat the simplest strong baseline, pooled retraining. I will run the pre-registered confirmation anyway (plan_v9). It was not made conditional, and a confirmed negative result with a clear explanation is reportable: when the imported model is already good, or when local labels are few, simple pooling wins.

analyze_v7.py is frozen at this commit. The best baselines are fixed in results/analysis/v7_best_baseline.json (T1 pooled, T2 source).
