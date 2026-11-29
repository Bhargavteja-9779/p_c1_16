# Hospital or patient population? A crossed site × ICU-unit design to locate the transport loss of sepsis early-warning models on open PhysioNet data

**Article type:** Research (draft for *Critical Care*)

**Authors:** to be completed by the authors

**Status of this draft:** all pre-registered confirmation runs (plans v2–v9) are complete and their results are final. Results labelled "exploration (validation)" are not confirmatory; each exploration is followed by its confirmation on the held-out test split.

---

## Abstract

**Background.** Machine-learning early-warning models for the intensive care unit (ICU) often lose discrimination when they are moved to another hospital. Published external validations report the size of the loss but rarely where it comes from. A hospital differs from another in its patients and in its practice (how and when things are measured and labelled), and the usual statistical tools for separating case mix from other effects need covariate overlap that ICU databases from different hospitals do not have.

**Methods.** We used the open PhysioNet/Computing in Cardiology 2019 sepsis data (hospital systems A and B, each with a medical (MICU) and surgical (SICU) ICU) and crossed hospital with ICU unit. For each target cell we compared the loss in hour-level AUROC when a model came from the other unit of the same hospital (a population shift with identical data encoding) with the loss when it came from the same unit of the other hospital. The difference, D = site gap − unit gap, estimates the excess transport loss attributable to the site. We fitted LightGBM and logistic regression with equal tuning budgets, used patient-level splits pinned in version control, and tested pre-registered hypotheses on a held-out test split with five fresh seeds (100–104), a patient-cluster bootstrap (2000 resamples) and Holm correction. Secondary pre-registered analyses tested three unlabelled "fixes", label-free estimators of transported AUROC, two further within-hospital control factors (age band, admission route), a feature-group mechanism contrast, size-matched training, a second sepsis task (one prediction per stay at hour 12) a dose-response control, a hypotension task across three databases and a practice-restricted local updating method (SPRU).

**Results.** Moving to the other hospital cost more than moving to the other unit: D = 0.026 [95% CI 0.005, 0.049] AUROC for LightGBM (Holm p = 0.018) and 0.063 [0.031, 0.098] for logistic regression (Holm p = 0.0015). Under a single Holm correction across all 32 confirmatory tests of the study (a post hoc sensitivity analysis), the logistic-regression result survived (p = 0.016) and the LightGBM result did not (p = 0.342). The site excess was also present with age band (D 0.058 and 0.091) and admission route (D 0.023 and 0.081) as the within-hospital control (all Holm p ≤ 0.006). Unlabelled fixes did not make models transfer better: the pre-specified "share of the site component removed" (0.85 [0.26, 3.13]) arose because within-hospital transfer degraded, while cross-site AUROC was unchanged. Label-free estimates of transported AUROC were off by more than 0.03 in 77–100% of transfers. The pre-specified mechanism contrast (all-feature minus vitals-only D, 0.018 [−0.001, 0.036], Holm p = 0.064) and the static 12-hour task (0 of 4 tests) were not confirmed. On test data, the dose-response control could not separate "site" from "large shift" (cross-hospital shifts lay outside the within-hospital range); for hypotension across three databases the site excess was confirmed for logistic regression (D 0.016 [0.011, 0.021], Holm p = 0.001) but not for LightGBM (−0.0007 [−0.0034, 0.0020]); and SPRU was worse than pooled retraining for sepsis (−0.012 [−0.023, −0.001]) and than no update for hypotension (−0.0065 [−0.0078, −0.0051]).

**Conclusions.** For hourly sepsis early warning on these open data, a hospital change costs more discrimination than a within-hospital population change, and unlabelled remedies or label-free estimates do not recover or reveal that loss. Whether this reflects something specific to the hospital or simply the larger size of between-hospital shift remains unresolved, and the effect was task- and model-dependent. Local labelled evaluation remains necessary before deployment; with few local labels, simple pooled retraining was the strongest updating strategy we tested.

**Keywords:** sepsis; early warning; external validation; transportability; dataset shift; machine learning; PhysioNet

---

## 1. Introduction

### 1.1 The problem

An early-warning model for sepsis is usually developed on data from one hospital and then offered to others. When it is validated elsewhere, its discrimination often falls. Recent machine-learning papers in this journal show the pattern repeatedly: a mortality model trained on MIMIC-IV fell from an AUROC of 0.897 internally to 0.773 at another database [3], an atrial-fibrillation model fell from 0.891 to 0.769 [4], and a short-term mortality model fell from 0.964 to 0.870 at AmsterdamUMC [5]. In the open PhysioNet 2019 sepsis data that we use here, an XGBoost model fell from 0.725 internally to 0.608 when moved from hospital system A to B [2].

A clinician deciding whether to adopt an imported model wants to know two things that such numbers do not answer. Is the loss a consequence of the patients being different, which might be addressed by checking that the local case mix resembles the development cohort? Or is it a consequence of the hospital itself (how it charts, which tests it orders and when, how its labels arise), which no case-mix check will detect? In a review of 15 recent machine-learning papers in *Critical Care* we found no study that separated these sources, none that reported variance across training seeds, and only two that used explicit missingness indicators (literature/reported_results.md).

### 1.2 What we tried first, and why it did not stand

Our first idea was to show that missingness and measurement-timing patterns act as hospital shortcuts, so that models relying on them transfer poorly. Before building anything we searched for it and found that it had just been done on exactly these data: a 2026 preprint audits PhysioNet 2019 A↔B transfer, reports the 0.725 → 0.608 drop, removes observation indicators and trains hospital-identification classifiers [2]. Related method work on sampling-pattern and missingness shift also existed [35,40,41]. We therefore dropped this as a primary claim and kept the reported drop as motivation (journal entry 004).

### 1.3 What the diagnosis showed

A diagnostic baseline on validation data (journal 007) redirected the project. Removing measurement-process features did not close the A↔B gap, and even a vitals-only model dropped from 0.758 to 0.625 when moved from B to A. A domain classifier separated the hospitals almost perfectly (AUC 0.99995), partly because of encoding differences in the raw data, so importance weighting was degenerate and density-ratio decompositions had no support. Yet pooled A+B training reached local performance at both sites: the shift was learnable once both hospitals were in the training data (details in Section 3.2).

Without overlap we could not decompose the shift statistically, but we could use the structure of the data. Both hospitals record whether a stay is in a MICU or a SICU. Moving a model between units *within* one hospital changes the patients while keeping encoding, record system and practice identical; moving it between hospitals *within* the same unit type changes the hospital while holding the unit type fixed. On single-seed validation data the within-hospital unit transfer cost about 0.039 AUROC and the cross-hospital same-unit transfer about 0.084 (journal 009). That contrast, made rigorous, became the study.

### 1.4 What happened next

We pre-registered the factorial comparison, confirmed it on the test split, and then tried to break it. Unlabelled fixes seemed on validation to remove most of the site component, but on the test split the decomposition by source role showed that they only made models worse within their own hospital (journals 010, 012). A blind reviewer objected that the within-hospital controls are smaller shifts than the hospital change, so "site costs more" might mean only "a bigger shift costs more"; our dose-response control could not answer this (journal 019). A local updating method built on the diagnosis did not beat simple baselines in exploration (journal 020). We report these negative results alongside the positive ones.

### 1.5 Contributions

Each item is checkable against the cited table.

1. A crossed hospital × ICU-unit design that estimates the excess transport loss of a site change relative to a within-hospital population change without requiring covariate overlap; applied to hourly sepsis early warning, the site excess is confirmed for two model classes (Table 3) and against two further within-hospital controls (Table 5).
2. Evidence that three unlabelled fixes (harmonisation, removal of process features, per-site quantile normalisation) do not improve cross-site AUROC, and that the "share removed" summary is an artefact of degraded within-hospital transfer (Table 4).
3. Evidence that label-free estimates of transported AUROC are unreliable in this setting and that small local labelled samples rarely give an AUROC within ±0.03 (Table 6).
4. Pre-registered negative and null results that bound the claim: the mechanism contrast (H5), the static 12-hour task (H7), the dose-response control (H8), LightGBM on a hypotension task (H9) and the practice-restricted updating method SPRU (H12) (Tables 5, 7, 8, 9, 9b).
5. A frozen, reproducible pipeline (pinned splits, frozen analysis scripts, leakage audit, fresh-clone reproduction) on open data.

---

## 2. Related work

### 2.1 Background

Clinical prediction research has long tried to separate case-mix effects from other reasons for poor external performance, through case-mix-corrected benchmarks [7], relatedness frameworks [8] and propensity-standardised c-statistics [9]; machine-learning methods decompose performance changes into shifts in p(X) and p(Y|X) [10–12]. All of these need covariate overlap, which is absent here (domain AUC ≥ 0.9993 between hospitals; Table 10). Harmonised multi-database ICU studies report AUROC drops of up to 0.20 and note that unit mix confounds validation [13]; laboratory ordering patterns themselves predict outcomes [34]; a model transported from MIMIC was attributed informally to case mix [36]; measurement indicators transfer within but not across hospitals [14]; site-specific practice is argued to imprint the data [15], and missing indicators can harm when the missingness mechanism changes between development and deployment [39] or under clinical-presence shift [38]; removing measurement counts reduced a cross-database drop [16]; unlabelled domain generalisation and adaptation mostly failed under clinical shift [17–19]. Label-free accuracy estimators [20–22] and few-label estimators [23–25] exist, so we used existing estimators as tools rather than proposing one (decision D15). Local updating strategies for sepsis models [26,27], stacked updating under temporal drift [37] and statistical updating methods [28,29] are well studied.

