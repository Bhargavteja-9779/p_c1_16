# Round 2 — Reviewer 1 (Methodology & Statistics)

**Manuscript:** Hospital change versus within-hospital population change: a crossed hospital × ICU-unit analysis of the transport loss of sepsis early-warning models on open PhysioNet data (revised submission, Critical Care)

**Overall score:** 5 / 10
**Recommendation:** Major revision

## Summary of the submission and of the revision

The authors cross hospital system (A = BIDMC, B = Emory) with ICU unit (MICU/SICU) in the PhysioNet 2019 sepsis data. For each target cell they define D(t) = AUROC_t(other unit, same hospital: W) − AUROC_t(same unit, other hospital: X), and they test whether the mean of D(t) over the four target cells is above 0. Inference uses a patient-cluster bootstrap with Holm correction within each plan, and a study-wide Holm correction (m = 36) is added as a sensitivity analysis. On the test split, D = 0.063 [0.031, 0.098] for LR and 0.026 [0.005, 0.049] for LightGBM. Plans v10 and v11, added after round 1, contribute pre-onset censoring, operating metrics, LR with encoding repairs and widened grids.

The revision is a real improvement:
- The estimand is now described honestly as an excess over within-hospital changes, not a site effect.
- The fragility of the LightGBM result is stated in the abstract.
- The defects of the dose–response analysis are disclosed.
- LR seed degeneracy and the p-value floor are disclosed.
- A commit timeline is given.
- Cohort descriptives (Table S14) have been added.

My re-check of the repository mostly supports the authors' account of prospective specification (details below). Most of the round-1 concerns that needed only rewording have been resolved. The remaining problems are of three kinds:
1. Two headline sentences are contradicted by the authors' own results.
2. The model-class divergence is interpreted one-sidedly.
3. Cheap analyses that would settle the uncertainty and model-specification questions have still not been run.

## What I verified

**Prospective specification (git history).**
- `scripts/analyze_transport.py` and `scripts/e5_estimators.py` were committed once, at 641c403 (24 Nov 22:26 UTC), and never changed. The first E6 test jobs were launched at 1f56e09 (22:27). D21 records that E6 was analysed with the unchanged scripts.
- `analyze_v3.py` was last changed at 9e2e93b (the freeze, with the disclosed domain-AUC fix), before the v3 confirmation jobs (1a17cce onward).
- `analyze_v5.py` (cb8eba8), `analyze_v6.py` (db67fa0) and `analyze_v7.py` (047e0dd) were each committed once, before their results.
- `static_factorial.py` was first committed together with the v4 exploration results (05f66d4). That is acceptable for exploration, and it was unchanged before the v4 confirmation.
- `analyze_v10.py` (a550227) and `analyze_v11.py` (c684859) were each committed once, before their exploration runs.
  - File timestamps put the v10 exploration log at 03:34:30, the "freeze" commit at 03:34:37 and the confirmation log at 03:39:00.
  - The v11 test-split result files were written from 03:46:05, after the freeze commit d97d4b1 at 03:45:53.
- `src/train_eval.py` changed after E6 only to add a `--grid` flag whose default leaves the original behaviour unchanged (c684859).

The timeline in Table S2 is therefore accurate. Git can show only that a script did not change after a commit; it cannot prove that a run did not happen earlier. Within that limit, the file timestamps are consistent with the stated order.

**Code.**
- The bootstrap (`analyze_transport.analyse_joint`) is paired: the same patient resample is used for every role and fix variant within a target cell.
- Seeds are averaged inside each replicate.
- The p-value is 2·min(tail) with a floor of 1/B.
- Patient-level analyses use max(400, B/5) = 400 resamples.
- All of this matches the Methods.

**Leakage.** `results/leakage_check.json` passes. I found one residual issue in `analyze_v10.py` (concern 9).

**Numbers spot-checked against result files (all matched unless noted).**

