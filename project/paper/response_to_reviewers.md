# Response to reviewers

## Round 1

*Note added in round 2:* study-wide Holm values quoted in the round-1 responses refer to the correction over 36 tests at that time. The current values (41 tests) are in Supplementary Table S12. Items that round 1 listed as missing but that were added later are marked "[updated]".

We thank the three reviewers for their careful reports. Section names refer to the revised manuscript (paper/manuscript.md). "S" numbers refer to the new Supplementary material (paper/supplement.md). The revision adds two prospectively specified analyses written after the review and before their jobs or analyses ran:
- plan v10 (analysis only): pre-onset label censoring, and operating metrics at a source-fixed threshold;
- plan v11 (new model fits): logistic regression with encoding repairs, and widened, equal-size tuning grids.

Several results cut against the original headline, and we report them as such. Concerns that need data we do not have are stated as limitations.

---

## Reviewer 1 (methodology and statistics)

**1. D does not identify a site effect; the dose–response control is uninformative.** We agree.
- **Reframing.** Throughout the abstract, Methods (Design and primary estimand), Discussion and Conclusions, D is now described as "the excess transport loss of a hospital change over the largest within-hospital population changes available". The text states that D cannot be separated from shift magnitude on these data. "Attributable to the site" has been removed, and the title has been changed.
- **Dose–response defects disclosed.** Results (Shift magnitude) and S8 disclose your points (a)–(c) and the extrapolation in (d):
  - the KL-type measure is bounded by probability clipping, and the site values lie near the bound;
  - the cross-hospital points come from the same two hospitals and are not independent;
  - the H8b partition-bootstrap probability equals (10/11)^11 and is uninformative;
  - the negative primary residual is an artefact of linear extrapolation.
- **Not done.** We did not build an adversarial or calendar-time within-hospital partition, or an unclipped cross-fitted shift measure. A within-hospital shift as large as the between-hospital shift (domain AUC near 1) would mostly separate patients by construction and would not be a natural population change. Calendar time is not available in the challenge data. A matched-shift test needs a multi-hospital database with unit labels, which requires credentialed access not available to us. This is listed as a limitation.

**2. Encoding repairs applied only to LightGBM.** We addressed this with new data (plan v11, H17).
- Logistic regression with the same encoding repairs gave D = 0.0626 [0.0290, 0.0965], against 0.0633 without repairs. Within-plan Holm p was 0.0015 and study-wide 0.0090 (Results, Robustness; Table 2).
- The XX > X pattern in the MICU targets is now reported and discussed (Discussion, What D can and cannot show; S5). It persists after the repairs and remains unexplained.
- Not done: the variant without source-range clipping or with pooled robust scaling. This is noted as a limitation of the encoding analysis, because other encoding differences such as charting resolution remain.

**3. Uncertainty understated; LR seeds identical; n = 2 hospitals.** Corrected in writing.
- Methods (Statistical analysis) now states that logistic regression is deterministic, that its seeds gave identical predictions and are not replicates, and that the bootstrap captures neither training-set variability nor hospital choice. It also states that all inference is conditional on two hospitals. S3 documents the zero seed variance.
- "Five fresh seeds" now refers to LightGBM only. Plan v11 used one LR seed.
- The two-hospital limitation appears in the abstract Conclusions and in the Limitations.
- Not done: refitting on bootstrap resamples of the training patients. We report this as a limitation (uncertainty understated) and do not claim the intervals cover training variability.

**4. LightGBM primary result fragile and overstated.** Agreed.
- **Abstract, Results and Discussion.** These now say that the LightGBM AUROC excess was confirmed within its plan but did not survive study-wide Holm correction (0.180), was not confirmed under pre-onset censoring (H15: 0.0187 [−0.0053, 0.0421]) or size matching (H6), and was confirmed with widened grids (H18: 0.0373) and in operating terms (H16).
- **Study-wide Holm recomputed.** It now uses one-sided p-values in each hypothesis's direction and only the primary dose–response specification (m = 36; S12).
- **p-value floor.** The floor of 0.0005 with 2000 resamples is disclosed in S12. We did not run an analytic clustered test or ≥ 20,000 resamples.
- **Size matching.** H6 was not re-run with more seeds, and training-set size remains a possible explanation for the LightGBM excess.

**5. Equal tuning budget nominal (grid boundary).** We addressed this with new data (plan v11, H18): five configurations per model.
- D was confirmed for LightGBM (0.0373 [0.0168, 0.0604]) and for logistic regression (0.0440 [0.0131, 0.0766]). The LR result did not survive study-wide Holm correction (0.0600).
- Logistic regression now chose interior values. LightGBM chose the new lower edge (4 leaves) in 12 of 20 fits, which we report as a limitation (Results, Robustness; S5).
- Early stopping on rounds remains an extra degree of freedom for LightGBM, as stated in S5.

