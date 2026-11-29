# Supplementary material

**Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study**

Reference numbers refer to the reference list of the main article. "Exploration" means validation-split analyses with seeds 0–2, which were used to develop and freeze each analysis. "Confirmation" means held-out test-split analyses with fresh seeds, on which all claims in the main article rest. All confirmation analyses reused one test split; "significant within plan" therefore does not mean independently replicated. Plans v3–v9 were specified after the primary result was known, and plans v10–v12 after the authors' review of interim results. Sections are numbered S1–S17 and tables S1–S25; references to main-article tables and figures say "main".

## Contents

- S1 Development of the analysis
- S2 Prospective specification: commit timeline and deviations
- S3 Splits, leakage checks, reproducibility, software and compute
- S4 Exploration (validation) results compared with confirmation
- S5 Per-cell AUROC by source role (primary analysis)
- S6 Unlabelled fixes, label-free estimation and few-label checks
- S7 Other within-hospital controls, mechanism and pooling
- S8 Dose–response control
- S9 Hypotension task across three databases
- S10 Few-label updating method (SPRU)
- S11 Pre-onset censoring and operating metrics: details
- S12 Study-wide Holm correction
- S13 Verification against published numbers
- S14 Cohort flow, characteristics, missingness and AUPRC
- S15 Analyses added in plan v12 (model specification, training-data uncertainty, alert-rate operating point, interaction)
- S16 TRIPOD+AI checklist
- S17 Full table of analyses and results

---

## S1 Development of the analysis

**First idea, abandoned.** Our first plan was to show that missingness and measurement-timing patterns act as hospital "shortcuts", so that models relying on them transfer poorly. A literature search before any code was written found that this had just been done on the same data: a 2026 preprint audits PhysioNet 2019 A↔B transfer, reports the AUROC drop from 0.725 to 0.608, removes observation indicators and trains hospital-identification classifiers [7]. Related method work on sampling-pattern and missingness shift also existed [48–50], as did work on missing indicators under changing missingness mechanisms [51] and clinical-presence shift [52]. We kept the reported drop as motivation only.

**Diagnostic baseline (validation data).** A diagnostic baseline on validation data changed the direction of the work:
- Removing measurement-process features did not close the A↔B gap. Removing them changed A→B external AUROC from 0.779 to 0.789 but lowered internal AUROC from 0.814 to 0.787. Internal validation therefore ranked the two variants the wrong way round for external use. For B→A the change was small (0.759 vs 0.753).
- Even a vitals-only model dropped from 0.758 to 0.625 when moved from B to A.
- A domain classifier separated the hospitals almost perfectly (AUC 0.99995). Part of this was encoding:
  - age was stored with decimals in A and as integers in B;
  - end-tidal CO2 was never recorded in A;
  - about 19% of B's calcium values were below 2, consistent with mixed units.
- After repairing these artefacts, the domain classifier still separated A from B with AUC 0.9996, and with 0.978 on vital-sign values and trends alone. The reason is that charting resolution differs: there were 597 distinct temperature values in A against 209 in B.
- Importance weighting gave wrong external estimates (A→B estimated 0.731 vs observed 0.779; B→A 0.799 vs 0.759).
- Per-hospital quantile normalisation improved B→A only from 0.759 to 0.772.
- Pooled A+B training reached local performance at both sites, so the shift was learnable once both hospitals were in the training data.

Without covariate overlap, density-ratio decompositions [16–18] had no support. The within-hospital unit transfer needs neither overlap nor density ratios. On single-seed validation data, the within-hospital unit transfer cost about 0.039 AUROC and the cross-hospital same-unit transfer about 0.084. The crossed design was built on this contrast. A learning curve for local updating was rejected as a main contribution because such strategies had already been compared across target-data sizes [4].

**Larger multi-hospital data.** The open demonstration subset of the eICU Collaborative Research Database (eICU-CRD) could not host the factorial. According to its PhysioNet description, it contains over 2,500 unit stays from 20 hospitals, too few per hospital × unit cell for this design. Larger multi-centre databases need credentialed access that was not available.

**Table S1. Sequence of analysis plans.**

| Plan | Content |
|---|---|
| v1 | Initial exploration plan (validation data only), superseded by v2 before any test-split run |
| v2 | Primary site excess (H1), unlabelled fixes (H2), label-free estimation (H3) |
| v3 (+ v3b confirmation) | Age-band and route controls (H4), mechanism contrast (H5), size-matched training (H6), pooling estimate |
| v4 (+ v4b) | Static 12-hour task (H7) |
| v5 (confirmed under v8) | Dose–response control (H8), added after the primary result, when the authors noted that the within-hospital controls are smaller shifts than the hospital change |
| v6 (confirmed under v8) | Hypotension across three databases (H9, H9b, H9c, H10) |
| v7 (confirmed under v9) | Few-label updating, SPRU (H12–H14) |
| v10 | Analysis only, after the authors' review of interim results: pre-onset censoring (H15), operating metrics (H16), descriptive calibration and alert burden |
| v11 | After the authors' review of interim results: LR with encoding repairs (H17), widened equal-size tuning grids (H18) |
| v12 | After a further review of interim results by the authors: training- and test-patient bootstrap (H19), spline-additive model (H20), per-hospital quantile scaling (H21), alert-rate operating point (H22), descriptive interaction |

## S2 Prospective specification: commit timeline and deviations

**Table S2. Commits at which plans were added and analysis scripts were frozen (UTC dates from the version-control history).**

| Plan / script | Commit | Date |
|---|---|---|
| plan_v1, plan_v2; analyze_transport.py frozen | 641c403 | 24 Nov 2026 |
| plan_v3 | 4a63a04 | 25 Nov 2026 |
| plan_v3b; analyze_v3.py frozen | 9e2e93b | 25 Nov 2026 |
| plan_v4 | fcc5d7e | 25 Nov 2026 |
| plan_v4b; static_factorial.py frozen | 05f66d4 | 25 Nov 2026 |
| plan_v5; analyze_v5.py (unchanged thereafter) | cb8eba8 | 25 Nov 2026 |
| plan_v6 | 9ff10a7 | 25 Nov 2026 |
| analyze_v6.py (unchanged thereafter) | db67fa0 | 25 Nov 2026 |
| plan_v7 | ef8b896 | 25 Nov 2026 |
| analyze_v7.py (unchanged thereafter) | 047e0dd | 25 Nov 2026 |
| plan_v8 (confirmation of v5 and v6) | c31bd86 | 28 Nov 2026 |
| plan_v9 (confirmation of v7, best baselines fixed) | 5d62ba2 | 28 Nov 2026 |
| plan_v10 and analyze_v10.py | a550227 | 29 Nov 2026 |
| analyze_v10.py frozen (after validation run) | 09a040d | 29 Nov 2026 |
| plan_v11 and analyze_v11.py | c684859 | 29 Nov 2026 |
| analyze_v11.py frozen (after validation run) | d97d4b1 | 29 Nov 2026 |
| plan_v12 and analyze_v12.py | 8c73f20 | 29 Nov 2026 |
| analyze_v12.py frozen (after validation run) | dcfba12 | 29 Nov 2026 |

**Status of the analyses.** Only plan v2 (primary site excess, unlabelled fixes, label-free estimation) was specified, with its analysis code frozen, before the test split was used. Plans v3–v9 were written after the primary test result was known, and plans v10–v12 (all committed on 29 November 2026) after the authors' review of the test results. Each was committed before its own analyses were run and its analysis script frozen before its own test run, but the same test split was reused throughout. These analyses are therefore secondary and specified after unblinding. They are not independent confirmations, and multiplicity correction does not remove the effect of choosing later analyses in the light of earlier results.

**Table S3. Cross-reference of analyses (main Tables 2–3, Table S25, main Figure 2) to plans and original hypothesis labels.**

