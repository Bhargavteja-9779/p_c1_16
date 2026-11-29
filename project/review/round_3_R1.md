# Round 3 — Reviewer 1 (Methodology and Statistics)

**Manuscript:** Hospital change versus within-hospital population change in sepsis early-warning models: a crossed hospital × ICU-unit case study of two hospital systems on open PhysioNet data

**Overall score:** 6 / 10

**Recommendation:** Major revision. This is a narrow call. None of the concerns below needs new data, and I do not consider any of them fatal for a two-hospital case study. But two of them change the headline claim about logistic regression, and one is a formal error in the estimand section that was added in this round.

---

## Summary of the revision as I see it

The paper is much more honest than earlier versions:
- The title and framing now present it as a two-hospital case study.
- Only plan v2 is called prospectively specified. Plans v3–v12 are labelled as post-unblinding, secondary analyses on the same test patients.
- The study-wide Holm correction (m = 41, one-sided) is reported alongside the within-plan verdicts.
- Failures are listed openly: H8b, LightGBM under pre-onset censoring, and the static task.
- The LR training-patient bootstrap, the spline-additive model, quantile scaling, the label-free alert-rate rule and the interaction answer the round-2 requests directly.

**Specification timeline.** I checked the git history and it supports the stated timeline:
- `analyze_transport.py` and `plan_v2.yaml` were last changed at 641c403 (24 Nov 22:26). The E6 test jobs launched at 1f56e09 (22:27) and were analysed at eaa330a (23:51).
- `analyze_v10/11/12.py` have not changed since the commits that created them (a550227, c684859, 8c73f20). Each of those commits precedes its validation and test result files.
- The changes to `src/train_eval.py` at c684859 and 8c73f20 only add options (`--grid ext`, `--train-boot`, `fit_lr_spline`, `harm_norm`). The default code paths are unchanged.
- The only irregularity is the B-split drift. Two A-cell LightGBM test jobs were committed before the split was pinned (1f56e09 → 1ca2f18). This is disclosed in S2 item 3 and S3.

**Leakage.** I found none on the target side:
- `results/leakage_check.json` passes.
- Model selection uses source-validation data only.
- LR preprocessing is fitted on source training rows only.
- Quantile normalisation uses unlabelled training rows only, by design.
- Rule (a) thresholds use *source* test labels. This is disclosed and is not target leakage.

**Number accuracy.** I spot-checked 25+ numbers against the result files. All matched except one rounding inconsistency (MINOR 9).
- Table 3, all rows: `tables/E6_confirm_test_transport.md`.
- Interaction for both models, and H19–H22 with their within-plan Holm values: `tables/v12_confirm.md`.
- Every row of Table 2's study-wide column: `tables/global_holm.md`.
- H15 and H16, and all of Table 4: `tables/v10_confirm.md`.
- H17, H18, and the leaf and C choices (12/20 fits at 4 leaves; C = 0.001 in 3/4 cells): `tables/v11_confirm.md`.
- H4–H6, the age-band gaps 0.003 and 0.004, and the domain AUCs: `tables/v3_confirm.md`.
- Static-task range and Holm ≥ 0.060: `tables/v4_confirm.md`.
- H8 residual, H8b 0.062 vs 0.198, and the domain-AUC ranges: `tables/v5_confirm.md`.
- Hypotension gaps and the per-pair D: `tables/v6_confirm.md`.
- H12 pooled 0.7624 vs 0.7503: `tables/v7_confirm.md`.
- Label-free shares 0.77–1.00 and few-label 41% / 37%: `tables/E5_E6_confirm_test.md`.
- Table 1, exclusion counts, and the septic share among excluded vs analysed A stays (10.4% vs 7.4%): `tables/descriptives.md`.
- Local, W and X AUROCs (0.834 / 0.789 / 0.763): recomputed from Table S5.
- The interaction was also recomputed by hand from the Table S5 per-cell AUROCs: (0.103 − 0.047 + 0.122 + 0.005)/4 = 0.0458.

---

## Concerns

### MAJOR 1. "Lost study-wide significance once training-data uncertainty was included" is an artefact of the number of replicates