**6. Pre-registration narrative inaccurate.** Corrected.
- "Pre-registered" has been replaced by "prospectively specified and version-controlled".
- Methods (Prospective specification) and S2 state that plan_v1 is evidenced only by the commit that contains exploration results, list plans v2–v11, and give a commit and date table (Table S2).
- S2 also states that the split reconstruction used test-file patient identifiers but no test outcomes or metrics.

**7. Bootstrap details mis-stated.** Corrected.
- The Table 3 note gives 2000 resamples at hour level and 400 at patient level, with a smallest attainable p of 0.0025.
- Methods (Statistical analysis) describes the p-value as 2·min(P(D* ≤ 0), P(D* ≥ 0)) from the percentile distribution.
- Not done: BCa or bootstrap-t intervals.

**8. Age-band test close to a null control; route uses a model feature.** Age is now labelled a weak control in Table 2 and in Results, which state that it mainly re-tests a positive site gap. Age is no longer used in a tally of independent support. The fact that the route variable is also a model feature is stated in S7 and the Limitations. The sensitivity analysis without that feature was not run.

**9. H2 share and counting H2 as passed.** The "passed" tally has been removed. Table 2 lists H2 as "passed as specified; an artefact (no cross-hospital gain)". The source-role AUROCs are reported (Results, Unlabelled fixes; S6), and S6 notes that the ratio is unstable.

**10. Few-label split-half check confounds two errors.** This is now stated in Results and S6, which say that the check understates the precision of a single sample. We did not compute clustered standard errors as a function of n or the n needed for a ±0.03 half-width.

**11. Hour-level AUROC includes post-onset hours; calibration and alert metrics.** We addressed this with new analyses (plan v10).
- Pre-onset censoring is reported in Methods (Outcome definition), Results and Table 2. It was confirmed for LR and not for LightGBM.
- Calibration and operating metrics at a source-fixed threshold are reported in Table 4 and S11.
- The challenge utility score was not computed.

**12. Cohort reporting (training sizes per cell, exclusions by hospital).** [updated] Addressed. Training, validation and test patients and septic patients per cell, and exclusion counts per hospital, are in Table S14. Table 1 now gives septic test patients per cell. The training-set drift of B_MICU between exploration and confirmation is disclosed in S3; it affects only exploration models.

**13. Small inconsistencies.**
- r = 0.18 is now labelled as the exploration value; the confirmation values (0.29 and 0.25) are used in Results.
- The shift-size table now uses test-split values only (S7).
- Self- and blind scores and internal file references have been removed.
- The "Status of this draft" line and the "exploration so far" wording have been removed.

---

## Reviewer 2 (novelty and related work)

**1. The significance claim outruns the identified quantity.** Agreed.
- The title, the abstract Methods sentence and the Design section have been reframed as in R1-1.
- The former contributions list has been removed.
- The Discussion states that the defensible claim is "the hospital change cost more than any within-hospital change we could construct".
- Gong et al. 2017 is cited as an example of the kind of within-hospital encoding change that a matched-shift control would need. No such change is available in open data (Discussion).

**2. Missing prior work on pooled training and updating.** Corrected.
- Wiens 2014, Yang 2022, Moor 2023 and Janssen 2008 are now cited (Discussion, Comparison with prior work; S10).
- The pooled-retraining result is presented as a replication.
- SPRU is reduced to a short Results paragraph, with details in S10.

**3. Mischaracterised motivating evidence.**
- The atrial fibrillation model [Guan 2024] is now described correctly as a temporal validation in an earlier-era cohort of the same hospital (Background).
- The "15 papers" statement is restricted to a scoping sample of one journal, explicitly not a systematic review, and the internal file path has been removed.
- Singh 2022 and Austin 2016 are cited as prior attempts to explain cross-hospital heterogeneity (Background; Discussion).

**4. Reference list incomplete.**
- The reference list was rebuilt from Crossref and arXiv metadata with authors, journal, year, volume and pages.
- References are numbered in order of first citation, and uncited entries were dropped.
- Nieboer 2016 and Pfeiffer 2022 are cited with the case-mix methods (Background).
- Preprint status is flagged in the text where a preprint carries a comparison (the closest same-data study, and the process-feature study).
- The human authors must still verify every reference (Methods, Use of artificial intelligence).

**5. Breadth narrow.** The abstract Conclusions now state "two hospital systems and one hourly sepsis task". Replication on eICU-CRD, MIMIC-IV, HiRID or AUMCdb requires credentialed access that was not available to us, and is listed as a limitation. The hidden third hospital system of the 2019 challenge is mentioned in the Background.

**6. Non-standard material.** The "Honest novelty assessment" section, the self- and blind scores, internal journal and decision IDs and the protocol gate labels have all been removed. The process narrative has moved to S1. The manuscript is restructured into Background, Methods, Results, Discussion and Conclusions.

