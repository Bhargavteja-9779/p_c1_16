# Hospital change versus within-hospital population change: a crossed hospital × ICU-unit analysis of the transport loss of sepsis early-warning models on open PhysioNet data

**Article type:** Research

**Authors:** [PLACEHOLDER: to be completed by the human authors]

---

## Abstract

**Background.** Machine-learning early-warning models often lose discrimination at a new hospital, but external validations rarely show whether the loss reflects different patients or the hospital itself (how it measures, documents and labels). Case-mix methods need covariate overlap, which is absent when hospitals are almost perfectly distinguishable.

**Methods.** Using open PhysioNet/Computing in Cardiology 2019 sepsis data from two US hospital systems, each with a medical and a surgical ICU, we crossed hospital with ICU unit. For each target unit we compared hour-level AUROC of models from the other unit of the same hospital and from the same unit of the other hospital. The difference, D, is the excess transport loss of a hospital change over the largest within-hospital population changes available. LightGBM and logistic regression (LR) had equal tuning budgets. Prospectively specified hypotheses were tested on a held-out test split with a patient-cluster bootstrap and Holm correction. Secondary analyses included other within-hospital controls, pre-onset label censoring, encoding repairs, widened tuning grids, operating metrics, unlabelled fixes, label-free performance estimation and a hypotension task.

**Results.** D was 0.063 (95% CI 0.031 to 0.098) for LR and 0.026 (0.005 to 0.049) for LightGBM. The LR excess persisted under study-wide Holm correction, pre-onset censoring, encoding repairs, widened grids, age-band and admission-route controls, and on the hypotension task. The LightGBM excess did not survive study-wide correction (adjusted p = 0.180) or pre-onset censoring (D 0.019, −0.005 to 0.042), but was larger with widened grids (0.037, 0.017 to 0.060), and at a source-fixed threshold other-hospital models detected 6.7 percentage points fewer septic hours. Unlabelled fixes did not improve cross-hospital AUROC; label-free estimates missed transported AUROC by > 0.03 in 77–100% of transfers. Cross-hospital shifts exceeded all within-hospital shifts, so a dose–response control could not separate a hospital effect from shift magnitude.

**Conclusions.** In two hospital systems and one hourly sepsis task, a hospital change cost more discrimination than any within-hospital population change we could construct, robustly for LR and less so for LightGBM. Whether this reflects the hospital itself or a larger shift cannot be determined from these data. Imported models need local labelled evaluation.

**Keywords:** sepsis; early warning; external validation; transportability; dataset shift; calibration; machine learning; PhysioNet

---

> **Glossary**
>
> - **Transport / transported AUROC:** applying a model trained in one setting (the source) to patients of another (the target) and measuring its discrimination there.
> - **Cell:** one ICU unit type (medical, MICU; surgical, SICU) in one hospital system.
> - **Site:** a hospital system as represented in the data. A site change bundles patients, clinical practice, record system and data extraction; "site" is not a narrower causal factor.
> - **Transport gap:** AUROC of the target's own (local) model minus AUROC of the transported model.
> - **W / X / XX source:** the same hospital, other unit (W); the other hospital, same unit (X); the other hospital, other unit (XX).
> - **Site excess D:** AUROC(W source) − AUROC(X source) in a target cell, averaged over the four target cells. D > 0 means the hospital change cost more than the within-hospital change.
> - **Unlabelled fixes:** changes made without target outcome labels: encoding repair ("harmonisation"), removal of measurement-process features, and per-hospital quantile normalisation.
> - **Label-free estimation:** estimating transported AUROC without target outcome labels.
> - **SPRU:** source-anchored, practice-restricted residual updating, a few-label local updating method tested here.

---

## Background

An early-warning model for sepsis is usually developed in one hospital and then offered to others, and its discrimination often falls when it is validated elsewhere. Examples in this journal include a mortality model trained on MIMIC-IV whose AUROC fell from 0.897 internally to 0.773 in another database [1], and a short-term mortality model that fell from 0.964 to 0.870 at AmsterdamUMC [2]; temporal validation within one hospital can show similar drops (0.891 to 0.769 for a new-onset atrial fibrillation model in an earlier-era cohort [3]). In the open PhysioNet 2019 sepsis data used here, an XGBoost model fell from 0.725 to 0.608 when moved from hospital system A to B (preprint) [4], and in the challenge itself performance was lower on a hidden third hospital system [5].

A clinician considering an imported model wants to know whether such a loss arises because the patients differ, which a case-mix comparison might reveal, or because of the hospital itself: how it charts, which tests it orders and when, and how its labels arise. No case-mix check detects the second kind of difference. Clinical prediction research has long tried to separate case-mix effects from other causes of poor external performance, through case-mix-corrected benchmarks [6], relatedness frameworks [7], case-mix-adjusted discrimination [8,9] and propensity-standardised c-statistics [10]. Machine-learning methods decompose performance changes into shifts in the distribution of predictors and in the outcome model [11–13]. Others have tried to explain why performance varies across hospitals, by geographic and temporal internal–external validation [14] or by asking which variable shifts drive the loss of generalisability across many hospitals [15]. Harmonised multi-database ICU studies report AUROC drops of up to 0.20 and note that unit mix confounds validation [16]. All decomposition methods need covariate overlap between hospitals. In the PhysioNet 2019 data a domain classifier separates the two hospitals almost perfectly (domain AUC ≥ 0.9993), partly because of encoding differences, so these methods have no support.

Without overlap the shift cannot be decomposed statistically, but the structure of the data can be used. Both hospitals record whether a stay is in a medical (MICU) or surgical ICU (SICU). Moving a model between units *within* a hospital changes the patients while the record system, data extraction and practice environment stay the same. Moving it between hospitals *within* a unit type changes the hospital while holding the unit type fixed. Futoma et al. compared within- and across-hospital transfer qualitatively and found that measurement indicators transfer within but not across hospitals [17]. Gong et al. studied a change of record system within one hospital [18]. To our knowledge no study has crossed hospital with ICU unit in a factorial design and estimated the contrast.

We used this crossed design to ask how much more discrimination a hospital change costs than a within-hospital population change. We also asked whether unlabelled remedies recover that loss, whether a receiving hospital can estimate it without labels, and whether the contrast holds on a second sepsis task and on a hypotension task. In a scoping sample of 15 machine-learning prediction papers published in this journal in 2023–2026, none separated these sources of loss. The sample covers one journal and is not a systematic review.

