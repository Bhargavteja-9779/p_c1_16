# Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study

**Article type:** Research

**Authors:** P. N. Bhargav Teja¹ and Ragavan K¹\*

¹ School of Computer Science and Engineering, Vellore Institute of Technology, Vellore 632014, Tamil Nadu, India

\* Corresponding author: Ragavan K, School of Computer Science and Engineering, Vellore Institute of Technology, Vellore 632014, Tamil Nadu, India. E-mail: ragavan.k@vit.ac.in

**Author e-mail addresses:** P. N. Bhargav Teja: bhargavteja.pn2023@vitstudent.ac.in; Ragavan K: ragavan.k@vit.ac.in

---

## Abstract

**Background.** Sepsis early-warning models often lose discrimination at a new hospital. It is rarely examined whether this reflects different patients or the hospital itself (how it measures, documents and labels), and case-mix methods fail when hospitals are almost perfectly distinguishable.

**Methods.** In open PhysioNet 2019 data from two US hospital systems, each with a medical and a surgical ICU, we crossed hospital with ICU unit. For each unit we compared the hourly discrimination (AUROC) of models trained in the other unit of the same hospital and in the same unit of the other hospital. Their difference is the extra loss of a hospital change over a unit change. We studied logistic regression and gradient boosting (LightGBM). Only the primary analysis plan was specified before the held-out test data were used. Later analyses reused the same test patients.

**Results.** For logistic regression (local AUROC 0.76–0.81; other unit 0.74; other hospital 0.67), the extra loss was 0.063 (95% CI 0.031 to 0.098). It depended on specification: with a wider tuning grid it was 0.044, and with a flexible additive model 0.032. Neither of these survived study-wide multiplicity correction. For LightGBM (local about 0.83; other unit 0.79; other hospital 0.76), the extra loss was 0.026 (0.005 to 0.049). It did not survive study-wide correction or restriction to pre-onset hours. A static sepsis task showed no significant excess. A descriptive interaction suggested sub-additive losses for logistic regression. For LightGBM, a within-hospital length-of-stay split cost more than the hospital change (0.198 vs 0.062). Every hospital change was a larger data shift than any within-hospital change. Bedside consequences depended on the threshold rule. Unlabelled data fixes and label-free performance estimates did not help.

**Conclusions.** In this two-hospital case study, a hospital change cost more discrimination than ICU-unit and admission-route changes within a hospital, but less than a length-of-stay split (LightGBM). The excess was specification-dependent for logistic regression and not robust for LightGBM, and it cannot be separated from the larger size of between-hospital data shift. Within-hospital transfer results did not predict cross-hospital loss. Imported models need local labelled evaluation.

**Keywords:** sepsis; early warning; external validation; transportability; dataset shift; calibration; machine learning; PhysioNet

---

> **Key messages**
>
> - In two US hospital systems, how well a sepsis early-warning model transferred between intensive care units (ICUs) of its own hospital did not predict how much it lost at the other hospital. Depending on which within-hospital split was used, the within-hospital loss was smaller or larger than the cross-hospital loss.
> - Models from the other hospital lost more discrimination than models from the other ICU unit. The excess was about 0.06 in area under the receiver operating characteristic curve (AUROC) for a strongly regularised logistic regression and shrank with a wider tuning grid (0.044) and a flexible additive model (0.032); for gradient boosting it was about 0.03 and not robust.
> - The bedside consequences of a hospital change depended on the model and on how the alert threshold was carried over. They appeared as more alerts, lower positive predictive value or lower sensitivity.
> - The design cannot tell whether the extra loss is caused by the hospital itself or by the larger data shift between hospitals.

> **Glossary**
>
> - **Cell:** one ICU unit type (medical, MICU; surgical, SICU) in one hospital system.
> - **Site:** a hospital system as represented in the data, bundling patients, practice, record system and data extraction.
> - **W / X / XX source:** same hospital, other unit (W); other hospital, same unit (X); other hospital, other unit (XX).
> - **Site excess D:** AUROC(W source) − AUROC(X source) on the same target patients, averaged over the four target cells.
> - **Significant within plan:** Holm-adjusted p < 0.05 within its own analysis plan, 95% CI excluding 0, expected direction. All plans reused one test split, so this is not an independent replication.
> - **Significant study-wide:** also significant after one Holm correction over all 41 tests of the study.

---

## Background

Sepsis prediction models often perform worse outside the hospital that developed them. The external validation of a widely implemented proprietary sepsis model showed lower discrimination than its developer reported [1]. Its performance also varied across networked hospitals of a single health system [2]. Deep-learning sepsis models evaluated across international ICU databases [3,4] and systematic reviews of sepsis machine learning [5] show the same pattern. In the PhysioNet 2019 challenge, performance was lower on a hidden third hospital system [6]. On the open challenge data, an XGBoost model fell from 0.725 to 0.608 AUROC when moved from hospital system A to B (preprint) [7], and cross-hospital adaptation methods have been studied on the same data (preprint) [8]. Similar drops are reported for other ICU models across databases, where differences in unit mix also confound validation [9,10].

A clinician considering an imported model wants to know whether a loss arises because the patients differ or because of the hospital itself: how it charts, which tests it orders and when, and how its labels arise. Several approaches separate case-mix effects from other causes of poor external performance:
- case-mix-corrected benchmarks [11];
- relatedness frameworks [12];
- case-mix-adjusted discrimination [13,14];
- propensity-standardised c-statistics [15];
- machine-learning decompositions of performance change [16–18].