### 2.4 Claim → closest prior work → difference

The tables below are condensed from our prior-art logs (literature/claim_table_v2.md, literature/prior_art_P5_P6.md). In total the novelty ledger records 166 queries and 87 papers opened (decision D35).

**Table 1. Claims and closest prior work.**

| Our claim | Closest prior work | Exact difference |
|---|---|---|
| Crossed hospital × unit design estimates a site component without overlap | Propensity-standardised c-statistic [9]; DISDE [10]; [11,12] | These need overlap or positivity; we use a design contrast (same hospital/other unit vs other hospital/same unit). |
| Same | Harmonised four-database ICU transfer [13] | Reports drops and notes unit-mix confounding, but dataset and unit type are confounded in its design; no component is estimated. |
| Same | Measurement indicators transfer within but not across hospitals [14] | Incomplete crossing (3 of 4 cells), one task, logistic regression, no estimated components; it is the closest qualitative precedent and we present our work as a formal, replicated quantification. |
| Same | Within-hospital and cross-hospital shifts reported side by side [30] | Different datasets for the two shifts, not a crossed design; target is conformal coverage, not AUROC. |
| Unlabelled fixes do not recover the site component | Removing measurement counts reduces the cross-database drop [16]; DG/UDA failures [17,18] | They measure total drop; none isolates a site component by design, and none tests harmonisation or per-site normalisation against it. |
| Label-free AUROC estimates fail across ICU sites | AUC estimation on chest radiographs [21]; summary-statistic estimation of external AUROC [22] | Imaging, or reweighting to shared statistics; not evaluated on multi-hospital ICU time series with domain AUC ≈ 1. |
| Dose-response control (gap vs shift size on within-hospital partitions) | Domain classifiers on synthetic shifts of varying size [31]; gap vs label shift across tasks [32]; MIMIC-IV↔eICU transport with hospital-disjoint partitions [33] | None fits a gap-versus-shift-size curve on natural clinical partitions or tests hospital transfers against it. |
| Practice-restricted residual updating (SPRU) | All-feature LightGBM continuation on local patients [27]; process/disease model split (concept) [15]; updating reviews [28,29] | Anchored boosting on all features is already done; the restriction to measurement-practice features with negative-control restrictions was not found. In exploration SPRU did not beat the best baseline (Section 6.8). |

### 2.5 Honest novelty assessment

Our protocol required a self-score and an independent blind score on five dimensions (0–5 each). After cycle 2 we scored the work 15/25 (differentiation 3, mechanism 3, evidence 4, breadth 2, significance 3); a fresh-context reviewer, blind to our score, gave 13/25 (differentiation 3, mechanism 2, evidence 3, breadth 2, significance 3). Under our rules the lower score counts. The reviewer's main concerns were the strength of the within-hospital controls relative to the site shift, the use of only two sites, and an overstated "share removed" framing (state/novelty_ledger.json). The first concern remains open (Section 8.1). The blind re-score has not been repeated since the cycle-3 experiments. We do not describe the work as state-of-the-art; it is an analysis design and a set of confirmed and refuted hypotheses, not a performance improvement.

---

## 3. Problem formulation and the failed first attempt

### 3.1 Notation

Let a cell c = (h, u) be an ICU unit u ∈ {MICU, SICU} in hospital h ∈ {A, B}. For a target cell t, let AUC_t(s) be the hour-level AUROC on t's evaluation patients of a model trained on source cell s. The *local* model is trained on t itself. Define three transport gaps into t:

- **W (within-site, other unit):** gap_unit(t) = AUC_t(t) − AUC_t(s_W), where s_W is the other unit in the same hospital;
- **X (other site, same unit):** gap_site(t) = AUC_t(t) − AUC_t(s_X), where s_X is the same unit in the other hospital;
- **XX (other site, other unit):** gap_both(t), for completeness.

The site excess is D(t) = gap_site(t) − gap_unit(t) = AUC_t(s_W) − AUC_t(s_X); the local model cancels. The primary statistic D is the mean of D(t) over the four target cells. If transport loss were driven only by population differences of the size seen between units, D would be near zero; D > 0 means that a hospital change costs more than a unit change within a hospital.

### 3.2 What did not work and why

Three attempts preceded this formulation; all are in the journal.

1. **"Missingness identifies the hospital" as a primary claim (journal 004).** Already published on the same data [2]; abandoned before any code was written.
2. **"Remove the process features and the gap closes" (journal 007).** On validation, removing them changed A→B external AUROC from 0.779 to 0.789 while lowering internal AUROC from 0.814 to 0.787, so internal validation ranked the two variants the wrong way round for external use. For B→A it changed little (0.759 vs 0.753).
3. **"Decompose the shift with density ratios" (journals 007, 009).** Age was stored with decimals in A and as integers in B, EtCO2 was never recorded in A, and about 19% of B's calcium values were below 2, consistent with mixed units. After repairing these artefacts a domain classifier still separated A from B with AUC 0.9996, and 0.978 on vital-sign values and trends alone, because charting resolution differs (597 distinct temperature values in A against 209 in B). Importance weighting gave wrong external estimates (A→B estimated 0.731 vs observed 0.779; B→A 0.799 vs 0.759), and per-site quantile normalisation improved B→A only from 0.759 to 0.772.

The within-hospital unit transfer needs neither overlap nor density ratios, which is why we turned to the crossed design (decision D16). We also rejected a learning curve for local model updating as the main contribution, because the closest papers already compared such strategies across target-data sizes [26] (journal 008).

---

## 4. Methods

### 4.1 Data and cohorts

**Task T1 (hourly sepsis early warning).** PhysioNet/Computing in Cardiology Challenge 2019 [1], hospital systems A and B, identified in the challenge paper as Beth Israel Deaconess Medical Center and Emory University Hospital. We used the challenge's hourly SepsisLabel as provided. Stays were assigned to MICU or SICU from the challenge's unit indicators; stays without a unit indicator were excluded from the factorial cells. The four cells (A_MICU, A_SICU, B_MICU, B_SICU) contain 24,719 patients (results/leakage_check.json). Test-split sizes and hourly prevalence are given in Table 2.

**Task T1-static (one prediction per stay at hour 12; plan_v4).** The protocol of the closest published study [2], which we reproduced for baseline verification (Section 5.4): one prediction per stay at hour 12 from a summary of the first 12 hours; label = any SepsisLabel after hour 12; stays with at least 24 hourly records and no positive label in hours 1–12.

**Task T2 (hypotension early warning; plan_v6, exploration on validation and confirmation on test).** Label = any hourly mean arterial pressure (MAP) < 65 mmHg in the next 6 hours, at hours t = 6…42 of stays covering hour 48, eligible if MAP was observed in hours t−1…t with the last value ≥ 65 and at least one MAP in (t, t+6]. Hypotension early warning has a clinical precedent in this journal [6]. Three databases: PhysioNet 2019 A and B, and the PhysioNet 2012 challenge data (site M), which the challenge description attributes to MIMIC-II. Whether MIMIC-II and hospital A are the same hospital is not verified in the sources we opened, so M is treated as a separate site and any A–M versus B–M contrast is descriptive (H10). Only the 24 variables present in both databases were used, so that a variable absent from a whole database cannot act as a site flag (decision D32). Cohort sizes are in Table 2.

**Table 2. Evaluation cohorts.**

| Task | Cell | Test patients | Test hourly prevalence | Source |
|---|---|---|---|---|
| T1 | A_MICU | 1,056 | 2.71% | E6 result files |
| T1 | A_SICU | 1,088 | 1.16% | E6 result files |
| T1 | B_MICU | 1,400 | 1.33% | E6 result files |
| T1 | B_SICU | 1,384 | 1.52% | E6 result files |

| Task | Cell | Train patients | Val patients | Test patients | Test positive rows / rows |
|---|---|---|---|---|---|
| T2 | A_MICU | 793 | 302 | 258 | 1,712 / 7,956 |
| T2 | A_SICU | 804 | 258 | 269 | 3,154 / 7,728 |
| T2 | B_MICU | 938 | 318 | 310 | 1,764 / 9,848 |
| T2 | B_SICU | 1,063 | 349 | 322 | 1,716 / 10,804 |
| T2 | M_MICU | 2,496 | 833 | 833 | 6,178 / 25,235 |
| T2 | M_SICU | 2,037 | 680 | 680 | 3,614 / 22,057 |

### 4.2 Features

For each patient-hour t, features use only data at times ≤ t: the last observed value of each variable (forward-filled within patient); for seven core vital signs, the 6-hour rolling mean, minimum, maximum and 6-hour difference; for each variable, two **measurement-process** features (hours since last observation and number of observations in the last 24 hours); and context (age, sex, ICU length of stay so far, time from hospital to ICU admission). For T1 this gives 134 features. The feature groups (values, trends, process, context) are kept so that groups can be removed in ablations.