---

## Methods

### Data sources and cohorts

**Hourly sepsis early warning (primary task).** We used the PhysioNet/Computing in Cardiology Challenge 2019 data [5] from hospital systems A and B, identified in the challenge paper as Beth Israel Deaconess Medical Center (BIDMC) and Emory University Hospital. Stays were assigned to MICU or SICU from the challenge's unit indicators. Stays without a unit indicator were excluded: 9,522 of 20,336 stays in hospital A (992 of them septic) and 6,095 of 20,000 in hospital B (324 septic). Because exclusion was far more common in A, the analysed A cohort may be selected differently from the B cohort (see Limitations). The four cells (A_MICU, A_SICU, B_MICU, B_SICU) contain 24,719 patients; their characteristics, hourly missingness and per-split septic counts are in Supplementary Table S14 (Section S14). Within each hospital, patients were split 60/20/20 into training, validation and test sets, stratified by ever-septic status. The split was pinned by checksum in version control (Supplementary Section S3). Test-split sizes are given in Table 1.

**Static sepsis task.** This task follows the protocol of the closest published study on these data [4]. One prediction was made per stay at hour 12 from a summary of the first 12 hours. The label was any positive SepsisLabel after hour 12. Eligible stays had at least 24 hourly records and no positive label in hours 1–12.

**Hypotension early warning across three databases.** The label was any hourly mean arterial pressure (MAP) < 65 mmHg in the next 6 hours, predicted at hours t = 6…42 of stays covering hour 48. A prediction hour was eligible if MAP was observed in hours t−1…t with the last value ≥ 65 mmHg and at least one MAP was observed in (t, t+6]. Hypotension early warning has a clinical precedent in this journal [19]. The cohorts were PhysioNet 2019 A and B and the PhysioNet/Computing in Cardiology Challenge 2012 data (site M), which the challenge describes as drawn from MIMIC-II. MIMIC-II was collected in ICUs of BIDMC [20], and hospital A is BIDMC [5]. A–M is therefore a same-institution shift across eras and data extractions, and only the B–M and A–B pairs are cross-institution. Only the 24 variables present in both challenge databases were used, so that a variable absent from a whole database could not act as a site flag.

**Table 1. Evaluation cohorts (test split).**

| Task | Cell | Test patients | Hourly prevalence (test) |
|---|---|---|---|
| Hourly sepsis | A_MICU | 1,056 | 2.71% |
| Hourly sepsis | A_SICU | 1,088 | 1.16% |
| Hourly sepsis | B_MICU | 1,400 | 1.33% |
| Hourly sepsis | B_SICU | 1,384 | 1.52% |

| Task | Cell | Train / validation / test patients | Test positive rows / rows |
|---|---|---|---|
| Hypotension | A_MICU | 793 / 302 / 258 | 1,712 / 7,956 |
| Hypotension | A_SICU | 804 / 258 / 269 | 3,154 / 7,728 |
| Hypotension | B_MICU | 938 / 318 / 310 | 1,764 / 9,848 |
| Hypotension | B_SICU | 1,063 / 349 / 322 | 1,716 / 10,804 |
| Hypotension | M_MICU | 2,496 / 833 / 833 | 6,178 / 25,235 |
| Hypotension | M_SICU | 2,037 / 680 / 680 | 3,614 / 22,057 |

### Outcome definition for the sepsis task

The challenge's SepsisLabel was used as provided [5]. For septic patients, the challenge defines a clinical onset time from Sepsis-3 criteria (suspected infection with an acute increase in SOFA score) and sets the hourly label to 1 from 6 hours before that onset onward. Septic stays are truncated after onset in the released challenge data. The primary endpoint, hour-level AUROC over all patient-hours, therefore includes the labelled hours after clinical onset as well as the six-hour early-warning window. A prospectively specified sensitivity analysis (pre-onset censoring) removed each septic patient's hours after the sixth positive hour. It keeps only the pre-onset early-warning window and all negative hours.

### Features and models

For each patient-hour, features used only data available up to that hour. They comprised the last observed value of each variable (forward-filled within patient); 6-hour rolling mean, minimum, maximum and difference for seven core vital signs; two measurement-process features per variable (hours since last observation and number of observations in the past 24 hours); and context (age, sex, ICU length of stay so far, time from hospital to ICU admission). This gives 134 features for the hourly sepsis task.

LightGBM (learning rate 0.05, minimum child samples 100, feature and bagging fraction 0.8, L2 penalty 1.0) chose the number of leaves from {15, 63, 255}, with the number of rounds set by early stopping on the source cell's validation split. Missing values were handled natively by LightGBM. L2-penalised logistic regression chose C from {0.01, 0.1, 1.0} on the same validation split, after clipping at the source's 0.5th/99.5th percentiles, median imputation with missingness indicators, and standardisation, all fitted on source training rows. Both model classes thus had three configurations, selected only on source-cell validation data. Because both grids were often at their boundary, a later prospectively specified analysis widened them to five configurations each: leaves {4, 7, 15, 63, 255} and C {0.0001, 0.001, 0.01, 0.1, 1.0}. The static task used elastic-net logistic regression.

### Design and primary estimand

Let a cell be a unit u ∈ {MICU, SICU} in hospital h ∈ {A, B} (Figure 1). For target cell t, the transport gap from source s is AUROC_t(local model) − AUROC_t(model trained on s). The W source is the other unit in the same hospital and the X source is the same unit in the other hospital. The site excess in t is D(t) = gap_X(t) − gap_W(t) = AUROC_t(W source) − AUROC_t(X source); the local model cancels out. The primary statistic D is the mean of D(t) over the four target cells. Each source cell is the W source for one target and the X source for another, so an additive source-quality effect and an additive target-difficulty effect cancel in the mean.

We interpret D as the excess transport loss of a hospital change over the largest within-hospital population changes available. It is not a causal effect of the hospital. A hospital change in these data is also a much larger distributional shift than any within-hospital change (see Results), and D cannot separate the two.

**Figure 1.** Design. Each target cell (shaded) is evaluated with its local model, a model from the other unit of the same hospital (W), a model from the same unit of the other hospital (X) and a model from the other unit of the other hospital (XX). D(t) = AUROC_t(W) − AUROC_t(X), averaged over the four target cells. (figures/fig1_design.png)