| Analysis | Original label | Plan (confirmation plan) | Status |
|---|---|---|---|
| Site excess, ICU-unit control | H1 | v2 | Primary |
| Unlabelled fixes reduce D | H2 | v2 | Primary family |
| Label-free estimates | H3 | v2 | Primary family |
| Age-band and admission-route controls | H4 | v3 (v3b) | Secondary, after primary result |
| Mechanism contrast | H5 | v3 (v3b) | Secondary, after primary result |
| Size-matched training | H6 | v3 (v3b) | Secondary, after primary result |
| Static 12-hour task | H7 | v4 (v4b) | Secondary, after primary result |
| Dose–response control (residual; no-extrapolation) | H8; H8b | v5 (v8) | Secondary, after primary result |
| Hypotension task (overall; site pairs; process ablation; A↔M vs B↔M) | H9; H9b; H9c; H10 | v6 (v8) | Secondary, after primary result |
| Few-label updating (best baseline; ablations; X vs W gain) | H12; H13; H14 | v7 (v9) | Secondary, after primary result |
| Pre-onset censoring; sensitivity at rule (a) | H15; H16 | v10 | Secondary, after review of interim results |
| Encoding repairs; widened grids | H17; H18 | v11 | Secondary, after review of interim results |
| Training-patient bootstrap; spline-additive model; quantile scaling; sensitivity at rule (b) | H19; H20; H21; H22 | v12 | Secondary, after review of interim results |

The label H11 was never assigned.