H19 uses 50 training-bootstrap replicates (`v12_confirm.json`: `n_train_boot = 50`). `analyze_v12.py` computes `tail_p` as `max(2·min(P(D*≤0), P(D*≥0)), 1/len(b))`. The reported two-sided p is 0.0200, which is exactly the floor 1/50: **none of the 50 replicates had D ≤ 0**.

The consequences:
- The one-sided p is 0.0100, the smallest value H19 could ever produce. At its Holm rank this becomes 0.22.
- H19 could therefore not survive study-wide correction whatever the data showed.
- The within-plan Holm value of 0.040 (2 × 0.02) is also set by the floor.

Despite this, the abstract ("lost study-wide significance once training-data uncertainty was included"), Results, Discussion and Table 2 all present the study-wide failure as an empirical finding. It is not; the result is indeterminate.

There are three further problems with H19:
- (a) The 95% percentile CI comes from only 50 values. The 2.5th percentile is interpolated between the 1st and 2nd order statistics, so it is unstable.
- (b) Each training replicate is paired with a single test-patient resample. The total-variance distribution is therefore represented by only 50 draws.
- (c) The reported "estimate" 0.0565 is the mean over bootstrap-trained models (a bagged quantity), not the full-sample D (0.063). Models trained on bootstrap resamples contain about 63% unique patients.

A normal approximation from the reported interval gives SE ≈ 0.020, z ≈ 2.8 and a one-sided p ≈ 0.003. That might still fail study-wide (about 0.08 at its rank), but the paper must not present the floor-determined value as evidence either way.

*What would resolve this:*
- Re-run H19 with at least 500 (preferably 1,000) training replicates. This is 4 cells × 3 C values of L2-LR per replicate, which is cheap. Alternatively, draw several test resamples per training replicate and report the (b+1)/(B+1) p-value.
- Report the full-sample D as the estimate, with the double-bootstrap interval.
- Until then, change the abstract, Results, Discussion and Table 2 to say that the study-wide verdict for H19 is "indeterminate (p at the resolution floor of 50 replicates)", not "lost significance".
- Disclose the 1/B floor for H19 in S12 next to the 2000-resample floor.

### MAJOR 2. The "clear" LR excess rests on a regularisation-boundary, misspecified linear model

Every LR analysis that survives study-wide correction (primary H1, H6, H15, H17, H21) used the original grid C ∈ {0.01, 0.1, 1}:
- C = 0.01, the lower boundary, was chosen in 20/20 primary fits.
- It was chosen in 4/4 H17 fits.
- It was chosen in 3/4 H21 fits.
- It was chosen in 198/200 H19 fits (I checked the `selection` fields of the result JSONs).

Both analyses that relaxed tuning or specification failed study-wide:
- **Widened grid (H18-LR).** C = 0.001 was chosen in 3/4 cells, and D fell by about 30% to 0.044 (study-wide 0.070).
- **Spline-additive model (H20).** D halved to 0.032 (study-wide 0.081). Its validation AUROC was 0.76–0.84, similar to LightGBM's.

So the 0.063 headline describes a linear model held at its regularisation boundary. Once the model is properly tuned or made flexible, the excess shrinks towards the fragile LightGBM value.

The Conclusions ("clear for logistic regression"), the abstract ("confirmed in every hourly-sepsis sensitivity analysis") and the Key messages ("about 0.06 AUROC for logistic regression") therefore overstate how robust the LR result is. The supported statement is narrower: the excess is large for a strongly regularised linear model and shrinks as the model is tuned or made more flexible. The Discussion already hints at this ("linear extrapolation"), but the abstract and Conclusions do not carry it through.

In addition, the "linear extrapolation" explanation is weaker than stated:
- `fit_lr` already clips every input to the source 0.5th–99.5th percentiles, so per-feature extrapolation is bounded.
- The spline uses `extrapolation="constant"`.
- The spline's gain more plausibly reflects better in-distribution fit (nonlinearity). D may simply scale with how well the source model fits its own data.