### 4.3 Models and tuning budget

LightGBM (learning rate 0.05, minimum child samples 100, feature and bagging fraction 0.8, L2 penalty 1.0) chose the number of leaves from {15, 63, 255} with early stopping on the source cell's validation split. Logistic regression (L2) chose C from {0.01, 0.1, 1.0} on the same validation split, after clipping at the 0.5th/99.5th percentiles, median imputation with missingness indicators and standardisation, all fitted on the source training rows. Both model classes therefore had the same budget of three configurations, selected only on source-cell validation data (plan_v2). For the static task an elastic-net logistic regression replaced the L2 model with the same C grid (plan_v4).

### 4.4 Unlabelled fixes (H2)

Three cumulative fixes were applied to LightGBM: **harm**, repairing encoding artefacts (calcium values < 2 set to missing, age floored at both sites, EtCO2 dropped); **harm_noproc**, additionally removing all measurement-process features; and **harm_noproc_norm**, additionally replacing each feature by its within-hospital quantile, fitted on unlabelled training rows of each hospital. The last fix uses unlabelled target-hospital training rows by design; no test rows and no labels are used (decision D22).

### 4.5 Label-free estimation and few-label checks (H3, E5)

For each cross-cell transfer we compared the observed transported AUROC with three label-free estimates: the developer's internal AUROC; the model-implied AUROC, computed from target predictions alone (exact if the model were calibrated in the target); and an importance-weighted AUROC on the source cell, with weights from a LightGBM domain classifier clipped at the 99th percentile. For the few-label check, target patients were split at random into halves; n labelled patients (n ∈ {50, 100, 200, 400}) were drawn from one half and their AUROC was compared with the AUROC on the disjoint half, over 500 draws. We report the probability that the two differ by at most 0.03. An earlier version that compared against the full population overstated precision and was replaced before confirmation (journal 010, decision D17).

### 4.6 Additional control factors, mechanism and size (plan_v3)

**H4** replaced the unit by two other within-hospital control factors fixed before any outcome was examined: age band (< 65 vs ≥ 65) and admission route (ICU admission within 24 hours of hospital admission vs later). **H5** compared D for all-feature LightGBM with D for vitals-only models (D_all − D_vitals > 0), and estimated D for labs-only, process-only and no-process models. **H6** repeated the H1 contrast with every source cell subsampled to the same number of patients. **E10** estimated, without a test, the benefit of pooling the other hospital's same-unit data with the local other-unit data.

### 4.7 Second task (plan_v4, H7)

The factorial was repeated on the static 12-hour task with unit and route as control factors and LightGBM and elastic-net logistic regression (four tests), using patient-level AUROC.

### 4.8 Dose-response control (plan_v5, H8)

To address the blind reviewer's concern that the site gap might only reflect a larger shift, we defined eight further within-hospital partitions before running them (sex; age ≥ 50; age ≥ 75; ICU admission within 6 hours of hospital admission; length of stay ≥ 48 hours; and three random patient halves as negative controls), reused unit, age and route, and measured shift size S for every transfer with a LightGBM domain classifier, without outcome labels, as a symmetric KL divergence (primary) or domain AUC (sensitivity). **H8:** the mean residual of cross-hospital gaps above the ordinary-least-squares line of within-hospital gaps on S is > 0 (bootstrap over partitions). Sensitivity analyses used domain AUC and an isotonic fit. **H8b** (no extrapolation): the mean cross-hospital gap exceeds the largest partition-level mean within-hospital gap.

### 4.9 Hypotension across three databases (plan_v6, H9–H10)

With six cells (A, B, M × MICU, SICU), each target has one W transfer and two X transfers (6 W, 12 X and 12 XX transfers in total). **H9 (primary for v6):** D9 = mean over targets of [mean X-gap − W-gap] > 0, per model class, Holm over two models, with a non-trivial effect defined as D9 ≥ 0.01. **H9b:** D for each site pair (A–B, A–M, B–M), Holm over six tests. **H9c:** D9(all) − D9(noproc) > 0 for LightGBM. **H10:** descriptive comparison of A↔M with B↔M gaps.

### 4.10 Source-anchored, practice-restricted residual updating (SPRU; plan_v7)

Plan_v7 turns the diagnosis into a method: if the site component lives in how measurement-practice variables relate to the outcome, a receiving hospital might repair an imported model with few local labels by updating only those relationships. SPRU fits a LightGBM residual booster on n local patients with the imported model's logit as initial score, using only process and context features. Comparators: the imported **source** model; a **local** model on the n patients; **pooled** training on source data plus the n local patients (local rows up-weighted by the source-to-local row ratio, capped at 20); and **resid_all**, the residual booster on all features. Ablations: **resid_phys** (value and trend features only) and **resid_rand** (a random subset of SPRU's size). Every method that trains on local data chooses its number of rounds from {25, 50, 100, 200, 400} by three-fold patient-level cross-validation within the n local patients, with otherwise fixed parameters (learning rate 0.05, 7 leaves, minimum child samples 20, L2 penalty 10): an equal local tuning budget. Local patients (n ∈ {50, 100, 200, 400}; primary n = 100) are drawn from the target cell's training split. Tasks: T1 (four cells) and T2 (six cells).

Pre-registered hypotheses (plan_v7): **H12 (primary):** at n = 100 on X transfers, SPRU AUROC minus the best baseline > 0, per task, Holm over two tasks; the best baseline is the one with the highest mean exploration AUROC at n = 100 on X transfers, fixed before confirmation; non-trivial effect ≥ 0.01. **H13:** SPRU − resid_phys > 0 and SPRU − resid_rand > 0, per task, Holm over four tests. **H14 (descriptive):** SPRU's gain over the source model is larger on X than on W transfers.

### 4.11 Statistical analysis

All inference used a patient-cluster bootstrap within each target cell: patients are resampled, the same resample is applied to every model being compared, the seeds are averaged inside each replicate, and the statistic is averaged over target cells. Confirmation runs used 2000 resamples (exploration: 1000 for plans v2–v3, 500 for v6). P-values are two-sided. Holm correction was applied within each pre-registered family: {H1-LightGBM, H1-LR, H2 "D reduction > 0"} (plan_v2); {H4 × 4, H5, H6 × 2} (plan_v3); {H7 × 4} (plan_v4). Our protocol's main-result standard (G5) required Holm p < 0.05, a 95% CI excluding 0 and a non-trivial effect.

### 4.12 Pre-registration and freezing

Every plan was written and committed before any job of that plan ran (experiments/plan_v2.yaml to plan_v8.yaml), and was never edited after training started; changes went into a new version with the reason logged. Each analysis script was frozen at a recorded commit before its confirmation run (analyze_transport.py at 641c403; analyze_v3.py at 9e2e93b; static_factorial.py at the commit in decision D28; analyze_v6.py at 4e06573; analyze_v5.py at the commit adding plan_v8; analyze_v7.py, with the best baselines fixed, at the commit adding plan_v9). Confirmation phases were added only after freezing (plans v3b, v4b, v8, v9) and were run whatever the exploration result. Exploration used seeds 0–2 on validation splits; confirmation used seeds 100–104 on test splits, fixed at the start of the project.

---

## 5. Experimental setup

### 5.1 Splits

Within each hospital, patients were split 60/20/20 into training, validation and test sets, stratified by ever-septic status, with a fixed split seed. After a data re-download the rule-based split reassigned some hospital-B patients, because the earlier download had contained malformed files (journal 011). Rather than accept a new B test set overlapping patients seen in exploration, we reconstructed the original assignment from prediction files in version control and pinned it (configs/splits_v1.csv, md5 0883ae5b4726bdc6fbe0c41bbc4f7d6d); all validation and test sets matched exactly. One defect remains: the B_MICU training set used in exploration differed by a small, unknown number of patients from the one used in confirmation (single-seed validation AUROCs moved by up to 0.011; decision D19). The 2012 data have their own pinned split (configs/splits_v6_m.csv), and 2019 patients kept their v1 split in all later plans.

### 5.2 Leakage checks

An automated audit (scripts/leakage_check.py → results/leakage_check.json) found 0 patients in more than one split or cell, 0 duplicate patient series, 0 look-ahead mismatches in 200 patients checked, no forbidden features, and assertions that training rows come from the source training split only, model selection uses source validation only, logistic-regression preprocessing is fitted on training rows, and the quantile-normalisation reference uses training rows only.

### 5.3 Baselines and seeds

The two model classes (LightGBM and logistic regression) are the baselines and objects of study; neither was tuned more than the other. Exploration seeds were 0, 1 and 2; confirmation seeds were 100 to 104. The E6 confirmation comprised 100 model fits (two model classes, four fix levels for LightGBM, four source cells, five seeds), all completed.

### 5.4 Verification against published numbers (G4)

We re-implemented the static protocol of the closest published PhysioNet 2019 cross-hospital study [2] on our pinned split (validation halves only). Our cohort had 30,629 stays and 1,837 events against 30,646 and 1,843 published, and the drop pattern matched (Table 11). Absolute AUROCs were a few points higher than the published XGBoost values, which we attribute to different predictors, a single seed and small evaluation halves (about 1,500 stays each).

### 5.5 Hardware, software and compute