**7. "Pre-registered" too strong.** The wording has been replaced (see R1-6). The Methods state that the plans were not deposited in a public registry. Depositing them on OSF or Zenodo with the original timestamps is left to the human authors. The inconsistencies (plan range, "exploration so far") have been fixed.

**8. Label-free contribution close to tautological.** Agreed. The Discussion now presents it as an expected consequence of near-zero overlap and a practical illustration, not a finding. The analytic Hanley–McNeil or DeLong comparison was not done (S6).

**9. Clinical significance.** Calibration-in-the-large, Brier score, calibration slope, sensitivity, PPV and alerts per 100 patient-hours at a source-fixed threshold are now reported for W versus X transfers (Table 4; Results, Operating metrics and calibration; Van Calster 2019 cited). Metrics for XX transfers were not analysed.

---

## Reviewer 3 (clarity, reproducibility, journal fit)

**1. Structure and register.**
- The manuscript has been restructured into Background, Methods, Results, Discussion and Conclusions.
- The autobiographical narrative, internal IDs, gate labels and the novelty section have been removed, and the history has moved to S1.
- Hypotheses now have plain names in one table with category (primary, secondary, exploratory) and plan label (Table 2).
- Section numbering has been removed in line with journal style, and a glossary box has been added.

**2. Abstract over the limit.** The abstract was rewritten to within 350 words (349 in round 2, including section labels). The seed numbers and the undefined "SPRU" have been removed from it. [updated] A Key messages box was added in round 2. Whether the article type allows it should be confirmed against the current instructions.

**3. Figures, flow diagram, Table 1.**
- Figure 1 (design schematic) and Figure 2 (forest plot of D across all confirmatory contrasts) have been added.
- The secondary tables have moved to the Supplement, and the reference to a non-existent Table 11 has been resolved: the verification is now Table S13.
- [updated] Exclusion counts per hospital and patient characteristics per cell (age, sex, hours of data, septic %), hourly missingness and AUPRC are in Table S14, cited in Methods and Limitations. Still missing: a participant flow diagram as a figure. The flow counts are given as a table.

**4. Outcome definition.**
- A new Methods subsection (Outcome definition) states that SepsisLabel is 1 from 6 hours before the Sepsis-3-based clinical onset, that septic stays are truncated after onset in the challenge data, and that the primary hour-level AUROC includes post-onset labelled hours. The pre-onset censoring analysis (H15) is reported, with numbers of rows censored per cell in S11.
- [updated] Septic test patients per cell are in Table 1, and AUPRC by source role is in Table S14.

**5. Site M versus hospital A.** The text now states that hospital A is BIDMC [Reyna 2020] and that MIMIC-II was drawn from BIDMC ICUs [Saeed 2011]. A–M is therefore described as a same-institution shift across eras and extractions, and B–M and A–B as the cross-institution pairs (Methods; Results, Mechanism, static task and hypotension task; S9). Patient overlap between A and M cannot be excluded, which is listed as a limitation. H9 and H10 are reinterpreted accordingly: the small A–M excess is what a same-institution pair would be expected to show. H9 itself was not recomputed on cross-institution pairs only; the per-pair estimates are reported.

**6. Stale statements.** A consistency pass has been done:
- plan range now v2–v11;
- every results section leads with confirmation, and exploration is in S4 and S8–S11;
- the "should be expected to change on confirmation" text and the variant-ledger contradiction (S2) have been removed or corrected;
- SPRU is reported from its confirmation;
- the status line has been removed;
- Data availability refers to the README.

**7. Ethics, licences, authorship, AI use.**
- The 2019 licence is stated as CC BY 4.0, and the 2012 licence is marked "to be verified by the authors".
- A Methods paragraph on AI use has been added, with a placeholder for the human authors' verification statement. It states that the AI agent is not an author.
- Ethics, authorship, contributions, funding and competing interests remain clearly marked placeholders that only the human authors can complete.

**8. Clinical relevance: calibration, thresholds, alert burden.** Addressed with plan v10 (Table 4; S11). We have not translated the few-label results into a required number of local patients, because the split-half check understates precision (R1-10).

**9. Reproducibility of the README.** The manuscript and supplement now point to the README for every command and for licence information. The repository README now has a table-to-command map, including the static task, the label-free estimators, the published-protocol reproduction and the plan v10/v11 analyses. It also gives the full re-run time and a licence note. [updated] A fresh-clone run (results/repro_check.json, commit 15aa04a) now shows the primary, hypotension (v6) and plan v10 tables byte-identical. The script has been extended to plan v11 and fails on error, but no run of the extended script is recorded yet. The repository URL, archive DOI and public deposit remain for the authors.

**10. Sample size and missing data.** A precision statement has been added (Methods, Statistical analysis), and LightGBM's native handling of missing values is now stated. [updated] Hourly missingness of key variables by cell is in Table S14.