*What would resolve this:*
- Rewrite the abstract Results, Conclusions, Key messages and Discussion so that the LR excess is described as dependent on tuning and specification. State the widened-grid value (0.044) next to 0.063 and the spline value.
- Replace "clear for logistic regression" with wording that reflects that the two best-specified LR variants did not survive study-wide correction.
- Optionally, as an analysis on existing fits: report local and source AUROC alongside D for the std-grid LR, widened-grid LR, spline LR and LightGBM, so readers can see whether D falls as source-model quality rises.
- Drop or qualify the extrapolation mechanism, given the source-range clipping.

### MAJOR 3. The estimand section (new this round) contains a formal error about additivity, and "difference-in-differences" is a misnomer

Under the stated model AUROC_t(s) = L_t − α·[oh] − β·[ou] − γ·[both]:
- D = AUROC_t(W) − AUROC_t(X) = α − β, which does not involve γ at all.
- Comparing the two changes from the opposite corner gives the same quantity: hospital change starting from W (W → XX) costs α + γ, and unit change starting from X (X → XX) costs β + γ. Their difference is again α − β.

D is therefore **invariant** to the reference corner and is identified whether or not additivity holds. Additivity is needed only to call α (or β) "the" hospital (unit) effect independent of the other factor. D is never α alone.

The following statements are therefore incorrect or misleading:
- "D can be read as 'how much more a hospital change costs than a unit change' only under … additivity" (Methods).
- "Additivity fails … so its D is a contrast of main effects that depends on the reference arrangement" (Results, Additivity).
- The corresponding sentence in the Discussion.

The quantity that actually is a difference-in-differences in this 2 × 2 is the interaction I: (XX − X) − (W − L). D is a difference of two simple effects that share a reference, which collapses to a single paired difference W − X. Calling D "a difference-in-differences contrast" will lead readers to expect parallel-trends-type assumptions that do not apply.

The interaction also has a substantive reading that the paper misses. The positive I for LR (0.046) means sub-additivity: losing both hospital and unit costs less than the sum of the two losses. That is what one expects if transport loss is a concave, saturating function of total shift size. It therefore supports the shift-magnitude explanation the paper cannot rule out, rather than a separate "hospital component".

Finally, I is driven by two MICU targets (+0.103 and +0.122), against −0.047 and +0.005 in the SICU targets. It is a descriptive analysis added after review, with no multiplicity control and a lower bound of 0.004. "Hospital and unit effects were not additive" (abstract) is stronger than this supports.

*What would resolve this:*
- Rewrite "Design and estimand":
  - D is a paired contrast of two simple effects, invariant to the reference corner.
  - The identifying concern for a "hospital-specific" reading is the comparability of the two shifts (and, causally, everything bundled in "site"), not additivity.
  - I is the 2 × 2 difference-in-differences, reported as a descriptive check on whether a single hospital effect exists.
- Correct the Results and Discussion sentences accordingly. Add the sub-additivity → saturation interpretation as one more reason why D cannot be separated from shift magnitude.
- Soften the abstract to "evidence of non-additivity for logistic regression (descriptive)".

---

### MINOR 4. With only four cells, D is the mean of heterogeneous contrasts from four source models

For LR, D(t) is 0.097 and 0.085 in the MICU targets and 0.044 and 0.026 in the SICU targets. With XX > X in both MICU targets, this points to a source × hospital-change pattern: the MICU-trained LR models transport poorly to the other hospital.

The statement that additive source-quality and target-difficulty effects cancel is correct, but non-additive source effects do not cancel. The test-patient bootstrap holds the four source models fixed. H19 covers training-sample noise, but not the choice of units.

*Resolve:* add one sentence in Methods or Limitations stating that D averages four cell-specific contrasts from four source models, that it is heterogeneous (give the range), and that inference conditions on these units as well as on the two hospitals.

### MINOR 5. P-value conventions

- `tail_p` floors at 1/B, and the study-wide analysis halves this to 0.00025. The standard (b + 1)/(B + 1) convention gives a one-sided 0.0005, which is more conservative.
- S12 says the "smallest attainable two-sided p is 0.0005". It is a floor: the smallest p attainable with one crossing is 0.001.

Verdicts would not change: 0.0005 × 41 = 0.0205.

*Resolve:* state the convention exactly in Methods and S12. Ideally, recompute with (b + 1)/(B + 1) and show that the verdicts are unchanged.

### MINOR 6. Rule (a) intervals understate uncertainty