| # | Manuscript value | Source | Match |
|---|---|---|---|
| 1 | LR D 0.063 [0.031, 0.098], within-plan Holm 0.0015; LightGBM 0.026 [0.005, 0.049], Holm 0.018 | tables/E6_confirm_test_transport.md | yes |
| 2 | Site/unit ratios 2.21 and 1.59; patient-level D 0.039 and 0.048 | same | yes |
| 3 | Per-cell D ranges (LR 0.026–0.097; LightGBM 0.016–0.036), Table S5 | same, per-cell block | yes |
| 4 | Fixes: X-source AUROC 0.763 → 0.762; W-source 0.790 → 0.766; local 0.834 → 0.813 | recomputed from per-cell rows | yes |
| 5 | H2 share 0.85 [0.26, 3.13], Holm 0.010 | E6 table | yes |
| 6 | Table 1 test patients and hourly prevalence (2.71/1.16/1.33/1.52%) | results/E6_confirm__lgbm__none__A_MICU__s100__test.json | yes |
| 7 | Censoring rows removed (410/172/257/299) | tables/v10_confirm.md | yes |
| 8 | Table 4 (sensitivity 0.8009 vs 0.7342; alerts 41.41 vs 38.53; LR 41.75 vs 56.86; PPV; Brier; calibration-in-the-large; slopes) | tables/v10_confirm.md | yes |
| 9 | H17 0.0626 [0.0290, 0.0965]; H18 0.0373 and 0.0440; leaves chosen 4/7/15 = 12/4/4 | tables/v11_confirm.md | yes |
| 10 | Study-wide Holm (H1 LightGBM 0.180, H1 LR 0.0090, H18 LR 0.0600, …) | tables/global_holm.md | yes |
| 11 | H4/H5/H6 estimates and Holm p values | tables/v3_confirm.md | yes |
| 12 | H9/H9b/H10 values; mean gaps W/X/XX | tables/v6_confirm.md | yes |
| 13 | Label-free MAE, mean error, share > 0.03; few-label 0.41/0.37 | tables/E5_E6_confirm_test.md | yes |
| 14 | Dose–response ranges, r = 0.29/0.25, H8 −0.152 [−1.621, −0.051] | tables/v5_confirm.md | yes |
| 15 | SPRU 0.7503 vs pooled 0.7624 | tables/v7_confirm.md | yes |
| 16 | Flow 9,522/20,336 and 6,095/20,000; 24,719 patients | tables/descriptives.md | yes (cell totals sum to 24,719) |
| 17 | Table 2, H12 "Holm p, within plan" shown as "—" | S10b gives 0.0360 and 0.0010 | inconsistent (minor) |

The numbers are well traced to result files. I found no substantive discrepancy.

**Study-wide correction under the pre-specified two-sided p.** I recomputed the m = 36 Holm correction using the two-sided p values specified in the plans (plan_v2: "Two-sided paired patient-cluster bootstrap p"), instead of the post hoc one-sided p values. Every verdict is unchanged:
- H1 LR 0.018; H1 LightGBM 0.324;
- H15 LR 0.026; H17 0.018; H18 LightGBM 0.026; H18 LR 0.115;
- H4 route LightGBM 0.048 (borderline).

The switch to one-sided p values therefore does not drive any conclusion. The authors should say so (concern 11).

---

## Concerns

### 1. [MAJOR] The headline claim that a hospital change "cost more than any within-hospital population change we could construct" is contradicted by the authors' own pre-specified results.

The claim appears in the Abstract conclusions, the Discussion ("the defensible statement is …") and the Conclusions. However:
- In the plan v5 dose–response analysis, the length-of-stay partition had a within-hospital mean gap of **0.198**, against a mean site gap of **0.056–0.062** (Table S8b; tables/v5_confirm.md).
- The pre-specified H8b ("the mean cross-hospital gap exceeds the largest partition-level within-hospital gap") failed, with `holds=False`.
- The authors set the length-of-stay partition aside post hoc, as "not only a covariate shift" (S8, defect e). That may be reasonable, but it does not permit the word "any".
- The dose–response analysis is LightGBM-only. Nothing comparable was done for LR, the model class on which the "robust" claim rests.

The abstract phrase "the largest within-hospital population changes available" is also inaccurate. The ICU-unit change is the largest by domain AUC, but not by transport gap.