**11. H3 criterion not specified.** Now stated in Methods (Hypotheses) and S6: supported if at least half of the cases have |error| > 0.03 for every estimator.

**12. Limitations gaps.** All six points have been added to the Limitations:
- (a) the A–M same-institution issue;
- (b) post-onset hours;
- (c) the unit-indicator exclusion;
- (d) old data and the label definition;
- (e) only two model classes and small grids, with no deep sequence models;
- (f) no subgroup or fairness analysis.

**13. Length and table density.** The main text (Background to Conclusions, excluding tables, captions and glossary) is about 4,600 words. It has four tables and two figures, and the rest is in the Supplement.

**14. Terminology.**
- A glossary box has been added.
- "Site" is defined operationally as a hospital system as represented in the data.
- Tables are captioned by content.
- The H11 gap is explained in the Table 2 note: the label was never assigned.

**15. Claims about this journal's literature.** The statement is softened to a scoping sample of 15 papers in one journal (2023–2026), and the internal file path has been removed. A description of the search is not included in this revision.

---

## Round 2

Since round 2, one new plan (v12) was written before any of its jobs, with its analysis script frozen after a validation run (Supplementary Section S15). It adds:
- a training- and test-patient bootstrap for logistic regression;
- a spline-additive logistic model;
- logistic regression with per-hospital quantile scaling;
- a fixed alert-rate operating point;
- the hospital × unit interaction.

The study-wide Holm correction now covers 41 tests. The title now describes the work as a two-hospital case study.

### Reviewer 1

**1. "More than any within-hospital change" is contradicted by the length-of-stay partition; H8b failed; H8 is LightGBM-only.** Agreed.
- **Headline restated.** Throughout, it now reads "more than the ICU-unit, age-band and admission-route changes within a hospital" (abstract Conclusions, Discussion, Conclusions). The abstract Results and the main Results (Shift magnitude) state that a length-of-stay split within each hospital cost more than the hospital change (0.198 vs 0.062).
- **No exclusion.** We do not exclude the length-of-stay partition.
- **H8b reported.** H8b is a separate "Failed" row in Table 2, and H8 is labelled "no interpretable test".
- **LR not run.** The dose–response partitions were not re-run for logistic regression. This is stated in Results ("run for LightGBM only").

**2. The LR excess may reflect misspecification of the linear model.** We tested this with plan v12.
- **Flexible model.** A spline-additive logistic model halved D (0.0319 [0.0094, 0.0551]; within-plan Holm 0.024; study-wide 0.0810), to near the LightGBM value.
- **Scaling.** Per-hospital quantile scaling did not reduce D (0.0709).
- **Interaction.** The hospital × unit interaction is reported with CIs: logistic regression 0.0458 [0.0043, 0.0861]; LightGBM 0.0169 [−0.0060, 0.0412].
- **Writing.** The abstract now leads with model-class dependence. The Discussion (What D can and cannot show) says that part of the logistic-regression excess plausibly reflects linear extrapolation under covariate shift.

**3. "Held in every robustness analysis" overstated.** This wording has been removed.
- H7 (static task) is now in the abstract and in the Results summary for both models.
- H15, H17, H18 and the v12 analyses are labelled as sensitivity analyses on the same patients, not replications (Methods, Analyses and their status; Results; Table 2).
- The study-wide failures are listed explicitly: widened grids 0.0700, training bootstrap 0.2200, spline 0.0810.

**4. Training-set variability.** Done for logistic regression (plan v12; 50 training-patient resamples with refitting and tuning, combined with test-patient resampling).
- D is 0.0565 [0.0183, 0.0983]: confirmed within plan (Holm 0.040) but not study-wide (0.2200). This is reported in the abstract.
- Not done for LightGBM, where training variability remains unpropagated (Limitations).

**5. v3–v11 specified after unblinding; test split reused.** Agreed and relabelled.
- Only the plan v2 analyses are called prospectively specified.
- Plans v3–v9 are "secondary, specified after the primary result", and v10–v12 "secondary, specified after external review" (Methods; Table 2 status column; S2).
- Reuse of the test split and analytic flexibility are stated in Methods and Limitations.
- Public deposit of the plans requires the human authors.

**6. Undisclosed H3 estimator deviation.** Disclosed in S2 (item 9): plan v1 listed ATC and DoC, which were not run, and the model-implied estimator was added. For logistic regression, the 60 cases are 12 unique transfers × 5 identical seeds. We did not add ATC or DoC, or recompute the shares over unique transfers.

**7. H8 dismissed post hoc.** Table 2 and Results now state that the pre-specified magnitude control "did not give an interpretable test" and that its no-extrapolation counterpart failed. The Discussion states that the design has no valid magnitude control on these data.

