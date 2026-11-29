# Hospital change versus within-hospital population change in sepsis early-warning models: a crossed hospital × ICU-unit case study of two hospital systems on open PhysioNet data

**Article type:** Research

**Authors:** [PLACEHOLDER: to be completed by the human authors]

---

## Abstract

**Background.** Sepsis early-warning models often lose discrimination at a new hospital. Whether this reflects different patients or the hospital itself (how it measures, documents and labels) is rarely examined; case-mix methods fail when hospitals are almost perfectly distinguishable.

**Methods.** In open PhysioNet 2019 data from two US hospital systems, each with a medical and a surgical ICU, we crossed hospital with ICU unit. For each unit we compared the hourly discrimination (AUROC) of models trained in the other unit of the same hospital and in the same unit of the other hospital; the difference is the extra loss of a hospital change over a unit change. We studied logistic regression and gradient boosting (LightGBM). The primary test was specified before the held-out test data were used. Secondary analyses were specified afterwards and reused the same test patients.

**Results.** The result depended on model class. Logistic-regression models from the other hospital lost 0.063 (95% CI 0.031 to 0.098) more AUROC than models from the other unit. This excess was confirmed in every hourly-sepsis sensitivity analysis, but halved with a flexible additive model (0.032) and lost study-wide significance once training-data uncertainty was included. For LightGBM (local AUROC about 0.83; other unit 0.79; other hospital 0.76) the excess was 0.026 (0.005 to 0.049). It did not survive study-wide correction or restriction to pre-onset hours. Neither model showed a confirmed excess on a static sepsis task. Hospital and unit effects were not additive for logistic regression. A within-hospital length-of-stay split cost more than the hospital change, and hospital changes were larger data shifts than any within-hospital change, so the excess cannot be separated from shift size. Bedside consequences depended on the threshold rule. Fixes without outcome labels did not improve cross-hospital AUROC; label-free estimates usually missed transported AUROC by more than 0.03.

**Conclusions.** In this two-hospital case study, a hospital change cost more discrimination than ICU-unit, age-band and admission-route changes within a hospital: clearly for logistic regression, weakly for LightGBM. Good transfer between a hospital's own ICUs does not show that a model will transfer to another hospital. Local labelled evaluation remains necessary.

**Keywords:** sepsis; early warning; external validation; transportability; dataset shift; calibration; machine learning; PhysioNet

---

> **Key messages**
>
> - A sepsis early-warning model that transfers well between the ICUs of its own hospital can still lose more discrimination at another hospital. In two US hospital systems, the extra loss was about 0.06 AUROC for logistic regression and about 0.03 for gradient boosting; the gradient-boosting result was not robust.
> - What the loss looks like at the bedside depends on the model and on how the alert threshold is carried over. Imported logistic-regression models over-predicted risk and fired more alerts. Imported gradient-boosting models lost sensitivity or positive predictive value.
> - Neither data fixes that use no outcome labels nor label-free performance estimates replaced evaluation on local labelled data.
> - The design cannot tell whether the extra loss is caused by the hospital itself or by the larger size of the data shift between hospitals.

> **Glossary**
>
> - **Cell:** one ICU unit type (medical, MICU; surgical, SICU) in one hospital system.
> - **Site:** a hospital system as represented in the data. This bundles patients, practice, record system and data extraction.
> - **Transport gap:** AUROC of the target's own (local) model minus AUROC of a model trained elsewhere.
> - **W / X / XX source:** same hospital, other unit (W); other hospital, same unit (X); other hospital, other unit (XX).
> - **Site excess D:** AUROC(W source) − AUROC(X source) in a target cell, averaged over the four target cells.
> - **Unlabelled fixes:** data changes made without outcome labels (encoding repair, removal of measurement-process features, per-hospital normalisation).

---

## Background

Sepsis prediction models often perform worse outside the hospital that developed them. Examples include a widely implemented proprietary sepsis model, whose external validation showed lower discrimination than reported by its developer [1], and deep-learning sepsis models evaluated across international ICU databases [2,3]. In the PhysioNet 2019 sepsis challenge, performance was lower on a hidden third hospital system [4]. On the open challenge data, an XGBoost model fell from 0.725 to 0.608 AUROC when moved from hospital system A to B (preprint) [5]. Similar drops are reported for other ICU models across databases [6,7].

A clinician considering an imported model wants to know whether such a loss arises because the patients differ, or because of the hospital itself: how it charts, which tests it orders and when, and how its labels arise. Clinical prediction research separates case-mix effects from other causes of poor external performance with case-mix-corrected benchmarks [8], relatedness frameworks [9], case-mix-adjusted discrimination [10,11] and propensity-standardised c-statistics [12]. Machine-learning methods decompose performance changes into shifts in the predictors and in the outcome model [13–15]. Others have tried to explain heterogeneity across hospitals by internal–external validation [16] or by asking which variable shifts drive the loss of generalisability [17]. All of these methods need covariate overlap between hospitals. On PhysioNet 2019, a preprint reported that the hospital system can be identified almost perfectly from observation indicators alone [5], echoing earlier evidence that the source hospital is identifiable from clinical data [18]. We replicate this on the unit-annotated subset (domain AUC ≥ 0.9993). Without overlap, decomposition has no support.

The structure of the data offers another route. Both hospitals record whether a stay is in a medical (MICU) or surgical ICU (SICU). Moving a model between units *within* a hospital changes the patients while the record system and practice environment stay the same. Moving it between hospitals *within* a unit type changes the hospital. Futoma et al. used a partial (three-cell) hospital × care-setting layout and found that measurement indicators transfer within but not across hospitals [19]. Other work has reported within- and between-hospital shifts side by side without crossing them (preprint) [20], or has compared transport within one health system with transport to an external database [21]. Gong et al. studied a change of record system within one hospital [22]. To our knowledge, no study has crossed hospital with ICU unit in a complete factorial and estimated the contrast. We used this design to ask how much more discrimination a hospital change costs than a within-hospital population change. We also asked whether unlabelled remedies recover the loss, and whether a receiving hospital can estimate it without labels.

