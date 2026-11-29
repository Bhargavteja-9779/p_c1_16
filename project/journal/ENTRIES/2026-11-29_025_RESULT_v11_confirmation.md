# 2026-11-29 — RESULT (cycle 4, plan_v11, test): the site excess survives the encoding repairs (LR) and wider tuning grids (both models)

Plan written before any job (experiments/plan_v11.yaml). analyze_v11.py frozen at d97d4b1 after the validation run. Confirmation on test with fresh seeds (LightGBM 100–104; LR deterministic, seed 100), nboot 2000. Files: tables/v11_confirm.md, results/analysis/v11_confirm.json.

- **H17: LR with the encoding repairs (harm).** D = 0.0626 [0.0290, 0.0965], Holm 0.0015. **Confirmed.** This is nearly the same as without repairs (0.0633), so R1's concern that the LR result came from unrepaired encoding artefacts is not borne out.
- **H18: widened, equal-size grids (5 configurations each).**
  - LightGBM: D = 0.0373 [0.0168, 0.0604], Holm 0.002, larger than the original 0.0264.
  - LR: D = 0.0440 [0.0131, 0.0766], Holm 0.005.
  - Both **confirmed**.
- **Where the tuning landed.** LR again chose interior values (C 0.001 in 3 of 4 cells; 0.01 in 1). LightGBM chose num_leaves 4, the new lower edge, in 12 of 20 fits. The tuning grid therefore still truncates LightGBM's optimum, and we record this as a limitation.
- **Study-wide one-sided Holm (m = 36).** H17 0.0090 survives, H18-LightGBM 0.0135 survives, H18-LR 0.060 does not.

**Overall pattern after cycle 4.** For LR, the site excess on hourly sepsis holds in every robustness check we pre-specified. For LightGBM it is sensitive to analysis choices:
- it fails study-wide correction for the original grid;
- it fails pre-onset censoring;
- it passes with a wider grid;
- it is clear in operating terms (sensitivity at a fixed threshold).

The construct problem (site vs shift size) and the two-hospital limit are untouched by any of this; they need data we do not have.