Others have tried to explain heterogeneity across hospitals by internal–external validation [19], by variable-level shift analysis [20], or by attributing the loss to site-specific feature distributions [21]. All of these approaches need covariate overlap between hospitals. On PhysioNet 2019, the hospital system can be identified almost perfectly from observation indicators alone (preprint) [7], as in other clinical data [22], and we replicate this on the unit-annotated subset (domain AUC ≥ 0.9993).

The structure of the data offers another route. Both hospitals record whether a stay is in a medical (MICU) or surgical ICU (SICU). Moving a model between units *within* a hospital changes the patients while the record system and practice environment stay the same. Moving it between hospitals *within* a unit type changes the hospital. Related designs have been used before:
- Futoma et al. used a partial (three-cell) hospital × care-setting layout and found that measurement indicators transfer within but not across hospitals [23].
- Eickelberg et al. compared transport within one health system with transport to an external database, and attributed the difference informally to case mix [24].
- Another study reported within- and between-hospital shifts side by side without crossing them (preprint) [25].
- Changes of record system within one hospital have also been studied [26,27].

To our knowledge, no study has crossed hospital with ICU unit in a complete factorial. The resulting contrast can be read as a "hospital component" only if the two changes are shifts of comparable size. We show that this condition does not hold here, so this is a worked example of the design, not an estimate of a hospital effect.

---

## Methods

### Data sources and cohorts

**Hourly sepsis early warning (primary task).** We used the PhysioNet/Computing in Cardiology Challenge 2019 data [6] from hospital systems A and B. The challenge paper identifies them as Beth Israel Deaconess Medical Center (BIDMC) and Emory University Hospital. Data-collection years are not given in the released challenge files (see [6]). Stays were assigned to MICU or SICU from the challenge's unit indicators. Stays without a unit indicator were excluded: 9,522 of 20,336 in hospital A (992 septic) and 6,095 of 20,000 in hospital B (324 septic). The four cells contain 24,719 patients (Table 1; Additional file 1, Tables S20 and S21). Within each hospital, patients were split 60/20/20 into training, validation and test sets, stratified by ever-septic status, and the split was pinned by checksum (Additional file 1, Section S3).

**Secondary tasks.** The *static sepsis task* follows the protocol of [7]: one prediction per stay at hour 12. The *hypotension task* used hospitals A and B and the PhysioNet 2012 challenge data (site M, from MIMIC-II, which was collected in BIDMC ICUs [28]). Because hospital A is also BIDMC, A–M is a same-institution pair. Hypotension early warning has clinical precedent [29]. Details of both tasks are in Additional file 1, Section S9.

**Table 1. Evaluation cohorts, hourly sepsis task (test split).**

| Cell | Test patients | Septic test patients | Hourly prevalence (test) |
|---|---|---|---|
| A_MICU | 1,056 | 115 | 2.71% |
| A_SICU | 1,088 | 48 | 1.16% |
| B_MICU | 1,400 | 75 | 1.33% |
| B_SICU | 1,384 | 85 | 1.52% |

Training, validation and test sizes per cell are in Additional file 1, Table S21; hypotension cohorts are in Additional file 1, Table S13.

### Outcome and intended use

The challenge's SepsisLabel was used as provided [6]. The label was derived algorithmically by the challenge organisers, so outcome assessment was blind to our models. For septic patients, the challenge defines a clinical onset time from Sepsis-3 criteria (suspected infection with an acute increase in Sequential Organ Failure Assessment (SOFA) score) and sets the hourly label to 1 from 6 hours before onset. Septic stays are truncated after onset in the released data.

The primary endpoint, hour-level AUROC over all patient-hours, therefore includes labelled hours after onset as well as the six-hour early-warning window. Including post-recognition hours is known to inflate the apparent performance of sepsis models [30]. A sensitivity analysis kept only the pre-onset window.

The models predict hourly, in the ICU, whether a patient is within the labelled sepsis window. They are research instruments and are not proposed for clinical deployment.

### Features and models

For each patient-hour, features used only data available up to that hour:
- the last observed value of each variable;
- 6-hour rolling summaries for seven vital signs;
- two measurement-process features per variable;
- context (age, sex, ICU length of stay so far, time from hospital to ICU admission).

This gave 134 features.

**LightGBM** (learning rate 0.05, minimum child samples 100, feature and bagging fraction 0.8) chose the number of leaves from {15, 63, 255}, with early stopping on source validation data, and handled missing values natively.

**L2-penalised logistic regression** (lbfgs solver, at most 300 iterations) chose C from {0.01, 0.1, 1.0}. Before fitting, inputs were clipped to the source's 0.5th–99.5th percentiles, median-imputed with missingness indicators and standardised, all on source training rows.

No class reweighting or resampling was used. Models were tuned only on source-cell validation data.

### Design and estimand

For target cell t, the transport gap from source s is AUROC_t(local) − AUROC_t(s) (Figure 1). We write

AUROC_t(s) = L_t − α·[other hospital] − β·[other unit] − γ·[both]

where L_t is the AUROC of the local model, so that gap_W = β, gap_X = α and gap_XX = α + β + γ.

The site excess D(t) = AUROC_t(W) − AUROC_t(X) = α − β is a paired comparison of two transported models on the same target patients. It does not involve γ, and it is the same whether the two changes are compared from the local corner or from the XX corner, because (α + γ) − (β + γ) = α − β. D is the mean of D(t) over the four target cells. Additive source-quality and target-difficulty effects cancel in this mean, but non-additive source effects do not. D therefore averages four cell-specific contrasts from four source models, and inference is conditional on these units and hospitals.

Reading D as "the hospital component" requires two further conditions:
- **Comparable shift sizes:** the unit change and the hospital change must be data shifts of comparable size. This is checked with a domain classifier.
- **A single hospital effect:** α must not depend on whether the unit also changes (γ = 0).