---

## Methods

### Data sources and cohorts

**Hourly sepsis early warning (primary task).** We used the PhysioNet/Computing in Cardiology Challenge 2019 data [4] from hospital systems A and B, identified in the challenge paper as Beth Israel Deaconess Medical Center (BIDMC) and Emory University Hospital. Data-collection years are not given in the released challenge files; see the source publication [4]. Stays were assigned to MICU or SICU from the challenge's unit indicators, and stays without a unit indicator were excluded: 9,522 of 20,336 stays in hospital A (992 of them septic) and 6,095 of 20,000 in hospital B (324 septic). The four cells contain 24,719 patients (characteristics, hourly missingness and septic counts in Supplementary Table S14). Within each hospital, patients were split 60/20/20 into training, validation and test sets, stratified by ever-septic status, and the split was pinned by checksum (Supplementary Section S3).

**Secondary tasks.** The *static sepsis task* follows the protocol of [5]: one prediction per stay at hour 12, with the label any positive SepsisLabel after hour 12. The *hypotension task* predicts mean arterial pressure < 65 mmHg in the next 6 hours at hours 6–42. Hypotension early warning has a clinical precedent in this journal [23]. The task used PhysioNet 2019 A and B and the PhysioNet/Computing in Cardiology Challenge 2012 data (site M), drawn from MIMIC-II. MIMIC-II was collected in BIDMC ICUs [24], and hospital A is BIDMC [4], so A–M is a same-institution shift across eras and extractions; only A–B and B–M are cross-institution pairs. Cohort details are in Table 1 and Supplementary Section S9.

**Table 1. Evaluation cohorts (test split).**

| Task | Cell | Test patients | Septic test patients | Hourly prevalence (test) |
|---|---|---|---|---|
| Hourly sepsis | A_MICU | 1,056 | 115 | 2.71% |
| Hourly sepsis | A_SICU | 1,088 | 48 | 1.16% |
| Hourly sepsis | B_MICU | 1,400 | 75 | 1.33% |
| Hourly sepsis | B_SICU | 1,384 | 85 | 1.52% |

| Task | Cell | Train / validation / test patients | Test positive rows / rows |
|---|---|---|---|
| Hypotension | A_MICU | 793 / 302 / 258 | 1,712 / 7,956 |
| Hypotension | A_SICU | 804 / 258 / 269 | 3,154 / 7,728 |
| Hypotension | B_MICU | 938 / 318 / 310 | 1,764 / 9,848 |
| Hypotension | B_SICU | 1,063 / 349 / 322 | 1,716 / 10,804 |
| Hypotension | M_MICU | 2,496 / 833 / 833 | 6,178 / 25,235 |
| Hypotension | M_SICU | 2,037 / 680 / 680 | 3,614 / 22,057 |

### Outcome and intended use

The challenge's SepsisLabel was used as provided [4]. For septic patients, the challenge defines a clinical onset time from Sepsis-3 criteria (suspected infection with an acute increase in SOFA score) and sets the hourly label to 1 from 6 hours before onset onward. Septic stays are truncated after onset in the released data. The primary endpoint, hour-level AUROC over all patient-hours, therefore includes labelled hours after onset as well as the six-hour early-warning window. A sensitivity analysis removed each septic patient's hours after the sixth positive hour, keeping only the pre-onset window. The models predict hourly, in the ICU, whether a patient is within the labelled sepsis window. They are research instruments for studying transport and are not proposed for clinical deployment.

### Features and models

For each patient-hour, features used only data available up to that hour:
- the last observed value of each variable;
- 6-hour rolling summaries for seven vital signs;
- two measurement-process features per variable (hours since last observation, number of observations in 24 hours);
- context (age, sex, ICU length of stay so far, time from hospital to ICU admission).

This gave 134 features.

**LightGBM** (learning rate 0.05, minimum child samples 100, feature and bagging fraction 0.8, L2 penalty 1.0) chose the number of leaves from {15, 63, 255}, with early stopping on the source cell's validation split. It handled missing values natively.

**L2-penalised logistic regression** chose C from {0.01, 0.1, 1.0}. Before fitting, values were clipped at the source's 0.5th/99.5th percentiles, missing values were median-imputed with missingness indicators, and features were standardised, all fitted on source training rows.

No class reweighting or resampling was used; the low prevalence is reflected only in the reporting (AUROC, AUPRC in Supplementary Table S14). Models were tuned only on source-cell validation data.

### Design and estimand

For target cell t, the transport gap from source s is AUROC_t(local) − AUROC_t(s) (Figure 1). Write the AUROC of a source as

AUROC_t(s) = L_t − α·[other hospital] − β·[other unit] − γ·[both]

where L_t is the AUROC of the local model. Then gap_W = β, gap_X = α and gap_XX = α + β + γ. The site excess D(t) = gap_X − gap_W = AUROC_t(W) − AUROC_t(X) = α − β. This is a difference-in-differences contrast: the loss from changing hospital minus the loss from changing unit, both measured against the same local reference. The local model cancels. D is the mean of D(t) over the four target cells. Because each source cell serves as the W source for one target and the X source for another, additive source-quality and target-difficulty effects also cancel.

D can be read as "how much more a hospital change costs than a unit change" only under two conditions:
- **Additivity:** γ = 0, so that the hospital effect does not depend on whether the unit also changes.
- **Comparable shift sizes:** the unit change is a population shift of comparable size to the hospital change.

We report the interaction I = AUROC_t(XX) − AUROC_t(X) − AUROC_t(W) + L_t = −γ to check the first condition. Domain-classifier AUC addresses the second. D is not a causal effect of the hospital.

**Figure 1.** Design. Each target cell (shaded) is evaluated with its local model and with models from the other unit of the same hospital (W), the same unit of the other hospital (X) and the other unit of the other hospital (XX). D(t) = AUROC_t(W) − AUROC_t(X), averaged over the four target cells. (figures/fig1_design.png)