All work ran on a cloud container with 4 CPU cores, 15 GB RAM and no GPU. Software: Python 3.13, LightGBM 4.7.0, scikit-learn 1.9.1, pandas 3.0.5, NumPy 2.5.3, SciPy 1.18.1, statsmodels 0.15.0, pyarrow 26.0.1, PyYAML 6.0.3 (requirements.txt). The compute ledger recorded 21,714 machine-occupied seconds in total (4,363, 8,155 and 9,196 seconds in cycles 1–3; state/budget.json). The ledger under-counts slightly: about 0.1 hours of a crashed first diagnosis run was added manually (decision D13), and about 5 minutes of a killed partial static-task fit and some analysis CPU time are not included (decision D30).

### 5.6 Reproducibility check (G9)

A fresh clone of the repository at commit ec7fe63 reproduced the pinned split checksum, produced a byte-identical E6 transport table and analysis JSON, and re-trained one E6 model (LightGBM, A_MICU, seed 100) from raw data with a maximum absolute prediction difference of 0.0 (results/repro_check.json).

### 5.7 Multiplicity ledger

Our protocol requires every variant to be logged in state/variants_tried.csv. The file was not updated during cycles 2 and 3 while the work ran; it was backfilled retroactively from the plan files, the job queue and the analyses (decision D40), and the backfilled rows are marked as such. We report this as a deviation from our own protocol. All 1,296 queued model-fitting jobs of the final plan completed (state/queue.json), excluding the in-process fits of the static task. All confirmatory claims rest on pre-registered tests with Holm correction on fresh seeds and on a held-out test split, not on selection among variants.

---

## 6. Results

### 6.1 Main confirmation: the site excess (H1)

On the test split with seeds 100–104, moving a model to the other hospital cost more AUROC than moving it to the other unit of the same hospital, for both model classes (Table 3). For LightGBM the site gap was 1.59 times the unit gap; for logistic regression 2.21 times. D was positive in all four target cells for both model classes (Table 3b). Patient-level AUROC agreed. Both H1 tests met the pre-specified standard (Holm p < 0.05, CI excluding 0). The effect was smaller than on validation (LightGBM D 0.043 [0.021, 0.066] in exploration), so validation was optimistic.

**Table 3. E6 confirmation: transport gaps (AUROC, local − transported; mean of four target cells; test split, seeds 100–104, 2000 cluster-bootstrap resamples).**

| Model / level | Unit gap (W) [95% CI] | Site gap (X) [95% CI] | D = site − unit [95% CI] | p (bootstrap) | Site/unit ratio |
|---|---|---|---|---|---|
| LightGBM, hour | 0.045 [0.027, 0.061] | 0.071 [0.053, 0.090] | 0.026 [0.005, 0.049] | 0.0180 | 1.59 |
| LightGBM, patient | 0.048 [0.025, 0.072] | 0.087 [0.062, 0.110] | 0.039 [0.010, 0.067] | 0.0150 | 1.82 |
| LR, hour | 0.052 [0.027, 0.077] | 0.116 [0.087, 0.146] | 0.063 [0.031, 0.098] | 0.0005 | 2.21 |
| LR, patient | 0.053 [0.025, 0.079] | 0.101 [0.069, 0.132] | 0.048 [0.014, 0.081] | 0.0025 | 1.89 |

Holm-corrected family (plan_v2): H1-LightGBM p = 0.018 (Holm 0.018); H1-LR p = 0.0005 (Holm 0.0015); H2 "D reduction > 0" p = 0.005 (Holm 0.010).

**Table 3b. Hour-level AUROC by source role in each target cell (E6, test).**

| Model | Target | Local | Unit-source (W) | Site-source (X) | Both (XX) | D |
|---|---|---|---|---|---|---|
| LightGBM | A_MICU | 0.806 | 0.726 | 0.699 | 0.699 | 0.026 |
| LightGBM | A_SICU | 0.836 | 0.809 | 0.781 | 0.725 | 0.028 |
| LightGBM | B_MICU | 0.841 | 0.814 | 0.778 | 0.742 | 0.036 |
| LightGBM | B_SICU | 0.853 | 0.809 | 0.793 | 0.774 | 0.016 |
| LR | A_MICU | 0.759 | 0.725 | 0.627 | 0.696 | 0.097 |
| LR | A_SICU | 0.804 | 0.738 | 0.694 | 0.581 | 0.044 |
| LR | B_MICU | 0.786 | 0.734 | 0.648 | 0.718 | 0.085 |
| LR | B_SICU | 0.808 | 0.751 | 0.725 | 0.673 | 0.026 |

### 6.2 Unlabelled fixes (H2): the pre-specified number is misleading

The pre-specified estimate of the share of the site component removed by the full set of fixes was 0.85 [0.26, 3.13], and the Holm-family test of "D reduction > 0" passed (Holm p = 0.010). Taken at face value this would suggest that most of the site penalty can be removed without labels. The decomposition by source role shows otherwise (Table 4). Mean site-source AUROC did not change (0.763 without fixes, 0.762 with all three). What fell was the unit-source AUROC (0.790 → 0.766) and the local model (0.834 → 0.813). D shrank because the fixes made models worse within their own hospital until the two gaps looked alike, not because models transferred better to the other hospital. Harmonisation alone removed nothing (share −0.07 [−0.62, 0.26]). We therefore report H2 as a negative result: in these data, the three unlabelled fixes did not recover cross-site discrimination (decision D21).

**Table 4. Unlabelled fixes (LightGBM, hour level, E6 test).**

| Fixes | D | Share of site component removed [95% CI] | Site gap | Unit gap |
|---|---|---|---|---|
| none | 0.026 | — | 0.071 | 0.045 |
| harm | 0.028 | −0.07 [−0.62, 0.26] | 0.073 | 0.045 |
| harm + noproc | 0.014 | 0.48 [−0.05, 2.06] | 0.063 | 0.050 |
| harm + noproc + norm | 0.004 | 0.85 [0.26, 3.13] | 0.051 | 0.047 |

The source-role means quoted above are averages of the four per-cell values in tables/E6_confirm_test_transport.md (journal 012).

### 6.3 Other within-hospital controls, mechanism and size (H4–H6, E10)

With age band or admission route in place of the ICU unit as the within-hospital control, the site excess remained for both model classes (all four H4 tests confirmed; Table 5). The control factors differ in strength. A model trained on older patients worked almost as well on younger patients in the same hospital (age unit-gap 0.004 [−0.005, 0.013] for LightGBM), so age is a weak control; route (gap 0.026 [0.014, 0.039]) and unit (0.045) are the informative ones.

The pre-specified mechanism contrast (H5) was not confirmed: D_all − D_vitals = 0.018 [−0.001, 0.036], p = 0.059, Holm p = 0.064. Descriptively, the model using only measurement-process features had the largest site excess (D = 0.046 [0.022, 0.070]), whereas vitals-only, labs-only and no-process models had D of 0.008–0.009 with CIs including 0. We report this pattern as suggestive only.

Size-matched training (H6) confirmed the site excess for logistic regression (0.062 [0.030, 0.095], Holm p = 0.0035) but not for LightGBM (0.023 [0.002, 0.045], p = 0.032, Holm p = 0.064). The LightGBM point estimate is close to the full-size D (0.026); subsampling widened the interval rather than moving the estimate towards 0, but under the pre-registered rule this test failed.

Pooling the other hospital's same-unit data with the local other-unit data improved AUROC by only 0.012 [−0.000, 0.026] over the local other-unit model alone (E10, estimation only).

**Table 5. Plan_v3 confirmation (test, seeds 100–104, 2000 resamples; Holm over seven tests).**

| Test | Estimate [95% CI] | p (bootstrap) | p (Holm) | Verdict |
|---|---|---|---|---|
| H4 age, LightGBM | 0.058 [0.045, 0.072] | 0.0005 | 0.0035 | confirmed |
| H4 age, LR | 0.091 [0.069, 0.113] | 0.0005 | 0.0035 | confirmed |
| H4 route, LightGBM | 0.023 [0.008, 0.038] | 0.0020 | 0.0060 | confirmed |
| H4 route, LR | 0.081 [0.056, 0.107] | 0.0005 | 0.0035 | confirmed |
| H5 D_all − D_vitals | 0.018 [−0.001, 0.036] | 0.0590 | 0.0640 | **not confirmed** |
| H6 size-matched, LightGBM | 0.023 [0.002, 0.045] | 0.0320 | 0.0640 | **not confirmed** |
| H6 size-matched, LR | 0.062 [0.030, 0.095] | 0.0005 | 0.0035 | confirmed |

Feature-group D estimates (LightGBM, unit control, test): all 0.026 [0.005, 0.049]; vitals 0.009 [−0.016, 0.034]; labs 0.008 [−0.016, 0.033]; no-process 0.009 [−0.015, 0.033]; process-only 0.046 [0.022, 0.070].

### 6.4 Label-free estimates and few-label checks (H3)

Every label-free estimator missed the observed transported AUROC by more than 0.03 in most transfers (Table 6). The developer's internal AUROC was optimistic (mean error +0.072 for LightGBM, +0.097 for LR). Importance weighting was nearly unbiased for LightGBM (mean error +0.003) but still had a mean absolute error of 0.067, consistent with near-zero overlap. Few-label local checks were imprecise: with 400 labelled local patients, the AUROC fell within ±0.03 of an independent half-sample AUROC only 41% of the time for LightGBM and 37% for LR. H3 was supported for every estimator.

