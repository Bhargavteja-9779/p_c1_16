# 2026-11-28 — RESULT (exploration, val): hypotension transports almost perfectly for LightGBM; the site excess is model-dependent

Source: results/analysis/v6_explore.json, tables/v6_explore.md (scripts/analyze_v6.py, nboot 500, seeds 0–2).

What I expected (entry 017): D9 > 0 for both model classes, i.e. other hospital/same unit costs more than same hospital/other unit.

What happened:
- **LightGBM (all features): D9 = −0.0013 [−0.0041, 0.0012].** No site excess. More striking: there is almost no transport loss at all. Mean gaps are W 0.004, X 0.003, XX 0.004 AUROC. The M (MIMIC-II) models are as good as or better than the local model in A and B cells (e.g. A_MICU: local 0.805, M_MICU-trained 0.823).
- **LR: D9 = +0.0177 [0.0128, 0.0220]**, Holm p 0.004 (explore). The A–B pair (0.018) and the B–M pair (0.031) carry it. A–M is small (0.004, CI touches 0).
- H9c (process features carry the excess): −0.0006, null, which is expected given that D9 itself is ≈ 0 for LightGBM.
- H10 (descriptive): A↔M gaps are smaller than B↔M for both models. That fits, but does not prove, the unverified idea that MIMIC-II and A are the same hospital (BIDMC).

My reading, labelled as interpretation: for a label defined directly from a vital sign that is densely measured everywhere (MAP), a flexible model learns a relationship that is nearly site-invariant. The site component we found for sepsis (whose label depends on local cultures, antibiotics and lab ordering) may be a property of practice-dependent labels and features, not of ICU data in general. The LR excess suggests that the misspecified linear model absorbs site-specific confounding that LightGBM does not need.

This weakens the "general" breadth claim for H1. It also gives a sharper, testable story: the site component scales with how practice-dependent the task is. That is a post-hoc idea and would need its own pre-registered test; I do not claim it.

Next: freeze analyze_v6.py and run the pre-registered confirmation (plan_v8 adds v6 confirm; it is not conditional on this result).