### Analyses and their status

Table 2 lists all analyses. Their status differs:
- **Primary analysis.** The primary hypothesis (D > 0 for each model class), together with two tests in the same plan (unlabelled fixes; label-free estimation), was specified and its analysis code frozen before the test split was used. This analysis is prospectively specified.
- **Secondary analyses specified after the primary result was known (plans v3–v9).** These were other within-hospital controls (age band; admission route), size-matched training, a mechanism contrast, the static task, a dose–response control, the hypotension task and a few-label updating method.
- **Secondary analyses also specified after external review (plans v10–v12).** These were pre-onset censoring, operating metrics, logistic regression with encoding repairs, widened tuning grids, a training-patient bootstrap, a spline-additive logistic model, per-hospital quantile scaling and a fixed alert-rate operating point.

Each secondary plan was committed before its own jobs ran, and each analysis script was frozen after a validation run and before its test run (commits in Supplementary Table S2). However, all analyses reused the same test patients. Sensitivity analyses of the primary estimate are therefore not independent replications, and the choice of later analyses was informed by earlier results. The plans were not deposited in a public registry. Further method details (fixes, label-free estimators, dose–response partitions, hypotension design, updating method, plan v12 models) are in Supplementary Sections S6–S11 and S15.

**Operating points.** Two threshold rules were used, each fixed in the source cell and applied unchanged in the target:
- **(a) 80% hour-level sensitivity**, set on the source cell's own test labels (plan v10). This rule gives alert rates far above clinical practice.
- **(b) A 5% source alert rate**, set as the 95th percentile of the source model's predictions on its own evaluation split (label-free; plan v12).

Calibration (Brier score, calibration-in-the-large as mean predicted minus observed risk, calibration slope [25]) was descriptive.

### Statistical analysis

Inference used a paired patient-cluster bootstrap within each target cell (2000 resamples; 400 for patient-level AUROC), with LightGBM seeds averaged inside each replicate. P-values were 2·min(P(D* ≤ 0), P(D* ≥ 0)), with a floor of 0.0005. Holm correction was applied within each plan. A result was called confirmed if the Holm-adjusted p was < 0.05, the 95% CI excluded 0 and the estimate was in the hypothesised direction. As a post hoc sensitivity analysis, a single Holm correction was applied across all 41 tests of the study using one-sided p-values (Supplementary Table S12).

LightGBM used five seeds (100–104) per source cell. Logistic regression is deterministic, so its seeds are not replicates. The standard bootstrap ignores variability from the finite training sets. For logistic regression, one analysis (plan v12) refitted all source models on 50 bootstrap resamples of training patients in addition to resampling test patients. Between-hospital variance cannot be estimated with two hospitals, and all inference is conditional on them. The sample size was fixed by the open data.

### Use of artificial intelligence