**Table 6. Label-free estimation of transported AUROC and few-label checks (E6 test; 60 transfer × seed cases per row).**

| Model | Estimator | MAE | Mean error | Share with \|error\| > 0.03 |
|---|---|---|---|---|
| LightGBM | internal | 0.072 | +0.072 | 0.80 |
| LightGBM | implied | 0.064 | +0.045 | 0.77 |
| LightGBM | importance-weighted | 0.067 | +0.003 | 0.77 |
| LR | internal | 0.097 | +0.097 | 0.92 |
| LR | implied | 0.164 | +0.164 | 1.00 |
| LR | importance-weighted | 0.138 | −0.086 | 0.92 |

| Model | P(\|Δ\| ≤ 0.03), n = 50 | n = 100 | n = 200 | n = 400 |
|---|---|---|---|---|
| LightGBM | 0.16 | 0.23 | 0.32 | 0.41 |
| LR | 0.14 | 0.20 | 0.29 | 0.37 |

### 6.5 Second sepsis task: static prediction at hour 12 (H7, not confirmed)

On the static task, none of the four pre-registered tests was confirmed (Table 7). All four point estimates were positive, in the same direction as for the hourly task, but each test cell held only about 25–60 septic stays (journal 016), and the intervals were wide. In exploration the within-hospital unit shift alone cost about as much as the site change on this task. We therefore restrict the site-excess claim to hourly early warning.

**Table 7. Plan_v4 confirmation, static 12-hour task (test, patient-level AUROC, Holm over four tests).**

| Test | D [95% CI] | Within gap | Site gap | p (bootstrap) | p (Holm) |
|---|---|---|---|---|---|
| unit, LightGBM | 0.023 [−0.021, 0.068] | 0.065 | 0.088 | 0.3250 | 0.6500 |
| unit, elastic-net LR | 0.025 [−0.032, 0.081] | 0.065 | 0.091 | 0.3800 | 0.6500 |
| route, LightGBM | 0.032 [−0.001, 0.064] | 0.040 | 0.072 | 0.0530 | 0.1590 |
| route, elastic-net LR | 0.054 [0.010, 0.098] | 0.053 | 0.107 | 0.0150 | 0.0600 |

### 6.6 Dose-response control (H8; exploration and confirmation)

*These results are from validation data (seeds 0–2) and are not confirmatory.* H8 was not supported (Table 8). The residual of cross-hospital gaps above the within-hospital line was −0.076 [−1.524, 0.032] on the KL scale and 0.016 [−0.065, 0.059] on the domain-AUC scale; isotonic fits were also null. H8b failed: the mean cross-hospital gap (0.069) was smaller than the within-hospital gap of the length-of-stay partition (0.197; partition-bootstrap probability 0.348).

Two limits of the design are visible in the data. First, shift sizes did not overlap: within-hospital KL ranged from −0.02 to 8.4 and domain AUC from 0.49 to 0.97, whereas every cross-hospital pair had KL between 20 and 23 and domain AUC ≥ 0.9993 (Table 10). Any residual is an extrapolation, which explains a KL-scale interval of width about 1.5. Second, the length-of-stay partition is not only a covariate shift: stays shorter than 48 hours have a different timing structure for the sepsis label, producing a gap that no covariate-shift curve would predict. The within-hospital correlation between gap and shift size was weak (r = 0.18). The random-half negative controls behaved as expected (within gaps 0.005, 0.007 and 0.005; domain AUC ≈ 0.5).

**Table 8. Plan_v5 dose-response exploration (validation).**

| Test | Residual [95% CI] | p (bootstrap) |
|---|---|---|
| H8, KL, OLS (primary) | −0.076 [−1.524, 0.032] | 0.3950 |
| H8 sensitivity, AUC, OLS | 0.016 [−0.065, 0.059] | 0.4680 |
| H8 sensitivity, KL, isotonic | −0.023 [−0.130, 0.056] | 0.7670 |
| H8 sensitivity, AUC, isotonic | 0.023 [−0.032, 0.057] | 0.3760 |

| Partition | Within-hospital mean gap | Cross-hospital mean gap |
|---|---|---|
| sex | 0.008 | 0.070 |
| age (65) | 0.004 | 0.067 |
| age50 | 0.005 | 0.068 |
| age75 | 0.012 | 0.068 |
| route (24 h) | 0.033 | 0.069 |
| route6 | 0.029 | 0.066 |
| unit | 0.035 | 0.078 |
| length of stay | 0.197 | 0.062 |
| rand1 | 0.005 | 0.075 |
| rand2 | 0.007 | 0.069 |
| rand3 | 0.005 | 0.067 |

**Confirmation of H8 (plan_v8, test, seeds 100–104, 2000 partition resamples; tables/v5_confirm.md):** H8 was not supported. The primary residual was negative, −0.152 [−1.621, −0.051] (p = 0.006): cross-hospital gaps lay *below*, not above, the OLS extrapolation of within-hospital gaps on symmetric KL. Because the site shifts (KL 20.0–22.8; domain AUC ≥ 0.9993) lie far outside the within-hospital range (KL −0.02 to 8.40; domain AUC 0.49–0.97), this is an extrapolation of a linear fit and not evidence that sites cost less than their shift size predicts. The three sensitivity analyses were null (domain-AUC OLS 0.003 [−0.076, 0.049]; KL isotonic −0.036 [−0.139, 0.048]; domain-AUC isotonic 0.008 [−0.039, 0.049]). H8b also failed: the mean site gap (0.062) was smaller than the length-of-stay within-hospital gap (0.198). The dose-response control therefore cannot separate "a different hospital" from "a large shift" on these data.

### 6.7 Hypotension across three databases (H9–H10; exploration and confirmation)

*These results are from validation data (seeds 0–2, 500 resamples) and are not confirmatory.* For LightGBM there was no site excess on the hypotension task: D9 = −0.0013 [−0.0041, 0.0012] (Table 9). There was also almost no transport loss of any kind: mean gaps were 0.0039 (W), 0.0026 (X) and 0.0044 (XX). Models trained on the 2012 data were as good as or better than the local model in some 2019 cells (for example, A_MICU: local 0.805, M_MICU-trained 0.823). For logistic regression, D9 was 0.0177 [0.0128, 0.0220] (exploration Holm p = 0.004), carried by the A–B pair (0.0176) and the B–M pair (0.0311); the A–M pair was small (0.0043, CI including 0). H9c was null (−0.0006 [−0.0018, 0.0005]), as expected given that D9 itself was near 0 for LightGBM. Descriptively (H10), A↔M gaps were smaller than B↔M gaps for both models (LightGBM −0.0054, LR −0.0281).

**Table 9. Plan_v6 exploration, hypotension (validation, hour-level AUROC).**

| Test | Estimate | 95% CI | p | p (Holm, explore) |
|---|---|---|---|---|
| H9 LightGBM | −0.0013 | [−0.0041, 0.0012] | 0.3000 | 0.3000 |
| H9b A–B, LightGBM | −0.0019 | [−0.0060, 0.0020] | 0.4040 | 0.4040 |
| H9b A–M, LightGBM | −0.0039 | [−0.0075, −0.0008] | 0.0080 | 0.0320 |
| H9b B–M, LightGBM | 0.0019 | [−0.0010, 0.0049] | 0.1920 | 0.3840 |
| H9 LR | 0.0177 | [0.0128, 0.0220] | 0.0020 | 0.0040 |
| H9b A–B, LR | 0.0176 | [0.0077, 0.0268] | 0.0020 | 0.0120 |
| H9b A–M, LR | 0.0043 | [−0.0004, 0.0098] | 0.0880 | 0.2640 |
| H9b B–M, LR | 0.0311 | [0.0240, 0.0380] | 0.0020 | 0.0120 |
| H9c (LightGBM, all − noproc) | −0.0006 | [−0.0018, 0.0005] | 0.2920 | — |

**Confirmation of H9–H10 (plan_v8, test, seeds 100–104, 2000 resamples; tables/v6_confirm.md).** The exploration pattern was reproduced. For LightGBM, H9 was not confirmed: D9 = −0.0007 [−0.0034, 0.0020] (Holm p = 0.59), and no site pair showed an excess (A–B −0.0031, A–M −0.0016, B–M 0.0026; all Holm p ≥ 0.356). For logistic regression, H9 was confirmed with an effect above the pre-specified 0.01: D9 = 0.0159 [0.0111, 0.0207] (Holm p = 0.001), carried by A–B (0.0127 [0.0034, 0.0217], Holm p = 0.030) and B–M (0.0296 [0.0230, 0.0361], Holm p = 0.003) but not A–M (0.0055 [−0.0008, 0.0116], Holm p = 0.356). H9c was null (0.0003 [−0.0007, 0.0012]). Descriptively (H10), A↔M gaps were smaller than B↔M gaps (LightGBM −0.0007 [−0.0051, 0.0037]; LR −0.0193 [−0.0285, −0.0104]). The site excess on this task is therefore model-dependent: a flexible model trained at one hospital lost almost nothing elsewhere (mean gaps W 0.0053, X 0.0045, XX 0.0067), while a linear model did.