### Hypotheses

All hypotheses, their category and their plan label are listed in Table 2. The primary hypothesis was that D > 0 for each model class on the hourly sepsis task. Secondary hypotheses were specified in later plan versions, each written before its jobs ran:
- other within-hospital controls (age band < 65 vs ≥ 65; ICU admission within 24 hours of hospital admission vs later);
- training on size-matched source cells;
- a mechanism contrast (all-feature D minus vitals-only D);
- the static task;
- a dose–response control;
- the hypotension task;
- the few-label updating method;
- pre-onset censoring;
- sensitivity at a source-fixed threshold;
- logistic regression with encoding repairs;
- widened tuning grids.

The **unlabelled fixes** were applied cumulatively to LightGBM:
1. *harmonisation*: calcium values < 2 set to missing, age floored at both sites, end-tidal CO2 dropped;
2. removal of all measurement-process features;
3. per-hospital quantile normalisation fitted on unlabelled training rows.

For **label-free estimation**, the observed transported AUROC was compared with three estimates: the developer's internal AUROC; the model-implied AUROC from target predictions alone; and importance-weighted AUROC with weights from a domain classifier. The pre-specified criterion was that at least half of the transfer × seed cases had an absolute error > 0.03 for every estimator. For a **few-label check**, the AUROC on n labelled target patients (n ∈ {50, 100, 200, 400}) was compared with the AUROC on a disjoint half-sample of the target.

The **dose–response control** defined eight further within-hospital partitions before they were run: sex; age ≥ 50; age ≥ 75; ICU admission within 6 hours; length of stay ≥ 48 hours; and three random halves. It measured shift size without labels with a domain classifier and tested whether cross-hospital gaps lay above the within-hospital gap–shift line.

For the **hypotension task**, each target had one W and two X sources, and D9 was the mean over targets of (mean X gap − W gap). D9 was also estimated per site pair.

For the **operating-metric analysis**, a threshold was fixed in each source cell at 80% hour-level sensitivity on that cell's own evaluation patients. Sensitivity, positive predictive value (PPV) and alerts per 100 patient-hours were then compared between W and X transfers. Calibration (Brier score, calibration-in-the-large as mean predicted minus observed risk, and calibration slope [21]) was summarised descriptively. The updating method is described in Supplementary Section S10.

### Statistical analysis

Inference used a patient-cluster bootstrap within each target cell. Patients were resampled, the same resample was applied to every model compared, seeds were averaged inside each replicate, and the statistic was averaged over target cells. Confirmatory analyses used 2000 resamples (400 for patient-level AUROC). Per-plan p-values were 2·min(P(D* ≤ 0), P(D* ≥ 0)) from the percentile bootstrap distribution, with a floor of 0.0005. Holm correction was applied within each plan's family of tests. A confirmed result required a Holm-adjusted p < 0.05, a 95% CI excluding 0 and an estimate in the hypothesised direction. As a sensitivity analysis added after all confirmations, a single Holm correction was applied across all 36 confirmatory tests of the study using one-sided p-values in each hypothesis's direction ("study-wide Holm"; Supplementary Table S12).

The sample size was fixed by the open data. No formal sample-size calculation was done, and precision is shown by the confidence intervals. LightGBM was fitted with five seeds per source cell (100–104) for confirmation. Logistic regression is deterministic in our implementation: the five seeds gave identical predictions, so they are not replicates. The bootstrap resamples target evaluation patients only. It does not capture variability from the finite training sets or from the choice of hospitals, and with two hospital systems the between-hospital variance cannot be estimated. All inference is conditional on these two hospitals and these fitted models.

### Prospective specification

Each analysis plan (plan versions v2 to v11) was written and committed to version control before any of its jobs ran. Each analysis script was frozen at a recorded commit after its exploration run on validation data and before its confirmation run on the test split. Confirmation runs went ahead whatever the exploration result. Commit hashes and dates are listed in Supplementary Table S2. Exploration used seeds 0–2 on validation splits and confirmation used seeds 100–104 on test splits. The plans were not deposited in a public registry. Their timing can be verified only from the repository history. The first plan (v1) is evidenced only by a commit that also contains exploration results (Supplementary Section S2).

### Use of artificial intelligence