The study was planned, coded, run and analysed, and this manuscript was drafted, by an autonomous AI research agent (Claude, Anthropic). It worked under a written protocol requiring version-controlled plans, frozen analysis code, a research log and an automated check that every number traces to a result file. The AI agent is not an author. The human authors must verify the data, code, results and every reference before submission. [PLACEHOLDER: human authors' verification statement, stating what each author checked.]

### Reporting and patient involvement

Reporting follows TRIPOD+AI (checklist in Supplementary Section S16). Patients and the public were not involved.

---

## Results

### Primary analysis

On the test split, models from the other hospital lost more AUROC than models from the other unit of the same hospital, for both model classes (Table 3).
- **Logistic regression:** D was 0.063 [0.031, 0.098] (Holm p = 0.0015), and the site gap was 2.21 times the unit gap.
- **LightGBM:** D was 0.026 [0.005, 0.049] (Holm p = 0.018), with a ratio of 1.59. In absolute terms, mean target AUROC was 0.834 for local LightGBM models, 0.789 for W sources and 0.763 for X sources.

D was positive in all four target cells for both models (Supplementary Table S5). Validation estimates were larger than test estimates (Supplementary Section S4).

**Table 3. Primary analysis: transport gaps on the hourly sepsis task (AUROC, local − transported; mean of four target cells; test split).**

| Model, level | Unit gap (W) [95% CI] | Site gap (X) [95% CI] | D = site − unit [95% CI] | p (bootstrap) | Site/unit ratio |
|---|---|---|---|---|---|
| LightGBM, hour | 0.045 [0.027, 0.061] | 0.071 [0.053, 0.090] | 0.026 [0.005, 0.049] | 0.0180 | 1.59 |
| LightGBM, patient | 0.048 [0.025, 0.072] | 0.087 [0.062, 0.110] | 0.039 [0.010, 0.067] | 0.0150 | 1.82 |
| LR, hour | 0.052 [0.027, 0.077] | 0.116 [0.087, 0.146] | 0.063 [0.031, 0.098] | 0.0005 | 2.21 |
| LR, patient | 0.053 [0.025, 0.079] | 0.101 [0.069, 0.132] | 0.048 [0.014, 0.081] | 0.0025 | 1.89 |

Hour level: 2000 cluster-bootstrap resamples, LightGBM seeds 100–104. Patient level: 400 resamples. LR, logistic regression.

**Additivity.** The hospital × unit interaction was 0.0458 [0.0043, 0.0861] for logistic regression and 0.0169 [−0.0060, 0.0412] for LightGBM. For logistic regression, losing both hospital and unit therefore cost less than the sum of the two separate losses. In both MICU targets, the XX source outperformed the X source (Supplementary Table S5). The additivity condition fails for logistic regression, so its D is a contrast of main effects that depends on the reference arrangement, not a separable hospital component.

### Secondary and sensitivity analyses

**Table 2. Analyses, status and results (test split).** Estimates are AUROC differences unless stated. P = primary (specified before the test split was used); S1 = secondary, specified after the primary result; S2 = secondary, specified after external review. Holm p values are within plan and study-wide (m = 41, one-sided, post hoc).

| Analysis | Status | Model | Estimate [95% CI] | Holm p, within plan | Holm p, study-wide | Verdict |
|---|---|---|---|---|---|---|
| Site excess, ICU-unit control | P | LightGBM | 0.026 [0.005, 0.049] | 0.018 | 0.207 | Confirmed within plan only |
| | | LR | 0.063 [0.031, 0.098] | 0.0015 | 0.0103 | Confirmed |
| Unlabelled fixes reduce D | P | LightGBM | share removed 0.85 [0.26, 3.13] | 0.010 | 0.125 | Passed as specified; an artefact (no cross-hospital gain) |
| Label-free estimates err > 0.03 in ≥ half of transfers | P | Both | share 0.77–1.00 | — | — | Supported |
| Age-band control | S1 | LightGBM | 0.058 [0.045, 0.072] | 0.0035 | 0.0103 | Confirmed (weak control) |
| | | LR | 0.091 [0.069, 0.113] | 0.0035 | 0.0103 | Confirmed (weak control) |
| Admission-route control | S1 | LightGBM | 0.023 [0.008, 0.038] | 0.0060 | 0.0290 | Confirmed |
| | | LR | 0.081 [0.056, 0.107] | 0.0035 | 0.0103 | Confirmed |
| Mechanism: all-feature minus vitals-only D | S1 | LightGBM | 0.018 [−0.001, 0.036] | 0.064 | 0.5605 | Not confirmed |
| Size-matched training (same test patients) | S1 | LightGBM | 0.023 [0.002, 0.045] | 0.064 | 0.336 | Not confirmed |
| | | LR | 0.062 [0.030, 0.095] | 0.0035 | 0.0103 | Confirmed |
| Static 12-hour task, unit and route controls | S1 | Both | 0.023 to 0.054 (4 tests) | ≥ 0.060 | ≥ 0.1800 | Not confirmed (0 of 4) |
| Dose–response residual above within-hospital line | S1 | LightGBM | −0.152 [−1.621, −0.051] | — | 1.000 | No interpretable test (extrapolation) |
| Dose–response, no extrapolation: site gap > largest within-hospital gap | S1 | LightGBM | 0.062 vs 0.198 | — | — | Failed |
| Site excess, hypotension, three databases | S1 | LightGBM | −0.0007 [−0.0034, 0.0020] | 0.59 | 1.000 | Not confirmed |
| | | LR | 0.0159 [0.0111, 0.0207] | 0.001 | 0.0103 | Confirmed |
| Restricted few-label update beats best baseline | S1 | LightGBM | sepsis −0.0122 [−0.0234, −0.0010]; hypotension −0.0065 [−0.0078, −0.0051] | 0.036; 0.001 (wrong direction) | 1.000 | Not supported (worse) |
| Pre-onset hours only (same predictions) | S2 | LightGBM | 0.0187 [−0.0053, 0.0421] | 0.248 | 0.930 | Not confirmed |
| | | LR | 0.0593 [0.0249, 0.0928] | 0.0030 | 0.0155 | Confirmed |
| Sensitivity, W − X, rule (a) | S2 | LightGBM | 0.0668 [0.0297, 0.1053] | 0.0020 | 0.0103 | Confirmed |
| | | LR | 0.0062 [−0.0444, 0.0564] | 0.803 | 1.000 | Not confirmed |
| Encoding repairs (same patients) | S2 | LR | 0.0626 [0.0290, 0.0965] | 0.0015 | 0.0103 | Confirmed |
| Widened, equal-size tuning grids (same patients) | S2 | LightGBM | 0.0373 [0.0168, 0.0604] | 0.0020 | 0.0155 | Confirmed |
| | | LR | 0.0440 [0.0131, 0.0766] | 0.0050 | 0.0700 | Confirmed within plan only |
| Training- and test-patient bootstrap | S2 | LR | 0.0565 [0.0183, 0.0983] | 0.040 | 0.2200 | Confirmed within plan only |
| Spline-additive logistic model | S2 | Spline LR | 0.0319 [0.0094, 0.0551] | 0.024 | 0.0810 | Confirmed within plan only |
| Per-hospital quantile-scaled features | S2 | LR | 0.0709 [0.0403, 0.1009] | 0.0025 | 0.0103 | Confirmed |
| Sensitivity, W − X, rule (b) | S2 | LightGBM | 0.0312 [−0.0022, 0.0642] | 0.068 | 0.612 | Not confirmed |
| | | LR | −0.0584 [−0.1007, −0.0154] | 0.030 (wrong direction) | 1.000 | Not supported |

Exploratory and descriptive analyses (hospital × unit interaction, hypotension by site pair, feature-group D, pooling, updating ablations, calibration and alert burden) are in the text and Supplement. Plan labels and the original hypothesis numbers are cross-referenced in Supplementary Table S2b. LR, logistic regression; W, other unit of the same hospital; X, same unit of the other hospital.

**Figure 2.** Site excess D (estimate and 95% bootstrap CI, test split) for every contrast, by model. For the age-band and route rows the within-hospital source is the other age band or admission route. The hypotension row compares the W source with the mean of two X sources. Filled markers: confirmed within plan; open markers: not confirmed. Labels in parentheses are the original hypothesis labels (Supplementary Table S2b). (figures/fig2_forest.png)

The two model classes behaved differently (Table 2; Figure 2).

**Logistic regression.** The excess was confirmed within plan in every sensitivity analysis on the hourly sepsis task:
- size matching;
- pre-onset hours only;
- encoding repairs;
- widened grids;
- the training-patient bootstrap;
- the spline-additive model;
- quantile scaling;
- the age-band and admission-route controls.

These analyses share the same test patients and are not replications. Three did not survive study-wide correction: widened grids (0.0700), the training-patient bootstrap (0.2200) and the spline-additive model (0.0810). Including training-data uncertainty widened the interval (0.0565 [0.0183, 0.0983]). Per-hospital quantile scaling did not reduce D (0.0709), but the flexible additive model halved it (0.0319), to a value close to LightGBM's. The elastic-net logistic model on the static task was not confirmed. Age band is a weak control, because a model lost almost nothing between age bands within a hospital (within-hospital gap 0.003 for logistic regression; 0.004 for LightGBM).

**LightGBM.** The primary excess did not survive study-wide correction (0.207). It was not confirmed with pre-onset hours only (0.0187 [−0.0053, 0.0421]) or with size matching. It was confirmed with widened grids (0.0373 [0.0168, 0.0604]), although the selected number of leaves sat at the new lower edge (4 leaves) in 12 of 20 fits. It was also confirmed with the route and age-band controls.

### Operating points and calibration

Under rule (a), 80% source sensitivity (Table 4), transported models fired 38.5–56.9 alerts per 100 patient-hours at a PPV of 0.023–0.033. This operating point is not clinically realistic. LightGBM models from the other hospital had lower sensitivity than models from the other unit (0.7342 vs 0.8009). Logistic-regression models from the other hospital kept their sensitivity but fired more alerts (56.9 vs 41.8 per 100 patient-hours) and over-predicted risk (calibration-in-the-large 0.0162 vs 0.0029).

Under rule (b), a 5% source alert rate, the picture changed:
- **LightGBM:** the sensitivity difference was not confirmed (0.3518 vs 0.3206), but PPV was lower for X sources (0.0815 vs 0.0997).
- **Logistic regression:** X sources had *higher* sensitivity (0.3361 vs 0.2777) because they fired about twice as many alerts in the target (11.1 vs 5.7 per 100 patient-hours), at lower PPV (0.0582 vs 0.0850).

The bedside consequence of a hospital change therefore depends on the threshold rule: lost sensitivity, alert inflation or lower PPV. Calibration slopes of transported models were below 1 for both W and X sources. For reference, local models had slopes of 0.62–1.11 (LightGBM, per cell and seed) and 0.52–0.85 (logistic regression).

**Table 4. Operating metrics and calibration of transported models on the hourly sepsis task (test split; mean of four target cells).**

| Threshold rule | Model | Metric | W source | X source | W − X [95% CI] |
|---|---|---|---|---|---|
| (a) 80% source sensitivity | LightGBM | Sensitivity | 0.8009 | 0.7342 | 0.0668 [0.0297, 0.1053] |
| | LightGBM | PPV | 0.0327 | 0.0332 | −0.0005 [−0.0023, 0.0015] |
| | LightGBM | Alerts per 100 patient-hours | 41.41 | 38.53 | 2.87 [1.99, 3.79] |
| | LR | Sensitivity | 0.7305 | 0.7243 | 0.0062 [−0.0444, 0.0564] |
| | LR | PPV | 0.0300 | 0.0229 | 0.0071 [0.0046, 0.0095] |
| | LR | Alerts per 100 patient-hours | 41.75 | 56.86 | −15.11 [−16.23, −13.92] |
| (b) 5% source alert rate | LightGBM | Sensitivity | 0.3518 | 0.3206 | 0.0312 [−0.0022, 0.0642] |
| | LightGBM | PPV | 0.0997 | 0.0815 | 0.0182 [0.0085, 0.0324] |
| | LightGBM | Alerts per 100 patient-hours | 6.10 | 6.28 | −0.18 [−0.72, 0.38] |
| | LR | Sensitivity | 0.2777 | 0.3361 | −0.0584 [−0.1007, −0.0154] |
| | LR | PPV | 0.0850 | 0.0582 | 0.0268 [0.0148, 0.0424] |
| | LR | Alerts per 100 patient-hours | 5.69 | 11.12 | −5.42 [−6.16, −4.71] |
| Calibration (no threshold) | LightGBM | Brier score | 0.0169 | 0.0172 | −0.0003 [−0.0010, 0.0003] |
| | LightGBM | Calibration-in-the-large | 0.0046 | 0.0031 | 0.0016 [0.0000, 0.0030] |
| | LightGBM | Calibration slope (point) | 0.816 | 0.713 | 0.103 |
| | LR | Brier score | 0.0176 | 0.0226 | −0.0051 [−0.0076, −0.0031] |
| | LR | Calibration-in-the-large | 0.0029 | 0.0162 | −0.0133 [−0.0165, −0.0105] |
| | LR | Calibration slope (point) | 0.603 | 0.408 | 0.195 |

Only sensitivity was tested. Rule (a) thresholds were set on source test labels. No confidence intervals are available for calibration slopes. LR, logistic regression; PPV, positive predictive value.

### Shift magnitude

The dose–response control did not give an interpretable test. Within-hospital partitions produced shifts with domain AUC 0.49–0.97, whereas every cross-hospital pair had domain AUC ≥ 0.9993. The primary residual (−0.152 [−1.621, −0.051]) therefore reflects linear extrapolation across the gap between these ranges. The pre-specified no-extrapolation comparison failed: splitting patients by length of stay (≥ 48 hours vs shorter) within a hospital produced a mean gap of 0.198, larger than the mean site gap (0.062). This partition alters the timing structure of the sepsis label, but it was pre-specified and we do not exclude it. The other within-hospital partitions produced smaller gaps than the hospital change (Supplementary Table S8b). The analysis was run for LightGBM only and has further defects (Supplementary Section S8).

### Other secondary results

- **Unlabelled fixes.** These did not make models transfer better. Mean AUROC of X sources was unchanged (0.763 without fixes, 0.762 with all three). D shrank only because AUROC within the developing hospital fell (W source 0.790 to 0.766).
- **Label-free estimation.** Every label-free estimator missed transported AUROC by more than 0.03 in 77–100% of cases. With 400 labelled local patients, local AUROC was within ±0.03 of an independent half-sample in 41% (LightGBM) and 37% (logistic regression) of draws.
- **Mechanism contrast.** Not confirmed (0.018 [−0.001, 0.036]). Descriptively, a process-features-only model had the largest excess (0.046 [0.022, 0.070]), in line with [19].
- **Hypotension task.** LightGBM showed almost no transport loss (mean gaps W 0.0053, X 0.0045). The logistic-regression excess came from the cross-institution pairs A–B (0.0127) and B–M (0.0296), not from the same-institution pair A–M (0.0055 [−0.0008, 0.0116]).
- **Updating.** The restricted few-label update was worse than pooled retraining for sepsis (pooled 0.7624 vs 0.7503 at 100 local patients) and worse than the unchanged model for hypotension.

Details are in Supplementary Sections S6–S10.

---

## Discussion

### Principal findings

In two US hospital systems, models for hourly sepsis early warning lost more discrimination when moved to the other hospital than when moved to another ICU unit, age band or admission route within their own hospital. A length-of-stay split within each hospital cost more than the hospital change. The size and robustness of the excess depended on the model:
- **Logistic regression:** about 0.06 AUROC. It was confirmed within plan in all hourly-sepsis sensitivity analyses, but these re-analyse the same patients. It failed study-wide correction once training-data uncertainty was included or a flexible additive model was used.
- **LightGBM:** about 0.03 AUROC, and fragile.

Neither model showed a confirmed excess on the static task. Unlabelled fixes did not recover the loss, and label-free methods did not reveal it.

### What D can and cannot show

D is a difference-in-differences contrast. It measures a "hospital component" only if hospital and unit effects are additive and the two changes are shifts of comparable size. Neither condition holds here:
- **Additivity fails.** It fails for logistic regression (interaction 0.0458 [0.0043, 0.0861]).
- **Shift sizes are not comparable.** The hospital change is a far larger data shift than any within-hospital change.

The dose–response control meant to address shift size could not do so. D therefore cannot be separated from shift magnitude.

The model dependence suggests that part of the logistic-regression excess reflects how a linear model extrapolates under covariate shift:
- **Model flexibility matters.** The excess halved with spline-additive terms (0.0319), to near the LightGBM value.
- **Transported linear models were badly calibrated** (calibration-in-the-large 0.0162 vs 0.0029).
- **Scale alone is not the explanation.** Rescaling each feature within each hospital did not reduce D (0.0709).

A credible matched-magnitude test would need a within-hospital change as large as the hospital change, such as a change of record system [22], or many hospitals with unit labels. These are available only in credentialed databases that we could not access.

### Comparison with prior work

The closest same-data study, a preprint [5], already reported several elements we use. On PhysioNet 2019 A and B, it reported near-perfect identification of the hospital system from observation indicators, a frozen source threshold set at 80% sensitivity (our rule (a)), external calibration slopes after transfer and an indicator-removal ablation that barely changed external AUROC. Our findings agree on all four: hospitals were separable at domain AUC ≥ 0.9993, operating metrics deteriorated in the same way, transported calibration slopes were below 1, and removing process features did not help cross-hospital AUROC. The new element relative to [5] is the within-hospital ICU-unit contrast and its extensions. Our process-feature result also agrees descriptively with Futoma et al. [19] and with arguments that site-specific practice imprints clinical data [26,27], although our formal mechanism test was not confirmed.

The negative secondary results replicate known findings:
- **Unlabelled adaptation.** Unlabelled domain generalisation and adaptation mostly fail under clinical shift [28–30], although removing measurement counts reduced a cross-database drop in one study (preprint) [31].
- **Label-free estimation.** Label-free estimators need overlap [32–34], so their failure at domain AUC near 1 is expected.
- **Updating.** Pooling a few local patients with source data, rather than restricted updating, replicates earlier work on transfer learning across hospitals [35], site-specific customisation [36], multi-site sepsis prediction [2] and updating methods [37–39], and agrees with comparisons of local updating strategies for sepsis models [3,40].

### Clinical implications

The recommendation to evaluate an imported model locally is not new. It is already standard guidance [1,25]. What these data add is narrower. Good transfer between the ICUs of a developing hospital does not show that a model will transfer to another hospital: a model that loses about 0.05 AUROC across units can lose 0.07–0.12 at another hospital (Table 3). How the loss appears also depends on the threshold rule. With an imported fixed alert rate, logistic-regression models doubled the alert load. With an imported sensitivity target, gradient-boosting models lost sensitivity. Local checks should therefore cover calibration and alert rates at the intended threshold, not AUROC alone.

### Limitations

- **Two hospital systems, one primary task.** This is a case study. Between-hospital variance cannot be estimated, and the hidden third challenge hospital is not openly available. Site M is not independent of hospital A, and patient overlap between them cannot be excluded.
- **Credentialed databases not used.** Multi-hospital databases with unit labels (for example eICU-CRD) require credentialing that was not completed for this study.
- **Analytic flexibility.** Twelve plan versions were written within about five days, and the later ones were written after seeing results or review comments. All secondary analyses reused the test split. Study-wide correction addresses the number of tests but not the adaptive choice of tests.
- **Uncertainty.** Training-data variability was propagated only for logistic regression in one analysis. LightGBM seeds vary only subsampling.
- **Shift magnitude and additivity.** These are discussed above.
- **Tuning grids.** LightGBM's widened-grid optimum often sat at the grid edge.
- **Route control.** The admission-route variable is also a model feature.
- **ICU time.** We did not stratify AUROC by ICU day or remove the ICU length-of-stay feature, so differences in onset timing could contribute to D.
- **Outcome label.** The challenge label depends on local practice, the data-collection years are not given in the released files, and the primary AUROC includes post-onset hours. LightGBM's excess did not survive pre-onset censoring.
- **Operating points.** Rule (a) implies an unrealistic alert burden, and its thresholds were set on source test labels.
- **Selective exclusion.** About one in ten excluded stays in hospital A was septic, more than among analysed A patients overall (Supplementary Table S14). In hospital B the proportions were similar. No sensitivity analysis with imputed units was run.
- **Model coverage.** Only two model classes, plus a spline-additive variant, were studied. No deep sequence models and no subgroup (fairness) analyses were included.

---

## Conclusions

In this two-hospital case study on open data, moving an hourly sepsis early-warning model to another hospital cost more discrimination than moving it to another ICU unit, age band or admission route within its hospital. The excess was clear for logistic regression and weak for gradient boosting, and it was not additive across hospital and unit. Whether it reflects the hospital itself or the larger size of between-hospital data shift cannot be determined from these data. Transfer within a hospital is not a proxy for transfer to another hospital, and the bedside consequences depend on how thresholds are carried over. Imported models need local labelled evaluation, including calibration and alert rates at the intended threshold.

---

## Declarations

**Ethics approval and consent to participate.** The study used only de-identified, openly available data from PhysioNet, under the PhysioNet data terms. Data collection and de-identification were carried out by the contributing institutions and challenge organisers, as described in the source publications [4,24]. [PLACEHOLDER for the human authors: local institutional determination.]

**Consent for publication.** Not applicable.

**Availability of data and materials.** The PhysioNet/Computing in Cardiology Challenge 2019 data are available from PhysioNet under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). The PhysioNet/Computing in Cardiology Challenge 2012 data are available from PhysioNet; licence to be verified by the authors. Download commands are given in the repository README.

