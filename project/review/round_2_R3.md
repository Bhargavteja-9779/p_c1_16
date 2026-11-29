# Round 2 — Reviewer 3 (Clarity, Reproducibility, Journal Fit, Ethics, Limitations)

**Manuscript:** "Hospital change versus within-hospital population change: a crossed hospital × ICU-unit analysis of the transport loss of sepsis early-warning models on open PhysioNet data" (revised), with Supplement, Response to Reviewers, README and repository.

**Overall score:** 5 / 10

**Recommendation:** Major revision

## Summary assessment

The revision is a real improvement. The paper now has a standard clinical structure (Background, Methods, Results, Discussion, Conclusions), a glossary, one hypothesis table with categories, two figures, an outcome-definition subsection, operating metrics and calibration, and a Limitations list that is mostly candid. The claims have been reframed: D is described as an excess over within-hospital changes, not a hospital effect. The authors report the results that cut against their original headline (LightGBM's fragility, the H2 artefact, SPRU failing, the dose–response control failing) rather than hiding them. The abstract is 348 words, inside the 350-word limit. The primary analysis reproduces from a fresh clone (split checksum, byte-identical E6 table and JSON, and a retrained model with zero prediction difference). Most README commands and paths exist, and the scripts take the flags the README gives them.

Four issues remain from my perspective. There is no TRIPOD+AI checklist, and several of its items are missing. The reproducibility evidence does not cover the v10/v11 analyses that the revised claims now depend on. The "clinical" operating point is not clinically realistic, yet it is headlined in the abstract. The clinical message for a Critical Care readership is thin. Several smaller consistency problems also remain: the Response to Reviewers is now out of date with respect to the manuscript, S14 is missing from the Supplement's contents, Figure 2's axis label is inaccurate for some rows, and the README framing is stale.

## What I checked

- Abstract length: 348 words including section labels, so it complies.
- Main text (Background to Conclusions, including tables): about 6,000 words, or about 4,600 by the authors' count, which excludes tables, captions and glossary. It has 4 tables, 2 figures and 43 references.
- README paths: `experiments/plan_v*.yaml`, `experiments/CURRENT_PLAN`, `state/decisions.md`, `state/variants_tried.csv`, `journal/ENTRIES/`, `state/budget.json`, `configs/splits_v6_m.csv`, `scripts/download_physionet2019.sh`, `run_all.py` and every script in the §4 table exist. The argument flags match argparse in `analyze_transport`, `analyze_v3/v5/v6/v7/v10/v11`, `run_v11`, `static_factorial` and `e5_estimators`. `ids.txt` (for `format_refs.py`) is not in the repository. `scripts/descriptives.py` (which produces Table S14) is not in the README table. `CURRENT_PLAN` points to `plan_v9.yaml`, so "full current plan" does not re-run the v10/v11 work.
- Prediction files: 208 `.npz` files (126 MB) are tracked, so the analyses can be re-run without retraining, as claimed.
- `results/repro_check.json` (commit ec7fe63) records only the split md5, E6 table/JSON identity and one retrain. `scripts/repro_check.sh` has since been extended to compare `v6_confirm.md` and `v10_confirm.md`, but it has not been re-run, so the JSON has no `v6_table_identical` or `v10_table_identical` fields. The extended steps also end in `|| true`, which hides script failures.
- Installed environment: Python 3.13, LightGBM 4.7.0 and scikit-learn 1.9.1 match `requirements.txt`.
- Figures: Figure 1 (design) is clear. Figure 2 (forest plot) matches `figures/fig2_forest_data.csv` and Table 2.
- Cohort numbers: Table S14 sums to 24,719 patients, consistent with the leakage check and the Methods. The last commit fixed the earlier contradiction where the Limitations said exclusion counts and cell characteristics were unreported while Methods cited Table S14.

---

## Concerns

### 1. [MAJOR] No TRIPOD+AI checklist; several TRIPOD+AI items are still missing

Critical Care expects a completed reporting checklist for prediction-model studies, and this study develops and externally validates prediction models. Neither the manuscript nor the Supplement mentions TRIPOD+AI, or any other guideline. Against TRIPOD+AI, the following items are absent or incomplete:
- **Item 5a/6a, data dates:** the study period (years of data collection) for PhysioNet 2019 hospitals A and B and for 2012/MIMIC-II is never stated. "Several years old" in the Limitations is not enough.
- **Item 3c/2, intended use and users:** the models are research instruments, not candidates for deployment. The paper should say so explicitly, and should state the intended prediction moment (hourly, in the ICU, 6 hours before onset).
- **Item 12, class imbalance:** hourly prevalence is 1.2–2.7%. The paper does not say whether any reweighting or resampling was used. As far as I can tell from `src/`, none was. State that.
- **Item 12/23, calibration uncertainty:** calibration slope is reported as a point estimate only (Table 4). Calibration of the local models is not reported, so there is no reference point for the transported slopes.
- **Item 14, fairness:** subgroup performance (sex, age) was not assessed. This is acknowledged, but the checklist should point to the acknowledgement.
- **Item 18/27, open science:** the protocol is not in a public registry. The checklist should state where the version-controlled plans can be accessed.

**What change would resolve this:** add a completed TRIPOD+AI checklist as an additional file, with a page or section reference for each item. Add the data-collection years per database to the Methods ("Data sources and cohorts"). Add one sentence each on intended use, class imbalance handling, and the fact that the models are not proposed for deployment. Add bootstrap CIs for the calibration slopes in Table 4, and report the local models' calibration slope and calibration-in-the-large for reference.

### 2. [MAJOR] The reproducibility evidence does not cover the analyses the revised claims depend on

The revised abstract and Discussion rest heavily on plan v10 (pre-onset censoring, operating metrics) and plan v11 (LR with encoding repairs, widened grids). v11 involved new model fits. The only executed reproducibility check (`results/repro_check.json`) predates these and covers the E6 primary analysis only. Supplement S3 says "the reproduction script was later extended to re-run further confirmation analyses", and the Response (R3-9) concedes that the JSON still documents only the original check. Even the extended script does not cover v11 or the new fits. Because its added steps end in `|| true`, a crash would show up only as `false`, with no error recorded.

**What change would resolve this:** re-run `scripts/repro_check.sh` from a fresh clone of the submission commit, and commit the new `repro_check.json`. Extend it to include `analyze_v11.py --phase confirm`, a retrain of at least one v11 job (one LR job with encoding repairs and one LightGBM job with the widened grid), and `global_holm.py`. Remove `|| true` so that failures surface, or log exit codes into the JSON. Then update S3 to describe what was actually verified.

### 3. [MAJOR] The headline operating point is not clinically meaningful

Table 4 fixes the threshold at 80% hour-level sensitivity. At that threshold the models raise about 39–57 alerts per 100 patient-hours, so roughly half of all ICU hours alarm, at a PPV of 2–3%. No unit would run a sepsis alert at that burden. Yet the abstract and Discussion translate the LightGBM result into clinical terms through this threshold: "detected 6.7 percentage points fewer septic hours". For a clinician reader, a 6.7-point sensitivity difference at a near-useless operating point says little about what would happen at a deployable alert rate. The Discussion's claim that the hospital change "appeared mainly as ... a larger alert load" is also tied to this threshold. Separately, hour-level sensitivity counts post-onset hours. It is not "patients detected before onset".

**What change would resolve this:** either justify the 80%-sensitivity threshold clinically, or add (descriptively, labelled as post hoc) a clinically plausible operating point. Examples are a threshold giving a fixed alert rate of about 5–10 alerts per 100 patient-hours in the source, or a patient-level "alerted at least once in the 6 h before onset" sensitivity with alerts per patient-day. In the abstract and Discussion, state the alert burden next to the 6.7-point figure, or move that figure out of the abstract. The Limitations should note that the operating analysis uses an alert rate that is not clinically realistic.

### 4. [MAJOR] Journal fit: the clinical take-home is a restatement of existing guidance, and the paper is long and methodologically dense for a Critical Care readership

The actionable conclusion, "imported models need local labelled evaluation, including calibration and alert burden", is already standard guidance (TRIPOD+AI, Van Calster 2019, and the updating literature the paper itself cites). The novel content is a methodological contrast (D) whose interpretation, by the authors' own account, cannot separate a hospital effect from shift magnitude, plus a set of negative secondary analyses that replicate known results. The paper needs a glossary of 9 terms (W, X, XX, D, D9, SPRU, "unlabelled fixes", and so on). Its Table 2 lists 18 hypotheses across 10 plan versions, with columns for within-plan and study-wide Holm. The Results section reads like a methods report. A clinician reader of Critical Care will struggle to extract what to do differently.

**What change would resolve this:** add a short "Key messages" or "Take-home" box for clinicians, if the article type allows one; the authors should confirm. Reframe the Discussion's clinical implications around something the data add beyond existing guidance. An example: "between-unit transfer within a hospital is not a valid proxy for performance at another hospital; a model that transfers well across your own ICUs can still lose about 0.07–0.12 AUROC elsewhere." Move the dose–response, SPRU, label-free and hypotension sections largely to the Supplement, keeping one sentence each in the main text. Target about 3,500–4,000 words of main text. Alternatively, consider a methods-oriented venue. If the authors stay with Critical Care, the editor should be told explicitly why this belongs in a clinical journal.

### 5. [MINOR] The Response to Reviewers is out of date with respect to the revised manuscript

Responses R1-12, R3-3, R3-4 and R3-10 still say that exclusion counts per hospital, patient characteristics per cell, septic patients per test cell, AUPRC and missingness by variable "have not been added" and "are flagged as missing in the Limitations". All of these are now in Supplementary Table S14 and cited in the Methods and Limitations. Reviewers comparing the documents will find them contradictory.

**What change would resolve this:** update those four responses to say that the items were added (Table S14; Methods, Data sources; Limitations, "Selective exclusion"), and note what remains missing (no participant flow diagram figure; characteristics limited to age, sex, hours of data and septic %).

### 6. [MINOR] The exclusion is differential by outcome in hospital A, and this is not reported

From Table S14: in hospital A, 992 of the 9,522 excluded stays were septic (10.4%), against about 798 of the 10,814 analysed stays (7.4%, from the cell totals). In hospital B the proportions are similar (5.3% excluded, 5.3% analysed). So the unit-indicator exclusion in A preferentially removed septic stays, which bears directly on the "Selective exclusion" limitation.

**What change would resolve this:** report septic prevalence among excluded and included stays per hospital in Table S14, and in one sentence of the Limitations. Also include a CONSORT-style flow diagram, from 40,336 stays to 24,719 patients in four cells, with split sizes, as a figure or supplementary figure.

### 7. [MINOR] Supplement navigation and the Table 1 content

The Supplement's Contents list stops at S13, but S14 exists and is cited in the main text. Table 1 (hourly sepsis) gives test patients and hourly prevalence but not septic patients per test cell (115/48/75/85), and that number is what governs precision.

**What change would resolve this:** add S14 to the Contents. Add a "septic patients (test)" column to Table 1 for the hourly sepsis task, and the analogous counts for the static task, whose small numbers (about 25–60 septic stays) are cited as a reason for null results.

### 8. [MINOR] Figure 2 labelling

The x-axis label reads "AUROC(other unit, same hospital) − AUROC(same unit, other hospital)" for every row. For the age-band and route rows (H4), the within-hospital source is the other age band or admission route, not the other unit. The hypotension row is also a W-versus-mean-of-two-X contrast (D9). The figure also does not mark which contrasts were confirmed. For example, the static route-control LR interval excludes 0 but was not confirmed after Holm correction, which a reader may misread.

**What change would resolve this:** relabel the axis generically ("AUROC(within-hospital source) − AUROC(other-hospital source)") and define the source per row in the caption. Mark confirmed contrasts, for example with filled markers for confirmed and open markers for not confirmed. Consider visually separating the primary row and the hypotension row.

### 9. [MINOR] Abstract and Results readability for clinicians

The Results paragraph of the abstract uses the symbol D, "study-wide Holm", "encoding repairs", "widened grids", "unlabelled fixes" and "label-free estimates" without definition. A clinician cannot interpret "D was 0.063" without knowing that it is an AUROC difference. In the main Results, bullets such as "study-wide Holm correction (adjusted p = 0.0090)" duplicate Table 2.

**What change would resolve this:** in the abstract, write the result in words ("models from the other hospital lost 0.063 (95% CI 0.031–0.098) more AUROC than models from the other ICU unit of the same hospital"), and give the local, W and X AUROCs once so readers see the absolute scale (for example, local about 0.83, other unit about 0.79, other hospital about 0.76 for LightGBM). Replace jargon with plain terms. In Results, cite Table 2 rather than repeating every p-value in the text.

### 10. [MINOR] Licences, ethics statement and the 2012 data

- The PhysioNet 2012 challenge licence is still "to be verified". This can be checked now on the PhysioNet project page (I believe it is the Open Data Commons Attribution License v1.0) and stated in the README and Data availability.
- The ethics statement is a placeholder. Even for de-identified open data, Critical Care expects a sentence noting that the original data collection was approved by the contributing institutions' review boards with waivers of consent, citing the challenge papers [5, 20], plus the local determination (exempt / not human-subjects research).
- "Consent for publication: Not applicable" carries an unnecessary placeholder.

**What change would resolve this:** state the 2012 licence, add the source-IRB sentence with citations, and leave only genuinely author-specific placeholders (local IRB determination, contributions, funding, competing interests, verification statement).

### 11. [MINOR] AI-use disclosure and verification

The AI-use statement is unusually transparent and consistent with Springer Nature policy: the AI is not an author and its use is described in the Methods. However, the whole study, including the reference list, was produced by an autonomous agent, and the human verification statement is still a placeholder. One reference DOI looks unusual and needs checking: ref 27, a medRxiv preprint whose DOI prefix is 10.64898 rather than medRxiv's usual 10.1101. The scoping claim ("15 machine-learning prediction papers in this journal, none separated these sources of loss") is unverifiable as written.

**What change would resolve this:** the human authors must complete the verification statement, specifying who checked data, code, results and each reference. Check ref 27 and every other DOI/arXiv identifier against the source. Either describe the scoping search (database, query, dates, inclusion criteria, list of the 15 papers in the Supplement) or delete the sentence.

### 12. [MINOR] README is stale relative to the paper

- The README still frames the study as estimating "how much of the performance loss is due to the site" and whether a hospital can "repair the site component" with SPRU. The paper explicitly disavows that site attribution, and SPRU failed.
- It calls the plans "Pre-registered", which the manuscript has correctly withdrawn.
- It points readers to internal files (`HANDOFF.md`, `state/`, `journal/`) without explanation.
- `ids.txt` for `format_refs.py` is not provided.
- `scripts/descriptives.py` (Table S14) is missing from the command table.
- `CURRENT_PLAN` → v9, so `launch.sh` "full current plan" does not reproduce the v11 fits. The v11 command line covers them, but the README should say so.
- The README does not state that PhysioNet 2019 access requires no credentialing but does require acceptance of the licence.

**What change would resolve this:** rewrite the README introduction to match the manuscript's framing ("prospectively specified, version-controlled plans"). Add `descriptives.py` and `make_figures.py` outputs to the table, commit `ids.txt` or the reference identifier list, and explain that the v10/v11 jobs are run by their own commands. Add a short "map from manuscript table/figure to result file" (for example Table 3 → `results/analysis/E6_confirm_test.json`, Table 4 → `results/analysis/v10_confirm.json`).

### 13. [MINOR] Limitations: remaining gaps

The Limitations section is now largely complete and honest. It addresses two hospitals, site M's dependence on A, understated uncertainty, shift magnitude, grids, route as a feature, the label, selective exclusion and model coverage. Four items are still missing:
- (a) The study ran 11 plan versions within about five days, several written after seeing earlier results or reviewer comments (v5, v10, v11). The prospective-specification safeguards are described, but the risk of analytic flexibility across plans, the "garden of forking paths", deserves one sentence. The post hoc study-wide Holm correction mitigates this only partly.
- (b) The operating-point limitation (concern 3).
- (c) Only test-split patients from two hospitals were used. The hidden third challenge hospital, which would be the natural external test, is not openly available, so this is not a choice the authors could avoid but should be said.
- (d) The B_MICU training set differed slightly between exploration and confirmation (S3). This is minor, but it belongs with the other deviations if mentioned at all in the main text.

**What change would resolve this:** add (a) and (b) as Limitations bullets. Optionally merge (c) into the "Two hospital systems" bullet.

### 14. [MINOR] Table 2 density and internal labels

Table 2 has eight columns and mixes plan labels ("v5 (v8)", "v7 (v9)") that are meaningful only to someone who has read the repository. The note "The label H11 was not assigned" shows that the numbering is internal.

**What change would resolve this:** move the plan column and the H-labels to the Supplement (keep a cross-reference table in S2). Renumber the hypotheses consecutively in the main text, and split Table 2 into "primary and robustness" and "other secondary" so that the main table fits on one page.

---

## Summary of MAJOR concerns

1. No TRIPOD+AI checklist; data-collection dates, intended use, class-imbalance handling and calibration-slope uncertainty are missing.
2. The executed reproducibility check covers only the original primary analysis. The extended script has not been run, does not cover v11, and hides failures.
3. The 80%-sensitivity operating point (about 40–57 alerts per 100 patient-hours, PPV about 3%) is not clinically realistic, yet it is used for the abstract's clinical translation.
4. Journal fit: the clinical take-home restates existing guidance, and the main text is long and jargon-heavy for a Critical Care readership.