*What would resolve this:*
- Restate the claim precisely, for example: "more than the ICU-unit, age-band and admission-route changes, and than five of six further covariate partitions; a length-of-stay partition produced a larger loss".
- Report H8b as a failed pre-specified test in the main text and in Table 2.
- If the exclusion of the length-of-stay partition is kept, give a pre-stated criterion for it, applied symmetrically.
- Ideally, re-run the plan v5 partitions for LR (the stored pipeline makes this cheap), so the claim is checked for the model class it is made about.

### 2. [MAJOR] The "robust for LR, fragile for LightGBM" divergence is read as a statement about hospitals, but the evidence points at least as much to misspecification of the linear model under covariate shift.

Several results in the paper fit the reading that the LR excess partly reflects a misspecified linear model extrapolating across encoding and scale differences, rather than anything about hospitals:
- **Tuning alone moved the LR estimate.** Changing only the regularisation strength cut LR D by 30% (0.063 → 0.044 with C = 0.001, H18), and the result then failed study-wide correction.
- **Transported LR models are badly miscalibrated.** LR X-source models over-predict (calibration-in-the-large 0.016 vs 0.003; slope 0.41).
- **LR per-cell results are strongly non-additive.** In both MICU targets the XX source beats the X source by about 0.07. From the per-cell table, the hospital × unit interaction gap_XX − gap_W − gap_X is about −0.046 for LR and −0.017 for LightGBM.
- **On the hypotension task the flexible model shows no transport loss of any kind.** All LightGBM gaps are ≤ 0.007. The LR "excess" there is 0.016 AUROC.

Misspecified parametric models are known to be less robust to covariate shift than well-specified or flexible ones. The better-performing model class, the one a hospital would actually deploy, shows the smaller and non-robust excess. The abstract and conclusions nonetheless lead with the LR robustness.

*What would resolve this:*
- Add a pre-specified flexible additive model, for example LR with restricted cubic splines or binned features, or an explainable boosting machine / GAM. Explore it on validation, freeze it, then confirm on test. Then test whether D shrinks as flexibility increases.
- Report the hospital × unit interaction, gap_XX − gap_W − gap_X, with a bootstrap CI for both model classes.
- Rebalance the abstract and conclusions. The robust finding is model-class specific and is largest for the weaker, poorly calibrated model. Clinicians should not read it as a general property of hospital change.

### 3. [MAJOR] "Held in every robustness analysis" overstates the evidence: the analyses are not independent, and one that failed is left out.

- **Omitted failure.** The Discussion says that for LR "this excess … held in every prospectively specified robustness analysis we ran". The abstract lists the hypotension task as support. But the static 12-hour task (H7) is an equally pre-specified replication on a second sepsis task, and the elastic-net LR was **not** confirmed under the unit control: 0.025 [−0.032, 0.081], within-plan Holm 0.65. This failure is omitted from both lists.
- **Same test patients and same hospitals.** H15 re-scores the *same stored test predictions* as H1. H6, H17 and H18 refit on the same training patients and score the same test patients. These are sensitivity analyses of one estimate, not corroboration. Counting them as "persisted under …" invites a reader to treat them as replications.
- **Study-wide failure in the abstract.** The abstract also lists "widened grids" among the conditions under which the LR excess persisted, although H18-LR failed study-wide correction (0.060).

*What would resolve this:*
- Include H7 in the robustness summary for both model classes.
- Label H15, H17 and H18 explicitly as sensitivity analyses of the same data.
- Remove "widened grids" from the abstract's list of study-wide-robust conditions, or qualify it.
- Replace "held in every" with an accurate tally.

### 4. [MAJOR] Uncertainty still omits training-set variability, although the fix is cheap for the model class carrying the claim.

- **Seeds do not supply training variability.** The bootstrap resamples only target test patients. LR is deterministic, so its intervals contain no training-set uncertainty at all. LightGBM seeds vary bagging on fixed training patients.
- **The response declined the fix.** In round 1 the authors chose not to refit on bootstrap resamples of the training patients.
- **The fix is cheap.** For LR, an analysis in which the training patients are resampled is computationally trivial: each fit takes about 10 s (logs/run_v11.log).
- **The CIs may be too narrow.** The source cells hold only 129–349 septic patients (Table S14). Training-set variability could plausibly widen the CIs enough to matter for the LightGBM result and for H18-LR.