The 2 × 2 difference-in-differences is the interaction I = (AUROC_t(XX) − AUROC_t(X)) − (AUROC_t(W) − L_t) = −γ. It was reported descriptively (specified after the primary result was known, in plan v12). D is not a causal effect of the hospital.

**Figure 1.** Design. Each target cell (shaded) is evaluated with its local model and with models from the other unit of the same hospital (W), the same unit of the other hospital (X) and the other unit of the other hospital (XX). D(t) = AUROC_t(W) − AUROC_t(X), averaged over the four target cells.

### Analyses and their status

**Status.** The primary hypothesis (D > 0 for each model class), and two tests in the same plan, were specified and their analysis code frozen before the test split was used (24 November 2026). Later analyses were specified after the primary result was known (plans v3–v9). Some (plans v10–v12, committed on 29 November 2026) were specified after the authors reviewed interim results. Each later plan was committed before its own analyses were run, and its analysis script was frozen after a validation run (commits in Additional file 1, Table S2). All analyses reused the same test patients. They are therefore sensitivity and secondary analyses, not independent replications, and the choice of later analyses was informed by earlier results. The plans were not publicly registered.

**Sensitivity analyses of the primary estimate:**
- other within-hospital controls (age band; admission route);
- size-matched training;
- pre-onset hours only;
- logistic regression with encoding repairs;
- widened, equal-size tuning grids (leaves {4, 7, 15, 63, 255}; C {0.0001, 0.001, 0.01, 0.1, 1.0});
- logistic regression refitted on 50 bootstrap resamples of training patients;
- a spline-additive logistic model;
- per-hospital quantile-scaled features.

The static task was a second sepsis task. The remaining secondary analyses are described in Additional file 1: unlabelled fixes, label-free estimation, the dose–response control, the hypotension task and a few-label updating method (Additional file 1, Sections S6–S10 and S15; full results in Additional file 1, Table S25).

