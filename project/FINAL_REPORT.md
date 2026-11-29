# FINAL REPORT — honest exit (2026-11-29)

**Project:** Does moving an ICU sepsis early-warning model to another hospital cost more discrimination than moving it within a hospital? A crossed hospital × ICU-unit design on open PhysioNet data, written up as a two-hospital case study.
**Branch:** `claude/great-hopper-ge5xdc`. **Status:** STOPPED by an honest exit (decision D49). This was not a pass.
**Manuscript:** `paper/manuscript.md`, with `paper/supplement.md` and `paper/response_to_reviewers.md`. Integrity audit: `scripts/audit_numbers.py`.

## (i) Gates

| Gate | Result | Evidence |
|---|---|---|
| G1 Journal (Critical Care) | PASS for turnaround ≤ 72 days and publisher; **JCR Q1 not verified** | journal_selection/selected_journal.md |
| G2 Prior art | PASS: 166 queries and 87 papers opened; reference list rebuilt from Crossref/arXiv metadata | state/novelty_ledger.json, scripts/format_refs.py |
| G3 Novelty ≥ 20/25 (blind) | **FAIL**: blind scores 13, 11, 11, 9 over the cycles; reported score **9/25** | review/blind_score_cycle{3,4,5}.json |
| G4 Baselines | PASS: published protocol reproduced (cohort and A→B drop) | results/g4_reproduce.json |
| G5 Main result | PASS for the primary H1 within its own plan, for both models. The LightGBM result is fragile, and the SPRU method claim FAILED | results/analysis/E6_confirm_test.json, tables/global_holm.md |
| G6 Ablation | PASS-partial | tables/E6_confirm_test_transport.md |
| G7 Generalisation | PASS with limitations: depends on task and model; only 2 hospitals | tables/v3/v4/v6/v11/v12_confirm.md |
| G8 Leakage | PASS | results/leakage_check.json |
| G9 Reproducibility | PASS: fresh clone reproduces the E6, v6, v10 and v11 tables byte for byte; LightGBM retrain Δ 0.0; LR retrain Δ 0.0 with 2 BLAS threads | results/repro_check.json, results/repro_thread_note.json |
| G10 Review panel (two clean rounds) | **FAIL**: R1/R2/R3 scored 5/4/5 (round 1), 5/5/5 (round 2) and 6/5/6 (round 3; R3 minor revision, R1 and R2 major) | review/round_{1,2,3}.md |
| G11 Integrity | PASS: 0 unmatched numbers in the manuscript and supplement | scripts/audit_numbers.py |

## (ii) Best verified results (test split; every number is in the named file)

1. **Primary contrast (plan v2, specified before any test result).** D = AUROC(source from the other unit of the same hospital) − AUROC(source from the same unit of the other hospital), hourly sepsis, PhysioNet 2019 hospitals A and B:
   - LightGBM: **0.026 [0.005, 0.049]**, within-plan Holm 0.018.
   - Logistic regression: **0.063 [0.031, 0.098]**, Holm 0.0015 (tables/E6_confirm_test_transport.md).
   - Under one study-wide Holm correction over 41 tests, LR survives (0.0103) and LightGBM does not (0.207) (tables/global_holm.md).
2. **Other within-hospital controls (age band, admission route):** 4 of 4 confirmed (results/analysis/v3_confirm.json).
3. **LR sensitivity analyses, all on the same test patients:**
   - D stays positive with pre-onset censoring (0.0593), encoding repairs (0.0626), a widened grid (0.0440), a training-patient bootstrap (0.0565), a spline-additive model (0.0319) and quantile scaling (0.0709) (tables/v10, v11, v12_confirm.md).
   - The widened-grid, spline and bootstrap results do not survive study-wide correction. The bootstrap's verdict is indeterminate because 50 replicates set a p-value floor.
4. **LightGBM:** not robust to pre-onset censoring (0.0187 [−0.0053, 0.0421]). Larger with widened grids (0.0373, which survives study-wide).
5. **What failed or was null:**
   - the mechanism contrast (H5);
   - the static 12-h task (0 of 4);
   - the dose-response control (H8 not interpretable; H8b failed, because the length-of-stay split, 0.198, cost more than the hospital change, 0.062);
   - LightGBM on hypotension across three databases (LR was confirmed there, 0.0159);
   - SPRU, which was worse than pooled retraining or no update.