*What would resolve this:* Run a two-stage bootstrap: resample training patients within each source cell, refit (including tuning), then resample test patients, with B ≥ 200 for LR and ≥ 50 for LightGBM. Report D with these intervals alongside the current ones. Label it a post hoc sensitivity analysis.

### 5. [MAJOR] Plans v3–v11 are "prospectively specified" only relative to their own runs; the test split had already been unblinded, and it was reused adaptively.

My git check confirms that each plan and analysis script preceded its own jobs. However:
- **Unblinding.** Every secondary plan (v3 onward) was written after the H1 test results had been analysed (eaa330a). Several were motivated by those results or by reviewers' reactions to them.
- **v10.** Plan v10 is an analysis-only re-scoring of test predictions that had already been examined cell by cell, including per-cell AUROC and calibration.
- **v11.** Plan v11 fits new models but scores them on a test split now used in eleven plans and 36 tests.
- **Holm is not enough.** The study-wide Holm correction deals with the number of tests, not with the adaptive choice of which tests to run after seeing the holdout.
- **Shrinkage.** The validation-to-test shrinkage in S4 (LightGBM D 0.043 → 0.026; censored LightGBM 0.048 → 0.019) shows how selection on validation inflates estimates. Confirmatory status should be reserved accordingly.

*What would resolve this:*
- In Methods and Table 2, distinguish three categories:
  - (a) H1–H3: confirmatory, test split unseen;
  - (b) v3–v9: specified after the H1 test result but before their own test runs;
  - (c) v10–v11: specified after external review of test results.
- Call (b) and (c) "secondary, specified after unblinding" rather than "prospectively specified".
- State that the test split was reused adaptively.
- Deposit the plans with their commit hashes in a public archive (for example Zenodo or OSF), so the timeline can be checked independently.

### 6. [MINOR] An undisclosed deviation in the label-free estimators (H3).

- **The change.** plan_v1 specified the estimators "internal, IW, ATC, DoC". The analysis used internal, model-implied and IW. ATC and DoC were dropped, and "model-implied" was added.
- **The record.** plan_v2 states that "H3 … UNCHANGED", and S2 does not list the change.
- **Why it matters.** H3 is supported only if *every* estimator errs in at least half of cases. Changing the set of estimators changes how easy the criterion is to meet.
- **Pseudo-replication.** The 60 "transfer × seed" cases for LR are 12 distinct transfers repeated over 5 identical seeds.

*What would resolve this:* Disclose the deviation in S2. Either add ATC/DoC (which needs only stored predictions) or state why they were dropped. Report the LR shares over the 12 unique transfers.

### 7. [MINOR] The pre-specified H8 result is dismissed post hoc.

- **The result.** The primary dose–response test gave a significant result in the *opposite* direction: −0.152 [−1.621, −0.051], two-sided p = 0.006.
- **How it is reported.** The manuscript calls this an extrapolation artefact. The diagnosis is plausible and the defects are disclosed.
- **What follows.** The pre-specified control produced an uninterpretable answer. The design therefore has no valid magnitude control at all, and this should weigh more heavily in the framing of D (see concern 1).

*What would resolve this:* State plainly in the Results and Table 2 that the pre-specified magnitude control failed to deliver an interpretable test. Do not present it only as "not supported".

### 8. [MINOR] The interaction structure of the 2 × 2 design is unexplored.

- **What D is.** D equals the difference between the hospital and unit main effects of the per-target 2 × 2 factorial, with the local model as reference.
- **Why it is incomplete.** With a sizeable interaction (concern 2), main effects alone are an incomplete summary.
- **XX source not analysed.** The XX source is reported but not analysed.

*What would resolve this:* Report the interaction contrast with its CI, and comment on what sub-additivity implies for the interpretation of D.

### 9. [MINOR] H16 thresholds are fixed on the source cell's *test* labels, and the operating point is not clinically realistic.