**Operating points.** Two threshold rules were fixed in the source cell and applied unchanged in the target:
- **(a) 80% hour-level sensitivity,** set on source test labels. Thresholds were held fixed across bootstrap replicates, and this rule implies an unrealistic alert burden.
- **(b) A 5% source alert rate** (95th percentile of the source model's predictions; label-free).

Calibration (Brier score, calibration-in-the-large as mean predicted minus observed risk, calibration slope [31]) was descriptive.

### Statistical analysis

Inference used a paired patient-cluster bootstrap within each target cell (2000 resamples; 400 for patient-level AUROC), with LightGBM seeds averaged inside each replicate. P-values were computed as 2·min(P(D* ≤ 0), P(D* ≥ 0)) over replicates, floored at 1/B (0.0005 for 2000 resamples), and Holm correction was applied within each plan. As a post hoc sensitivity analysis, one Holm correction was applied across all 41 tests using one-sided p-values (Additional file 1, Table S18).

LightGBM used five seeds per source cell. Logistic regression is deterministic at a fixed thread count, so its seeds are not replicates. The training-patient bootstrap for logistic regression used 50 replicates, so its p-value floor is 1/50 (see Results). Between-hospital variance cannot be estimated with two hospitals, and the sample size was fixed by the open data.

### Use of artificial intelligence tools

Artificial intelligence tools assisted in the preparation of this work and manuscript. All content, including the data processing, code, analyses, results, text and references, was reviewed and verified by the authors, who take full responsibility for the work.

### Reporting and patient involvement

Reporting follows TRIPOD+AI (Additional file 1, Section S16; checklist in Additional file 1, Table S24). Patients and the public were not involved.

---

## Results

### Primary analysis

On the test split, models from the other hospital lost more AUROC than models from the other unit of the same hospital (Table 2).
- **Logistic regression:** D was 0.063 [0.031, 0.098] (within-plan Holm p = 0.0015).
- **LightGBM:** D was 0.026 [0.005, 0.049] (Holm p = 0.018).

In absolute terms, mean target AUROC for LightGBM was 0.834 for local models, 0.789 for W sources and 0.763 for X sources. For logistic regression, the corresponding means were 0.737 for W sources and 0.674 for X sources, with local AUROC 0.759–0.808 per cell. D was positive in all four target cells for both models, ranging from 0.026 to 0.097 for logistic regression and from 0.016 to 0.036 for LightGBM (Additional file 1, Table S6).

**Table 2. Primary analysis: transport gaps on the hourly sepsis task (AUROC, local − transported; mean of four target cells; test split).**

| Model, level | Unit gap (W) [95% CI] | Site gap (X) [95% CI] | D [95% CI] | p, unadjusted (two-sided) | p, Holm within plan |
|---|---|---|---|---|---|
| LightGBM, hour | 0.045 [0.027, 0.061] | 0.071 [0.053, 0.090] | 0.026 [0.005, 0.049] | 0.0180 | 0.018 |
| LightGBM, patient | 0.048 [0.025, 0.072] | 0.087 [0.062, 0.110] | 0.039 [0.010, 0.067] | 0.0150 | — |
| LR, hour | 0.052 [0.027, 0.077] | 0.116 [0.087, 0.146] | 0.063 [0.031, 0.098] | 0.0005 | 0.0015 |
| LR, patient | 0.053 [0.025, 0.079] | 0.101 [0.069, 0.132] | 0.048 [0.014, 0.081] | 0.0025 | — |

Hour level: 2000 cluster-bootstrap resamples, LightGBM seeds 100–104. Patient level: 400 resamples (not part of the Holm family). LR, logistic regression.

**Interaction (descriptive).** I was 0.046 [0.004, 0.086] for logistic regression and 0.017 [−0.006, 0.041] for LightGBM. A positive I means sub-additive losses: losing both hospital and unit cost less than the sum of the two separate losses. For logistic regression this was concentrated in the two MICU targets, where the XX source outperformed the X source (Additional file 1, Table S6). Sub-additivity is what one would expect if transport loss saturates as the total data shift grows. It is therefore consistent with the shift-magnitude explanation, not evidence for a separate hospital component.

### Sensitivity analyses

Table 3 gives the site excess in the sensitivity analyses of the primary estimate and on the static task; Figure 2 shows the same contrasts together with the hypotension task.

**Table 3. Site excess D in sensitivity analyses of the primary estimate (hourly sepsis, test split, same test patients) and on the static task.**

| Analysis | Model | D [95% CI] | Holm p, within plan | Holm p, study-wide | Verdict |
|---|---|---|---|---|---|
| Primary (ICU-unit control) | LightGBM | 0.026 [0.005, 0.049] | 0.018 | 0.207 | Within plan only |
| | LR | 0.063 [0.031, 0.098] | 0.0015 | 0.0103 | Study-wide |
| Admission-route control | LightGBM | 0.023 [0.008, 0.038] | 0.0060 | 0.0290 | Study-wide |
| | LR | 0.081 [0.056, 0.107] | 0.0035 | 0.0103 | Study-wide |
| Age-band control (weak control) | LightGBM | 0.058 [0.045, 0.072] | 0.0035 | 0.0103 | Study-wide |
| | LR | 0.091 [0.069, 0.113] | 0.0035 | 0.0103 | Study-wide |
| Size-matched training | LightGBM | 0.023 [0.002, 0.045] | 0.064 | 0.336 | Not significant |
| | LR | 0.062 [0.030, 0.095] | 0.0035 | 0.0103 | Study-wide |
| Pre-onset hours only | LightGBM | 0.019 [−0.005, 0.042] | 0.248 | 0.930 | Not significant |
| | LR | 0.059 [0.025, 0.093] | 0.0030 | 0.0155 | Study-wide |
| Encoding repairs | LR | 0.063 [0.029, 0.096] | 0.0015 | 0.0103 | Study-wide |
| Widened tuning grids | LightGBM | 0.037 [0.017, 0.060] | 0.0020 | 0.0155 | Study-wide |
| | LR | 0.044 [0.013, 0.077] | 0.0050 | 0.0700 | Within plan only |
| Training-patient bootstrap (50 replicates) | LR | 0.057 [0.018, 0.098] | 0.040* | 0.220* | Indeterminate* |
| Spline-additive logistic model | Spline LR | 0.032 [0.009, 0.055] | 0.024 | 0.0810 | Within plan only |
| Per-hospital quantile-scaled features | LR | 0.071 [0.040, 0.101] | 0.0025 | 0.0103 | Study-wide |
| Static 12-hour task, unit and route controls (4 tests) | Both | 0.023 to 0.054 | ≥ 0.060 | ≥ 0.1800 | Not significant (0 of 4) |

Verdicts: "Study-wide", significant within plan and after study-wide Holm correction (m = 41, one-sided, post hoc); "Within plan only", significant only within its plan; "Not significant". \*At the p-value floor of 1/50 (no replicate had D ≤ 0), so the study-wide verdict could not have been positive whatever the data. The estimate is the mean over bootstrap-trained models (full-sample D 0.063). All analyses except the static task re-analyse the same test patients. Original hypothesis labels: Additional file 1, Table S3; all other secondary analyses: Additional file 1, Table S25. LR, logistic regression.

**Figure 2.** Site excess D (estimate and 95% bootstrap CI, test split) for each contrast, by model. Row labels give the original hypothesis numbers:
- H1, primary (ICU-unit control);
- H4, age-band and admission-route controls, where the within-hospital source is the other age band or admission route;
- H6, size-matched training;
- H15, pre-onset hours only;
- H17, encoding repairs;
- H18, widened tuning grids;
- H19, training-patient bootstrap;
- H21, quantile scaling;
- H20, spline-additive model;
- H7, static 12-hour task (unit and route controls);
- H9, hypotension task, which compares the W source with the mean of two X sources.

Filled markers are significant within plan and open markers are not significant; study-wide status is given in Table 3 and Additional file 1, Table S25.

**Logistic regression.** The excess was significant within plan in every AUROC sensitivity analysis on the hourly task. These analyses re-analyse the same patients, and the logistic-regression operating-point analyses below were not significant. The size of the excess depended on tuning and specification:
- **Regularisation boundary.** With the original grid, logistic regression chose the boundary value C = 0.01 in all 20 primary fits and in 198 of 200 training-bootstrap fits.
- **Widened grid.** It chose C = 0.001 in three of four cells, and D fell to 0.044 (not significant study-wide).
- **Spline-additive model.** D halved to 0.032 (not significant study-wide), close to the LightGBM value.
- **Quantile scaling.** Per-hospital quantile scaling did not reduce D.

Age band is a weak control, because within-hospital transfer between age bands cost almost nothing (gap 0.003 for logistic regression and 0.004 for LightGBM).

**LightGBM.** The primary excess was not significant study-wide (Holm p = 0.207). It was not significant with pre-onset hours only or with size matching. It was significant study-wide with widened grids (D = 0.037; Holm p = 0.0155), although the chosen number of leaves sat at the new lower edge in 12 of 20 fits.

The static task showed no significant excess for either model. Its test cells held only 29–62 septic stays each for the unit control and 57–161 for the route control, so power was limited.

### Operating points and calibration

**Rule (a), 80% source sensitivity (Table 4).** Transported models fired 38.5–56.9 alerts per 100 patient-hours, at a positive predictive value (PPV) of 0.023–0.033. LightGBM models from the other hospital had lower sensitivity (0.734 vs 0.801). Logistic-regression models from the other hospital kept their sensitivity but fired more alerts (56.9 vs 41.8 per 100 patient-hours). They also over-predicted risk: calibration-in-the-large was 0.0162 vs 0.0029, about 1.6 percentage points of over-prediction against hourly prevalences of 1.16–2.71%.

**Rule (b), 5% source alert rate.**
- **LightGBM:** the sensitivity difference was not significant (0.352 vs 0.321), but PPV was lower for X sources (0.082 vs 0.100).
- **Logistic regression:** X sources had *higher* sensitivity (0.336 vs 0.278), because they fired about twice as many alerts in the target (11.1 vs 5.7 per 100 patient-hours), at lower PPV (0.058 vs 0.085).

Mean calibration slopes of transported models were below 1 for both source types (Table 4). For reference, local models had slopes of 0.62–1.11 (LightGBM, per cell and seed) and 0.52–0.85 (logistic regression).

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

Only sensitivity was tested. For rule (a), LightGBM was significant study-wide and logistic regression was not significant. For rule (b), LightGBM was not significant and logistic regression was in the opposite direction. Rule (a) thresholds were set on source test labels and held fixed across bootstrap replicates, so its intervals are too narrow. No confidence intervals are available for calibration slopes. LR, logistic regression; PPV, positive predictive value.

### Shift magnitude

Within-hospital partitions produced data shifts with domain AUC 0.49–0.97. Every cross-hospital pair had domain AUC ≥ 0.9993, so a dose–response control could not place hospital changes on the within-hospital curve (Additional file 1, Section S8). A pre-specified comparison failed: splitting patients by length of stay (≥ 48 hours vs shorter) produced a mean within-hospital gap of 0.198, larger than the mean cross-hospital gap over all 11 partitions (0.062; Additional file 1, Table S12). This partition uses information available only at discharge and linked to the construction of the sepsis label, but it was pre-specified and we keep it. Among partitions defined at admission, the largest within-hospital gap was that of the ICU unit itself (0.045).

### Other secondary results (Additional file 1)

- **Unlabelled fixes:** none improved cross-hospital AUROC (Additional file 1, Section S6).
- **Label-free estimation:** label-free estimates missed transported AUROC by more than 0.03 in 77–100% of cases (Additional file 1, Section S6).
- **Hypotension task:** LightGBM showed almost no transport loss, and the logistic-regression excess came from the cross-institution pairs (Additional file 1, Section S9).
- **Few-label updating:** the restricted update was worse than pooled retraining (Additional file 1, Section S10).

---

## Discussion

### Principal findings

In two US hospital systems, models for hourly sepsis early warning lost more discrimination when moved to the other hospital than when moved to another ICU unit or admission route within their own hospital. LightGBM models lost less than under a within-hospital length-of-stay split. For logistic regression the excess was about 0.06 AUROC with the original, boundary-limited tuning. It shrank to 0.044 with a wider grid and 0.032 with a flexible additive model, and neither of these survived study-wide correction. For LightGBM the excess was about 0.03 and not robust. The static task showed no significant excess.

### What D can and cannot show

D is a paired contrast of two transported models on the same patients. It is identified without assuming additivity. Its interpretation as a hospital component fails for a different reason: the hospital change is a far larger data shift than any within-hospital change, and "hospital" bundles patients, practice, record system and extraction. The sub-additive interaction for logistic regression points the same way, because it is consistent with loss that saturates as the total shift grows.

The dependence on model specification also argues against a fixed "hospital cost". Inputs were clipped to the source range, so raw extrapolation is bounded. The smaller excess of better-specified models may instead reflect how well the source model fits its own data.

A matched-magnitude test would need a within-hospital change as large as the hospital change, such as a record-system change [26,27], or many hospitals with unit labels. Such data are available only in credentialed databases that we did not access.

### Comparison with prior work

The closest same-data study, a preprint [7], has already reported on PhysioNet 2019 A and B:
- near-perfect identification of the hospital system from observation indicators;
- a frozen 80%-sensitivity source threshold (our rule (a));
- external calibration slopes;
- an indicator-removal ablation that barely changed external AUROC.

Our findings agree with all four of its reported results, as given in its abstract. On its own protocol, the static 12-hour task, our crossed contrast showed no significant excess. We could not determine whether its subgroup analyses include unit type. The new element relative to [7] is the within-hospital ICU-unit contrast. Our process-feature findings agree descriptively with Futoma et al. [23] and with arguments that practice imprints clinical data [32,33]. The variation of a proprietary sepsis model across hospitals of one system [2] shows that hospital-level heterogeneity matters even with a common record system and vendor. Our secondary results replicate known findings:
- unlabelled adaptation mostly fails under clinical shift [34–36], although removing measurement counts reduced a cross-database drop in one preprint [37];
- label-free estimators need overlap [38–40];
- pooling local with source data is a strong updating strategy [41–45].

### What this means for an ICU considering an imported sepsis alert

Good performance of a vendor or partner model across the ICUs of its home hospital does not tell you how it will perform in yours. In our data, within-hospital checks gave smaller or larger losses than the hospital change, depending on how patients were split. The way performance is lost also depends on how the alert threshold is carried over: more alerts, lower positive predictive value or lower sensitivity. Before switching an imported alert on, test it on your own labelled patients and check calibration and the alert rate at the threshold you intend to use. This is consistent with existing guidance [31,46,47].

### Limitations

- **Scope.** This is a two-hospital case study with one primary task. Between-hospital variance cannot be estimated, and the hidden third challenge hospital is not openly available. Site M is not independent of hospital A, and patient overlap between them cannot be excluded. Multi-hospital databases with unit labels require credentialing that was not completed.
- **Analytic flexibility.** Twelve plan versions were written within about five days, the later ones after the authors had reviewed interim results. All secondary analyses reused the test split.
- **Uncertainty.** Training-data variability was propagated only for logistic regression, with 50 replicates. LightGBM seeds vary only subsampling. Rule (a) intervals ignore threshold-estimation error.
- **Logistic-regression fitting.** Fitting used at most 300 lbfgs iterations. Predictions changed by up to 0.010781 between the default thread setting and two Basic Linear Algebra Subprograms (BLAS) threads, and per-cell AUROC by at most 0.0003 with four threads (Additional file 1, Section S3), which suggests the solver may not fully converge. Convergence warnings were not recorded.
- **Tuning.** Logistic regression chose the grid boundary in nearly all original fits, and LightGBM's widened-grid optimum often sat at the new edge.
- **Controls.** The admission-route variable is also a model feature. The length-of-stay partition uses discharge information.
- **ICU time.** We did not stratify AUROC by ICU day or remove the ICU length-of-stay feature, so differences in onset timing could contribute to D.
- **Outcome and weighting.** The challenge label depends on local practice, the data-collection years are not given, the primary AUROC includes post-onset hours, and hour-level AUROC weights long stays more heavily.
- **Selective exclusion.** About one in ten excluded hospital A stays was septic, more than among analysed A patients (Additional file 1, Tables S20 and S21).
- **Model coverage.** No deep sequence models and no subgroup (fairness) analyses were included.
- **No clinical input.** Practising clinicians were not involved in the design or interpretation of the study.

---

## Conclusions

In this two-hospital case study, moving an hourly sepsis early-warning model to the other hospital cost more discrimination than moving it to another ICU unit or admission route within its hospital, but, for gradient boosting, less than a within-hospital length-of-stay split. The excess depended on how the logistic-regression model was specified and was not robust for gradient boosting. It cannot be separated from the larger size of between-hospital data shift. Within-hospital transfer results did not predict cross-hospital loss. Imported models need local labelled evaluation, including calibration and alert rates at the intended threshold.

---

## Supplementary Information

**Additional file 1.** Supplementary material (.docx). Title: Supplementary material for "Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study". Description: Sections S1–S17 and Tables S1–S25, covering the development of the analysis and the sequence of analysis plans; prospective specification, commit timeline and deviations; splits, leakage checks and reproducibility; exploration versus confirmation results; per-cell AUROC by source role; unlabelled fixes, label-free estimation and few-label checks; other within-hospital controls; the dose–response control; the hypotension task; the few-label updating method; operating metrics; the study-wide Holm correction; verification against published numbers; cohort flow, characteristics, missingness and AUPRC; analyses added in plan v12; the TRIPOD+AI checklist; and the full table of analyses and results.

## Abbreviations

AUC: area under the curve (domain classifier); AUROC: area under the receiver operating characteristic curve; BIDMC: Beth Israel Deaconess Medical Center; BLAS: Basic Linear Algebra Subprograms; CI: confidence interval; ICU: intensive care unit; LR: logistic regression; LightGBM: light gradient-boosting machine; MICU: medical ICU; MIMIC: Medical Information Mart for Intensive Care; PPV: positive predictive value; SICU: surgical ICU; SOFA: Sequential Organ Failure Assessment; TRIPOD+AI: Transparent Reporting of a multivariable prediction model for Individual Prognosis Or Diagnosis, AI extension.

## Declarations

**Ethics approval and consent to participate.** The study used only de-identified, openly available data from PhysioNet, under the PhysioNet data terms. Data collection and de-identification were done by the contributing institutions and challenge organisers, as described in the source publications [6,28]. Because only publicly available, de-identified data were analysed, ethics approval and informed consent were not required.

**Consent for publication.** Not applicable.

**Availability of data and materials.** The PhysioNet/Computing in Cardiology Challenge 2019 data are available from PhysioNet (https://physionet.org/content/challenge-2019/1.0.0/) under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). The PhysioNet/Computing in Cardiology Challenge 2012 data are available from PhysioNet (https://physionet.org/content/challenge-2012/1.0.0/) under the Open Data Commons Attribution License v1.0. The code used in this study, including the analysis plans, frozen analysis scripts and pinned data splits, is available from the corresponding author on request.

**Competing interests.** The authors declare that they have no competing interests.

**Funding.** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

**Authors' contributions.** PNBT developed the software, carried out the experiments and analyses, and prepared the manuscript. RK supervised the study and critically revised the manuscript. Both authors read and approved the final manuscript.

**Acknowledgements.** We thank the organisers of the PhysioNet/Computing in Cardiology Challenges 2012 and 2019 and the contributing institutions for making the data openly available.

---

## References

1. Wong A, Otles E, Donnelly JP, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. JAMA Intern Med. 2021;181(8):1065-1070. doi:10.1001/jamainternmed.2021.2626
2. Lyons PG, Hofford MR, Yu SC, et al. Factors Associated With Variability in the Performance of a Proprietary Sepsis Prediction Model Across 9 Networked Hospitals in the US. JAMA Intern Med. 2023;183(6):611. doi:10.1001/jamainternmed.2022.7182
3. Moor M, Bennett N, Plečko D, et al. Predicting sepsis using deep learning across international sites: a retrospective development and validation study. eClinicalMedicine. 2023;62:102124. doi:10.1016/j.eclinm.2023.102124
4. Tranchellini F, Farag Y, Jutzeler C, et al. Evaluating deep learning sepsis prediction models in ICUs under distribution shift: a multi-centre retrospective cohort study. NPJ Digit Med. 2026;9(1):306. doi:10.1038/s41746-026-02364-4
5. Fleuren LM, Klausch TLT, Zwager CL, et al. Machine learning for the prediction of sepsis: a systematic review and meta-analysis of diagnostic test accuracy. Intensive Care Med. 2020;46(3):383-400. doi:10.1007/s00134-019-05872-y
6. Reyna MA, Josef CS, Jeter R, et al. Early Prediction of Sepsis From Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019. Crit Care Med. 2020;48(2):210-217. doi:10.1097/ccm.0000000000004145
7. Aaron SA, Abir SH, Newaz A, et al. When Missingness Identifies the Hospital: Bidirectional External Validation of Prediction and Explanation Transport in Sepsis AI. Preprints.org [preprint]. 2026. doi:10.20944/preprints202610.1449.v1
8. Ding R, Zhou Y, Xu J, et al. Semi-supervised Optimal Transport with Self-paced Ensemble for Cross-hospital Sepsis Early Detection. arXiv [preprint]. 2021. arXiv:2106.10352
9. Allyn J, Oliver M, Cerveau R, et al. Multi-source data integration through pooling and transfer learning improves generalizability and specialization of deep learning models for ICU mortality and length of stay prediction: a four-database external validation study. Crit Care. 2026;30(1):364. doi:10.1186/s13054-026-06034-5
10. Rockenschaub P, Hilbert A, Kossen T, et al. The Impact of Multi-Institution Datasets on the Generalizability of Machine Learning Prediction Models in the ICU. Crit Care Med. 2024;52(11):1710-1721. doi:10.1097/ccm.0000000000006359
11. Vergouwe Y, Moons KGM, Steyerberg EW. External Validity of Risk Models: Use of Benchmark Values to Disentangle a Case-Mix Effect From Incorrect Coefficients. Am J Epidemiol. 2010;172(8):971-980. doi:10.1093/aje/kwq223
12. Debray TPA, Vergouwe Y, Koffijberg H, et al. A new framework to enhance the interpretation of external validation studies of clinical prediction models. J Clin Epidemiol. 2015;68(3):279-289. doi:10.1016/j.jclinepi.2014.06.018
13. Nieboer D, van der Ploeg T, Steyerberg EW. Assessing Discriminative Performance at External Validation of Clinical Prediction Models. PLoS One. 2016;11(2):e0148820. doi:10.1371/journal.pone.0148820
14. Pfeiffer RM, Chen Y, Gail MH, et al. Accommodating population differences when validating risk prediction models. Stat Med. 2022;41(24):4756-4780. doi:10.1002/sim.9447
15. de Jong VMT, Hoogland J, Moons KGM, et al. Propensity-based standardization to enhance the validation and interpretation of prediction model discrimination for a target population. Stat Med. 2023;42(19):3508-3528. doi:10.1002/sim.9817
16. Cai T, Namkoong H, Yadlowsky S. Diagnosing Model Performance Under Distribution Shift. Oper Res. 2026;74(2):898-916. doi:10.1287/opre.2023.0217
17. Zhang H, Singh H, Ghassemi M, et al. "Why did the Model Fail?": Attributing Model Performance Changes to Distribution Shifts. arXiv [preprint]. 2022. arXiv:2210.10769
18. Feng J, Singh H, Xia F, et al. A hierarchical decomposition for explaining ML performance discrepancies. arXiv [preprint]. 2024. arXiv:2402.14254
19. Austin PC, van Klaveren D, Vergouwe Y, et al. Geographic and temporal validity of prediction models: different approaches were useful to examine model performance. J Clin Epidemiol. 2016;79:76-85. doi:10.1016/j.jclinepi.2016.05.007
20. Singh H, Mhasawade V, Chunara R. Generalizability challenges of mortality risk prediction models: A retrospective analysis on a multi-center database. PLOS Digit Health. 2022;1(4):e0000023. doi:10.1371/journal.pdig.0000023
21. Song X, Yu ASL, Kellum JA, et al. Cross-site transportability of an explainable artificial intelligence model for acute kidney injury prediction. Nat Commun. 2020;11(1):5668. doi:10.1038/s41467-020-19551-w
22. Zech JR, Badgeley MA, Liu M, et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study. PLoS Med. 2018;15(11):e1002683. doi:10.1371/journal.pmed.1002683
23. Futoma J, Simons M, Doshi-Velez F, et al. Generalization in Clinical Prediction Models: The Blessing and Curse of Measurement Indicator Variables. Crit Care Explor. 2021;3(7):e0453. doi:10.1097/cce.0000000000000453
24. Eickelberg G, Sanchez-Pinto LN, Kline AS, et al. Transportability of bacterial infection prediction models for critically ill patients. J Am Med Inform Assoc. 2023;31(1):98-108. doi:10.1093/jamia/ocad174
25. You L, Ou D, Shi H, et al. Missingness-Aware Conformal Prediction Under Cross-Hospital Distribution Shift. arXiv [preprint]. 2026. arXiv:2609.30781
26. Gong JJ, Naumann T, Szolovits P, et al. Predicting Clinical Outcomes Across Changing Electronic Health Record Systems. Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. 2017:1497-1505. doi:10.1145/3097983.3098064
27. Nestor B, McDermott MBA, Boag W, et al. Feature Robustness in Non-stationary Health Records: Caveats to Deployable Model Performance in Common Clinical Machine Learning Tasks. arXiv [preprint]. 2019. arXiv:1908.00690
28. Saeed M, Villarroel M, Reisner AT, et al. Multiparameter Intelligent Monitoring in Intensive Care II: A public-access intensive care unit database. Crit Care Med. 2011;39(5):952-960. doi:10.1097/CCM.0b013e31820a92c6
29. Chiang DH, Jiang Z, Tian C, et al. Development and validation of a dynamic early warning system with time-varying machine learning models for predicting hemodynamic instability in critical care: a multicohort study. Crit Care. 2025;29(1):318. doi:10.1186/s13054-025-05553-x
30. Kamran F, Tjandra D, Heiler A, et al. Evaluation of Sepsis Prediction Models before Onset of Treatment. NEJM AI. 2024;1(3):AIoa2300032. doi:10.1056/AIoa2300032
31. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17(1):230. doi:10.1186/s12916-019-1466-7
32. Lasko TA, Strobl EV, Stead WW. Why do probabilistic clinical models fail to transport between sites. NPJ Digit Med. 2024;7(1):53. doi:10.1038/s41746-024-01037-4
33. Agniel D, Kohane IS, Weber GM. Biases in electronic health record data due to processes within the healthcare system: retrospective observational study. BMJ. 2018;361:k1479. doi:10.1136/bmj.k1479
34. Guo LL, Pfohl SR, Fries J, et al. Evaluation of domain generalization and adaptation on improving model robustness to temporal dataset shift in clinical medicine. Sci Rep. 2022;12(1):2726. doi:10.1038/s41598-022-06484-1
35. Zhang H, Dullerud N, Seyyed-Kalantari L, et al. An empirical framework for domain generalization in clinical settings. Proceedings of the Conference on Health, Inference, and Learning. 2021:279-290. doi:10.1145/3450439.3451878
36. Londschien M, Burger M, Rätsch G, et al. Domain generalization and adaptation in intensive care with anchor regression. RSS: Data Science and Artificial Intelligence. 2026;2(1):udag001. doi:10.1093/rssdat/udag001
37. Yamamoto R, Wu F, Sprehe LK, et al. Observation-process features are associated with larger domain shift in sepsis mortality prediction: a cross-database evaluation using MIMIC-IV and eICU-CRD. medRxiv [preprint]. 2026. doi:10.64898/2026.04.05.26350209
38. Garg S, Balakrishnan S, Lipton ZC, et al. Leveraging Unlabeled Data to Predict Out-of-Distribution Performance. arXiv [preprint]. 2022. arXiv:2201.04234
39. Flühmann T, Bissoto A, Hoang T, et al. Label-free estimation of clinically relevant performance metrics under distribution shifts. arXiv [preprint]. 2025. arXiv:2507.22776
40. El-Hay T, Reps JM, Yanover C. Extensive benchmarking of a method that estimates external model performance from limited statistical characteristics. NPJ Digit Med. 2025;8(1):59. doi:10.1038/s41746-024-01414-z
41. Wiens J, Guttag J, Horvitz E. A study in transfer learning: leveraging data from multiple hospitals to enhance hospital-specific predictions. J Am Med Inform Assoc. 2014;21(4):699-706. doi:10.1136/amiajnl-2013-002162
42. Yang J, Soltan AAS, Clifton DA. Machine learning generalizability across healthcare settings: insights from multi-site COVID-19 screening. NPJ Digit Med. 2022;5(1):69. doi:10.1038/s41746-022-00614-9
43. Janssen KJM, Moons KGM, Kalkman CJ, et al. Updating methods improved the performance of a clinical prediction model in new patients. J Clin Epidemiol. 2008;61(1):76-86. doi:10.1016/j.jclinepi.2007.04.018
44. Su TL, Jaki T, Hickey GL, et al. A review of statistical updating methods for clinical prediction models. Stat Methods Med Res. 2018;27(1):185-197. doi:10.1177/0962280215626466
45. Binuya MAE, Engelhardt EG, Schats W, et al. Methodological guidance for the evaluation and updating of clinical prediction models: a systematic review. BMC Med Res Methodol. 2022;22(1):316. doi:10.1186/s12874-022-01801-8
46. Sperrin M, Riley RD, Collins GS, et al. Targeted validation: validating clinical prediction models in their intended population and setting. Diagn Progn Res. 2022;6(1):24. doi:10.1186/s41512-022-00136-8
47. Van Calster B, Steyerberg EW, Wynants L, et al. There is no such thing as a validated prediction model. BMC Med. 2023;21(1):70. doi:10.1186/s12916-023-02779-w
48. Kim C, Lee J, Lee K, et al. Domain Generalization under Sampling Pattern Shifts in Irregular Time Series. arXiv [preprint]. 2026. arXiv:2609.33279
49. Rockenschaub P, Xian Z, Zamanian A, et al. Robust prediction under missingness shifts. arXiv [preprint]. 2024. arXiv:2406.16484
50. Zhou H, Balakrishnan S, Lipton ZC. Domain Adaptation under Missingness Shift. arXiv [preprint]. 2022. arXiv:2211.02093
51. Sisk R, Sperrin M, Peek N, et al. Imputation and missing indicators for handling missing data in the development and deployment of clinical prediction models: A simulation study. Stat Methods Med Res. 2023;32(8):1461-1477. doi:10.1177/09622802231165001
52. Jeanselme V, Martin G, Sperrin M, et al. Prediction of Survival Outcomes under Clinical Presence Shift: A Joint Neural Network Architecture. arXiv [preprint]. 2025. arXiv:2508.05472