The rule (a) thresholds were set on source test labels and held fixed across bootstrap replicates (S2 item 10). The H16 CIs therefore omit threshold-estimation error, and the LightGBM H16 result is one of the "confirmed" study-wide rows.

*Resolve:* re-estimate the threshold within each bootstrap replicate on the resampled source data. This is analysis only, on stored predictions. Alternatively, label H16 study-wide survival as conditional on fixed thresholds.

### MINOR 7. LR convergence and determinism

`fit_lr` uses lbfgs with `max_iter=300`. The thread-count note reports prediction differences of up to 0.011 between 2 and 4 BLAS threads. For a strictly convex L2 problem, differences that large suggest the solver stops before converging; this is not just floating-point noise. "Logistic regression is deterministic" holds only at a fixed thread count.

*Resolve:*
- Report whether `ConvergenceWarning`s occurred.
- Refit the four primary LR models with a larger `max_iter` or tighter `tol` and confirm that D is unchanged to 3 decimals.
- Qualify the determinism statement in Methods and S3.

### MINOR 8. Abstract wording: "confirmed in every hourly-sepsis sensitivity analysis"

The two LR operating-point analyses on the hourly sepsis task were not confirmed: H16-LR 0.006 [−0.044, 0.056], and H22-LR in the wrong direction. "Confirmed" here also means "within plan" for three of the analyses.

*Resolve:* say "in every AUROC sensitivity analysis (within plan; three did not survive study-wide correction)" and keep the qualifier next to it.

### MINOR 9. Rounding inconsistency

The mean W-source LightGBM AUROC is given as 0.789 in Results (Primary analysis; `v10_confirm.md` 0.7892) and as 0.790 in "Other secondary results" ("W source 0.790 to 0.766"). The latter appears to be computed from rounded per-cell values.

*Resolve:* use 0.789 throughout.

### MINOR 10. ICU-time confounding remains untested, and the test is cheap

Septic stays are truncated after onset, the label depends on onset timing, and ICU length of stay so far is a model feature. A hospital difference in truncation or onset-timing practice could produce D on its own. The paper lists this as a limitation, but the check needs only stored predictions.

*Resolve:* compute D within ICU-hour strata (for example hours 1–24, 25–48 and > 48), or with ICU-hour-matched negatives, on the E6 test predictions, and report it as descriptive.

### MINOR 11. The length-of-stay partition is defined by future, outcome-related information

The `los` partition uses whole-stay length (≥ 48 h), which is known only at discharge and is mechanically linked to septic truncation. Keeping it is honest, and I agree it should stay in the comparison. But "population change" is not a fair description of it, and the failed H8b comparison is partly driven by this construction.

*Resolve:* state in Results (Shift magnitude) that the partition uses post-baseline information tied to the label's construction. Report the largest within-hospital gap among baseline-defined partitions (route, 0.026) next to it, so readers can see both.

### MINOR 12. Repository artefact wording

`tables/global_holm.md` and the docstring of `scripts/global_holm.py` still describe the family as "pre-registered confirmatory tests", which contradicts the relabelling in the manuscript.

*Resolve:* update the header text. The values do not change.

### MINOR 13. Reproducibility of plan v12

S3 correctly states that plan v12 has not been re-run from a fresh clone. Given MAJOR 1, the H19 re-run should be the case added to `repro_check.sh`.

*Resolve:* record a fresh-clone run of `analyze_v12.py --phase confirm`, which is analysis only, plus one E17 retrain at two threads.

---

## Items from round 2 that I consider adequately handled

- Relabelling of plan status.
- Disclosure of test-split reuse and analytic flexibility.
- The length-of-stay failure placed in the headline.
- The H3 estimator deviation (disclosed).
- The H8 "no interpretable test" wording.
- The label-free operating point.
- The study-wide Holm recomputed both one- and two-sided.

The remaining items not done are acceptable as stated limitations for a case study: LightGBM training variability, LR dose–response, and threshold re-estimation (but see MINOR 6).

## Fatal concerns

None for the paper as now framed. The inability to separate a hospital effect from shift magnitude would be fatal for any causal or "site-attributable" claim. The manuscript no longer makes such a claim, and MAJOR 3 strengthens rather than weakens that framing.