- **Threshold source.** `analyze_v10.build()` sets each source threshold at 80% sensitivity using `P[s][c][f"{c}__y"]`, the source cell's own test-split labels and predictions. The threshold is then held fixed across bootstrap replicates. The contrast is roughly balanced, because each source threshold serves once as W and once as X. Even so, a source-fixed threshold should come from the source *validation* split, and its uncertainty should be propagated.
- **Operating point.** At this operating point the models alert in about 40–57% of patient-hours, with PPV about 0.03. No unit would deploy such a model, so "6.7 percentage points fewer septic hours detected" has limited clinical meaning.

*What would resolve this:* Fix thresholds on the source validation split. Add operating points at clinically plausible alert rates, for example 5% and 10% of patient-hours, or specificity 0.95. Re-estimate the threshold within each bootstrap replicate. Label the result a post hoc sensitivity analysis.

### 10. [MINOR] Possible ICU-time confounding of hour-level AUROC.

- **The mechanism.** Septic stays are truncated shortly after onset, and positive hours cluster at specific ICU hours. "ICU length of stay so far" is a model feature.
- **Why it matters for D.** Differences in onset-time distributions between hospitals and units could contribute to D, independently of physiology.

*What would resolve this:* Report D (a) with the ICU-LOS feature removed, and (b) with AUROC stratified by ICU day (computed within strata of ICU hour and then averaged). Both can be done from existing pipelines.

### 11. [MINOR] Study-wide Holm: present the version that follows the plans.

- **One-sided versus two-sided.** The one-sided revision was made after external review and departs from the two-sided p specified in the plans. My recomputation (above) shows that the two-sided version leaves every verdict unchanged.
- **H2 inconsistency.** H2 keeps its two-sided p while all other tests are halved.

*What would resolve this:* Report the two-sided study-wide Holm as primary, or both side by side, and treat H2 consistently. The p-value floor would be removed by an analytic clustered test (for example a DeLong test with patient clustering, or Obuchowski's clustered AUROC test) or by B ≥ 20,000 for the top-ranked tests. This would make the ordering of the strongest tests meaningful.

### 12. [MINOR] Internal consistency and documentation.

**(a) Stale response letter.** The response to reviewers (R1-12, R3-3, R3-4, R3-10) still says that exclusion counts, per-cell characteristics, missingness, septic counts per test cell and AUPRC are not reported. Table S14 now reports them, and the response should be updated.

**(b) H12 within-plan Holm p values.** Table 2 gives "—" for the H12 within-plan Holm p, whereas S10b gives 0.036 and 0.001.

**(c) Contradictory sentence in the Discussion.** The sentence "held in every … Only the widened-grid analysis failed study-wide correction" contradicts itself.

**(d) Selective exclusion by hospital.** The septic share among excluded stays differs by hospital: 10.4% in A against 5.3% in B. A sensitivity analysis is needed that either assigns unit-unknown stays with a pre-specified rule or reweights the analysed cohorts. Alternatively, say why it cannot be done.

**(e) B_MICU training drift.** The B_MICU training set differed between exploration and confirmation (S3). Report which B_MICU-trained models enter which D(t), so readers can judge the impact.

*What would resolve this:* Make the textual corrections in (a)–(c). For (d) and (e), add the analysis or the reporting described.

---

## Assessment

- **Statistical machinery.** It is sound and correctly implemented, and the reporting is unusually transparent.
- **Prospective specification.** The git-level claims hold up.
- **Weakness 1: claims outrunning results.**
  - The "any within-hospital change" sentence conflicts with the length-of-stay partition and the failed H8b.
  - The LR "held in every robustness analysis" sentence omits H7 and counts re-analyses of the same data as corroboration.
- **Weakness 2: interpretation.** The authors read the model-class divergence as robustness of a hospital effect. It may instead be fragility of a misspecified linear model.
- **What is needed.** Concerns 1–3 can be fixed largely by rewriting, plus one modest model-flexibility experiment. Concern 4 (training-resampling bootstrap) is cheap. Concern 5 needs only relabelling.

With these changes the paper would be a careful, honest, if narrow, contribution.