The study was planned, coded, run and analysed, and this manuscript was drafted, by an autonomous AI research agent (Claude, Anthropic), working under a written protocol. The protocol required prospectively specified plans, frozen analysis code, a research log and an automated check that every number in the manuscript traces to a result file. The AI agent is not an author. The human authors must verify the data, the code, the results and every reference before submission. [PLACEHOLDER: human authors' verification statement, stating what each author checked.]

### Patient and public involvement

Patients and the public were not involved in this study.

---

## Results

### Primary analysis

Table 2 summarises every prospectively specified test; Figure 2 shows all site-excess contrasts.

**Table 2. Hypotheses, category and confirmatory results (test split).** Estimates are AUROC differences unless stated. Holm p values are within plan and study-wide (m = 36, one-sided).

| Hypothesis (plan label) | Category | Plan | Model | Estimate [95% CI] | Holm p, within plan | Holm p, study-wide | Verdict |
|---|---|---|---|---|---|---|---|
| Site excess, hourly sepsis, ICU-unit control (H1) | Primary | v2 | LightGBM | 0.026 [0.005, 0.049] | 0.018 | 0.180 | Confirmed within plan; not robust |
| | | | LR | 0.063 [0.031, 0.098] | 0.0015 | 0.0090 | Confirmed |
| Unlabelled fixes reduce D (H2) | Secondary | v2 | LightGBM | share removed 0.85 [0.26, 3.13] | 0.010 | 0.110 | Passed as specified; an artefact (no cross-hospital gain) |
| Label-free estimates err > 0.03 in ≥ half of transfers (H3) | Secondary | v2 | Both | share 0.77–1.00 | — | — | Supported |
| Age-band control (H4) | Secondary | v3 | LightGBM | 0.058 [0.045, 0.072] | 0.0035 | 0.0090 | Confirmed (weak control) |
| | | | LR | 0.091 [0.069, 0.113] | 0.0035 | 0.0090 | Confirmed (weak control) |
| Admission-route control (H4) | Secondary | v3 | LightGBM | 0.023 [0.008, 0.038] | 0.0060 | 0.0250 | Confirmed |
| | | | LR | 0.081 [0.056, 0.107] | 0.0035 | 0.0090 | Confirmed |
| Mechanism: all-feature minus vitals-only D (H5) | Secondary | v3 | LightGBM | 0.018 [−0.001, 0.036] | 0.064 | 0.5015 | Not confirmed |
| Size-matched training (H6) | Secondary | v3 | LightGBM | 0.023 [0.002, 0.045] | 0.064 | 0.304 | Not confirmed |
| | | | LR | 0.062 [0.030, 0.095] | 0.0035 | 0.0090 | Confirmed |
| Static 12-hour task, unit and route controls (H7) | Secondary | v4 | Both | 0.023 to 0.054 (4 tests) | ≥ 0.060 | ≥ 0.1575 | Not confirmed (0 of 4) |
| Dose–response residual above within-hospital line (H8) | Secondary | v5 (v8) | LightGBM | −0.152 [−1.621, −0.051] | — | 1.000 | Not supported |
| Site excess, hypotension, three databases (H9) | Secondary | v6 (v8) | LightGBM | −0.0007 [−0.0034, 0.0020] | 0.59 | 1.000 | Not confirmed |
| | | | LR | 0.0159 [0.0111, 0.0207] | 0.001 | 0.0090 | Confirmed |
| Practice-restricted update beats best baseline (H12) | Secondary | v7 (v9) | LightGBM | sepsis −0.0122 [−0.0234, −0.0010]; hypotension −0.0065 [−0.0078, −0.0051] | — | 1.000 | Not supported (worse than baseline) |
| Pre-onset censoring (H15) | Secondary | v10 | LightGBM | 0.0187 [−0.0053, 0.0421] | 0.248 | 0.868 | Not confirmed |
| | | | LR | 0.0593 [0.0249, 0.0928] | 0.0030 | 0.0135 | Confirmed |
| Sensitivity at source-fixed threshold, W − X (H16) | Secondary | v10 | LightGBM | 0.0668 [0.0297, 0.1053] | 0.0020 | 0.0090 | Confirmed |
| | | | LR | 0.0062 [−0.0444, 0.0564] | 0.803 | 1.000 | Not confirmed |
| LR with encoding repairs (H17) | Secondary | v11 | LR | 0.0626 [0.0290, 0.0965] | 0.0015 | 0.0090 | Confirmed |
| Widened, equal-size tuning grids (H18) | Secondary | v11 | LightGBM | 0.0373 [0.0168, 0.0604] | 0.0020 | 0.0135 | Confirmed |
| | | | LR | 0.0440 [0.0131, 0.0766] | 0.0050 | 0.0600 | Confirmed within plan; not study-wide |
| Hypotension by site pair (H9b); feature-group D; benefit of pooling other-hospital data; updating ablations (H13, H14); calibration and alert burden | Exploratory / descriptive | v3–v10 | — | see text and Supplement | — | — | — |

Plan v5 (dose–response), v6 (hypotension) and v7 (updating) were confirmed under plans v8 and v9. The label H11 was not assigned. LR, logistic regression; W, other unit of the same hospital; X, same unit of the other hospital.

On the test split, moving a model to the other hospital cost more AUROC than moving it to the other unit of the same hospital, for both model classes (Table 3). D was 0.063 [0.031, 0.098] for logistic regression (Holm p = 0.0015) and 0.026 [0.005, 0.049] for LightGBM (Holm p = 0.018). The site gap was 2.21 times the unit gap for logistic regression and 1.59 times for LightGBM. D was positive in all four target cells for both models, ranging from 0.026 to 0.097 for logistic regression and from 0.016 to 0.036 for LightGBM (Supplementary Table S5). Patient-level AUROC gave the same direction. Validation estimates were larger than test estimates (Supplementary Section S4).

**Table 3. Primary analysis: transport gaps on the hourly sepsis task (AUROC, local − transported; mean of four target cells; test split).**

| Model, level | Unit gap (W) [95% CI] | Site gap (X) [95% CI] | D = site − unit [95% CI] | p (bootstrap) | Site/unit ratio |
|---|---|---|---|---|---|
| LightGBM, hour | 0.045 [0.027, 0.061] | 0.071 [0.053, 0.090] | 0.026 [0.005, 0.049] | 0.0180 | 1.59 |
| LightGBM, patient | 0.048 [0.025, 0.072] | 0.087 [0.062, 0.110] | 0.039 [0.010, 0.067] | 0.0150 | 1.82 |
| LR, hour | 0.052 [0.027, 0.077] | 0.116 [0.087, 0.146] | 0.063 [0.031, 0.098] | 0.0005 | 2.21 |
| LR, patient | 0.053 [0.025, 0.079] | 0.101 [0.069, 0.132] | 0.048 [0.014, 0.081] | 0.0025 | 1.89 |

Hour level: 2000 cluster-bootstrap resamples, LightGBM seeds 100–104. Patient level: 400 resamples (smallest attainable p 0.0025). LR, logistic regression.

### Robustness of the primary result

The two model classes behaved differently (Table 2; Figure 2).

**Logistic regression.** The site excess held in every robustness analysis:
- study-wide Holm correction (adjusted p = 0.0090);
- pre-onset censoring (D 0.0593 [0.0249, 0.0928], Holm p = 0.0030; study-wide 0.0135);
- encoding repairs (D 0.0626 [0.0290, 0.0965], Holm p = 0.0015; study-wide 0.0090), nearly identical to the unrepaired estimate;
- widened grids (D 0.0440 [0.0131, 0.0766], Holm p = 0.0050). This analysis did not survive study-wide correction (0.0600);
- size-matched source cells (0.062 [0.030, 0.095]);
- admission-route control (0.081 [0.056, 0.107]);
- age-band control (0.091 [0.069, 0.113]).

Age is a weak control, because a model trained on one age band lost almost nothing on the other within a hospital (within-hospital gap 0.003 for logistic regression and 0.004 for LightGBM; Supplementary Section S7). The age-band test therefore mainly re-tests that the site gap is positive. With the widened grid, logistic regression chose interior values (C = 0.001 in three of four source cells).

**LightGBM.** The primary AUROC excess was confirmed within its pre-specified family but was not robust:
- It did not survive study-wide Holm correction (0.180).
- It was not confirmed under pre-onset censoring (D 0.0187 [−0.0053, 0.0421], Holm p = 0.248).
- It was not confirmed with size-matched source cells (0.023 [0.002, 0.045], Holm p = 0.064). The point estimate barely moved, but the interval widened.

The excess was confirmed with widened tuning grids, with a larger estimate (D 0.0373 [0.0168, 0.0604], Holm p = 0.0020; study-wide 0.0135). However, the selected number of leaves sat at the new lower edge of the grid (4 leaves) in 12 of 20 fits, so the grid still truncated LightGBM's optimum. The excess was also confirmed with the admission-route control (0.023 [0.008, 0.038], study-wide 0.0250) and the age-band control (0.058 [0.045, 0.072]).

**Figure 2.** Site excess D (point estimate and 95% bootstrap CI, test split) for every confirmatory contrast, by model class. Labels in parentheses refer to Table 2. (figures/fig2_forest.png)

### Operating metrics and calibration

At a threshold fixed at 80% sensitivity in the source cell, the two model classes failed in different ways when moved to another hospital (Table 4).

**LightGBM.** Models from the other hospital detected fewer septic hours: sensitivity was 0.7342 against 0.8009 for models from the other unit, 6.7 percentage points lower (Holm p = 0.0020). They also produced slightly fewer alerts (38.5 vs 41.4 per 100 patient-hours), with no difference in PPV or Brier score.

**Logistic regression.** Sensitivity did not differ (0.7243 vs 0.7305). Models from the other hospital raised more alerts (56.9 vs 41.8 per 100 patient-hours) at lower PPV (0.0229 vs 0.0300). Their calibration was also worse: calibration-in-the-large 0.0162 vs 0.0029 (over-prediction), Brier score 0.0226 vs 0.0176 and calibration slope 0.408 vs 0.603.

For both model classes, the calibration slope of transported models was below 1 for W and X sources alike.

**Table 4. Operating metrics and calibration of transported models on the hourly sepsis task (test split; mean of four target cells; threshold fixed at 80% sensitivity in the source cell).**

| Model | Metric | W source | X source | W − X [95% CI] |
|---|---|---|---|---|
| LightGBM | Sensitivity | 0.8009 | 0.7342 | 0.0668 [0.0297, 0.1053] |
| LightGBM | PPV | 0.0327 | 0.0332 | −0.0005 [−0.0023, 0.0015] |
| LightGBM | Alerts per 100 patient-hours | 41.41 | 38.53 | 2.87 [1.99, 3.79] |
| LightGBM | Brier score | 0.0169 | 0.0172 | −0.0003 [−0.0010, 0.0003] |
| LightGBM | Calibration-in-the-large | 0.0046 | 0.0031 | 0.0016 [0.0000, 0.0030] |
| LightGBM | Calibration slope (point) | 0.816 | 0.713 | 0.103 |
| LR | Sensitivity | 0.7305 | 0.7243 | 0.0062 [−0.0444, 0.0564] |
| LR | PPV | 0.0300 | 0.0229 | 0.0071 [0.0046, 0.0095] |
| LR | Alerts per 100 patient-hours | 41.75 | 56.86 | −15.11 [−16.23, −13.92] |
| LR | Brier score | 0.0176 | 0.0226 | −0.0051 [−0.0076, −0.0031] |
| LR | Calibration-in-the-large | 0.0029 | 0.0162 | −0.0133 [−0.0165, −0.0105] |
| LR | Calibration slope (point) | 0.603 | 0.408 | 0.195 |

Only sensitivity was tested (Table 2); other rows are descriptive. Calibration-in-the-large is mean predicted minus observed risk. LR, logistic regression; PPV, positive predictive value.

### Shift magnitude: the dose–response control

The dose–response control could not separate a hospital effect from shift size. The within-hospital partitions produced shifts with domain AUC 0.49–0.97, whereas every cross-hospital pair had domain AUC ≥ 0.9993. On the KL-type scale the ranges were −0.02 to 8.40 within hospitals and 20.0 to 22.8 across them. The primary residual was negative (−0.152 [−1.621, −0.051]), which reflects linear extrapolation across the gap between the two ranges. It is not evidence that hospitals cost less than their shift predicts. The three sensitivity specifications were null. The within-hospital correlation between gap and shift size was weak (r = 0.29 on the KL-type scale, 0.25 on domain AUC).

The analysis has further defects:
- The KL-type measure is bounded by the probability clipping used to compute it, and the cross-hospital values lie close to that bound.
- The cross-hospital points come from the same two hospitals seen through different partitions, so they are not independent.
- The "no-extrapolation" comparison failed: the mean site gap (0.062) was smaller than the within-hospital gap of the length-of-stay partition (0.198). Its partition-bootstrap probability equals (10/11)^11, the chance that one particular partition is left out of a resample of 11 partitions, and is uninformative.

Details are in Supplementary Section S8.

### Unlabelled fixes and label-free estimation

The pre-specified share of the site excess removed by the three fixes was 0.85 [0.26, 3.13] (Holm p = 0.010 for "D reduction > 0"). The fixes did not make models transfer better, however. Mean AUROC of models from the other hospital was unchanged (0.763 without fixes, 0.762 with all three). D shrank because AUROC within the developing hospital fell: unit-source AUROC went from 0.790 to 0.766 and local AUROC from 0.834 to 0.813. Harmonisation alone removed nothing (share −0.07 [−0.62, 0.26]). We therefore read this result as negative (Supplementary Section S6).

Every label-free estimator missed the observed transported AUROC by more than 0.03 in 77–100% of transfer × seed cases. The developer's internal AUROC was optimistic, with a mean error of +0.072 for LightGBM and +0.097 for logistic regression. With 400 labelled local patients, the local AUROC fell within ±0.03 of an independent half-sample AUROC in 41% (LightGBM) and 37% (logistic regression) of draws. This split-half comparison contains two sampling errors and so understates the precision of a single local sample (Supplementary Section S6).

### Mechanism, static task and hypotension task

The pre-specified mechanism contrast was not confirmed (D_all − D_vitals 0.018 [−0.001, 0.036], Holm p = 0.064). Descriptively, a model using only measurement-process features had the largest site excess (0.046 [0.022, 0.070]), and vitals-only, labs-only and no-process models had D of 0.008–0.009 with intervals including 0.

On the static 12-hour task none of four tests was confirmed. All estimates were positive, but test cells held only about 25–60 septic stays.

On the hypotension task, LightGBM showed almost no transport loss of any kind (mean gaps W 0.0053, X 0.0045, XX 0.0067) and no site excess. Logistic regression showed a site excess (D9 0.0159 [0.0111, 0.0207]). Two pairs carried this excess: A–B (0.0127 [0.0034, 0.0217], Holm p = 0.030; study-wide 0.069) and B–M (0.0296 [0.0230, 0.0361], Holm p = 0.003). The A–M pair did not (0.0055 [−0.0008, 0.0116], Holm p = 0.356). For logistic regression, A↔M gaps were smaller than B↔M gaps (−0.0193 [−0.0285, −0.0104]). Because A and M are both BIDMC, the A–M contrast is a same-institution shift across eras and extractions. The pattern fits that reading: little or no excess within BIDMC, and a clear excess only for the cross-institution pairs.

### Few-label updating

The updating method (SPRU) was worse than the best pre-specified baseline on both tasks: pooled retraining for sepsis (−0.0122 [−0.0234, −0.0010]; pooled 0.7624 vs SPRU 0.7503 at 100 local patients) and the unchanged source model for hypotension (−0.0065 [−0.0078, −0.0051]). Pooled retraining on source data plus local patients was the best sepsis updating strategy at every n ≥ 200 (Supplementary Section S10).

---

## Discussion

### Principal findings

In two US hospital systems and on hourly sepsis early warning, a model moved to the other hospital lost more discrimination than a model moved to another ICU unit, age band or admission route within its own hospital. For logistic regression this excess, about 0.06 AUROC, held in every prospectively specified robustness analysis we ran: study-wide correction, censoring to the pre-onset window, encoding repairs, size matching and wider tuning grids. Only the widened-grid analysis failed study-wide correction. A smaller excess appeared on a hypotension task. For LightGBM the AUROC excess was smaller and fragile. It passed within its pre-specified family and with wider grids, but not under study-wide correction or pre-onset censoring. In operating terms, a LightGBM model from the other hospital missed 6.7 percentage points more septic hours at a source-fixed threshold. A logistic-regression model from the other hospital kept its sensitivity but raised many more alerts and was worse calibrated. Unlabelled fixes did not improve cross-hospital transport. A receiving hospital could not estimate the loss without its own labels.

### What D can and cannot show

D compares a hospital change with the largest within-hospital population changes available, and on these data the two differ in size. A domain classifier separated the hospitals almost perfectly and the within-hospital groups far less well. Our dose–response control was meant to place hospital transfers on a within-hospital gap–shift curve, but it could not do so: the shift ranges did not overlap, the shift measure was bounded by probability clipping, and the cross-hospital points came from only two hospitals. D therefore cannot be separated from shift magnitude on these data. The defensible statement is that the hospital change cost more than any within-hospital change we could construct, not that the excess is caused by the hospital. Part of the hospital change is encoding. We repaired the obvious artefacts (age precision, a variable never recorded in one hospital, probable mixed calcium units), and logistic-regression D did not change. Charting resolution and other encoding differences remain. Testing a hospital change against within-hospital controls of matched shift size would require a within-hospital change of comparable magnitude, such as a change of record system [18], or many hospitals with unit labels. Neither is available in open data.

The logistic-regression per-cell results were not additive. In both MICU targets, the source from the other hospital and other unit outperformed the same-unit source from the other hospital (Supplementary Table S5). A simple "site plus unit" account does not explain this, and the encoding repairs did not remove it.

### Comparison with prior work

The direction of the result agrees with qualitative comparisons of within- and across-hospital transfer [17], with multi-database ICU studies [16] and with work arguing that site-specific practice imprints clinical data [22,23]. It also agrees with attempts to explain cross-hospital heterogeneity by geographic and temporal validation [14] or by variable-level shift analysis [15]. What the crossed design adds is a contrast with a confidence interval that needs no covariate overlap. Its limitation, shared with the decomposition methods [8–13], is that it cannot identify why hospitals differ.

The negative secondary results replicate known findings. Unlabelled domain generalisation and adaptation methods have mostly failed under clinical shift [24–26], and here encoding repair, removal of process features and per-hospital normalisation did not improve cross-hospital AUROC, although removing measurement counts reduced a cross-database drop in one study (preprint) [27]. Label-free performance estimators need overlap [28–30]. With hospitals separable at domain AUC near 1, their failure here is expected, and our result illustrates the practical consequence rather than revealing a new limitation. That pooling a few local patients with source data beat restricted updating replicates earlier work on multi-hospital transfer learning [31], site-specific customisation [32], multi-site sepsis prediction [33] and classical updating methods [34–36], and agrees with comparisons of local updating strategies for sepsis models [37,38]. SPRU, the restricted method we derived from our diagnosis, added nothing.

The operating-metric results matter clinically because calibration and alert burden, not AUROC alone, decide whether a transported model is usable [21]. For logistic regression, the hospital change appeared mainly as systematic over-prediction and a larger alert load at unchanged sensitivity. Recalibration on local data might address this. For LightGBM it appeared as lost sensitivity at the imported threshold.

### Clinical implications

A model that transfers acceptably between units of its developing hospital can still lose 0.071 (LightGBM) or 0.116 (logistic regression) AUROC at another hospital. In this study a receiving hospital could not predict that loss from unlabelled data or from the developer's internal validation, and small labelled samples gave imprecise estimates. Thresholds and calibration also need local checking, because the alert burden or the sensitivity at the imported threshold changed with the hospital. These results support local labelled evaluation of an imported sepsis model, including calibration and alert rates at the intended threshold, before clinical use.

### Limitations

- **Two hospital systems.** Only two hospital systems contribute to the sepsis results, so every inference is about these two institutions. Between-hospital variance cannot be estimated.
- **Site M is not independent.** It is drawn from BIDMC ICUs, as is hospital A, and patient overlap between A and M cannot be excluded.
- **Larger databases not used.** Multi-hospital databases with unit labels, where D could be estimated across many hospital pairs, require credentialed access that was not available. The open eICU demonstration subset has too few events per hospital × unit cell (Supplementary Section S1).
- **Uncertainty is understated.** The bootstrap ignores training-set variability. Logistic-regression seeds are not replicates, and LightGBM seeds vary only subsampling on the same training patients.
- **Shift magnitude.** The site excess cannot be separated from shift magnitude (see above).
- **Tuning grids.** LightGBM's widened-grid optimum often sat at the new lower edge.
- **Admission-route control.** Admission route is defined by a variable that is also a model feature.
- **Outcome label.** The challenge label is derived from data that depend on local practice, the data are several years old, and the label may not match current Sepsis-3 operationalisations. The primary hour-level AUROC includes post-onset hours. The pre-onset analysis addresses this, and LightGBM's excess did not survive it.
- **Selective exclusion.** Stays without a unit indicator were excluded: 9,522 of 20,336 in hospital A and 6,095 of 20,000 in hospital B (Supplementary Table S14). The exclusion is larger in A and may select the analysed cohorts differently by hospital, which could inflate or deflate the site contrast; we did not test a sensitivity analysis with imputed units.
- **Model coverage.** Only two model classes were studied. Deep sequence models were not tested, and subgroup performance by sex or age was not assessed.

---

## Conclusions

On open data from two US hospital systems, a hospital change cost hourly sepsis early-warning models more discrimination than any within-hospital population change we could construct. The result was robust for logistic regression and less robust for LightGBM. Whether this reflects the hospital itself or the larger size of between-hospital shift cannot be determined from these data. Unlabelled fixes did not recover the loss and label-free estimates did not reveal it. When moved between hospitals, logistic regression mainly over-predicted risk and raised more alerts, and LightGBM lost sensitivity at the imported threshold. Imported models should be evaluated on local labelled data, including calibration and alert burden at the intended threshold, before clinical use.

---

## Declarations

**Ethics approval and consent to participate.** [PLACEHOLDER for the human authors: institutional statement.] The study used only de-identified, openly available data from PhysioNet, used under the PhysioNet data terms.

**Consent for publication.** Not applicable. [PLACEHOLDER: to be confirmed by the authors.]

**Availability of data and materials.** The PhysioNet/Computing in Cardiology Challenge 2019 data are available from PhysioNet under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). The PhysioNet/Computing in Cardiology Challenge 2012 data are available from PhysioNet; licence to be verified by the authors. Download commands for both datasets are given in the repository README.