**8. Interaction structure unexplored.** D is now formalised as a difference-in-differences contrast with explicit conditions, additivity and comparable shift size (Methods, Design and estimand). The interaction is reported with CIs (Results, Additivity; S5 and S15), and its implication is discussed: for logistic regression, D is not a separable hospital component.

**9. H16 thresholds on source test labels; unrealistic operating point.**
- Disclosed in Methods, Table 4 note, S2 (item 10) and Limitations.
- A label-free alert-rate rule (5% of source predictions; plan v12) was added. Under it, the LightGBM sensitivity difference was not confirmed (0.0312, Holm 0.068), and logistic-regression models from the other hospital fired about twice as many alerts (11.1 vs 5.7 per 100 patient-hours).
- The 80%-sensitivity figure was removed from the abstract. The text states that bedside consequences depend on the threshold rule.
- Not done: re-estimating the threshold within each bootstrap replicate, and specificity-based thresholds.

**10. ICU-time confounding.** Not done. It is listed as a limitation (ICU time).

**11. Study-wide Holm per plan specification.** We recomputed the correction with the two-sided p-values from the per-plan tables over the current 41 tests. The verdicts are unchanged except that the LightGBM admission-route control no longer survives (S12). H2 enters with its stored p-value in both versions. An analytic clustered test was not run.

**12. Consistency.**
- (a) Response letter updated (marked [updated] in Round 1).
- (b) Table 2 now gives the H12 within-plan Holm p values (0.036; 0.001, wrong direction).
- (c) The contradictory sentence was removed.
- (d) The selective exclusion is reported qualitatively in Limitations and S14: about one in ten excluded A stays were septic, more than among analysed A patients. No reweighting or unit-imputation sensitivity analysis was run.
- (e) The B_MICU training drift affects only exploration models (S3). Confirmation used the pinned split, so no confirmed D(t) involves the drifted training set.

### Reviewer 2

**1. The closest same-data preprint [Aaron et al.] is under-credited.**
- **Background.** It now attributes near-perfect hospital identification on PhysioNet 2019 to the preprint, and presents our domain AUC as a replication on the unit-annotated subset.
- **Discussion (Comparison with prior work).** A new paragraph states that the preprint already reported hospital separability, a frozen 80%-sensitivity source threshold (our rule (a)), external calibration slopes and an indicator ablation. It also says that our findings agree and that the new element is the within-hospital unit contrast.
- **Values.** [updated in round 3] According to reviewer R2, the specific values (for example its AUROC for hospital identification and its calibration slopes) are reported in the preprint's abstract. We did not re-extract them, and they are not quoted because the manuscript reports only numbers from our own result files.

**2. D not formalised; additivity fails.**
- (a) Done: D is formalised as a difference-in-differences contrast with its identifying conditions, and the interaction is reported as a test of additivity. Additivity fails for logistic regression (Methods; Results; Discussion).
- (b) Not done: a simulation study. The design is described as a contrast and case study, not a validated method.

**3. Breadth: two hospitals; eICU credentialing is free.** We agree that credentialing is routine. It requires a named human to complete training and sign a data use agreement, which could not be done within this study. The paper is retitled and reframed as a two-hospital case study (title, abstract Conclusions, Limitations). Replication on eICU-CRD or MIMIC-IV is left to the human authors.

**4. Significance disproportionate; LR may reflect scale handling.**
- (a) Done: per-hospital quantile scaling (D unchanged, 0.0709) and a spline-additive model (D halved, 0.0319) are reported in the abstract (spline) and Results.
- (b) Done: the abstract leads with model dependence.
- (c) The local-evaluation recommendation is now presented as consistent with existing guidance (Clinical implications, citing Van Calster 2019 and the external validation of a proprietary sepsis model by Wong et al. 2021). Sperrin et al. 2022 was not added because we could not verify its metadata; the authors may add it.

**5. Missing related work.** Added from references we could verify or that were already in our verified list:
- the missingness-aware conformal preprint (arXiv:2609.30781);
- Eickelberg et al. 2023;
- Zech et al. 2018;
- Wong et al. 2021.

The novelty statement is qualified ("complete factorial"). Not added because full metadata could not be verified in this revision: Suresh 2018, Johnson 2018, Nestor 2019, Ding 2021, Song 2020, Finlayson 2021 and Fleuren 2020. Nestor 2019 and Ding 2021 are particularly relevant and should be added after verification.

**6. Futoma et al. as a partial crossed design.** It is now described as a partial (three-cell) hospital × care-setting layout. The text says our process-feature result agrees with it descriptively but that our formal mechanism test was not confirmed.

**7. "Scoping sample of 15 papers".** The sentence has been deleted.

**8. Stale statements versus S14.** The Limitations bullet and the response letter have been updated. The selective-exclusion limitation is kept and now notes the higher septic proportion among excluded A stays.

