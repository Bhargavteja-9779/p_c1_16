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
- **Not verified.** The specific values from the preprint (for example its AUROC for hospital identification) are not quoted, because we could not verify them against the preprint text.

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
- A run of the extended script, and any reproduction of v11 or v12 fits, is not yet recorded. S3 states exactly what was verified.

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
- Reference [Yamamoto et al.] (DOI prefix 10.64898) and two newly added references (Wong 2021, Zech 2018; metadata taken from the reviewers' reports) must be checked against Crossref before submission.

**12. README stale.** Outside the scope of this manuscript revision, which changed only the paper files. The README framing ("site component", "pre-registered"), the missing descriptives command and the CURRENT_PLAN note need updating in the repository.

**13. Limitation gaps.** Analytic flexibility across twelve plan versions, the unrealistic operating point and the unavailability of the hidden third hospital have been added. The B_MICU drift is described in S3 and affects exploration only.

**14. Table 2 density and internal labels.** The plan column and the H-labels were removed from main Table 2, which now has a status column. A cross-reference table (S2b) maps each analysis to its plan and original label, including the unassigned H11. Table 2 was not split into two tables.