### 6.8 Practice-restricted residual updating (SPRU; H12–H14; exploration and confirmation)

*These results are from validation data (seeds 0–2, 500 resamples; T1 36 jobs, T2 90 jobs) and are not confirmatory.* The frozen analysis fixed the best baseline at n = 100 on X transfers as **pooled** retraining for T1 and the unchanged **source** model for T2 (results/analysis/v7_best_baseline.json).

SPRU did not beat the best baseline on either task (Table 9b). For sepsis (T1), pooled retraining reached 0.7501 against 0.7380 for SPRU (H12 −0.0121 [−0.0258, 0.0015]); pooled was the best method on X transfers at every n ≥ 100, and SPRU exceeded the unchanged source model on X transfers only at n = 400 (0.7562 vs 0.7485). For hypotension (T2), every updating method was below the source model at n ≤ 100, and SPRU was significantly worse than not updating (H12 −0.0081 [−0.0099, −0.0060], Holm p = 0.004). This matches the hypotension factorial (Section 6.7): where there is little transport loss, a local update adds variance without removing bias.

Two weaker signals held for T1 only. Restricting the update to practice features was better than restricting it to physiology (H13-phys +0.0132 [0.0031, 0.0231], Holm p = 0.032), but not shown to be better than a random subset of the same size (H13-rand +0.0060 [−0.0010, 0.0137], Holm p = 0.240). SPRU's gain over the source model was larger on cross-site than on within-site transfers (H14 +0.0126 [0.0009, 0.0244]). These are consistent with a practice-linked site component but do not make SPRU a useful method. For T2, H13 and H14 were null.

**Table 9b. Plan_v7 exploration: mean hour-level AUROC on X transfers (other site, same unit) by number of local patients n (validation).**

| Task | n | source | local | pooled | resid_all | SPRU | resid_phys | resid_rand |
|---|---|---|---|---|---|---|---|---|
| T1 | 50 | 0.7485 | 0.6295 | 0.7483 | 0.7399 | 0.7227 | 0.7321 | 0.7392 |
| T1 | 100 | 0.7485 | 0.6620 | 0.7501 | 0.7268 | 0.7380 | 0.7247 | 0.7319 |
| T1 | 200 | 0.7485 | 0.7026 | 0.7614 | 0.7345 | 0.7429 | 0.7280 | 0.7482 |
| T1 | 400 | 0.7485 | 0.7380 | 0.7754 | 0.7582 | 0.7562 | 0.7357 | 0.7539 |
| T2 | 50 | 0.8061 | 0.7540 | 0.7914 | 0.7932 | 0.7962 | 0.7908 | 0.7942 |
| T2 | 100 | 0.8061 | 0.7740 | 0.7944 | 0.7991 | 0.7980 | 0.7978 | 0.7995 |
| T2 | 200 | 0.8061 | 0.7947 | 0.8030 | 0.8040 | 0.8032 | 0.8037 | 0.8039 |
| T2 | 400 | 0.8061 | 0.8017 | 0.8060 | 0.8056 | 0.8048 | 0.8058 | 0.8058 |

| Test (n = 100) | Estimate | 95% CI | p | p (Holm, explore) |
|---|---|---|---|---|
| H12 T1 (SPRU − pooled) | −0.0121 | [−0.0258, 0.0015] | 0.1040 | 0.1040 |
| H12 T2 (SPRU − source) | −0.0081 | [−0.0099, −0.0060] | 0.0020 | 0.0040 |
| H13 T1, SPRU − resid_phys | 0.0132 | [0.0031, 0.0231] | 0.0080 | 0.0320 |
| H13 T1, SPRU − resid_rand | 0.0060 | [−0.0010, 0.0137] | 0.1200 | 0.2400 |
| H13 T2, SPRU − resid_phys | 0.0002 | [−0.0016, 0.0022] | 0.7640 | 0.7640 |
| H13 T2, SPRU − resid_rand | −0.0015 | [−0.0029, −0.0000] | 0.0480 | 0.1440 |
| H14 T1 (gain X − gain W) | 0.0126 | [0.0009, 0.0244] | 0.0360 | — |
| H14 T2 (gain X − gain W) | 0.0002 | [−0.0009, 0.0012] | 0.6760 | — |

**Confirmation of H12–H14 (plan_v9, test, seeds 100–104, 2000 resamples, best baselines as fixed above; tables/v7_confirm.md).** SPRU failed. For sepsis it was significantly worse than pooled retraining (H12 −0.0122 [−0.0234, −0.0010], Holm p = 0.036; X transfers at n = 100: pooled 0.7624, SPRU 0.7503), and for hypotension it was significantly worse than leaving the source model unchanged (H12 −0.0065 [−0.0078, −0.0051], Holm p = 0.001; source 0.8111, SPRU 0.8047). The exploration advantage of the practice restriction over physiology did not replicate (H13-phys T1 +0.0055 [−0.0025, 0.0140], Holm p = 0.483), nor did it beat a random subset (H13-rand T1 +0.0026 [−0.0031, 0.0083], Holm p = 0.770). The cross-site versus within-site gain difference (H14) was +0.0064 [−0.0018, 0.0145] for T1 and negligible for T2 (+0.0009 [0.0000, 0.0018]). On sepsis X transfers, pooled retraining was the best updating strategy at every n ≥ 200 (0.7720 and 0.7785), and SPRU exceeded the unchanged source model only at n ≥ 200 (0.7633 and 0.7724 vs 0.7628). We report SPRU as a pre-registered negative result, not as a method contribution.

---

## 7. Analysis

### 7.1 What the confirmed results say

For hourly sepsis early warning in these two hospital systems, a model moved to another hospital loses more discrimination than a model moved to another ICU unit, age band or admission route within its own hospital, for a flexible and a linear model class, at hour and patient level, and in every target cell. Three practical consequences follow. A model that transfers acceptably between units of the developing hospital can still lose 0.071 (LightGBM) or 0.116 (LR) AUROC at another hospital (Table 3). The unlabelled remedies we tested do not recover that loss (Table 4). And a receiving hospital cannot estimate the loss without its own labels, while a small labelled sample gives an imprecise estimate (Table 6).

### 7.2 Why the H2 "share removed" was an artefact

The share statistic is a ratio of differences between gaps. A fix can shrink D by raising the site-source AUROC or by lowering the unit-source AUROC; in our data only the second happened. Removing process features and normalising per site removed information that was useful inside the developing hospital. This fits the descriptive mechanism result: process features carried the largest site excess (D 0.046) and are also informative at home, so removing them hurts both. Such summaries should always be reported with the source-role AUROCs that produce them.

### 7.3 Where the site excess lives (mechanism, not confirmed)

The feature-group pattern (Table 5) and the precedent that measurement indicators transfer within but not across hospitals [14] point to measurement practice as a carrier of the site component, but the pre-specified contrast fell short (Holm p = 0.064). Two exploration results bear on this indirectly. For hypotension, a label defined from a densely measured vital sign, LightGBM transported almost without loss across three databases, whereas the sepsis label depends on cultures, antibiotics and laboratory ordering. In the SPRU exploration, updating only practice features beat updating only physiology features for sepsis, but this did not replicate on test data (Section 6.8). The idea that the site component scales with how practice-dependent a task is would need its own pre-registered test; we do not claim it.

### 7.4 Failure cases and mixed results

- The site excess was not shown for the static 12-hour task (Table 7), where the within-hospital unit shift was itself large.
- LightGBM size-matched training (H6) failed under Holm, although its point estimate did not move.
- On test data, logistic regression showed a site excess for hypotension while LightGBM did not; one interpretation is that the linear model absorbs site-specific structure that a flexible model does not need.
- Per-cell D ranged from 0.016 to 0.036 for LightGBM and from 0.026 to 0.097 for LR (Table 3b).
- SPRU, the method we derived from the diagnosis, lost to pooled retraining for sepsis and to no update at all for hypotension, in exploration and in confirmation. When the imported model is already good, or when local labels are few, a restricted update spends variance without removing enough bias.

### 7.5 Score of pre-registered confirmatory tests

Across plans v2 and v3 there were ten pre-registered confirmatory tests (H1 × 2, H2, H4 × 4, H5, H6 × 2). All ten point estimates were positive. Under Holm within their families, eight passed (H1 × 2, H2, H4 × 4, H6-LR) and two failed (H5, H6-LightGBM); H2 passed but is not interpretable as a remedy (Section 6.2). Plan v4 added four tests, none of which passed. The dose-response control (H8, plus three sensitivity specifications) was not supported; its primary residual was significant in the wrong direction. The hypotension factorial (H9) passed for logistic regression and failed for LightGBM. SPRU (H12 × 2) was significantly worse than its comparator on both tasks, and none of its four secondary H13 tests passed.

---

## 8. Threats to validity and limitations

### 8.1 Construct validity: is "site" really site?

