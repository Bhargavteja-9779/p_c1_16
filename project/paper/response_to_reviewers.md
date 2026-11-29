# Response to reviewers (round 1)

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

**12. Cohort reporting (training sizes per cell, exclusions by hospital).** Partly addressed. Table 1 gives training, validation and test sizes for the hypotension cells. T1 training sizes per cell and exclusion counts per hospital are not in the stored result files and have not been added in this revision. Their absence is stated in the Limitations. They should be produced from the processed data before submission.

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

**2. Abstract over the limit.** The abstract has been rewritten to 348 words, including the four section labels. The seed numbers and the undefined "SPRU" have been removed from it. We found no requirement for a Key messages box for this article type. The authors should confirm against the current instructions.

**3. Figures, flow diagram, Table 1.**
- Figure 1 (design schematic) and Figure 2 (forest plot of D across all confirmatory contrasts) have been added.
- The secondary tables have moved to the Supplement, and the reference to a non-existent Table 11 has been resolved: the verification is now Table S13.
- Not done in this revision: a participant flow diagram with exclusion counts per hospital, and a table of patient characteristics per cell. These numbers are not in the stored result files. They must be generated from the processed data and are flagged as missing in the Limitations.

**4. Outcome definition.**
- A new Methods subsection (Outcome definition) states that SepsisLabel is 1 from 6 hours before the Sepsis-3-based clinical onset, that septic stays are truncated after onset in the challenge data, and that the primary hour-level AUROC includes post-onset labelled hours. The pre-onset censoring analysis (H15) is reported, with numbers of rows censored per cell in S11.
- Septic patients per T1 test cell and AUPRC are not reported in this revision.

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

**9. Reproducibility of the README.** The manuscript and supplement now point to the README for every command and for licence information. The repository README now has a table-to-command map, including the static task, the label-free estimators, the published-protocol reproduction and the plan v10/v11 analyses. It also gives the full re-run time and a licence note. The reproduction script was extended to re-run further confirmation analyses, but results/repro_check.json still documents only the original check of the primary analysis. An updated run is needed. The repository URL, archive DOI and public deposit remain for the authors.

**10. Sample size and missing data.** A precision statement has been added (Methods, Statistical analysis), and LightGBM's native handling of missing values is now stated. Missingness by variable and hospital is not reported; this is listed as a limitation.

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