**Code availability.** All code, configuration files, pinned splits, analysis plans (plan versions v2 to v11 and their confirmation phases), frozen analysis scripts, result files and prediction files are in the project repository, with a fresh-clone reproduction script. Repository URL and archive DOI: [PLACEHOLDER: to be completed by the authors].

**Competing interests.** [PLACEHOLDER: to be completed by the authors.]

**Funding.** [PLACEHOLDER: to be completed by the authors.]

**Authors' contributions.** [PLACEHOLDER: to be completed by the authors. The AI research agent that performed the work (see Methods, Use of artificial intelligence) is not an author.]

**Acknowledgements.** [PLACEHOLDER: to be completed by the authors.]

---

## References

References were generated from Crossref and arXiv metadata for each identifier. Preprints are marked. References 39, 40, 41, 42, 43 are cited in the Supplementary material only.

1. Allyn J, Oliver M, Cerveau R, et al. Multi-source data integration through pooling and transfer learning improves generalizability and specialization of deep learning models for ICU mortality and length of stay prediction: a four-database external validation study. Crit Care. 2026;30(1):364. doi:10.1186/s13054-026-06034-5
2. Lim L, Gim U, Cho K, et al. Real-time machine learning model to predict short-term mortality in critically ill patients: development and international validation. Crit Care. 2024;28(1):76. doi:10.1186/s13054-024-04866-7
3. Guan C, Gong A, Zhao Y, et al. Interpretable machine learning model for new-onset atrial fibrillation prediction in critically ill patients: a multi-center study. Crit Care. 2024;28(1):349. doi:10.1186/s13054-024-05138-0
4. Aaron SA, Abir SH, Newaz A, et al. When Missingness Identifies the Hospital: Bidirectional External Validation of Prediction and Explanation Transport in Sepsis AI. Preprints.org [preprint]. 2026. doi:10.20944/preprints202610.1449.v1
5. Reyna MA, Josef CS, Jeter R, et al. Early Prediction of Sepsis From Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019. Critical Care Medicine. 2020;48(2):210-217. doi:10.1097/ccm.0000000000004145
6. Vergouwe Y, Moons KGM, Steyerberg EW. External Validity of Risk Models: Use of Benchmark Values to Disentangle a Case-Mix Effect From Incorrect Coefficients. American Journal of Epidemiology. 2010;172(8):971-980. doi:10.1093/aje/kwq223
7. Debray TPA, Vergouwe Y, Koffijberg H, et al. A new framework to enhance the interpretation of external validation studies of clinical prediction models. Journal of Clinical Epidemiology. 2015;68(3):279-289. doi:10.1016/j.jclinepi.2014.06.018
8. Nieboer D, van der Ploeg T, Steyerberg EW. Assessing Discriminative Performance at External Validation of Clinical Prediction Models. PLoS ONE. 2016;11(2):e0148820. doi:10.1371/journal.pone.0148820
9. Pfeiffer RM, Chen Y, Gail MH, et al. Accommodating population differences when validating risk prediction models. Statistics in Medicine. 2022;41(24):4756-4780. doi:10.1002/sim.9447
10. de Jong VMT, Hoogland J, Moons KGM, et al. Propensity-based standardization to enhance the validation and interpretation of prediction model discrimination for a target population. Statistics in Medicine. 2023;42(19):3508-3528. doi:10.1002/sim.9817
11. Cai T, Namkoong H, Yadlowsky S. Diagnosing Model Performance Under Distribution Shift. Operations Research. 2026;74(2):898-916. doi:10.1287/opre.2023.0217
12. Zhang H, Singh H, Ghassemi M, et al. "Why did the Model Fail?": Attributing Model Performance Changes to Distribution Shifts. arXiv [preprint]. 2022. arXiv:2210.10769
13. Feng J, Singh H, Xia F, et al. A hierarchical decomposition for explaining ML performance discrepancies. arXiv [preprint]. 2024. arXiv:2402.14254
14. Austin PC, van Klaveren D, Vergouwe Y, et al. Geographic and temporal validity of prediction models: different approaches were useful to examine model performance. Journal of Clinical Epidemiology. 2016;79:76-85. doi:10.1016/j.jclinepi.2016.05.007
15. Singh H, Mhasawade V, Chunara R. Generalizability challenges of mortality risk prediction models: A retrospective analysis on a multi-center database. PLOS Digit Health. 2022;1(4):e0000023. doi:10.1371/journal.pdig.0000023
16. Rockenschaub P, Hilbert A, Kossen T, et al. The Impact of Multi-Institution Datasets on the Generalizability of Machine Learning Prediction Models in the ICU. Critical Care Medicine. 2024;52(11):1710-1721. doi:10.1097/ccm.0000000000006359
17. Futoma J, Simons M, Doshi-Velez F, et al. Generalization in Clinical Prediction Models: The Blessing and Curse of Measurement Indicator Variables. Critical Care Explorations. 2021;3(7):e0453. doi:10.1097/cce.0000000000000453
18. Gong JJ, Naumann T, Szolovits P, et al. Predicting Clinical Outcomes Across Changing Electronic Health Record Systems. Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. 2017:1497-1505. doi:10.1145/3097983.3098064
19. Chiang DH, Jiang Z, Tian C, et al. Development and validation of a dynamic early warning system with time-varying machine learning models for predicting hemodynamic instability in critical care: a multicohort study. Crit Care. 2025;29(1):318. doi:10.1186/s13054-025-05553-x
20. Saeed M, Villarroel M, Reisner AT, et al. Multiparameter Intelligent Monitoring in Intensive Care II: A public-access intensive care unit database*. Critical Care Medicine. 2011;39(5):952-960. doi:10.1097/CCM.0b013e31820a92c6
21. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17(1):230. doi:10.1186/s12916-019-1466-7
22. Lasko TA, Strobl EV, Stead WW. Why do probabilistic clinical models fail to transport between sites. npj Digit. Med. 2024;7(1):53. doi:10.1038/s41746-024-01037-4
23. Agniel D, Kohane IS, Weber GM. Biases in electronic health record data due to processes within the healthcare system: retrospective observational study. BMJ. 2018:k1479. doi:10.1136/bmj.k1479
24. Guo LL, Pfohl SR, Fries J, et al. Evaluation of domain generalization and adaptation on improving model robustness to temporal dataset shift in clinical medicine. Sci Rep. 2022;12(1):2726. doi:10.1038/s41598-022-06484-1
25. Zhang H, Dullerud N, Seyyed-Kalantari L, et al. An empirical framework for domain generalization in clinical settings. Proceedings of the Conference on Health, Inference, and Learning. 2021:279-290. doi:10.1145/3450439.3451878
26. Londschien M, Burger M, Rätsch G, et al. Domain generalization and adaptation in intensive care with anchor regression. RSS: Data Science and Artificial Intelligence. 2026;2(1):udag001. doi:10.1093/rssdat/udag001
27. Yamamoto R, Wu F, Sprehe LK, et al. Observation-process features are associated with larger domain shift in sepsis mortality prediction: a cross-database evaluation using MIMIC-IV and eICU-CRD. medRxiv [preprint]. 2026. doi:10.64898/2026.04.05.26350209
28. Garg S, Balakrishnan S, Lipton ZC, et al. Leveraging Unlabeled Data to Predict Out-of-Distribution Performance. arXiv [preprint]. 2022. arXiv:2201.04234
29. Flühmann T, Bissoto A, Hoang T, et al. Label-free estimation of clinically relevant performance metrics under distribution shifts. arXiv [preprint]. 2025. arXiv:2507.22776
30. El-Hay T, Reps JM, Yanover C. Extensive benchmarking of a method that estimates external model performance from limited statistical characteristics. npj Digit. Med. 2025;8(1):59. doi:10.1038/s41746-024-01414-z
31. Wiens J, Guttag J, Horvitz E. A study in transfer learning: leveraging data from multiple hospitals to enhance hospital-specific predictions. Journal of the American Medical Informatics Association. 2014;21(4):699-706. doi:10.1136/amiajnl-2013-002162
32. Yang J, Soltan AAS, Clifton DA. Machine learning generalizability across healthcare settings: insights from multi-site COVID-19 screening. npj Digit. Med. 2022;5(1):69. doi:10.1038/s41746-022-00614-9
33. Moor M, Bennett N, Plečko D, et al. Predicting sepsis using deep learning across international sites: a retrospective development and validation study. eClinicalMedicine. 2023;62:102124. doi:10.1016/j.eclinm.2023.102124
34. Janssen KJM, Moons KGM, Kalkman CJ, et al. Updating methods improved the performance of a clinical prediction model in new patients. Journal of Clinical Epidemiology. 2008;61(1):76-86. doi:10.1016/j.jclinepi.2007.04.018
35. Su TL, Jaki T, Hickey GL, et al. A review of statistical updating methods for clinical prediction models. Stat Methods Med Res. 2018;27(1):185-197. doi:10.1177/0962280215626466
36. Binuya MAE, Engelhardt EG, Schats W, et al. Methodological guidance for the evaluation and updating of clinical prediction models: a systematic review. BMC Med Res Methodol. 2022;22(1):316. doi:10.1186/s12874-022-01801-8
37. Tranchellini F, Farag Y, Jutzeler C, et al. Evaluating deep learning sepsis prediction models in ICUs under distribution shift: a multi-centre retrospective cohort study. npj Digit. Med. 2026;9(1):306. doi:10.1038/s41746-026-02364-4
38. Chen Q, Li R, Lin C, et al. Transferability and interpretability of the sepsis prediction models in the intensive care unit. BMC Med Inform Decis Mak. 2022;22(1):343. doi:10.1186/s12911-022-02090-3
39. Kim C, Lee J, Lee K, et al. Domain Generalization under Sampling Pattern Shifts in Irregular Time Series. arXiv [preprint]. 2026. arXiv:2609.33279
40. Rockenschaub P, Xian Z, Zamanian A, et al. Robust prediction under missingness shifts. arXiv [preprint]. 2024. arXiv:2406.16484
41. Zhou H, Balakrishnan S, Lipton ZC. Domain Adaptation under Missingness Shift. arXiv [preprint]. 2022. arXiv:2211.02093
42. Sisk R, Sperrin M, Peek N, et al. Imputation and missing indicators for handling missing data in the development and deployment of clinical prediction models: A simulation study. Stat Methods Med Res. 2023;32(8):1461-1477. doi:10.1177/09622802231165001
43. Jeanselme V, Martin G, Sperrin M, et al. Prediction of Survival Outcomes under Clinical Presence Shift: A Joint Neural Network Architecture. arXiv [preprint]. 2025. arXiv:2508.05472