The main open threat is the blind reviewer's: every within-hospital control is a smaller covariate shift than the hospital change (domain AUC 0.71–0.97 within hospital vs ≥ 0.9993 across; Table 10). Our dose-response control could not resolve this, because the shift sizes do not overlap and the within-hospital relationship between gap and shift size is weak (Section 6.6; confirmed on test data). The confirmed result is therefore best read as: "the hospital change costs more than any within-hospital population change we could construct", not as an isolated causal effect of the hospital. Part of the hospital change is the data encoding itself (journal 007); we repaired the obvious encoding artefacts in the fix experiments, but other encoding differences may remain.

**Table 10. Shift size: domain-classifier AUC (no outcome labels; test-time plan_v3 values; dose-response values from plan_v5 exploration).**

| Factor | Within A | Within B | Across hospitals (same level) |
|---|---|---|---|
| unit | 0.968 | 0.902 | 0.9999, 0.9999 |
| age band | 0.816 | 0.781 | 0.9995, 0.9996 |
| route | 0.714 | 0.779 | 0.9999, 0.9999 |
| random halves (rand3) | 0.489 | 0.495 | 0.9999, 0.9999 |

### 8.2 External validity

Only two hospital systems contribute to the confirmed results, and both are US academic centres. The site excess was confirmed for one task (hourly sepsis) and not for a second (static sepsis); for hypotension across three databases it was confirmed for logistic regression but not for LightGBM. The open eICU-CRD demo could not host the factorial: it has 2,520 stays from 186 hospitals, at most 40 per hospital and about 220 deaths, so most hospital × unit cells would have fewer than five events (journal 013). Larger multi-centre databases require credentialed access that was not available to us.

### 8.3 Internal validity

- **Split defect.** The B_MICU training set in exploration differed slightly from the one used in confirmation (Section 5.1). Confirmation runs, which carry all confirmatory claims, used the pinned split.
- **Sample size.** Test cells hold 1,056–1,400 patients for the hourly task but only about 25–60 septic stays per cell for the static task, which limits H7.
- **Label.** The PhysioNet 2019 sepsis label is derived from clinical data that themselves depend on local practice; label construction is part of what differs between sites.
- **Unit assignment.** Stays without a unit indicator were excluded, which may select differently in each hospital.
- **Site identity of the 2012 data.** MIMIC-II's identity with hospital A is not verified in the sources we opened; A–M contrasts are descriptive.

### 8.4 Statistical conclusion validity

The cluster bootstrap resamples patients within target cells and averages over five seeds; it does not account for uncertainty from the choice of the two hospitals, which cannot be resampled. Holm correction was pre-registered within each plan's family, not across all plans. As a sensitivity analysis added after all confirmations (tables/global_holm.md), we applied one Holm correction across all 32 confirmatory tests of plans v2–v9 using the stored bootstrap p-values. The logistic-regression primary result (H1 LR, global Holm p = 0.016), the age-band control for both models, the route control for LR and size-matched training for LR (each 0.016) and the LightGBM route control (0.048) survived, as did H9 for logistic regression (0.016). **The LightGBM primary result did not survive (H1 LightGBM, global Holm p = 0.342)**, nor did H6 for LightGBM (0.544). The smallest attainable bootstrap p-value with 2000 resamples is 0.0005, which bounds every globally adjusted p-value from below at 0.016. Validation estimates were consistently larger than test estimates (H1, H5).

### 8.5 Multiplicity and protocol deviations

The variant ledger was not maintained after cycle 1 (Section 5.7). The fix experiments' quantile normalisation uses unlabelled target-hospital rows by design. About 5 minutes of compute from a killed partial run are missing from the ledger. One analysis-script bug (the domain classifier for age and route was given the variable defining the cells) was fixed before freezing and before any confirmation run (decision D25).

### 8.6 Clinical relevance

AUROC differences of 0.026–0.063 are modest in absolute terms, and AUROC is only one aspect of usefulness. We did not analyse calibration, alert burden or clinical utility for the transport contrasts, although calibration statistics were recorded in every result file.

---

## 9. Conclusion

We set out to explain why sepsis early-warning models lose discrimination at a new hospital. Our first idea had already been published, and our first diagnostic attempts showed that neither removing process features nor density-ratio decompositions could explain the loss on these data. A crossed hospital × ICU-unit design gave a contrast that needs no covariate overlap. On held-out test data with fresh seeds, a hospital change cost more AUROC than a unit, age-band or admission-route change within a hospital, for both model classes tested (for LightGBM only under the pre-registered per-plan correction; Section 8.4). Unlabelled fixes did not improve cross-hospital transfer, and label-free estimates did not reveal the loss. The mechanism contrast, the static task and the dose-response control did not confirm, and on a hypotension task across three databases the effect was absent for LightGBM. For hourly sepsis early warning, our results support a practical recommendation: evaluate an imported model on the receiving hospital's own labelled data, with enough patients to make the estimate precise, before relying on it. A practice-restricted local update (SPRU) did worse than simple pooled retraining or the unchanged source model in its pre-registered confirmation; with few local labels, pooling them with the source data was the strongest strategy we tested.

---

## Declarations

**Ethics approval and consent to participate.** To be completed by the authors. The study used only de-identified open data from PhysioNet.

**Consent for publication.** To be completed by the authors.

**Availability of data and materials.** All data are open and available from PhysioNet: the PhysioNet/Computing in Cardiology Challenge 2019 data (CC BY 4.0) and the PhysioNet/Computing in Cardiology Challenge 2012 data (licence to be confirmed by the authors). Download scripts are in the repository (scripts/download_physionet2019.sh; the 2012 commands are in HANDOFF.md).

**Code availability.** All code, configuration files, pinned splits (configs/splits_v1.csv, configs/splits_v6_m.csv), pre-registration plans (experiments/plan_v2.yaml to plan_v8.yaml), frozen analysis scripts, result files and the research journal are in the project repository; a fresh-clone reproduction check is provided (scripts/repro_check.sh). Repository URL: to be completed by the authors.

**Competing interests.** To be completed by the authors.

**Funding.** To be completed by the authors.

**Authors' contributions.** To be completed by the authors.

**Compute.** CPU only (4 cores, 15 GB RAM); 21,714 machine-occupied seconds in total (state/budget.json).

**Use of AI assistance.** This study was planned, coded, run, analysed and drafted by an autonomous AI research agent (Claude, Anthropic) operating under a written protocol (MASTER_PROMPT.md) that required pre-registration, frozen analysis code, an append-only research journal and decision log, and an automated audit tracing every number in this manuscript to a result file. Literature extraction was partly delegated to sub-agents and spot-checked; the novelty assessment was re-scored by an independent agent blind to the self-score. The human authors are responsible for verifying the content, the references and the conclusions before submission.

**Acknowledgements.** To be completed by the authors.

---

## References

References were generated from Crossref and arXiv metadata for each identifier (scripts/format_refs.py). Preprints are marked.