**9. Motivating examples.** The Background now leads with sepsis-specific transport failures: a proprietary sepsis model, multi-site deep-learning sepsis models and the hidden third challenge hospital. One cross-domain ICU example is kept.

**10. Preprint dependence.** Preprints remain flagged in the text. Whether [Aaron et al.], [Yamamoto et al.] and the arXiv decomposition papers have peer-reviewed versions must be checked by the authors before submission.

### Reviewer 3

**1. TRIPOD+AI checklist and missing items.** A checklist is added (S16), with an item → section map.
- Methods now state: intended use (research instrument, not for deployment, with the prediction moment); class imbalance (no reweighting or resampling; verified in src/train_eval.py); and data-collection years (not given in the released challenge files, with reference to the source publications).
- Local-model calibration slopes are given as a reference range (Results, Operating points and calibration).
- Bootstrap CIs for calibration slopes are not available, as stated in the Table 4 note.

**2. Reproducibility of v10/v11.**
- A fresh-clone run now reproduces the primary, plan v6 and plan v10 tables byte for byte (results/repro_check.json, commit 15aa04a).
- The script no longer ignores failures and has been extended to plan v11.
- [updated in round 3] The extended script has since been run (results/repro_check.json, commit 05da696): the primary, v6, v10 and v11 tables were byte-identical, and an LR retrain matched exactly with two BLAS threads (thread-count note in S3). Plans v3, v4, v5, v7 and v12 have not been re-run from a fresh clone.

**3. Unrealistic operating point.** The 80%-sensitivity figure was removed from the abstract. Its alert burden (38.5–56.9 per 100 patient-hours, PPV 0.023–0.033) is stated next to it. A label-free 5% alert-rate rule was added (plan v12; Table 4), and the operating-point limitation is in the Limitations. A patient-level "alerted before onset" metric was not computed.

**4. Journal fit, length, jargon.**
- A Key messages box was added, and the glossary was shortened.
- The main text is shorter: about 3,750 words, excluding tables, captions and boxes.
- The hypotension, label-free and updating results are reduced to one bullet each.
- The clinical implication is reframed around what the data add beyond existing guidance: within-hospital transfer is not a proxy for transfer to another hospital, and operating consequences depend on the threshold rule.
- Whether a clinical or a methods venue is preferable is for the authors to decide.

**5. Response to reviewers out of date.** Updated; see the [updated] items in Round 1.

**6. Differential exclusion by outcome in hospital A.** Reported qualitatively in Limitations and S14. Exact proportions were not added beyond the counts in Table S14. A flow diagram figure is not provided; the flow table is.

**7. Supplement contents and Table 1.** The Contents now list S14–S16. Table 1 has a septic-test-patients column. Septic counts per cell for the static task are not available in the result files.

**8. Figure 2 labelling.** The figure was regenerated with a generic axis label and with filled and open markers for confirmed and not-confirmed contrasts. The caption defines the within-hospital source for the age-band and route rows and the D9 contrast for hypotension.

**9. Abstract readability.** The abstract now states results in words, with the absolute AUROC scale (local about 0.83, other unit 0.79, other hospital 0.76 for LightGBM). Terms such as "study-wide Holm", "encoding repairs" and "widened grids" were removed from it. The Results text cites Table 2 rather than repeating most p-values.

**10. Licences and ethics.**
- The ethics statement now notes that data collection and de-identification were done by the contributing institutions and challenge organisers, citing the source publications. The local determination is left as a placeholder.
- The "Consent for publication" placeholder was removed.
- The 2012 licence is still marked "to be verified", because we could not check the PhysioNet page.

**11. AI-use verification.**
- The verification statement remains a placeholder for the human authors.
- The unverifiable scoping sentence was deleted.
- Reference [Yamamoto et al.] (a medRxiv DOI with an unusual prefix) and the two references added in round 2 (Wong 2021, Zech 2018) must be checked against Crossref before submission. The repository history records that Wong and Zech were verified via Crossref after round 2.

**12. README stale.** [updated in round 3] The README has since been updated in the repository (descriptives command, CURRENT_PLAN note, no "pre-registered" or "site component" wording).

**13. Limitation gaps.** Analytic flexibility across twelve plan versions, the unrealistic operating point and the unavailability of the hidden third hospital have been added. The B_MICU drift is described in S3 and affects exploration only.

**14. Table 2 density and internal labels.** The plan column and the H-labels were removed from main Table 2, which now has a status column. A cross-reference table (S2b) maps each analysis to its plan and original label, including the unassigned H11. Table 2 was not split into two tables.

---

## Round 3

This is a text-only revision with no new analyses. The title is shortened to "Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study". The main text is restructured around the primary contrast, its sensitivity analyses and the operating-point results. New references are marked [VERIFY] in the list until checked against Crossref or arXiv.

### Reviewer 1

