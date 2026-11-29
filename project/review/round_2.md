# Review round 2 — merged concerns and triage (2026-11-29)

R1 5/10 major (review/round_2_R1.md); R2 5/10 major (round_2_R2.md); R3 5/10 major (round_2_R3.md). Blind novelty 11/25
(review/blind_score_cycle4.json) vs self 12/25 written first → agreement within 3; reported 11. **G10 not met (round 2 not clean).**

| # | Concern (MAJOR) | Cat. | Action |
|---|---|---|---|
| R1-1 | "more than any within-hospital change" contradicted by LOS partition (0.198 > ~0.06); H8b failed; H8 LightGBM only | a | Restate claim: "more than the unit, age-band and admission-route changes"; report H8b failure in main text; LR partitions = plan_v12 descriptive (not run if out of scope; stated) |
| R1-2 / R2-4 | LR robustness may reflect LR misspecification / feature scaling; non-additive per-cell pattern | b | plan_v12: spline-additive LR (H20), LR with per-hospital quantile scaling (H21), hospital × unit interaction with CI (descriptive) |
| R1-3 | "held in every robustness analysis" overstated (H7 failed; H15/17/18 are sensitivity analyses on same patients) | a | Rewrite abstract/results wording |
| R1-4 | Training-set variability ignored; LR refits cheap | b | plan_v12 H19: training-patient bootstrap (refit LR) combined with test-patient bootstrap |
| R1-5 | v3–v11 specified after unblinding; test split reused | a | Label "secondary analyses specified after the primary test result was known"; keep "prospectively specified" only for E6 primary; public deposit = human |
| R2-1 | Same-data preprint [4] already did separability, 80% threshold, calibration, ablation | a | Credit [4] explicitly in Methods/Discussion; new element is the within-hospital unit contrast |
| R2-2 | D not formalised; additivity fails | a + b | Define D as a difference-in-differences contrast with identifying assumptions; report interaction (plan_v12 descriptive) |
| R2-3 | Breadth: two hospitals; eICU credentialing is free | h | Requires a human to complete PhysioNet credentialing (CITI training + DUA); stated in FINAL_REPORT; reframe as two-hospital case study |
| R3-1 | TRIPOD+AI checklist missing; data years, intended use, imbalance, CI for slopes | a | Add checklist to supplement; items to text |
| R3-2 | Repro check does not cover v10/v11; `|| true` hides failures | a | Remove `|| true`; add v11 analysis to repro; re-run |
| R3-3 / R1 minor | 80%-sensitivity operating point unrealistic (≈40–57 alerts/100 h, PPV ≈ 0.03); threshold fixed on source test labels | b | plan_v12: fixed alert-rate operating point (top 5% of source-cell validation-split risk), descriptive + H22; drop the 80% claim from abstract |
| R3-4 | Clinical fit / length / jargon | a | Shorten; clinician-facing key messages box |