**Code availability.** All code, configuration files, pinned splits, analysis plans (v1–v12), frozen analysis scripts, result files and prediction files are in the project repository, with a fresh-clone reproduction script. Repository URL and archive DOI: [PLACEHOLDER: to be completed by the authors].

**Competing interests.** [PLACEHOLDER: to be completed by the authors.]

**Funding.** [PLACEHOLDER: to be completed by the authors.]

**Authors' contributions.** [PLACEHOLDER: to be completed by the authors. The AI research agent that performed the work is not an author.]

**Acknowledgements.** [PLACEHOLDER: to be completed by the authors.]

---

## References

References were generated from Crossref and arXiv metadata for each identifier. Preprints are marked. References 41, 42, 43, 44, 45 are cited in the Supplementary material only.

1. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. JAMA Intern Med. 2021;181(8):1065-1070. doi:10.1001/jamainternmed.2021.2626
2. Moor M, Bennett N, Plečko D, et al. Predicting sepsis using deep learning across international sites: a retrospective development and validation study. eClinicalMedicine. 2023;62:102124. doi:10.1016/j.eclinm.2023.102124
3. Tranchellini F, Farag Y, Jutzeler C, et al. Evaluating deep learning sepsis prediction models in ICUs under distribution shift: a multi-centre retrospective cohort study. npj Digit. Med. 2026;9(1):306. doi:10.1038/s41746-026-02364-4
4. Reyna MA, Josef CS, Jeter R, et al. Early Prediction of Sepsis From Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019. Critical Care Medicine. 2020;48(2):210-217. doi:10.1097/ccm.0000000000004145
5. Aaron SA, Abir SH, Newaz A, et al. When Missingness Identifies the Hospital: Bidirectional External Validation of Prediction and Explanation Transport in Sepsis AI. Preprints.org [preprint]. 2026. doi:10.20944/preprints202610.1449.v1
6. Allyn J, Oliver M, Cerveau R, et al. Multi-source data integration through pooling and transfer learning improves generalizability and specialization of deep learning models for ICU mortality and length of stay prediction: a four-database external validation study. Crit Care. 2026;30(1):364. doi:10.1186/s13054-026-06034-5
7. Rockenschaub P, Hilbert A, Kossen T, et al. The Impact of Multi-Institution Datasets on the Generalizability of Machine Learning Prediction Models in the ICU. Critical Care Medicine. 2024;52(11):1710-1721. doi:10.1097/ccm.0000000000006359
8. Vergouwe Y, Moons KGM, Steyerberg EW. External Validity of Risk Models: Use of Benchmark Values to Disentangle a Case-Mix Effect From Incorrect Coefficients. American Journal of Epidemiology. 2010;172(8):971-980. doi:10.1093/aje/kwq223
9. Debray TPA, Vergouwe Y, Koffijberg H, et al. A new framework to enhance the interpretation of external validation studies of clinical prediction models. Journal of Clinical Epidemiology. 2015;68(3):279-289. doi:10.1016/j.jclinepi.2014.06.018
10. Nieboer D, van der Ploeg T, Steyerberg EW. Assessing Discriminative Performance at External Validation of Clinical Prediction Models. PLoS ONE. 2016;11(2):e0148820. doi:10.1371/journal.pone.0148820
11. Pfeiffer RM, Chen Y, Gail MH, et al. Accommodating population differences when validating risk prediction models. Statistics in Medicine. 2022;41(24):4756-4780. doi:10.1002/sim.9447
12. de Jong VMT, Hoogland J, Moons KGM, et al. Propensity-based standardization to enhance the validation and interpretation of prediction model discrimination for a target population. Statistics in Medicine. 2023;42(19):3508-3528. doi:10.1002/sim.9817
13. Cai T, Namkoong H, Yadlowsky S. Diagnosing Model Performance Under Distribution Shift. Operations Research. 2026;74(2):898-916. doi:10.1287/opre.2023.0217
14. Zhang H, Singh H, Ghassemi M, et al. "Why did the Model Fail?": Attributing Model Performance Changes to Distribution Shifts. arXiv [preprint]. 2022. arXiv:2210.10769
15. Feng J, Singh H, Xia F, et al. A hierarchical decomposition for explaining ML performance discrepancies. arXiv [preprint]. 2024. arXiv:2402.14254
16. Austin PC, van Klaveren D, Vergouwe Y, et al. Geographic and temporal validity of prediction models: different approaches were useful to examine model performance. Journal of Clinical Epidemiology. 2016;79:76-85. doi:10.1016/j.jclinepi.2016.05.007
17. Singh H, Mhasawade V, Chunara R. Generalizability challenges of mortality risk prediction models: A retrospective analysis on a multi-center database. PLOS Digit Health. 2022;1(4):e0000023. doi:10.1371/journal.pdig.0000023
18. Zech JR, Badgeley MA, Liu M, et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study. PLoS Med. 2018;15(11):e1002683. doi:10.1371/journal.pmed.1002683
19. Futoma J, Simons M, Doshi-Velez F, et al. Generalization in Clinical Prediction Models: The Blessing and Curse of Measurement Indicator Variables. Critical Care Explorations. 2021;3(7):e0453. doi:10.1097/cce.0000000000000453
20. You L, Ou D, Shi H, et al. Missingness-Aware Conformal Prediction Under Cross-Hospital Distribution Shift. arXiv [preprint]. 2026. arXiv:2609.30781
21. Eickelberg G, Sanchez-Pinto LN, Kline AS, et al. Transportability of bacterial infection prediction models for critically ill patients. Journal of the American Medical Informatics Association. 2023;31(1):98-108. doi:10.1093/jamia/ocad174
22. Gong JJ, Naumann T, Szolovits P, et al. Predicting Clinical Outcomes Across Changing Electronic Health Record Systems. Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. 2017:1497-1505. doi:10.1145/3097983.3098064
23. Chiang DH, Jiang Z, Tian C, et al. Development and validation of a dynamic early warning system with time-varying machine learning models for predicting hemodynamic instability in critical care: a multicohort study. Crit Care. 2025;29(1):318. doi:10.1186/s13054-025-05553-x
24. Saeed M, Villarroel M, Reisner AT, et al. Multiparameter Intelligent Monitoring in Intensive Care II: A public-access intensive care unit database*. Critical Care Medicine. 2011;39(5):952-960. doi:10.1097/CCM.0b013e31820a92c6
25. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17(1):230. doi:10.1186/s12916-019-1466-7
26. Lasko TA, Strobl EV, Stead WW. Why do probabilistic clinical models fail to transport between sites. npj Digit. Med. 2024;7(1):53. doi:10.1038/s41746-024-01037-4
27. Agniel D, Kohane IS, Weber GM. Biases in electronic health record data due to processes within the healthcare system: retrospective observational study. BMJ. 2018:k1479. doi:10.1136/bmj.k1479
28. Guo LL, Pfohl SR, Fries J, et al. Evaluation of domain generalization and adaptation on improving model robustness to temporal dataset shift in clinical medicine. Sci Rep. 2022;12(1):2726. doi:10.1038/s41598-022-06484-1
29. Zhang H, Dullerud N, Seyyed-Kalantari L, et al. An empirical framework for domain generalization in clinical settings. Proceedings of the Conference on Health, Inference, and Learning. 2021:279-290. doi:10.1145/3450439.3451878
30. Londschien M, Burger M, Rätsch G, et al. Domain generalization and adaptation in intensive care with anchor regression. RSS: Data Science and Artificial Intelligence. 2026;2(1):udag001. doi:10.1093/rssdat/udag001
31. Yamamoto R, Wu F, Sprehe LK, et al. Observation-process features are associated with larger domain shift in sepsis mortality prediction: a cross-database evaluation using MIMIC-IV and eICU-CRD. medRxiv [preprint]. 2026. doi:10.64898/2026.04.05.26350209
32. Garg S, Balakrishnan S, Lipton ZC, et al. Leveraging Unlabeled Data to Predict Out-of-Distribution Performance. arXiv [preprint]. 2022. arXiv:2201.04234
33. Flühmann T, Bissoto A, Hoang T, et al. Label-free estimation of clinically relevant performance metrics under distribution shifts. arXiv [preprint]. 2025. arXiv:2507.22776
34. El-Hay T, Reps JM, Yanover C. Extensive benchmarking of a method that estimates external model performance from limited statistical characteristics. npj Digit. Med. 2025;8(1):59. doi:10.1038/s41746-024-01414-z
35. Wiens J, Guttag J, Horvitz E. A study in transfer learning: leveraging data from multiple hospitals to enhance hospital-specific predictions. Journal of the American Medical Informatics Association. 2014;21(4):699-706. doi:10.1136/amiajnl-2013-002162
36. Yang J, Soltan AAS, Clifton DA. Machine learning generalizability across healthcare settings: insights from multi-site COVID-19 screening. npj Digit. Med. 2022;5(1):69. doi:10.1038/s41746-022-00614-9
37. Janssen KJM, Moons KGM, Kalkman CJ, et al. Updating methods improved the performance of a clinical prediction model in new patients. Journal of Clinical Epidemiology. 2008;61(1):76-86. doi:10.1016/j.jclinepi.2007.04.018
38. Su TL, Jaki T, Hickey GL, et al. A review of statistical updating methods for clinical prediction models. Stat Methods Med Res. 2018;27(1):185-197. doi:10.1177/0962280215626466
39. Binuya MAE, Engelhardt EG, Schats W, et al. Methodological guidance for the evaluation and updating of clinical prediction models: a systematic review. BMC Med Res Methodol. 2022;22(1):316. doi:10.1186/s12874-022-01801-8
40. Chen Q, Li R, Lin C, et al. Transferability and interpretability of the sepsis prediction models in the intensive care unit. BMC Med Inform Decis Mak. 2022;22(1):343. doi:10.1186/s12911-022-02090-3
41. Kim C, Lee J, Lee K, et al. Domain Generalization under Sampling Pattern Shifts in Irregular Time Series. arXiv [preprint]. 2026. arXiv:2609.33279
42. Rockenschaub P, Xian Z, Zamanian A, et al. Robust prediction under missingness shifts. arXiv [preprint]. 2024. arXiv:2406.16484
43. Zhou H, Balakrishnan S, Lipton ZC. Domain Adaptation under Missingness Shift. arXiv [preprint]. 2022. arXiv:2211.02093
44. Sisk R, Sperrin M, Peek N, et al. Imputation and missing indicators for handling missing data in the development and deployment of clinical prediction models: A simulation study. Stat Methods Med Res. 2023;32(8):1461-1477. doi:10.1177/09622802231165001
45. Jeanselme V, Martin G, Sperrin M, et al. Prediction of Survival Outcomes under Clinical Presence Shift: A Joint Neural Network Architecture. arXiv [preprint]. 2025. arXiv:2508.05472