**MAJOR 1. H19 study-wide failure is an artefact of 50 replicates.** Agreed.
- **What we now say.** The Results (Table 3 and its footnote), the Discussion, S12 and S15 state that no replicate had D ≤ 0. The p-value is therefore at its floor of 1/50, and the study-wide verdict is indeterminate (it could not have been positive).
- **Estimate.** We state that 0.0565 is the mean over bootstrap-trained models, against a full-sample D of 0.0633, and that the 50-value percentile CI is unstable.
- **Abstract.** The claim "lost study-wide significance once training-data uncertainty was included" was removed.
- **Not done.** A re-run with ≥ 500 replicates was not possible in this text-only round and is listed as a limitation.

**MAJOR 2. The LR excess rests on a regularisation-boundary model.** Agreed.
- **Reported dependence.** The abstract, Key messages, Results, Discussion and Conclusions now describe the LR excess as dependent on tuning and specification. They report that the original grid chose C = 0.01 in all 20 primary fits and in 198 of 200 training-bootstrap fits, and that D fell to 0.044 with the widened grid and to 0.032 with the spline-additive model. Neither survived study-wide correction.
- **Wording.** "Clearly" was removed.
- **Mechanism.** The extrapolation explanation is qualified: inputs are clipped to the source range, so the smaller excess of better-specified models may reflect fit quality.
- **Not done.** The optional table of source-model quality against D.

**MAJOR 3. Estimand error.** Agreed and corrected (Methods, Design and estimand; Results; Discussion).
- D = α − β does not involve γ, is invariant to the reference corner and does not require additivity. We no longer call D a difference-in-differences.
- The 2 × 2 difference-in-differences is the interaction I, which is reported descriptively and labelled as specified after review.
- The positive LR interaction is now read as sub-additive loss, consistent with loss that saturates with shift size, which supports the shift-magnitude explanation. We note that it is concentrated in the MICU targets.
- The abstract now says "a descriptive interaction suggested sub-additive losses for logistic regression".

**MINOR 4. Heterogeneity of D(t).** Methods now state that D averages four cell-specific contrasts from four source models, that non-additive source effects do not cancel, and that inference is conditional on these units. Results give the per-cell range (LR 0.026–0.097).

**MINOR 5. P-value convention.** Stated exactly in Methods and S12: floor 1/B, halved for one-sided tests. The (b + 1)/(B + 1) recomputation was not done.

**MINOR 6. Rule (a) intervals.** Stated in the Methods, the Table 4 note and the Limitations: intervals are too narrow because the thresholds were held fixed. Threshold re-estimation was not done.

**MINOR 7. LR convergence.** Added to the Limitations and S3. The fit uses at most 300 lbfgs iterations, and predictions differed by up to 0.010781 between two and four threads, which suggests possible non-convergence. Convergence warnings were not recorded. Determinism is now qualified as holding at a fixed thread count. No refit was done.

**MINOR 8. "Confirmed in every hourly-sepsis sensitivity analysis".** "Confirmed" has been replaced throughout by "significant within plan" or "significant study-wide", both defined in the Glossary. The Results state that the LR operating-point analyses were not significant.

**MINOR 9. 0.789 vs 0.790.** The result-file value 0.789 is now used; the sentence containing 0.790 moved to the Supplement summary.

**MINOR 10. ICU-time confounding.** Not analysed; it remains in the Limitations.

**MINOR 11. Length-of-stay partition uses future information.** Stated in Results (Shift magnitude) and S8. The largest gap among admission-defined partitions is given next to it (the ICU-unit partition, 0.045, rather than route, 0.026).

**MINOR 12. Repository wording in global_holm.md.** Outside paper/; it should be updated in the repository.

**MINOR 13. Reproducibility of plan v12.** S3 states that plan v12 has not been re-run from a fresh clone.

### Reviewer 2

**1. Headline conclusions selective.** The Abstract Conclusions, Key messages, Principal findings and Conclusions have been rewritten.
- (a) The length-of-stay result is stated alongside the other controls.
- (b) The age-band control is no longer listed in the conclusions and is flagged as weak in Results.
- (c) The LR result is described as specification-dependent and LightGBM as not robust.
- (d) The take-home now reads "within-hospital transfer results did not predict cross-hospital loss". The first Key message says that the within-hospital loss was smaller or larger than the cross-hospital loss depending on the split.

**2. Missing related work.** Added, using the bibliographic details and identifiers given in the review and marked [VERIFY]:
- Lyons 2023 (Background, Discussion);
- Kamran 2024 (Outcome);
- Ding 2021 (Background, same-data cross-hospital work);
- Nestor 2019 (Background, Discussion);
- Song 2020 (Background);
- Sperrin 2022 and Van Calster 2023 (clinical paragraph);
- Fleuren 2020 (Background).