6. **Practical findings:**
   - Unlabelled fixes did not raise cross-hospital AUROC.
   - Label-free AUROC estimates missed by more than 0.03 in 77–100% of transfers.
   - Operating-point costs depend on the threshold rule: lower sensitivity for LightGBM at a fixed source sensitivity; about twice the alert rate and lower PPV for LR at a fixed source alert rate (tables/v10_confirm.md, v12_confirm.md).

## (iii) Honest novelty score

The **reported score is 9/25** (blind reviewer, cycle 5: differentiation 3, mechanism 1, evidence 2, breadth 1, significance 2). My self-score of 12 was written down before the blind score. The two are within 3 points, so the lower score is reported.

The user's goal of 25/25 was not reached. Under the project rules the score cannot be raised by re-framing. What limits it is substantive:
- With 2 hospitals the hospital effect cannot be separated from shift size.
- Every mechanism test failed.
- The effect depends on the model class and the task.

## (iv) What a human must do

1. **Replication that could change the verdict.** Complete PhysioNet credentialing (CITI training plus the data use agreement) and obtain eICU-CRD (more than 200 hospitals with unit type) and/or MIMIC-IV. Then:
   - re-run the crossed design across many hospital pairs;
   - estimate the between-hospital variance of D;
   - test D at matched shift size.
   The code paths (`src/train_eval.py`, `scripts/analyze_*`) are reusable. Specify a new plan, publicly registered (OSF), before touching the data.
2. **Authorship and declarations:** authors, contributions, ethics or IRB determination, funding, competing interests, the human-verification statement in the AI-use paragraph, the model version used, and a code licence.
3. **Verification:** check every reference against the source paper, in particular the characterisation of the same-data preprint by Aaron et al. (2026). Confirm the PhysioNet 2012 licence (believed to be ODC-By 1.0; not verified).
4. **Public deposit:** archive the repository with its git history on Zenodo for a DOI, and deposit the plan files. The plans were committed only to this repository.
5. **Venue:** reviewers repeatedly suggested a methods venue may fit better than Critical Care.

## (v) What we learned (story draft)

We started with an idea that had already been published: missingness patterns act as hospital fingerprints in PhysioNet 2019. Our diagnostics showed two more problems. Hospitals A and B were almost perfectly separable, and density-ratio decompositions had no common support. So we built a contrast that needs no overlap: cross hospital with ICU unit, and ask whether a model from the other unit of the same hospital transfers better than one from the same unit of the other hospital.

On held-out test data it did, for both model classes, and also with age band and admission route as the within-hospital control. Then the questions began.
- A dose-response control could not tell "a different hospital" apart from "a bigger shift". Cross-hospital shifts were larger than anything within a hospital, and one within-hospital split by length of stay cost more than the hospital change.
- The repair method we built from the diagnosis (SPRU) lost to simple pooled retraining.
- Three rounds of simulated review narrowed the claim further:
  - the LightGBM excess did not survive study-wide correction or pre-onset censoring;
  - the LR excess held through many sensitivity analyses on the same patients but depended on tuning and model form;
  - one of our own estimand arguments was mathematically wrong and was corrected.

What remains is a carefully reproduced two-hospital case study. Within-hospital transfer results did not predict cross-hospital loss. Unlabelled fixes and label-free estimators did not help. Imported models need local labelled evaluation, including calibration and alert burden. Whether "hospital" is more than "large shift" is a question these two hospitals cannot answer.

## Where everything is

- **Manuscript:** paper/manuscript.md, paper/supplement.md, paper/response_to_reviewers.md, paper/audit_whitelist.txt.
- **Figures:** figures/ (generated by scripts/make_figures.py).
- **Results:**
  - tables/ and results/analysis/;
  - results/RESULTS_SUMMARY.md, generated by scripts/final_report.py;
  - results/descriptives.json.
- **Plans:** experiments/plan_v1–v12.yaml.
- **Process records:**
  - decisions: state/decisions.md (D1–D49);
  - variant ledger: state/variants_tried.csv;
  - journal: journal/ENTRIES (001–027);
  - reviews: review/.
- **Reproduction:** README.md and scripts/repro_check.sh.
- **Compute:** 11.68 h of 120 h overall (state/budget.json).
