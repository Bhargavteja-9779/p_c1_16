# Round 1 — Reviewer 1 (Methodology & Statistics)

**Manuscript:** "Hospital or patient population? A crossed site × ICU-unit design to locate the transport loss of sepsis early-warning models on open PhysioNet data" (paper/manuscript.md, current version including the global-Holm sensitivity analysis in Section 8.4 / tables/global_holm.md)

**Inputs reviewed:** paper/manuscript.md; tables/*.md; results/analysis/*.json (E6_confirm_test, v3–v7 confirm/explore, v5_shift, global_holm); per-job result files results/E6_confirm__*.json and results/preds/*.npz; experiments/plan_v1–v9.yaml; src/train_eval.py, src/features.py, src/splits.py; scripts/analyze_transport.py, analyze_v5.py, global_holm.py and others; git history of plans and analysis scripts.

**Overall score: 5 / 10**

**Recommendation: Major revision**

---

## Summary assessment

This is an unusually transparent study. Every confirmatory analysis I checked was run on a held-out test split with an analysis script committed before the confirmation jobs. The authors report their negative results (H2 reinterpreted, H5, H6-LightGBM, H7, H8, H9-LightGBM, SPRU) openly. The crossed 2 × 2 design has a real strength that the manuscript undersells. Each source cell is the W-source for exactly one target and the X-source for exactly one other target, so an additive "source-model quality" effect and an additive "target difficulty" effect cancel in the mean D. Nearly every reported number I spot-checked matches the result files (see the end of this report).

My concerns are about inference and interpretation, not bookkeeping:

1. The statistic D cannot separate "hospital" from "a bigger shift". The dose-response control meant to address this is uninformative by construction.
2. Known encoding artefacts were removed only for LightGBM. The more robust logistic-regression result is therefore the one most exposed to encoding confounding.
3. The confidence intervals are conditional on one trained model per source cell and on two hospitals. For logistic regression, the "five fresh seeds" are five identical models.
4. The LightGBM primary result does not survive study-wide multiplicity control, and its size-matched replication failed. Yet the abstract's first sentence, Section 7.1 and Contribution 1 still present it as confirmed without qualification.
5. Both tuning grids sit at their boundary in almost every fit, so the "equal three-configuration budget" is nominal.

---

## Numbered concerns

### 1. [MAJOR] D does not identify a "site" effect, and the dose-response control (H8/H8b) cannot address this as implemented

**Problem.** The authors concede that every within-hospital control is a far smaller shift than the hospital change (Section 8.1; Table 10: within-hospital domain AUC 0.49–0.97, between hospitals ≥ 0.9993). The H8 analysis has three further technical problems that make it uninformative, not just underpowered:

- **(a) The KL scale is saturated by the clipping.** In scripts/analyze_v5.py, S_kl is the difference in mean logits with probabilities clipped to [1e-6, 1−1e-6]. That caps S at about 2 × 13.8 ≈ 27.6. The site values (19.96–22.82, results/analysis/v5_shift.json) sit near this ceiling, so their position on the x-axis mostly reflects the clipping constant. Negative "KL" values (−0.0196 for rand3) also show that the quantity is not a divergence.
- **(b) Pseudo-replication.** The 44 "site" points are the same two hospitals seen through 11 different partitionings. The partition bootstrap treats them as 11 independent clusters.
- **(c) The H8b "partition-bootstrap probability" is an artefact.** It is 0.3485 in both exploration and confirmation (v5_explore.json, v5_confirm.json). This is (10/11)^11 ≈ 0.350, the probability that the length-of-stay partition is not drawn in a bootstrap of 11 partitions. It carries no information about site versus shift.

Finally, the H8 primary residual being significant in the wrong direction (−0.152 [−1.621, −0.051]) comes from linear extrapolation across a gap of more than 11 KL units.

**What would resolve this.**
- Build within-hospital contrasts whose shift size matches the between-hospital shift. One option is a domain-classifier-guided "adversarial" partition of patients within each hospital, splitting on the classifier's own score to reach domain AUC ≈ 0.99. Another is a partition by admission period or calendar time, if it can be recovered.
- Conversely, reduce the between-hospital shift (fully harmonised features, see concern 2) until it overlaps the within-hospital range, and test D at matched shift.
- Use an unclipped, bounded shift measure, such as domain AUC or a proper classifier-based Jensen–Shannon estimate, with cross-fitting.
- Drop H8b's bootstrap probability or replace it with a valid procedure, for example a patient-level bootstrap of the length-of-stay within-hospital gap against the site gap.
- Retitle the main claim as "the hospital change costs more than any within-hospital change we could construct" throughout, not only in Section 8.1.

### 2. [MAJOR] Encoding artefacts confound the "site" contrast, especially for logistic regression

**Problem.** Section 3.2 documents several encoding differences: age stored as decimals versus integers, EtCO2 never recorded in A, about 19% of B's calcium values below 2 (consistent with mixed units), and a different charting resolution. The "harm" repair was applied only to LightGBM (Section 4.4; train_eval.py `load_cells` is called with fixes only for lgbm jobs in E6). The headline logistic-regression D (0.063), which is also the only H1 result that survives global Holm, therefore uses unrepaired features.

The LR preprocessing also clips every target value to the source's 0.5th/99.5th percentiles (fit_lr). Under unit or resolution differences this is a mechanical, encoding-driven transport penalty, not "practice".

The per-cell results look non-additive for LR, as an artefact explanation would predict (Table 3b). In both MICU targets the other-site/other-unit source beats the same-unit other-site source: A_MICU 0.696 vs 0.627, B_MICU 0.718 vs 0.648. This is hard to square with D being a "site" increment over a "unit" increment.

**What would resolve this.**
- Re-run H1 for LR (and the H4/H6 LR tests) on the harmonised feature set ("harm"), with preprocessing that does not clip to source ranges, or with per-feature robust scaling fitted on pooled unlabelled rows as a sensitivity analysis.
- Report the site × unit interaction (XX versus X and W) and discuss the XX > X pattern.
- If LR D falls materially under harmonisation, the LR result should be described as largely encoding-driven.

### 3. [MAJOR] Uncertainty is understated: intervals condition on fixed fitted models, LR seeds are identical, and there are n = 2 hospitals

**Problem.** The cluster bootstrap resamples only target evaluation patients (scripts/analyze_transport.py, `analyse_joint`). Variability from the finite training samples in each source cell is not propagated. Seeds stand in for that variability, but for LR they contribute nothing:
- All 20 LR confirmation fits chose C = 0.01 with identical validation AUROC across seeds.
- The predictions of seeds 100 and 104 are byte-identical (maximum absolute difference 0.0; results/preds/E6_confirm__lr__none__A_MICU__s10{0,4}__test.npz).
- For LightGBM, seeds vary only bagging and feature subsampling on the same training patients.

The phrase "five fresh seeds" (abstract, Sections 4.11 and 6.1) therefore overstates the replication. Beyond this, with two hospitals the between-hospital variance is not estimable at all. This is acknowledged in Section 8.4 but not reflected in the strength of the claims.

**What would resolve this.**
- Add training-set variability, either by refitting each source model on B bootstrap or subsample draws of training patients (for example 50–100 refits, nested with the target bootstrap) or by repeated 60/20/20 resplitting.
- Report how much wider the intervals for D become.
- State explicitly that LR is deterministic and that its seeds are not replicates.
- Frame all inference as conditional on these two hospitals.

### 4. [MAJOR] The LightGBM primary result is fragile, and the headline text overstates it

**Problem.** The LightGBM H1 result is fragile on four counts:
- It has the smallest effect (D = 0.026, CI lower bound 0.005).
- It passes only under per-plan Holm and fails under the authors' own global Holm (p = 0.342; tables/global_holm.md).
- Its size-matched replication H6 failed (Holm p = 0.064). Training-set size therefore remains a viable explanation for LightGBM: the source cells differ in size, and the site-source and unit-source models for a given target are trained on different numbers of patients.
- Per-cell D ranges from 0.016 to 0.036 over only four cells.

Despite this, several passages still present the result as confirmed for both model classes without qualification:
- the abstract opens with "D = 0.026 … (Holm p = 0.018)";
- Contribution 1 (Section 1.5) says the site excess is "confirmed for two model classes";
- Section 7.1 says this holds "for a flexible and a linear model class, at hour and patient level, and in every target cell".

Only the Conclusion carries the qualifier.

The global-Holm sensitivity analysis is also built inconsistently:
- It includes the four H8 specifications, three of which were labelled sensitivity analyses in plan_v5.
- It uses two-sided p-values for one-sided hypotheses, so H12_T2 "survives" in the direction opposite to the hypothesis.
- With 2000 resamples the smallest p is 0.0005, which floors every adjusted p at 0.016 and makes the ranking among the strongest tests arbitrary.

**What would resolve this.**
- Revise the abstract, Contribution 1 and Section 7.1 so that LightGBM H1 is reported as positive under the pre-registered family but not robust to study-wide correction or to size matching.
- Recompute global Holm using only the pre-registered primary and confirmatory tests, with one-sided p-values matching each hypothesis's direction. Use either many more resamples (≥ 20,000) or an analytic clustered-AUROC test (for example a patient-clustered DeLong or U-statistic variance) so that p-values are not limited by B.
- Re-run H6 with more seeds or larger matched sizes, or model D as a function of training size, to settle whether size explains the LightGBM excess.

### 5. [MAJOR] The "equal tuning budget" is nominal: both grids are at the boundary

**Problem.**
- LR selected C = 0.01, the smallest value, in 20 of 20 confirmation fits.
- LightGBM selected 15 leaves, the smallest value, in 69 of 80 E6 fits (results/E6_confirm__*.json, field "selection").
- LightGBM also tunes the number of rounds continuously by early stopping (up to 3000) on top of its three configurations, so the two budgets are not equal in practice.

Regularisation strength plausibly affects transportability: a more regularised LR may rely less on site-specific features. A D estimated at a grid boundary is therefore not a stable property of the model class.

**What would resolve this.**
- Extend the grids (for example C ∈ {1e-4, 1e-3, 1e-2, 1e-1}; num_leaves ∈ {4, 7, 15, 31}) and give both models an explicit equal number of configurations, including the round count.
- Re-run exploration, re-freeze, and confirm H1 with fresh seeds. At minimum, report D as a function of the hyperparameter on validation data.

### 6. [MINOR] The pre-registration narrative is slightly inaccurate

All confirmation analyses I checked were frozen before their test jobs:

| Analysis | Script frozen | Confirmation jobs |
|---|---|---|
| E6 | analyze_transport.py / e5_estimators.py at 641c403 (22:26) | launched at 1f56e09 (22:27) |
| v3 | analyze_v3 at 9e2e93b | after |
| v4 | static_factorial at 05f66d4 | after |
| v5 / v6 | analyze_v5 / analyze_v6 unchanged since cb8eba8 / db67fa0; plan_v8 at c31bd86 | after |
| v7 | analyze_v7 unchanged since 047e0dd; plan_v9 at 5d62ba2 | after |

However:
- **(a)** plan_v1.yaml was first committed in the same commit (641c403) as 78 E1/E2 exploration result files and plan_v2. There is no repository evidence that plan_v1 preceded exploration, yet Section 4.12 says every plan was committed before any of its jobs ran.
- **(b)** Section 4.12 and the Code-availability statement list plans "v2 to v8", but v9 exists and carries the SPRU confirmation.
- **(c)** H2 was rewritten from directional to estimation after the exploration result (0.61) was seen. This is disclosed and acceptable.
- **(d)** E6 test jobs started (1f56e09) before the split drift was discovered. The pinned split was then reconstructed from prediction files in version control, which included E6 test prediction files.

**What would resolve this.** Correct Section 4.12 to say that plan_v1 is evidenced only from the commit containing exploration results, and list plans up to v9. Add a sentence that the reconstruction used test-file patient IDs but no test outcomes or metrics. A repository tag timeline (plan commit → script freeze → first test job, per plan) would make adherence auditable.

### 7. [MINOR] Bootstrap details are mis-stated or non-standard

- The Table 3 caption says "2000 cluster-bootstrap resamples", but patient-level rows use max(200, nboot // 5) = 400 resamples (analyze_transport.py, `main`; E6_confirm_test.json reports nboot 400). The patient-level p = 0.0025 is the 1/400 floor.
- The p-value is 2·min(P(D* ≤ 0), P(D* ≥ 0)) from the percentile bootstrap distribution, not a null-centred test. That is defensible but should be described as such.

**What would resolve this.** Correct the caption. Describe the p-value construction in Section 4.11. Consider BCa intervals or bootstrap-t intervals, especially for the ratio statistics.

### 8. [MINOR] The H4 age-band test is close to a null control and should not count as independent support

**Problem.** The within-hospital gap for age band is 0.004 [−0.005, 0.013] (LightGBM) and 0.003 [−0.009, 0.014] (LR). The H4-age D therefore essentially re-tests "site gap > 0", not a site excess over a population shift. Yet the abstract and Section 7.5 count the age-band tests among the confirmations. For the route control, the defining variable HospAdmTime is itself a model feature, so that within-hospital transfer is partly extrapolation along one feature.

**What would resolve this.** Present age as a weak control, as Section 6.3 already partly does, and exclude it from the "site excess confirmed against further controls" tally in the abstract and Contribution 1. Report route results with HospAdmTime removed from the features as a sensitivity analysis.

### 9. [MINOR] The H2 "share removed" statistic, and counting H2 as "passed"

The ratio statistic is unstable when its denominator is small (CI 0.26 to 3.13). The authors correctly reinterpret it as an artefact. However, Section 7.5 still counts H2 among the "eight passed" tests.

**What would resolve this.** Replace the share with source-role AUROC differences (site-source and unit-source, fix minus none) and their bootstrap CIs, which are already computable from the paired bootstrap. Remove H2 from the "passed" tally.

### 10. [MINOR] The few-label split-half check confounds two sampling errors

**Problem.** P(|AUROC_n − AUROC_half| ≤ 0.03) compares two noisy estimates, so it understates how often an n-patient sample lies within ±0.03 of the true target AUROC. The earlier version overstated precision; this version understates it.

**What would resolve this.** Report the clustered standard error of AUROC as a function of n, or compare against the full complement with a finite-population correction. State the required n for a ±0.03 half-width.

### 11. [MINOR] The hour-level AUROC endpoint

**Problem.** Hour-level AUROC pools all patient-hours. It is weighted toward long stays and includes post-onset hours (SepsisLabel stays 1 after onset), which are easy to classify and whose charting differs by site. Transport gaps on this endpoint may partly reflect post-onset documentation rather than early warning. Calibration and alert burden are recorded but not analysed (Section 8.6).

**What would resolve this.** Run a sensitivity analysis restricted to pre-onset hours, or to a fixed horizon before onset, plus the challenge utility score or alert-level metrics at a fixed sensitivity. Report calibration slope and intercept for W and X transfers from the existing result files.

### 12. [MINOR] Cohort reporting

**Problem.** Table 2 gives test sizes only for T1. It does not give training sizes per cell, which matter for concern 4, or the number and characteristics of stays excluded for a missing unit indicator per hospital (Section 8.3 raises differential selection).

**What would resolve this.** Add T1 train/validation/test patients and events per cell, plus an exclusions flow by hospital.

### 13. [MINOR] Small inconsistencies and presentation issues

- Section 6.6 quotes the within-hospital gap–shift correlation r = 0.18, which is the exploration value; confirmation gives r = 0.29 (KL) and 0.25 (AUC).
- The Table 10 caption mixes sources from plan_v3 confirmation and plan_v5 exploration.
- Section 2.5 and the Declarations refer to internal process artefacts (self/blind novelty scores, state/novelty_ledger.json, MASTER_PROMPT.md, HANDOFF.md) that a journal reader cannot evaluate. The scores are not peer-review evidence and should be removed from the article.
- The "Status of this draft" line and "exploration so far" wording should be removed.

**What would resolve this.** Make these editorial corrections.

---

## Leakage assessment

I found no leakage that would bias the confirmatory results:
- Features use only data at times ≤ t (src/features.py: forward fill, rolling windows, cumulative counts within patient).
- Model selection uses only source-validation rows; LR preprocessing is fitted on source-training rows (src/train_eval.py).
- Splits are patient-level and pinned (results/leakage_check.json).
- Diagnostic scripts state and appear to use validation data only.
- The quantile-normalisation fix uses unlabelled target-hospital training rows, which is disclosed as by design.

Remaining risks:
- **Hypothesis generation.** The study's central hypothesis came from single-seed validation data (journal 009). That is legitimate given the held-out test split, but it means the validation and test splits share the same two hospitals and the same training sets. The test confirms generalisation to new patients, not to new hospitals.
- **B_MICU training-set mismatch** between exploration and confirmation (D19). This is disclosed and immaterial for confirmation.

---

## Spot-check of reported numbers against result files (16 checks; all match except where noted)

1. Table 3, LightGBM hour: D 0.026 [0.005, 0.049], p 0.018, ratio 1.59. This matches results/analysis/E6_confirm_test.json (0.0264 [0.0050, 0.0495], p 0.018, ratio 1.591). ✓
2. Table 3, LR hour: D 0.063 [0.031, 0.098], p 0.0005, Holm 0.0015, ratio 2.21. ✓
3. Table 3, patient-level rows: estimates ✓, but nboot is 400, not 2000 as captioned. ✗ (concern 7)
4. Table 4, H2 shares: harm −0.07 [−0.62, 0.26]; noproc 0.48 [−0.05, 2.06]; norm 0.85 [0.26, 3.13]; H2 Holm 0.010. ✓
5. Section 6.2 source-role means, recomputed from the Table 3b and E6 per-cell values:
   - site-source 0.763 → 0.762 ✓
   - unit-source 0.790 → 0.766 ✓
   - local 0.834 → 0.813 ✓
6. Table 5, all seven v3 tests (estimates, CIs, raw and Holm p): match tables/v3_confirm.md and v3_confirm.json. ✓
7. Feature-group D values (vitals 0.009, labs 0.008, no-process 0.009, process-only 0.046). ✓
8. Table 6 (MAE, mean error, share > 0.03, few-label probabilities): match tables/E5_E6_confirm_test.md. ✓
9. Table 7, H7 (all four rows). ✓
10. Section 6.6, H8 confirmation: −0.152 [−1.621, −0.051], p 0.006; H8b 0.062 vs 0.198. ✓ (The r = 0.18 is the exploration value; concern 13.)
11. Table 10 domain AUCs (0.968/0.902; 0.816/0.781; 0.714/0.779; rand3 0.489/0.495; cross-hospital ≥ 0.9993): match v3_confirm.json domain_auc and v5_shift.json. ✓
12. Section 6.7, H9 confirmation (LightGBM −0.0007 [−0.0034, 0.0020], Holm 0.59; LR 0.0159 [0.0111, 0.0207], Holm 0.001; pairs; mean gaps W/X/XX 0.0053/0.0045/0.0067): match tables/v6_confirm.md. ✓
13. Section 6.8, H12 confirmation (T1 −0.0122 [−0.0234, −0.0010], Holm 0.036; T2 −0.0065 [−0.0078, −0.0051]; pooled 0.7624, SPRU 0.7503; n ≥ 200 values): match tables/v7_confirm.md. ✓
14. Table 2, T1 test sizes and prevalence (1,056/2.71%, 1,088/1.16%, 1,400/1.33%, 1,384/1.52%): match the eval block of the E6 result JSONs. ✓
15. Section 8.4 and abstract, global Holm (LR H1 0.016, LightGBM H1 0.342, LightGBM route 0.048): match tables/global_holm.md. ✓
16. Section 5.2, leakage audit claims (24,719 patients, 0 overlaps, 0 look-ahead mismatches in 200, split md5): match results/leakage_check.json. ✓

Bookkeeping fidelity is high. The issues are what the numbers support, not whether they are transcribed correctly.

---

## What the revised manuscript should claim

On present evidence the defensible statement is narrower than the current one.

**Supported:**
- For hourly sepsis early warning in two US hospital systems, logistic-regression models lose more AUROC moving between hospitals than between ICU units within a hospital. Whether this survives feature harmonisation is untested.
- LightGBM shows the same direction with a small effect that does not survive study-wide multiplicity control or size matching.
- Unlabelled fixes do not improve cross-site AUROC.
- Label-free estimates of transported AUROC are unreliable.

**Not supported:** separating "hospital" from "large shift", for the reasons in concern 1.