1. Reyna MA, Josef CS, Jeter R, et al. Early Prediction of Sepsis From Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019. Critical Care Medicine. 2020;48(2):210-217. doi:10.1097/ccm.0000000000004145
2. Aaron SA, Abir SH, Newaz A, et al. When Missingness Identifies the Hospital: Bidirectional External Validation of Prediction and Explanation Transport in Sepsis AI. Preprints.org [preprint]. 2026. doi:10.20944/preprints202610.1449.v1
3. Allyn J, Oliver M, Cerveau R, et al. Multi-source data integration through pooling and transfer learning improves generalizability and specialization of deep learning models for ICU mortality and length of stay prediction: a four-database external validation study. Crit Care. 2026;30(1):364. doi:10.1186/s13054-026-06034-5
4. Guan C, Gong A, Zhao Y, et al. Interpretable machine learning model for new-onset atrial fibrillation prediction in critically ill patients: a multi-center study. Crit Care. 2024;28(1):349. doi:10.1186/s13054-024-05138-0
5. Lim L, Gim U, Cho K, et al. Real-time machine learning model to predict short-term mortality in critically ill patients: development and international validation. Crit Care. 2024;28(1):76. doi:10.1186/s13054-024-04866-7
6. Chiang DH, Jiang Z, Tian C, et al. Development and validation of a dynamic early warning system with time-varying machine learning models for predicting hemodynamic instability in critical care: a multicohort study. Crit Care. 2025;29(1):318. doi:10.1186/s13054-025-05553-x
7. Vergouwe Y, Moons KGM, Steyerberg EW. External Validity of Risk Models: Use of Benchmark Values to Disentangle a Case-Mix Effect From Incorrect Coefficients. American Journal of Epidemiology. 2010;172(8):971-980. doi:10.1093/aje/kwq223
8. Debray TPA, Vergouwe Y, Koffijberg H, et al. A new framework to enhance the interpretation of external validation studies of clinical prediction models. Journal of Clinical Epidemiology. 2015;68(3):279-289. doi:10.1016/j.jclinepi.2014.06.018
9. de Jong VMT, Hoogland J, Moons KGM, et al. Propensity-based standardization to enhance the validation and interpretation of prediction model discrimination for a target population. Statistics in Medicine. 2023;42(19):3508-3528. doi:10.1002/sim.9817
10. Cai T, Namkoong H, Yadlowsky S. Diagnosing Model Performance Under Distribution Shift. Operations Research. 2026;74(2):898-916. doi:10.1287/opre.2023.0217
11. Zhang H, Singh H, Ghassemi M, et al. "Why did the Model Fail?": Attributing Model Performance Changes to Distribution Shifts. arXiv [preprint]. 2022. arXiv:2210.10769
12. Feng J, Singh H, Xia F, et al. A hierarchical decomposition for explaining ML performance discrepancies. arXiv [preprint]. 2024. arXiv:2402.14254
13. Rockenschaub P, Hilbert A, Kossen T, et al. The Impact of Multi-Institution Datasets on the Generalizability of Machine Learning Prediction Models in the ICU. Critical Care Medicine. 2024;52(11):1710-1721. doi:10.1097/ccm.0000000000006359
14. Futoma J, Simons M, Doshi-Velez F, et al. Generalization in Clinical Prediction Models: The Blessing and Curse of Measurement Indicator Variables. Critical Care Explorations. 2021;3(7):e0453. doi:10.1097/cce.0000000000000453
15. Lasko TA, Strobl EV, Stead WW. Why do probabilistic clinical models fail to transport between sites. npj Digit. Med. 2024;7(1):53. doi:10.1038/s41746-024-01037-4
16. Yamamoto R, Wu F, Sprehe LK, et al. Observation-process features are associated with larger domain shift in sepsis mortality prediction: a cross-database evaluation using MIMIC-IV and eICU-CRD. medRxiv [preprint]. 2026. doi:10.64898/2026.04.05.26350209
17. Guo LL, Pfohl SR, Fries J, et al. Evaluation of domain generalization and adaptation on improving model robustness to temporal dataset shift in clinical medicine. Sci Rep. 2022;12(1):2726. doi:10.1038/s41598-022-06484-1
18. Zhang H, Dullerud N, Seyyed-Kalantari L, et al. An empirical framework for domain generalization in clinical settings. Proceedings of the Conference on Health, Inference, and Learning. 2021:279-290. doi:10.1145/3450439.3451878
19. Londschien M, Burger M, Rätsch G, et al. Domain generalization and adaptation in intensive care with anchor regression. RSS: Data Science and Artificial Intelligence. 2026;2(1):udag001. doi:10.1093/rssdat/udag001
20. Garg S, Balakrishnan S, Lipton ZC, et al. Leveraging Unlabeled Data to Predict Out-of-Distribution Performance. arXiv [preprint]. 2022. arXiv:2201.04234
21. Flühmann T, Bissoto A, Hoang T, et al. Label-free estimation of clinically relevant performance metrics under distribution shifts. arXiv [preprint]. 2025. arXiv:2507.22776
22. El-Hay T, Reps JM, Yanover C. Extensive benchmarking of a method that estimates external model performance from limited statistical characteristics. npj Digit. Med. 2025;8(1):59. doi:10.1038/s41746-024-01414-z
23. Angelopoulos AN, Bates S, Fannjiang C, et al. Prediction-Powered Inference. arXiv [preprint]. 2023. arXiv:2301.09633
24. Kossen J, Farquhar S, Gal Y, et al. Active Testing: Sample-Efficient Model Evaluation. arXiv [preprint]. 2021. arXiv:2103.05331
25. Kossen J, Farquhar S, Gal Y, et al. Active Surrogate Estimators: An Active Learning Approach to Label-Efficient Model Evaluation. arXiv [preprint]. 2022. arXiv:2202.06881
26. Tranchellini F, Farag Y, Jutzeler C, et al. Evaluating deep learning sepsis prediction models in ICUs under distribution shift: a multi-centre retrospective cohort study. npj Digit. Med. 2026;9(1):306. doi:10.1038/s41746-026-02364-4
27. Chen Q, Li R, Lin C, et al. Transferability and interpretability of the sepsis prediction models in the intensive care unit. BMC Med Inform Decis Mak. 2022;22(1):343. doi:10.1186/s12911-022-02090-3
28. Su TL, Jaki T, Hickey GL, et al. A review of statistical updating methods for clinical prediction models. Stat Methods Med Res. 2018;27(1):185-197. doi:10.1177/0962280215626466
29. Binuya MAE, Engelhardt EG, Schats W, et al. Methodological guidance for the evaluation and updating of clinical prediction models: a systematic review. BMC Med Res Methodol. 2022;22(1):316. doi:10.1186/s12874-022-01801-8
30. You L, Ou D, Shi H, et al. Missingness-Aware Conformal Prediction Under Cross-Hospital Distribution Shift. arXiv [preprint]. 2026. arXiv:2609.30781
31. Rabanser S, Günnemann S, Lipton ZC. Failing Loudly: An Empirical Study of Methods for Detecting Dataset Shift. arXiv [preprint]. 2018. arXiv:1810.11953
32. Gardner J, Popovic Z, Schmidt L. Benchmarking Distribution Shift in Tabular Data with TableShift. Advances in Neural Information Processing Systems 36. 2023:53385-53432. doi:10.52202/075280-2324
33. Yu T. Retrospective evaluation of transportability and uncertainty in ICU mortality prediction across MIMIC-IV and eICU. Research Square [preprint]. 2026. doi:10.21203/rs.3.rs-11173088/v1
34. Agniel D, Kohane IS, Weber GM. Biases in electronic health record data due to processes within the healthcare system: retrospective observational study. BMJ. 2018:k1479. doi:10.1136/bmj.k1479
35. Kim C, Lee J, Lee K, et al. Domain Generalization under Sampling Pattern Shifts in Irregular Time Series. arXiv [preprint]. 2026. arXiv:2609.33279
36. Eickelberg G, Sanchez-Pinto LN, Kline AS, et al. Transportability of bacterial infection prediction models for critically ill patients. Journal of the American Medical Informatics Association. 2023;31(1):98-108. doi:10.1093/jamia/ocad174
37. Zhang X, Xue Y, Su X, et al. A Transfer Learning Approach to Correct the Temporal Performance Drift of Clinical Prediction Models: Retrospective Cohort Study. JMIR Med Inform. 2022;10(11):e38053. doi:10.2196/38053
38. Jeanselme V, Martin G, Sperrin M, et al. Prediction of Survival Outcomes under Clinical Presence Shift: A Joint Neural Network Architecture. arXiv [preprint]. 2025. arXiv:2508.05472
39. Sisk R, Sperrin M, Peek N, et al. Imputation and missing indicators for handling missing data in the development and deployment of clinical prediction models: A simulation study. Stat Methods Med Res. 2023;32(8):1461-1477. doi:10.1177/09622802231165001
40. Rockenschaub P, Xian Z, Zamanian A, et al. Robust prediction under missingness shifts. arXiv [preprint]. 2024. arXiv:2406.16484
41. Zhou H, Balakrishnan S, Lipton ZC. Domain Adaptation under Missingness Shift. arXiv [preprint]. 2022. arXiv:2211.02093
42. Wiens J, Guttag J, Horvitz E. A study in transfer learning: leveraging data from multiple hospitals to enhance hospital-specific predictions. Journal of the American Medical Informatics Association. 2014;21(4):699-706. doi:10.1136/amiajnl-2013-002162
43. Yang J, Soltan AAS, Clifton DA. Machine learning generalizability across healthcare settings: insights from multi-site COVID-19 screening. npj Digit. Med. 2022;5(1):69. doi:10.1038/s41746-022-00614-9
44. Moor M, Bennett N, Plečko D, et al. Predicting sepsis using deep learning across international sites: a retrospective development and validation study. eClinicalMedicine. 2023;62:102124. doi:10.1016/j.eclinm.2023.102124
45. Janssen KJM, Moons KGM, Kalkman CJ, et al. Updating methods improved the performance of a clinical prediction model in new patients. Journal of Clinical Epidemiology. 2008;61(1):76-86. doi:10.1016/j.jclinepi.2007.04.018
46. Singh H, Mhasawade V, Chunara R. Generalizability challenges of mortality risk prediction models: A retrospective analysis on a multi-center database. PLOS Digit Health. 2022;1(4):e0000023. doi:10.1371/journal.pdig.0000023
47. Austin PC, van Klaveren D, Vergouwe Y, et al. Geographic and temporal validity of prediction models: different approaches were useful to examine model performance. Journal of Clinical Epidemiology. 2016;79:76-85. doi:10.1016/j.jclinepi.2016.05.007
48. Nieboer D, van der Ploeg T, Steyerberg EW. Assessing Discriminative Performance at External Validation of Clinical Prediction Models. PLoS ONE. 2016;11(2):e0148820. doi:10.1371/journal.pone.0148820
49. Pfeiffer RM, Chen Y, Gail MH, et al. Accommodating population differences when validating risk prediction models. Statistics in Medicine. 2022;41(24):4756-4780. doi:10.1002/sim.9447
50. Gong JJ, Naumann T, Szolovits P, et al. Predicting Clinical Outcomes Across Changing Electronic Health Record Systems. Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining. 2017:1497-1505. doi:10.1145/3097983.3098064
51. Van Calster B, McLernon DJ, van Smeden M, et al. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17(1):230. doi:10.1186/s12916-019-1466-7
52. Saeed M, Villarroel M, Reisner AT, et al. Multiparameter Intelligent Monitoring in Intensive Care II: A public-access intensive care unit database*. Critical Care Medicine. 2011;39(5):952-960. doi:10.1097/CCM.0b013e31820a92c6