Not added: Finlayson 2021, because no identifier was given in the round-3 review, and SofaNet (arXiv:2302.05702), which was not in the list we were asked to add.

**3. Significance and generalisability.** The Background now ends by stating that this is a worked example of the design, not an estimate of a hospital effect, and that the design's key condition (comparable shift sizes) does not hold here. The data requirements are stated in the Discussion: a within-hospital shift of matched magnitude, or many hospitals with unit labels. An eICU-CRD replication requires human credentialing and was not done. Venue fit is for the editor and authors.

**4. Aaron et al.**
- (a) Values: per the reviewer, they are reported in the preprint's abstract. We do not quote them, because the manuscript reports only numbers from our own result files, and we have not re-extracted them. The Discussion says the values are in its abstract.
- (b) Subgroups: we could not determine whether its subgroup analyses include unit type; this is now stated.
- (c) Static task: the null static-task result on the preprint's own protocol is now stated where the preprint is discussed.

**5. Peer-reviewed versions of preprints.** Not changed. The bibliographic entries are kept as generated from Crossref and arXiv; the authors should update them to proceedings versions before submission.

**6. Design versus method novelty.** The Background now states up front that the contrast is interpretable as a hospital component only under comparable shift sizes, and that this condition does not hold here. With the estimand corrected, additivity is not required for D itself. No simulation was done.

**7. Prior within-versus-between-site work.** The descriptions of Eickelberg et al. (within-system vs external transport, attributed informally to case mix) and Rockenschaub et al. (unit mix confounds validation) were expanded. You et al. is described as reporting both shift types side by side without crossing them.

**8. Housekeeping.** Reference entries were not altered, so the Agniel volume and the Aaron server format are left for the authors to check. On the response-letter inconsistency: the study-wide correction reported in the manuscript uses one-sided p-values. The two-sided recomputation in S12 is a check, which changes one verdict (the LightGBM admission-route control).

### Reviewer 3

**1. Abstract and Conclusions overstate the LR result.**
- "Clearly" was removed, and LR absolute AUROCs are given (local 0.76–0.81, other unit 0.74, other hospital 0.67).
- The specification dependence is stated, and "confirmed" is replaced and defined.
- The Abstract Conclusions now state that the excess cannot be separated from the larger between-hospital shift, and that a length-of-stay split cost more.
- The abstract is 349 words including section labels.

**2. Journal fit.**
- The hypotension, dose–response details, updating and label-free analyses moved to the Supplement, with one line each in the main Results.
- The old Table 2 was split into a short main Table 3 (hourly-sepsis AUROC sensitivity analyses plus the static task) with one verdict vocabulary, and a full Supplementary Table S17.
- A plain-language paragraph for ICUs considering an imported sepsis alert was added to the Discussion.
- The Figure 2 caption now decodes every H-label. We did not regenerate the figure (plain row names, status shading, a study-wide marker, a shorter axis label); that is left to the figure step.

**3. Response letter out of date.** The README and reproducibility items have been updated (marked "updated in round 3").

**4. Code licence and repository hygiene.** A code-licence placeholder was added to Code availability. The LICENSE file, CITATION file, agent-operation files, HANDOFF link and ids.txt are outside paper/ and are left for the authors.

**5. Reproducibility coverage.** S3 now states which plans were reproduced from a fresh clone (primary, v6, v10, v11) and which were not (v3, v4, v5, v7, v12). README commands are outside paper/.

**6. PhysioNet 2012 licence.** Still marked "to be verified by the authors"; we could not check the PhysioNet page.

**7. AI-use statement.**
- It now gives the study dates (24–29 November 2026), with a placeholder for the model name and version.
- It states that reviews during the study were by AI reviewer agents and that no clinical expert was involved, with a placeholder for any human oversight.
- "External review" is replaced throughout by "simulated internal review panel (AI reviewer agents run within the same study workflow)".

**8. TRIPOD+AI.**
- A blinding statement was added: the label was derived algorithmically by the challenge organisers.
- Items 20, 22, 23 and 5b in S16 were annotated with what is and is not reported.
- Not done: line-level locations, a flow figure, an included-versus-excluded comparison beyond septic counts, and collection years from the source papers (not restated, to avoid numbers outside our result files).

**9. Limitation gaps.** Added: (a) no clinical input; (b) the static-task power limitation, stated in Results; (c) hour-level AUROC weighting long stays; (d) persistence of current MAP in the hypotension task (S9).

**10. Presentation.**
- The Table 2 p column is relabelled "p, unadjusted (two-sided)" and a Holm column added.
- AUROC differences in the main text and Table 3 use three decimals.
- Calibration-in-the-large is expressed in percentage points against hourly prevalence.
- An Abbreviations section was added.
- The title was shortened.

**11. Figures.** Figures were not regenerated in this round. The Figure 2 caption was updated, and an operating-point figure was not added.