**Deviations and qualifications.**
1. plan_v1 and plan_v2 were first committed in the same commit as the first exploration result files. There is therefore no version-control record showing that plan_v1 preceded its exploration runs. plan_v2 was written after the plan_v1 exploration and before any test-split run.
2. In plan_v2, H2 was rewritten from a directional hypothesis to an estimate after the exploration result had been seen. The change is recorded in the plan header.
3. The primary confirmation test runs started before a split drift was discovered (Section S3). The pinned split was reconstructed from prediction files in version control, including test prediction files. The reconstruction used patient identifiers only, not test outcomes or metrics.
4. The protocol required every analysis variant to be logged. This log was not kept up to date during the middle phase of the work and was completed retrospectively from the analysis plans, the run records and the stored analyses; retrospectively completed entries are marked. All 1,296 model fits specified in plan v9 were completed (excluding the static task's in-process fits).
5. One analysis-script bug, in which the domain classifier for age and route was given the variable defining the cells, was fixed before freezing and before any confirmation run.
6. The study-wide Holm correction (Section S12) is a post hoc sensitivity analysis. It was first computed with two-sided p-values and then revised, after the authors' review of interim results, to one-sided p-values in each hypothesis's direction, using only the primary specification of the dose–response control.
7. Plan v10 is an analysis-only plan on stored predictions, written before its analysis script was run on any data.
8. The plans were not deposited in a public registry.
9. plan_v1 listed the label-free estimators as internal, importance-weighted (IW), average thresholded confidence (ATC) and difference of confidences (DoC). plan_v2 used internal, model-implied and IW, although its header states that H3 was unchanged. ATC and DoC were not run, and the model-implied estimator was added. Because H3 requires every estimator to err in at least half of cases, changing the estimator set changes how easy the criterion is to meet. For logistic regression, the 60 transfer × seed cases are 12 distinct transfers repeated over five identical seeds.
10. The rule (a) operating-point thresholds (plan v10) were set on the source cell's own test labels and held fixed across bootstrap replicates. Rule (b) (plan v12) is label-free.

## S3 Splits, leakage checks, reproducibility, software and compute

**Splits.** Within each hospital, patients were split 60/20/20 into training, validation and test sets, stratified by ever-septic status, with a fixed seed. After a data re-download, the rule-based split reassigned some hospital-B patients, because the earlier download had contained malformed files. To avoid a new B test set overlapping patients seen in exploration, we reconstructed the original assignment from prediction files in version control and pinned it (md5 0883ae5b4726bdc6fbe0c41bbc4f7d6d). All validation and test sets matched exactly. One defect remains: the B_MICU training set used in exploration differed by a small, unknown number of patients from the one used in confirmation. Single-seed validation AUROCs moved by up to 0.011. The 2012 data have their own pinned split, and 2019 patients kept their original split in all later plans.

**Leakage checks.** A scripted leakage audit checked 24,719 patients and found:
- 0 patients in more than one split or cell;
- 0 duplicate patient series;
- 0 look-ahead mismatches in 200 patients checked;
- no forbidden features.

It also asserted that training rows came from the source training split only, that model selection used source validation data only, that logistic-regression preprocessing was fitted on training rows, and that the quantile-normalisation reference used training rows only. Quantile normalisation uses unlabelled target-hospital training rows by design.

**Reproducibility.** A clean copy of the version-controlled code (commit ec7fe63) reproduced the pinned split checksum. It produced a byte-identical primary transport table and analysis file, and re-trained one LightGBM model (A_MICU, seed 100) from raw data with a maximum absolute prediction difference of 0.0. A later clean copy (commit 15aa04a) again reproduced the split checksum and the primary table and analysis file, and in addition reproduced the hypotension (plan v6) and censoring/operating-metric (plan v10) confirmation tables byte for byte. An extended reproduction script (commit 05da696), which stops on any error, also reproduced the plan v11 confirmation table byte for byte and re-trained one plan v11 logistic-regression model (A_MICU, encoding repairs, seed 100). Under default threading its predictions differed from the committed ones by at most 0.010781; re-run with two Basic Linear Algebra Subprograms (BLAS) threads, as all reported models were, the difference was 0.0, and with four threads per-cell AUROC changed by at most 0.0003. The code fixes the BLAS thread count at two. Plans v3, v4, v5, v7 and v12 have not been re-run from a clean copy; the reproduced analyses are the primary analysis and plans v6, v10 and v11. Commands for every table are documented with the code, which is available from the corresponding author on request.

**Logistic-regression seeds.** Logistic regression (L2, lbfgs, at most 300 iterations) is deterministic at a fixed BLAS thread count; the thread-count dependence noted above suggests that the solver may stop before full convergence, and convergence warnings were not recorded. Across the five confirmation seeds of the primary analysis, the standard deviation of every transfer AUROC was 0.0. Plan v11 therefore used one logistic-regression seed per phase.

**Software and hardware.** The work ran on a cloud container with 4 CPU cores, 15 GB RAM and no GPU. Software: Python 3.13, LightGBM 4.7.0, scikit-learn 1.9.1, pandas 3.0.5, NumPy 2.5.3, SciPy 1.18.1, statsmodels 0.15.0, pyarrow 26.0.1 and PyYAML 6.0.3 (requirements.txt).

## S4 Exploration (validation) results compared with confirmation

Validation estimates were larger in magnitude than test estimates in 14 of the 20 contrasts shown here (the primary LightGBM estimate and Tables S4 and S5), and shrinkage was largest for LightGBM. Primary analysis, LightGBM: D 0.043 [0.021, 0.066] in exploration vs 0.026 [0.005, 0.049] in confirmation.

**Table S4. Plan v3 exploration (validation) vs confirmation (test).**

| Test | Exploration estimate [95% CI] | Confirmation estimate [95% CI] |
|---|---|---|
| Age-band control, LightGBM | 0.063 [0.050, 0.077] | 0.058 [0.045, 0.072] |
| Age-band control, LR | 0.100 [0.077, 0.122] | 0.091 [0.069, 0.113] |
| Route control, LightGBM | 0.036 [0.019, 0.052] | 0.023 [0.008, 0.038] |
| Route control, LR | 0.076 [0.054, 0.102] | 0.081 [0.056, 0.107] |
| Mechanism contrast (D_all − D_vitals) | 0.023 [0.002, 0.045] | 0.018 [−0.001, 0.036] |
| Size-matched, LightGBM | 0.043 [0.021, 0.064] | 0.023 [0.002, 0.045] |
| Size-matched, LR | 0.055 [0.022, 0.091] | 0.062 [0.030, 0.095] |

**Table S5. Plan v10–v12 exploration (validation) vs confirmation (test).**

| Analysis | Model | Exploration [95% CI] | Confirmation [95% CI] |
|---|---|---|---|
| Pre-onset censoring | LightGBM | 0.0483 [0.0257, 0.0711] | 0.0187 [−0.0053, 0.0421] |
| Pre-onset censoring | LR | 0.0651 [0.0275, 0.1031] | 0.0593 [0.0249, 0.0928] |
| Sensitivity at source-fixed threshold (W − X) | LightGBM | 0.0936 [0.0544, 0.1318] | 0.0668 [0.0297, 0.1053] |
| Sensitivity at source-fixed threshold (W − X) | LR | 0.0322 [−0.0227, 0.0857] | 0.0062 [−0.0444, 0.0564] |
| LR with encoding repairs | LR | 0.0653 [0.0288, 0.1017] | 0.0626 [0.0290, 0.0965] |
| Widened grids | LightGBM | 0.0471 [0.0241, 0.0711] | 0.0373 [0.0168, 0.0604] |
| Widened grids | LR | 0.0468 [0.0169, 0.0748] | 0.0440 [0.0131, 0.0766] |
| Training- and test-patient bootstrap | LR | 0.0562 [−0.0008, 0.0933] | 0.0565 [0.0183, 0.0983] |
| Spline-additive logistic model | Spline LR | 0.0279 [0.0065, 0.0497] | 0.0319 [0.0094, 0.0551] |
| Per-hospital quantile scaling | LR | 0.0622 [0.0351, 0.0887] | 0.0709 [0.0403, 0.1009] |
| Sensitivity at 5% source alert rate (W − X) | LightGBM | 0.0561 [0.0166, 0.1008] | 0.0312 [−0.0022, 0.0642] |
| Sensitivity at 5% source alert rate (W − X) | LR | −0.0563 [−0.1023, −0.0083] | −0.0584 [−0.1007, −0.0154] |

The largest shrinkages were for LightGBM: pre-onset censoring and the alert-rate operating point were clearly positive in exploration and not significant on test. The training-patient bootstrap used 20 training resamples in exploration and 50 in confirmation.

## S5 Per-cell AUROC by source role (primary analysis)

**Table S6. Hour-level AUROC by source role in each target cell (test split; LightGBM averaged over seeds 100–104).**

| Model | Target | Local | W source | X source | XX source | D |
|---|---|---|---|---|---|---|
| LightGBM | A_MICU | 0.806 | 0.726 | 0.699 | 0.699 | 0.026 |
| LightGBM | A_SICU | 0.836 | 0.809 | 0.781 | 0.725 | 0.028 |
| LightGBM | B_MICU | 0.841 | 0.814 | 0.778 | 0.742 | 0.036 |
| LightGBM | B_SICU | 0.853 | 0.809 | 0.793 | 0.774 | 0.016 |
| LR | A_MICU | 0.759 | 0.725 | 0.627 | 0.696 | 0.097 |
| LR | A_SICU | 0.804 | 0.738 | 0.694 | 0.581 | 0.044 |
| LR | B_MICU | 0.786 | 0.734 | 0.648 | 0.718 | 0.085 |
| LR | B_SICU | 0.808 | 0.751 | 0.725 | 0.673 | 0.026 |

For logistic regression in both MICU targets, the XX source outperformed the X source (A_MICU 0.696 vs 0.627; B_MICU 0.718 vs 0.648). A purely additive "site plus unit" account does not predict this. The plan v12 interaction I = AUROC(XX) − AUROC(X) − AUROC(W) + AUROC(local), averaged over target cells, was 0.0458 [0.0043, 0.0861] for logistic regression and 0.0169 [−0.0060, 0.0412] for LightGBM (exploration: 0.0553 [0.0065, 0.0978] and 0.0153 [−0.0082, 0.0393]). The pattern persisted with encoding repairs.

**Tuning boundaries.** With the original grids, logistic regression chose the smallest C (0.01) in every confirmation fit, and LightGBM chose the smallest number of leaves (15) in most fits. With the widened grids (plan v11), logistic regression chose C = 0.001 in three source cells and 0.01 in one, both interior values. LightGBM chose 4 leaves (the new lower edge) in 12 of 20 fits, 7 leaves in four and 15 leaves in four. LightGBM also tunes its number of rounds by early stopping, so the two model classes' budgets are equal in configurations, not in effective tuning freedom.

## S6 Unlabelled fixes, label-free estimation and few-label checks

**Unlabelled fixes.** The fixes were applied to LightGBM only in the original plan:
1. harmonisation (calcium values < 2 set to missing, age floored at both sites, end-tidal CO2 dropped);
2. removal of all measurement-process features;
3. per-hospital quantile normalisation fitted on unlabelled training rows of each hospital.

The pre-specified H2 statistic is the share of the site excess removed. Its Holm-family test was "D reduction > 0".

**Table S7. Unlabelled fixes (LightGBM, hour level, test).**

| Fixes | D | Share of site excess removed [95% CI] | Site gap | Unit gap |
|---|---|---|---|---|
| none | 0.026 | — | 0.071 | 0.045 |
| harmonisation | 0.028 | −0.07 [−0.62, 0.26] | 0.073 | 0.045 |
| + no process features | 0.014 | 0.48 [−0.05, 2.06] | 0.063 | 0.050 |
| + per-hospital normalisation | 0.004 | 0.85 [0.26, 3.13] | 0.051 | 0.047 |

With all three fixes, the mean source-role AUROCs (averages of the four per-cell values) changed as follows: X source 0.763 → 0.762; W source 0.789 → 0.766; local 0.834 → 0.813. The share statistic is a ratio of differences between gaps. A fix can shrink D by raising X-source AUROC or by lowering W-source AUROC, and only the second happened. Such ratios are unstable when the denominator is small and should be reported with the source-role AUROCs that produce them.

**Label-free estimation.** For each cross-cell transfer, the observed transported AUROC was compared with three estimates:
- the developer's internal AUROC;
- the model-implied AUROC, computed from target predictions alone (exact if the model were calibrated in the target);
- importance-weighted AUROC on the source cell, with weights from a LightGBM domain classifier clipped at the 99th percentile.

H3 was supported if at least half of the transfer × seed cases had an absolute error > 0.03 for every estimator.

**Table S8. Label-free estimation of transported AUROC (test; 60 transfer × seed cases per row). MAE, mean absolute error.**

| Model | Estimator | MAE | Mean error | Share with \|error\| > 0.03 |
|---|---|---|---|---|
| LightGBM | internal | 0.072 | +0.072 | 0.80 |
| LightGBM | implied | 0.064 | +0.045 | 0.77 |
| LightGBM | importance-weighted | 0.067 | +0.003 | 0.77 |
| LR | internal | 0.097 | +0.097 | 0.92 |
| LR | implied | 0.164 | +0.164 | 1.00 |
| LR | importance-weighted | 0.138 | −0.086 | 0.92 |

**Few-label checks.** Target patients were split at random into halves. n labelled patients were drawn from one half and their AUROC was compared with the AUROC on the other half, over 500 draws. An earlier version that compared against the full population overstated precision and was replaced before confirmation. The split-half version compares two noisy estimates and therefore understates how often an n-patient sample lies within ±0.03 of the true target AUROC. No analytic comparison with the sampling variance of AUROC at the observed prevalence was made.

**Table S9. Probability that the AUROC on n local patients is within ±0.03 of the AUROC on a disjoint half-sample (test; mean over 12 transfers).**

| Model | n = 50 | n = 100 | n = 200 | n = 400 |
|---|---|---|---|---|
| LightGBM | 0.16 | 0.23 | 0.32 | 0.41 |
| LR | 0.14 | 0.20 | 0.29 | 0.37 |

## S7 Other within-hospital controls, mechanism and pooling

The age-band control (< 65 vs ≥ 65) and the admission-route control (ICU admission within 24 hours of hospital admission vs later) were fixed before any outcome was examined. Within-hospital gaps were as follows:
- age band: 0.004 [−0.005, 0.013] for LightGBM and 0.003 [−0.009, 0.014] for logistic regression;
- route: 0.026 [0.014, 0.039] for LightGBM and 0.035 [0.021, 0.049] for logistic regression;
- ICU unit: 0.045 (LightGBM).

Age band is therefore a weak control. The route control is defined by a variable (time from hospital to ICU admission) that is also a model feature. A sensitivity analysis without that feature was not run.

**Feature groups (LightGBM, unit control, test).** D was:
- all features 0.026 [0.005, 0.049];
- vitals only 0.009 [−0.016, 0.034];
- labs only 0.008 [−0.016, 0.033];
- no process features 0.009 [−0.015, 0.033];
- process features only 0.046 [0.022, 0.070].

**Pooling (estimation only).** Adding the other hospital's same-unit data to the local hospital's other-unit data improved AUROC by 0.012 [−0.000, 0.026] over the other-unit model alone.

**Table S10. Shift size: domain-classifier AUC (no outcome labels; test split).**

| Factor | Within A | Within B | Across hospitals (same level) |
|---|---|---|---|
| ICU unit | 0.968 | 0.902 | 1.000, 1.000 |
| Age band | 0.816 | 0.781 | 1.000, 1.000 |
| Admission route | 0.714 | 0.779 | 1.000, 1.000 |

Across the dose–response partitions (Section S8), the within-hospital domain AUC ranged from 0.49 to 0.97 and the cross-hospital domain AUC from 0.9993 to 1.000.

## S8 Dose–response control

**Design (plan v5).** Eight further within-hospital partitions were defined before they were run: sex; age ≥ 50; age ≥ 75; ICU admission within 6 hours of hospital admission; length of stay ≥ 48 hours; and three random patient halves as negative controls. The unit, age-band and route partitions were reused. Shift size S was measured for every transfer with a LightGBM domain classifier, without outcome labels. The primary measure was a symmetric Kullback–Leibler (KL)-type divergence and the sensitivity measure was domain AUC.
- **H8:** the mean residual of cross-hospital gaps above the ordinary-least-squares line of within-hospital gaps on S is > 0 (bootstrap over partitions). Sensitivity analyses used domain AUC and isotonic fits.
- **H8b:** the mean cross-hospital gap exceeds the largest partition-level mean within-hospital gap.

**Limitations of the dose–response analysis.**
- **(a) Bounded scale.** The KL-type measure is computed from mean logits of classifier probabilities clipped away from 0 and 1. It is therefore bounded by the clipping constant, and the cross-hospital values (20.0–22.8) lie close to this bound. Negative values (minimum −0.02) also show that the quantity is not a true divergence.
- **(b) Pseudo-replication.** The cross-hospital points are the same two hospitals seen through 11 partitionings, but the partition bootstrap treats them as independent clusters.
- **(c) Uninformative H8b probability.** The H8b partition-bootstrap probability (0.348 in exploration and confirmation) is close to (10/11)^11 ≈ 0.350, the probability that the length-of-stay partition is not drawn in a bootstrap of 11 partitions.
- **(d) Extrapolation.** The negative primary residual arises from linear extrapolation across a gap of more than 11 units on the KL-type scale.
- **(e) Length of stay is not only a covariate shift.** The partition uses whole-stay length, known only at discharge and mechanically linked to the truncation of septic stays. Stays shorter than 48 hours have a different timing structure for the sepsis label. Among partitions defined at admission, the largest within-hospital gap was the ICU-unit partition (0.045).

**Table S11. Dose–response control: residual of cross-hospital gaps above the within-hospital fit.**

| Specification | Exploration (validation) [95% CI] | Confirmation (test) [95% CI] | p (bootstrap, confirmation) |
|---|---|---|---|
| KL-type, OLS (primary) | −0.076 [−1.524, 0.032] | −0.152 [−1.621, −0.051] | 0.0060 |
| Domain AUC, OLS | 0.016 [−0.065, 0.059] | 0.003 [−0.076, 0.049] | 0.7380 |
| KL-type, isotonic | −0.023 [−0.130, 0.056] | −0.036 [−0.139, 0.048] | 0.7080 |
| Domain AUC, isotonic | 0.023 [−0.032, 0.057] | 0.008 [−0.039, 0.049] | 0.5030 |

In confirmation, the within-hospital correlation between gap and shift size was r = 0.29 (KL-type) and 0.25 (domain AUC). In exploration it was 0.18 (KL-type) and 0.19 (domain AUC).

**Table S12. Partition-level mean gaps (confirmation, test).**

| Partition | Within-hospital mean gap | Cross-hospital mean gap |
|---|---|---|
| sex | −0.004 | 0.060 |
| age band (65) | 0.004 | 0.062 |
| age ≥ 50 | 0.010 | 0.078 |
| age ≥ 75 | 0.015 | 0.059 |
| route (24 h) | 0.026 | 0.050 |
| route (6 h) | 0.025 | 0.058 |
| ICU unit | 0.045 | 0.071 |
| length of stay | 0.198 | 0.056 |
| random half 1 | −0.006 | 0.059 |
| random half 2 | 0.005 | 0.065 |
| random half 3 | 0.003 | 0.063 |

## S9 Hypotension task across three databases

**Design (plan v6).** There were six cells (A, B, M × MICU, SICU), so each target had one W transfer and two X transfers (6 W, 12 X and 12 XX transfers in total). The hypotheses were:
- **H9:** D9 = mean over targets of (mean X gap − W gap) > 0, per model class, Holm over two models, with a non-trivial effect defined as D9 ≥ 0.01.
- **H9b:** D for each site pair (A–B, A–M, B–M), Holm over six tests.
- **H9c:** D9(all features) − D9(no process features) > 0 for LightGBM.
- **H10:** descriptive comparison of A↔M with B↔M gaps.

**Site M.** Site M (PhysioNet 2012, from MIMIC-II) and hospital A (PhysioNet 2019) both come from BIDMC [6,28]. The A–M pair is therefore a same-institution shift across eras and data extractions, not an independent site, and the same patients could appear in both. No admission dates or cross-database identifiers that would allow an overlap check were available to us.

**Table S13. Hypotension cohorts.**

| Cell | Train / validation / test patients | Test positive rows / rows |
|---|---|---|
| A_MICU | 793 / 302 / 258 | 1,712 / 7,956 |
| A_SICU | 804 / 258 / 269 | 3,154 / 7,728 |
| B_MICU | 938 / 318 / 310 | 1,764 / 9,848 |
| B_SICU | 1,063 / 349 / 322 | 1,716 / 10,804 |
| M_MICU | 2,496 / 833 / 833 | 6,178 / 25,235 |
| M_SICU | 2,037 / 680 / 680 | 3,614 / 22,057 |

The label is any hourly mean arterial pressure (MAP) < 65 mmHg in the next 6 hours, predicted at hours 6–42 of stays covering hour 48. A prediction hour is eligible if MAP was observed in hours t−1…t with the last value ≥ 65 mmHg and at least one MAP in (t, t+6]. Only the 24 variables present in both challenge databases were used. The near-zero transport loss for LightGBM may reflect a task dominated by persistence of current MAP, which limits its value as a second-task check.

**Table S14. Hypotension task: exploration (validation, 500 resamples) and confirmation (test, 2000 resamples).**

| Test | Exploration estimate [95% CI] | Confirmation estimate [95% CI] | Holm p (confirmation) |
|---|---|---|---|
| D9, LightGBM | −0.0013 [−0.0041, 0.0012] | −0.0007 [−0.0034, 0.0020] | 0.5900 |
| A–B, LightGBM | −0.0019 [−0.0060, 0.0020] | −0.0031 [−0.0076, 0.0012] | 0.3640 |
| A–M, LightGBM | −0.0039 [−0.0075, −0.0008] | −0.0016 [−0.0053, 0.0022] | 0.3640 |
| B–M, LightGBM | 0.0019 [−0.0010, 0.0049] | 0.0026 [−0.0005, 0.0058] | 0.3560 |
| D9, LR | 0.0177 [0.0128, 0.0220] | 0.0159 [0.0111, 0.0207] | 0.0010 |
| A–B, LR | 0.0176 [0.0077, 0.0268] | 0.0127 [0.0034, 0.0217] | 0.0300 |
| A–M, LR | 0.0043 [−0.0004, 0.0098] | 0.0055 [−0.0008, 0.0116] | 0.3560 |
| B–M, LR | 0.0311 [0.0240, 0.0380] | 0.0296 [0.0230, 0.0361] | 0.0030 |
| H9c (LightGBM, all − no process) | −0.0006 [−0.0018, 0.0005] | 0.0003 [−0.0007, 0.0012] | — |
| H10, LightGBM (A↔M − B↔M) | −0.0054 [−0.0100, −0.0012] | −0.0007 [−0.0051, 0.0037] | — |
| H10, LR (A↔M − B↔M) | −0.0281 [−0.0360, −0.0199] | −0.0193 [−0.0285, −0.0104] | — |

Mean confirmation gaps were as follows:
- LightGBM: W 0.0053, X 0.0045, XX 0.0067;
- logistic regression: W 0.0097, X 0.0256, XX 0.0308.

In exploration, models trained on the 2012 data were as good as or better than the local model in some 2019 cells. For example, in A_MICU the local model reached 0.805 and the M_MICU-trained model 0.823.

## S10 Few-label updating method (SPRU)

**Method (plan v7).** The rationale was that if the site excess lives in how measurement-practice variables relate to the outcome, a receiving hospital might repair an imported model with few local labels by updating only those relationships. SPRU fits a LightGBM residual booster on n local patients, using the imported model's logit as the initial score and only process and context features.

The comparators were:
- the imported **source** model;
- a **local** model trained on the n patients;
- **pooled** training on source data plus the n local patients, with local rows up-weighted by the source-to-local row ratio, capped at 20;
- **resid_all**, the residual booster on all features.

The ablations were **resid_phys** (value and trend features only) and **resid_rand** (a random subset of SPRU's size).

Every method that trains on local data chose its number of rounds from {25, 50, 100, 200, 400} by three-fold patient-level cross-validation within the n local patients. Other parameters were fixed (learning rate 0.05, 7 leaves, minimum child samples 20, L2 penalty 10). Local patients (n ∈ {50, 100, 200, 400}; primary n = 100) were drawn from the target cell's training split.

The hypotheses were:
- **H12 (primary):** at n = 100 on X transfers, SPRU AUROC minus the best baseline > 0, per task. The best baseline was the method with the highest mean exploration AUROC, fixed before confirmation: pooled retraining for sepsis and the unchanged source model for hypotension.
- **H13:** SPRU − resid_phys > 0 and SPRU − resid_rand > 0.
- **H14 (descriptive):** SPRU's gain over the source model is larger on X than on W transfers.

**Table S15. Updating, confirmation (test): mean hour-level AUROC on X transfers by number of local patients n.**

| Task | n | source | local | pooled | resid_all | SPRU | resid_phys | resid_rand |
|---|---|---|---|---|---|---|---|---|
| Sepsis | 50 | 0.7628 | 0.6110 | 0.7577 | 0.7428 | 0.7518 | 0.7444 | 0.7470 |
| Sepsis | 100 | 0.7628 | 0.6497 | 0.7624 | 0.7508 | 0.7503 | 0.7447 | 0.7476 |
| Sepsis | 200 | 0.7628 | 0.7077 | 0.7720 | 0.7555 | 0.7633 | 0.7486 | 0.7529 |
| Sepsis | 400 | 0.7628 | 0.7375 | 0.7785 | 0.7700 | 0.7724 | 0.7573 | 0.7668 |
| Hypotension | 50 | 0.8111 | 0.7537 | 0.7940 | 0.7994 | 0.7986 | 0.7993 | 0.8000 |
| Hypotension | 100 | 0.8111 | 0.7865 | 0.8026 | 0.8047 | 0.8047 | 0.8051 | 0.8061 |
| Hypotension | 200 | 0.8111 | 0.8024 | 0.8094 | 0.8094 | 0.8083 | 0.8094 | 0.8094 |
| Hypotension | 400 | 0.8111 | 0.8091 | 0.8126 | 0.8122 | 0.8106 | 0.8122 | 0.8117 |

**Table S16. Updating tests (n = 100).**

| Test | Exploration [95% CI] | Confirmation [95% CI] | Holm p (confirmation) |
|---|---|---|---|
| H12 sepsis (SPRU − pooled) | −0.0121 [−0.0258, 0.0015] | −0.0122 [−0.0234, −0.0010] | 0.0360 (wrong direction) |
| H12 hypotension (SPRU − source) | −0.0081 [−0.0099, −0.0060] | −0.0065 [−0.0078, −0.0051] | 0.0010 (wrong direction) |
| H13 sepsis, SPRU − resid_phys | 0.0132 [0.0031, 0.0231] | 0.0055 [−0.0025, 0.0140] | 0.4830 |
| H13 sepsis, SPRU − resid_rand | 0.0060 [−0.0010, 0.0137] | 0.0026 [−0.0031, 0.0083] | 0.7700 |
| H13 hypotension, SPRU − resid_phys | 0.0002 [−0.0016, 0.0022] | −0.0004 [−0.0019, 0.0011] | 0.7700 |
| H13 hypotension, SPRU − resid_rand | −0.0015 [−0.0029, −0.0000] | −0.0014 [−0.0025, −0.0002] | 0.0800 |
| H14 sepsis (gain X − gain W) | 0.0126 [0.0009, 0.0244] | 0.0064 [−0.0018, 0.0145] | — |
| H14 hypotension (gain X − gain W) | 0.0002 [−0.0009, 0.0012] | 0.0009 [0.0000, 0.0018] | — |

On sepsis X transfers, pooled retraining was the best updating strategy at every n ≥ 200 (0.7720 and 0.7785). SPRU exceeded the unchanged source model only at n ≥ 200 (0.7633 and 0.7724 vs 0.7628). This replicates the prior finding that pooling local data with source data is a strong updating strategy [3,41–43].

## S11 Pre-onset censoring and operating metrics: details

**Censoring (plan v10).** For each septic patient, rows after the sixth positive hour were removed. Because the challenge label starts 6 hours before clinical onset, this keeps the pre-onset early-warning window. The analysis used the stored hourly predictions of the primary analysis; no models were refitted. Rows removed per target cell (first seed; all removed rows were positive) were:
- A_MICU: 410 of 1,100 positive rows;
- A_SICU: 172 of 460;
- B_MICU: 257 of 702;
- B_SICU: 299 of 809.

**Operating metrics.** Rule (a): in each source cell, the threshold was set at 80% hour-level sensitivity using that cell's own test-split labels and predictions, held fixed across bootstrap replicates, and applied unchanged in the target cell. Rule (b) is described in Section S15. Only sensitivity (W − X) was tested (Holm over four tests together with censoring). PPV, alerts per 100 patient-hours, Brier score and calibration-in-the-large (mean predicted minus observed risk) are reported with bootstrap intervals but no test. Calibration slope is a point estimate. Confirmation values are in main Table 4.

**Table S17. Operating metrics, exploration (validation, 500 resamples).**

| Model | Metric | W source | X source | W − X [95% CI] |
|---|---|---|---|---|
| LightGBM | Sensitivity | 0.8264 | 0.7328 | 0.0936 [0.0544, 0.1318] |
| LightGBM | PPV | 0.0333 | 0.0328 | 0.0005 [−0.0017, 0.0026] |
| LightGBM | Alerts per 100 patient-hours | 44.20 | 40.65 | 3.55 [2.72, 4.44] |
| LightGBM | Brier score | 0.0160 | 0.0169 | −0.0009 [−0.0013, −0.0004] |
| LightGBM | Calibration slope (point) | 0.926 | 0.719 | 0.208 |
| LR | Sensitivity | 0.7362 | 0.7041 | 0.0322 [−0.0227, 0.0857] |
| LR | PPV | 0.0310 | 0.0243 | 0.0067 [0.0038, 0.0093] |
| LR | Alerts per 100 patient-hours | 40.23 | 55.13 | −14.90 [−16.03, −13.81] |
| LR | Brier score | 0.0165 | 0.0198 | −0.0033 [−0.0053, −0.0018] |
| LR | Calibration-in-the-large | −0.0000 | 0.0120 | −0.0120 [−0.0145, −0.0096] |
| LR | Calibration slope (point) | 0.734 | 0.437 | 0.298 |

## S12 Study-wide Holm correction

This is a post hoc sensitivity analysis: one Holm correction across all 41 tests of plans v2–v12, using one-sided bootstrap p-values in each hypothesis's pre-specified direction. Only the primary specification of the dose–response control is included. The one-sided version was adopted after the authors' review of interim results; the plans specified two-sided p-values. We recomputed the correction with the two-sided bootstrap p-values from the per-plan tables. The verdicts were the same except for one: the LightGBM admission-route control no longer survived. H2 has no directional estimate and enters with its plan-specified p-value in both versions.

**Table S18. Study-wide Holm correction (m = 41, one-sided).**

| Test | Plan | Estimate | p (one-sided, raw) | p (Holm, study-wide) | Survives 0.05 |
|---|---|---|---|---|---|
| Primary site excess, LightGBM (H1) | v2 | 0.0264 | 0.0090 | 0.2070 | no |
| Primary site excess, LR (H1) | v2 | 0.0633 | 0.0003 | 0.0103 | yes |
| Unlabelled fixes, D reduction (H2) | v2 | n/a | 0.0050 | 0.1250 | no |
| Age-band control, LightGBM (H4) | v3 | 0.0579 | 0.0003 | 0.0103 | yes |
| Age-band control, LR (H4) | v3 | 0.0906 | 0.0003 | 0.0103 | yes |
| Route control, LR (H4) | v3 | 0.0808 | 0.0003 | 0.0103 | yes |
| Size-matched, LR (H6) | v3 | 0.0619 | 0.0003 | 0.0103 | yes |
| Route control, LightGBM (H4) | v3 | 0.0234 | 0.0010 | 0.0290 | yes |
| Size-matched, LightGBM (H6) | v3 | 0.0230 | 0.0160 | 0.3360 | no |
| Mechanism contrast (H5) | v3 | 0.0176 | 0.0295 | 0.5605 | no |
| Static task, route, elastic-net LR (H7) | v4 | 0.0537 | 0.0075 | 0.1800 | no |
| Static task, route, LightGBM (H7) | v4 | 0.0321 | 0.0265 | 0.5300 | no |
| Static task, unit, LightGBM (H7) | v4 | 0.0227 | 0.1625 | 1.0000 | no |
| Static task, unit, elastic-net LR (H7) | v4 | 0.0255 | 0.1900 | 1.0000 | no |
| Dose–response, KL-type OLS (H8) | v5 (v8) | −0.1523 | 0.9970 | 1.0000 | no |
| Hypotension D9, LightGBM (H9) | v6 (v8) | −0.0007 | 0.7050 | 1.0000 | no |
| Hypotension A–B, LightGBM (H9b) | v6 (v8) | −0.0031 | 0.9090 | 1.0000 | no |
| Hypotension A–M, LightGBM (H9b) | v6 (v8) | −0.0016 | 0.8200 | 1.0000 | no |
| Hypotension B–M, LightGBM (H9b) | v6 (v8) | 0.0026 | 0.0520 | 0.8320 | no |
| Hypotension D9, LR (H9) | v6 (v8) | 0.0159 | 0.0003 | 0.0103 | yes |
| Hypotension A–B, LR (H9b) | v6 (v8) | 0.0127 | 0.0030 | 0.0810 | no |
| Hypotension A–M, LR (H9b) | v6 (v8) | 0.0055 | 0.0445 | 0.7565 | no |
| Hypotension B–M, LR (H9b) | v6 (v8) | 0.0296 | 0.0003 | 0.0103 | yes |
| SPRU vs pooled, sepsis (H12) | v7 (v9) | −0.0122 | 0.9820 | 1.0000 | no |
| SPRU vs resid_phys, sepsis (H13) | v7 (v9) | 0.0055 | 0.0805 | 1.0000 | no |
| SPRU vs resid_rand, sepsis (H13) | v7 (v9) | 0.0026 | 0.1925 | 1.0000 | no |
| SPRU vs source, hypotension (H12) | v7 (v9) | −0.0065 | 0.9998 | 1.0000 | no |
| SPRU vs resid_phys, hypotension (H13) | v7 (v9) | −0.0004 | 0.6950 | 1.0000 | no |
| SPRU vs resid_rand, hypotension (H13) | v7 (v9) | −0.0014 | 0.9900 | 1.0000 | no |
| Pre-onset censoring, LightGBM (H15) | v10 | 0.0187 | 0.0620 | 0.9300 | no |
| Sensitivity, rule (a), LightGBM (H16) | v10 | 0.0668 | 0.0003 | 0.0103 | yes |
| Pre-onset censoring, LR (H15) | v10 | 0.0593 | 0.0005 | 0.0155 | yes |
| Sensitivity, rule (a), LR (H16) | v10 | 0.0062 | 0.4015 | 1.0000 | no |
| LR with encoding repairs (H17) | v11 | 0.0626 | 0.0003 | 0.0103 | yes |
| Widened grids, LightGBM (H18) | v11 | 0.0373 | 0.0005 | 0.0155 | yes |
| Widened grids, LR (H18) | v11 | 0.0440 | 0.0025 | 0.0700 | no |
| LR training- and test-patient bootstrap (H19) | v12 | 0.0565 | 0.0100 | 0.2200 | no |
| Spline-additive logistic model (H20) | v12 | 0.0319 | 0.0030 | 0.0810 | no |
| LR, per-hospital quantile scaling (H21) | v12 | 0.0709 | 0.0003 | 0.0103 | yes |
| Sensitivity, rule (b), LightGBM (H22) | v12 | 0.0312 | 0.0340 | 0.6120 | no |
| Sensitivity, rule (b), LR (H22) | v12 | −0.0584 | 0.9950 | 1.0000 | no |

P-values are 2·min(P(D* ≤ 0), P(D* ≥ 0)), floored at 1/B: 0.0005 with 2000 resamples (one-sided 0.00025 after halving), and 0.0200 (one-sided 0.0100) for the 50-replicate training-patient bootstrap (H19), which therefore could not survive study-wide correction. The conventional (b + 1)/(B + 1) estimator would give slightly larger values; it was not computed. This floors the adjusted p-values of the strongest tests, so their ranking among themselves is arbitrary. An analytic clustered test or many more resamples would remove this floor; neither was run.

## S13 Verification against published numbers

We re-implemented the static protocol of the closest published PhysioNet 2019 cross-hospital study [7] on our pinned split (validation halves only). Our cohort had 30,629 stays and 1,837 events, against 30,646 and 1,843 published.

**Table S19. Static protocol: internal and external AUROC.**

| Model | Source | Internal AUROC | External AUROC |
|---|---|---|---|
| LightGBM (ours) | A | 0.773 | A→B 0.658 |
| LightGBM (ours) | B | 0.723 | B→A 0.646 |
| Elastic-net LR (ours) | A | 0.758 | A→B 0.694 |
| Elastic-net LR (ours) | B | 0.711 | B→A 0.661 |
| XGBoost (published [7]) | A | 0.725 | A→B 0.608 |
| XGBoost (published [7]) | B | 0.702 | B→A 0.636 |

The drop pattern matched. Absolute AUROCs were a few points higher than the published values, which we attribute to different predictors, a single seed and small evaluation halves.


## S14 Cohort flow, characteristics, missingness and AUPRC

Descriptive only. Hour-level AUPRC is shown because sepsis-labelled hours are rare (1.2–2.7% of hours); the ordering local > W > X in mean AUPRC matches the AUROC results. In hospital A, 992 of the 9,522 excluded stays (about one in ten) were septic, a higher proportion than among the analysed A patients taken together. In hospital B the septic proportions of excluded and analysed stays were similar. No participant flow figure is provided; Table S20 gives the counts.

**Table S20. Cohort flow (hourly sepsis task).**

| Hospital | Stays | ICU unit known (analysed) | Unit unknown (excluded) | Of which septic |
|---|---|---|---|---|
| A | 20,336 | 10,814 | 9,522 | 992 |
| B | 20,000 | 13,905 | 6,095 | 324 |

**Table S21. Characteristics by cell (all splits). IQR, interquartile range.**

| Cell | Patients train/val/test | Septic train/val/test | Age, median [IQR] | Female, % | Hours of data, median | Septic, % |
|---|---|---|---|---|---|---|
| A_MICU | 3,218/1,070/1,056 | 349/112/115 | 62 [48, 75] | 49.5 | 39 | 10.8 |
| A_SICU | 3,276/1,106/1,088 | 129/45/48 | 67 [58, 76] | 33.7 | 37 | 4.1 |
| B_MICU | 4,101/1,422/1,400 | 222/93/75 | 63 [50, 74] | 46.8 | 38 | 5.6 |
| B_SICU | 4,240/1,358/1,384 | 266/77/85 | 63 [52, 72] | 40.3 | 39 | 6.1 |

**Table S22. Hourly missingness (% of hours with no value), by cell. WBC, white blood cell count; MAP, mean arterial pressure; Temp, temperature; HR, heart rate.**

| Cell | Lactate | WBC | Creatinine | MAP | Temp | HR |
|---|---|---|---|---|---|---|
| A_MICU | 97.7 | 93.5 | 93.3 | 14.6 | 73.6 | 9.7 |
| A_SICU | 95.5 | 91.7 | 93.4 | 4.4 | 49.7 | 3.6 |
| B_MICU | 99.2 | 94.9 | 94.3 | 13.1 | 73.6 | 9.3 |
| B_SICU | 96.0 | 94.0 | 94.1 | 10.4 | 50.9 | 9.0 |

**Table S23. Hour-level AUPRC on test (primary analysis, mean over seeds), by source role.**

| Model | Target | Local | W (other unit, same hospital) | X (same unit, other hospital) |
|---|---|---|---|---|
| lgbm | A_MICU | 0.1263 | 0.0954 | 0.0716 |
| lgbm | A_SICU | 0.0976 | 0.0806 | 0.0669 |
| lgbm | B_MICU | 0.0618 | 0.0644 | 0.0568 |
| lgbm | B_SICU | 0.1119 | 0.0884 | 0.0596 |
| lgbm | mean | 0.0994 | 0.0822 | 0.0637 |
| lr | A_MICU | 0.1327 | 0.1099 | 0.0699 |
| lr | A_SICU | 0.0835 | 0.0570 | 0.0497 |
| lr | B_MICU | 0.0511 | 0.0403 | 0.0326 |
| lr | B_SICU | 0.0740 | 0.0758 | 0.0628 |
| lr | mean | 0.0853 | 0.0708 | 0.0538 |

## S15 Analyses added in plan v12

Plan v12 was written after a further review of interim results by the authors and before any of its models were fitted (commit 8c73f20). Its analysis script was frozen after the validation run (commit dcfba12). All analyses use the hourly sepsis task and the same test patients as the primary analysis.

- **Training- and test-patient bootstrap (H19).** In each of 50 replicates, all four logistic-regression source models were refitted, including tuning, on a cluster-bootstrap resample of training patients, and target test patients were resampled. The estimate (0.0565) is the mean of D over the 50 bootstrap-trained model sets, a bagged quantity, not the full-sample D (0.0633). The CI is the percentile interval over the 50 replicates, [0.0183, 0.0983]; with only 50 values its lower limit is unstable. With training resampling alone, the interval was [0.0316, 0.0934]. Each training replicate was paired with one test resample. No replicate had D ≤ 0, so the two-sided p-value (0.0200) equals its floor of 1/50. The within-plan Holm value (0.040) and the study-wide value (0.220) are therefore set by the floor: the study-wide verdict is indeterminate, not negative.
- **Spline-additive logistic model (H20).** A cubic B-spline basis with four knots was used per standardised, clipped feature, plus missingness indicators, with no interactions. C was chosen from {0.001, 0.01, 0.1}, an equal budget of three configurations. The unit gap was 0.0417 [0.0230, 0.0612], the site gap 0.0736 [0.0523, 0.0943] and D 0.0319 [0.0094, 0.0551].
- **Per-hospital quantile scaling (H21).** Logistic regression with encoding repairs, with every feature replaced by its within-hospital quantile fitted on unlabelled training rows of each hospital. The unit gap was 0.0525 [0.0323, 0.0729], the site gap 0.1234 [0.0969, 0.1516] and D 0.0709 [0.0403, 0.1009].
- **Alert-rate operating point (H22, rule (b)).** For each source model, the threshold was the 95th percentile of its predictions on its own cell's evaluation split, which needs no labels. It was applied unchanged in the target cell. Sensitivity, PPV and alerts per 100 patient-hours were compared between W and X sources (main Table 4). Exploration values: LightGBM sensitivity 0.3619 vs 0.3059; logistic regression 0.2779 vs 0.3342, with 6.47 vs 13.19 alerts per 100 patient-hours.
- **Interaction (descriptive).** I = AUROC_t(XX) − AUROC_t(X) − AUROC_t(W) + AUROC_t(local), averaged over target cells, with a bootstrap CI (Section S5).

Holm correction was applied over the five tests H19, H20, H21 and H22 for both models.

## S16 TRIPOD+AI checklist

Item numbering follows the TRIPOD+AI statement. "Main" refers to the main article.

**Table S24. TRIPOD+AI checklist.**

| Item | Topic | Where reported |
|---|---|---|
| 1 | Title | Main, title (study of transport of prediction models; open data; two hospitals) |
| 2 | Abstract | Main, Abstract |
| 3a–c | Background: healthcare context, rationale, existing models | Main, Background |
| 4 | Objectives | Main, Background, final paragraph |
| 5a | Data sources | Main, Methods, Data sources and cohorts |
| 5b | Dates of data collection | Not given in the released challenge files; the source publications [6,28] describe the collection periods |
| 6a | Setting (ICU types, hospitals) | Main, Methods, Data sources and cohorts |
| 6b | Eligibility criteria | Main, Methods; Section S9 (hypotension); static task in Main, Methods |
| 6c | Treatments received | Not available in the challenge data |
| 7 | Data preparation, harmonisation | Main, Methods, Features and models; Sections S1 and S6 (encoding repairs) |
| 8a–c | Outcome definition, timing, blinding | Main, Methods, Outcome and intended use (label derived algorithmically by the challenge organisers, blind to our models) |
| 9a–c | Predictors | Main, Methods, Features and models |
| 10 | Sample size | Main, Methods, Statistical analysis (fixed by open data; precision via CIs) |
| 11 | Missing data | Main, Methods, Features and models; Table S22 (missingness) |
| 12a | Data use (splits) | Main, Methods; Section S3 |
| 12b | Predictor handling | Main, Methods, Features and models |
| 12c | Model type, building, tuning | Main, Methods, Features and models; Sections S5 and S15 |
| 12d | Heterogeneity across clusters | Main, Methods, Design and estimand (crossed design) |
| 12e | Performance measures | Main, Methods (AUROC, calibration, operating points); Table S23 (AUPRC) |
| 12f | Model updating | Section S10 |
| 12g | Internal validation / uncertainty | Main, Methods, Statistical analysis |
| 13 | Class imbalance | Main, Methods, Features and models (no reweighting or resampling) |
| 14 | Fairness | Not assessed; Main, Limitations |
| 15 | Model output | Hourly predicted probability; Main, Methods |
| 16 | Training vs evaluation differences | Main, Methods, Design and estimand; Discussion |
| 17 | Ethical approval | Main, Declarations |
| 18a–b | Funding, conflicts of interest | Main, Declarations (no funding; no competing interests) |
| 18c–d | Protocol, registration | Main, Methods, Analyses and their status; Section S2 (version-controlled plans, available on request; not publicly registered) |
| 18e–f | Data and code sharing | Main, Declarations |
| 19 | Patient and public involvement | Main, Methods, Reporting and patient involvement |
| 20a–c | Participants: flow, characteristics, comparison of development and evaluation data | Main, Methods; main Table 1; Tables S20 and S21 (flow table; no flow figure; excluded vs included compared on septic counts only) |
| 21 | Model development (number of participants and outcome events) | Main Table 1; Tables S20 and S21 |
| 22 | Full model specification | Code available from the corresponding author on request (models are research instruments, not released for clinical use) |
| 23a–b | Performance, including in subgroups and clusters | Main, Results; main Tables 2–4; Section S5 and Table S6 (per cell); no sex or age subgroups |
| 24 | Model updating results | Section S10 |
| 25 | Interpretation | Main, Discussion |
| 26 | Limitations | Main, Discussion, Limitations |
| 27a–c | Usability, intended use, further research | Main, Methods, Outcome and intended use (research only; not for deployment); Discussion |

## S17 Full table of analyses and results

**Table S25. All analyses, status and results (test split).** Estimates are AUROC differences unless stated. Status: P, primary (specified before the test split was used); A, secondary, specified after the primary result; B, secondary, specified after the authors' review of interim results. Holm p values are within plan and study-wide (m = 41, one-sided, post hoc). Verdicts: "Study-wide", significant within plan and study-wide; "Within plan only"; "Not significant"; "Opposite direction", significant in the direction opposite to the hypothesis; "Indeterminate", p at its resolution floor. All analyses reused one test split.

| Analysis | Status | Model | Estimate [95% CI] | Holm p, within plan | Holm p, study-wide | Verdict |
|---|---|---|---|---|---|---|
| Site excess, ICU-unit control | P | LightGBM | 0.026 [0.005, 0.049] | 0.018 | 0.207 | Within plan only |
| | | LR | 0.063 [0.031, 0.098] | 0.0015 | 0.0103 | Study-wide |
| Unlabelled fixes reduce D | P | LightGBM | share removed 0.85 [0.26, 3.13] | 0.010 | 0.125 | Within plan only (artefact: no cross-hospital gain) |
| Label-free estimates err > 0.03 in ≥ half of transfers | P | Both | share 0.77–1.00 | — | — | Criterion met (descriptive) |
| Age-band control | A | LightGBM | 0.058 [0.045, 0.072] | 0.0035 | 0.0103 | Study-wide (weak control) |
| | | LR | 0.091 [0.069, 0.113] | 0.0035 | 0.0103 | Study-wide (weak control) |
| Admission-route control | A | LightGBM | 0.023 [0.008, 0.038] | 0.0060 | 0.0290 | Study-wide |
| | | LR | 0.081 [0.056, 0.107] | 0.0035 | 0.0103 | Study-wide |
| Mechanism: all-feature minus vitals-only D | A | LightGBM | 0.018 [−0.001, 0.036] | 0.064 | 0.5605 | Not significant |
| Size-matched training (same test patients) | A | LightGBM | 0.023 [0.002, 0.045] | 0.064 | 0.336 | Not significant |
| | | LR | 0.062 [0.030, 0.095] | 0.0035 | 0.0103 | Study-wide |
| Static 12-hour task, unit and route controls | A | Both | 0.023 to 0.054 (4 tests) | ≥ 0.060 | ≥ 0.1800 | Not significant (0 of 4) |
| Dose–response residual above within-hospital line | A | LightGBM | −0.152 [−1.621, −0.051] | — | 1.000 | Not interpretable (extrapolation) |
| Dose–response, no extrapolation: site gap > largest within-hospital gap | A | LightGBM | 0.062 vs 0.198 | — | — | Not met |
| Site excess, hypotension, three databases | A | LightGBM | −0.0007 [−0.0034, 0.0020] | 0.59 | 1.000 | Not significant |
| | | LR | 0.0159 [0.0111, 0.0207] | 0.001 | 0.0103 | Study-wide |
| Restricted few-label update beats best baseline | A | LightGBM | sepsis −0.0122 [−0.0234, −0.0010]; hypotension −0.0065 [−0.0078, −0.0051] | 0.036; 0.001 (wrong direction) | 1.000 | Opposite direction |
| Pre-onset hours only (same predictions) | B | LightGBM | 0.0187 [−0.0053, 0.0421] | 0.248 | 0.930 | Not significant |
| | | LR | 0.0593 [0.0249, 0.0928] | 0.0030 | 0.0155 | Study-wide |
| Sensitivity, W − X, rule (a) | B | LightGBM | 0.0668 [0.0297, 0.1053] | 0.0020 | 0.0103 | Study-wide |
| | | LR | 0.0062 [−0.0444, 0.0564] | 0.803 | 1.000 | Not significant |
| Encoding repairs (same patients) | B | LR | 0.0626 [0.0290, 0.0965] | 0.0015 | 0.0103 | Study-wide |
| Widened, equal-size tuning grids (same patients) | B | LightGBM | 0.0373 [0.0168, 0.0604] | 0.0020 | 0.0155 | Study-wide |
| | | LR | 0.0440 [0.0131, 0.0766] | 0.0050 | 0.0700 | Within plan only |
| Training- and test-patient bootstrap | B | LR | 0.0565 [0.0183, 0.0983] | 0.040 | 0.220 | Indeterminate (p at 1/50 floor) |
| Spline-additive logistic model | B | Spline LR | 0.0319 [0.0094, 0.0551] | 0.024 | 0.0810 | Within plan only |
| Per-hospital quantile-scaled features | B | LR | 0.0709 [0.0403, 0.1009] | 0.0025 | 0.0103 | Study-wide |
| Sensitivity, W − X, rule (b) | B | LightGBM | 0.0312 [−0.0022, 0.0642] | 0.068 | 0.612 | Not significant |
| | | LR | −0.0584 [−0.1007, −0.0154] | 0.030 (wrong direction) | 1.000 | Opposite direction |
| Hospital × unit interaction I (descriptive) | B | LightGBM | 0.0169 [−0.0060, 0.0412] | — | — | Descriptive |
| | | LR | 0.0458 [0.0043, 0.0861] | — | — | Descriptive |

Rule (a): threshold at 80% source sensitivity, set on source test labels; rule (b): threshold at a 5% source alert rate (label-free). LR, logistic regression; W, other unit of the same hospital; X, same unit of the other hospital.
