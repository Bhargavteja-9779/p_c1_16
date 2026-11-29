# Final pre-submission check: *Critical Care* (Research article)

Files checked: `submission/src/manuscript.md` (M), `submission/src/supplement.md` (S), `submission/src/cover_letter.md` (C). Line numbers refer to these sources. Reference PDFs and both figure PNGs were also inspected. No source file was edited.

## Summary verdict

**Ready after the listed fixes.** The numbers are in very good shape. All 60 values spot-checked against `tables/`, `results/` and `figures/fig2_forest_data.csv` match, with three exceptions: one count is wrong (static-task septic stays), one summary claim is contradicted by the authors' own table (S4, "consistently larger"), and one description of the reproducibility check differs from S3 (thread counts).

These must be fixed before upload:
- the "References were generated from Crossref…" sentence;
- an "external review" mention and a "(specified after review)" aside;
- Table 1 and Figure 2 are never cited in the text, and Table 3 is cited before Table 2;
- Additional file 1 is never cited in the BMC way;
- three places say the length-of-stay result applies to both models, but only LightGBM was tested.

The abstract has 342 words with headings (338 without), so it is under the 350 limit. There are 8 keywords. All BMC declaration headings are present and in the standard order, but there is one extra non-standard heading ("Code availability").

---

## MUST FIX

**1. M:372. Production trace in the reference list.**
Current: "References were generated from Crossref and arXiv metadata for each identifier. Preprints are marked."
Replacement: delete the whole line. Preprints are already labelled "[preprint]" in each entry.

**2. S:428. "External review" (implies earlier peer review, and contradicts S:115, which says "internal review").**
Current: "The one-sided version was adopted after external review; the plans specified two-sided p-values."
Replacement: "The one-sided version was adopted after the authors' review of interim results; the plans specified two-sided p-values."

**3. M:127. Review-process aside.**
Current: "It was reported descriptively (specified after review)."
Replacement: "It was reported descriptively (specified after the primary result was known, in plan v12)."

**4. M:74. Table 1 is never cited in the text (only its caption at M:78).**
Current: "The four cells contain 24,719 patients (Supplementary Table S14)."
Replacement: "The four cells contain 24,719 patients (Table 1; Additional file 1: Table S14)."

**5. Figure 2 is never cited in the text (only its legend at M:218).**
M:233 current: "**Logistic regression.** The excess was significant within plan in every AUROC sensitivity analysis on the hourly task."
Replacement: "**Logistic regression.** The excess was significant within plan in every AUROC sensitivity analysis on the hourly task (Table 3, Figure 2)."

**6. M:135. Table 3 is cited (in Methods) before Table 2 (first cited at M:173), so tables are not numbered in order of first citation.**
Current: "**Sensitivity analyses of the primary estimate (Table 3):**"
Replacement: "**Sensitivity analyses of the primary estimate:**"

**7. Additional file 1 is never cited as such.** BMC requires additional files to be cited as "Additional file 1" and listed with a title and description.
- Replace "Supplementary Table" with "Additional file 1: Table", and "Supplementary Section" with "Additional file 1: Section", throughout M. The affected lines are 74, 76, 87, 133, 155, 165, 177, 190, 216, 231, 282, 329 and 334. At M:145, "(Sections S6–S10 and S15; full results in Table S17)" becomes "(Additional file 1: Sections S6–S10 and S15; full results in Additional file 1: Table S17)". At M:286–289, "(S6)", "(S9)" and "(S10)" become "(Additional file 1: S6)", and so on.
- Insert a new section after Abbreviations (M:348), before Declarations:
  "## Supplementary Information
  **Additional file 1.** Supplementary material (.docx). Sections S1–S17: development of the analysis; prospective specification and deviations (Tables S2, S2b); splits, leakage checks and reproducibility; exploration versus confirmation (Tables S4a–b); per-cell AUROC (Table S5); unlabelled fixes, label-free estimation and few-label checks (Tables S6a–c); other within-hospital controls (Table S7); dose–response control (Tables S8a–b); hypotension task (Tables S9a–b); few-label updating (Tables S10a–b); operating metrics (Table S11); study-wide Holm correction (Table S12); verification against published numbers (Table S13); cohort flow, characteristics, missingness and AUPRC (Table S14); plan v12 analyses; TRIPOD+AI checklist; full table of analyses (Table S17)."

**8. Wrong count of septic stays in the static task (M:243).** The source files (`results/v4/E11_staticc__*__test.json`, field `events`) give 62/29/39/58 test events for the unit-control cells and 161/75/72/57 for the route-control cells.
Current: "Its test cells held only about 25–60 septic stays each, so this is largely a power limitation."
Replacement: "Its test cells held only 29–62 septic stays each for the unit control and 57–161 for the route control, so power was limited."

**9. S:141. Claim contradicted by the supplement's own tables.** Validation estimates were *not* consistently larger. In S4a, route LR (0.076 vs 0.081) and size-matched LR (0.055 vs 0.062) are smaller. In S4b, quantile scaling (0.0622 vs 0.0709), spline (0.0279 vs 0.0319), H19 (0.0562 vs 0.0565) and |rule (b) LR| (0.0563 vs 0.0584) are smaller. In total, 14 of the 20 contrasts shown were larger in validation.
Current: "Validation estimates were consistently larger than test estimates. Primary analysis, LightGBM: …"
Replacement: "Validation estimates were larger in magnitude than test estimates in 14 of the 20 contrasts shown here, and shrinkage was largest for LightGBM. Primary analysis, LightGBM: …"

**10. The length-of-stay result is stated for both models, but the dose–response control was LightGBM only (S8, S17 row "LightGBM").** The abstract (M:21, M:23) correctly says "(LightGBM)"; these three places do not:
- M:297 current: "They lost less than under a within-hospital length-of-stay split."
  Replacement: "LightGBM models lost less than under a within-hospital length-of-stay split."
- M:342 current: "…within its hospital, but less than a within-hospital length-of-stay split."
  Replacement: "…within its hospital, but, for gradient boosting, less than a within-hospital length-of-stay split."
- C:19 current: "A within-hospital length-of-stay split cost more than the hospital change."
  Replacement: "For gradient boosting, a within-hospital length-of-stay split cost more than the hospital change."

---

## SHOULD FIX

### Numbers, rounding and claims

**11. M:329. Thread-count wording disagrees with S:133.** S3 says the 0.010781 difference was "under default threading" against the two-thread committed run, and that four threads changed per-cell AUROC by ≤ 0.0003.
Current: "Predictions changed by up to 0.010781 between two and four BLAS threads (per-cell AUROC by at most 0.0003; Supplementary Section S3)"
Replacement: "Predictions changed by up to 0.010781 between the default thread setting and two Basic Linear Algebra Subprograms (BLAS) threads, and per-cell AUROC by at most 0.0003 with four threads (Additional file 1: Section S3)"

**12. M:253. Overstated.** Mean slopes are below 1 (Table 4), but the per-seed LightGBM W transfers A_MICU→A_SICU had slopes of 1.11–1.21 (`results/E6_confirm__lgbm__none__A_MICU__s10x__test.json`).
Current: "Calibration slopes of transported models were below 1 for both source types."
Replacement: "Mean calibration slopes of transported models were below 1 for both source types (Table 4)."

**13. M:241. P-value and estimate are written in the same format, which is ambiguous.**
Current: "The primary excess was not significant study-wide (0.207). … It was significant study-wide with widened grids (0.037), although…"
Replacement: "The primary excess was not significant study-wide (Holm p = 0.207). … It was significant study-wide with widened grids (D = 0.037; Holm p = 0.0155), although…"

**14. M:19 (abstract). Understates what was pre-specified.** Plan v2 also pre-specified H2 and H3 (M:133, S:87). This change adds one word; the abstract stays under 350.
Current: "Only the primary test was specified before the held-out test data were used."
Replacement: "Only the primary analysis plan was specified before the held-out test data were used."

**15. M:282 and M:21. The 0.062 is the mean cross-hospital gap over all 11 partitions, not the primary site gap (0.071, Table 2).** Readers will compare 0.062 with 0.071.
M:282 current: "larger than the mean site gap (0.062)."
Replacement: "larger than the mean cross-hospital gap over all 11 partitions (0.062; Additional file 1: Table S8b)."

**16. M:32 (Key messages). Overstated.** Encoding repairs (0.063) and quantile scaling (0.071) did not shrink the excess.
Current: "…and shrank with better-specified models;"
Replacement: "…and shrank with a wider tuning grid (0.044) and a flexible additive model (0.032);"

**17. S:277. "Equals" is not exact.** (10/11)^11 = 0.350, while the bootstrap value is 0.348.
Current: "equals (10/11)^11, the probability…"
Replacement: "is close to (10/11)^11 ≈ 0.350, the probability…"

**18. S:47. Cannot be verified against the result files.** The eICU-CRD demonstration documentation describes about 2,500 unit stays "from 20 of the larger hospitals", not 186. Check "2,520 stays from 186 hospitals, at most 40 per hospital" against the source before submission.

### Process traces and internal bookkeeping (keep the facts, neutral wording)

**19. "Internal review" / "second internal review".** These read as review-round language. Keep the disclosure but phrase it uniformly as the authors' review:
- M:133: "were specified after internal review of interim results" becomes "were specified after the authors reviewed interim results".
- M:327: "after seeing results and internal review comments" becomes "after the authors had reviewed interim results".
- S:5, S:87, S:115, S:599 (Table S17 legend, "S2"), S:56, S:59, S:60, S:103–105 (Table S2b, "after internal review"): replace with "after the authors' review of interim results". In Table S2b, use "Secondary, after review of interim results".
- S:542: "Plan v12 was written after a second internal review and before any of its jobs" becomes "Plan v12 was written after a further review of interim results by the authors and before any of its models were fitted".

**20. Plan v5 is classified inconsistently.** S:5 and S:56 put v5 in the "after internal review" group. S2b (S:100), S17 ("S1") and M:133 put it in the "after primary result" group. Pick one. Suggested fix at S:5: "Some later analyses (plans v10–v12) were added after the authors' review of interim results; plan v5 was motivated by the same review." Alternatively, change S2b/S17 for v5 to the S2 status.

**21. S:113. Bookkeeping language (ledger, backfilled, job queue).**
Current: "4. The protocol required every analysis variant to be logged in a variant ledger. The ledger was not updated during the middle phase of the work and was later backfilled from the plan files, the job queue and the analyses; the backfilled rows are marked. All 1,296 queued model-fitting jobs of plan v9 completed (the static task's in-process fits are excluded)."
Replacement: "4. The protocol required every analysis variant to be logged. This log was not kept up to date during the middle phase of the work and was completed retrospectively from the analysis plans, the run records and the stored analyses; retrospectively completed entries are marked. All 1,296 model fits specified in plan v9 were completed (excluding the static task's in-process fits)."

**22. Repository and clone wording that implies a public repository (the code is available on request).**
- S:64: "(UTC dates from the repository history)" becomes "(UTC dates from the version-control history)".
- S:110: "There is therefore no repository evidence that…" becomes "There is therefore no version-control record showing that…".
- S:133: "A fresh clone of the repository (commit ec7fe63) reproduced…" becomes "A clean copy of the version-controlled code (commit ec7fe63) reproduced…". "A later fresh clone (commit 15aa04a)" becomes "A later clean copy (commit 15aa04a)". "The extended script (commit 05da696; fails on any error) also reproduced…" becomes "An extended reproduction script (commit 05da696), which stops on any error, also reproduced…". "The script now pins two threads." becomes "The code fixes the BLAS thread count at two." "have not been re-run from a fresh clone" becomes "have not been re-run from a clean copy".
- S:585 (TRIPOD 18c–d): "S2 (version-controlled plans in the repository; not publicly registered)" becomes "S2 (version-controlled plans, available on request; not publicly registered)".

**23. S:125. Wording that describes an automated pipeline.**
"An automated audit checked 24,719 patients" becomes "A scripted leakage audit checked 24,719 patients".

**24. S:211. Leftover drafting note ("in the main text", "result-file value").** The main text does not report these means.
Current: "The source-role means in the main text (X-source AUROC 0.763 → 0.762; W-source 0.789 → 0.766 (0.789 is the result-file value; the mean of the rounded per-cell values is 0.790); local 0.834 → 0.813) are averages of the four per-cell values."
Replacement: "With all three fixes, the mean source-role AUROCs (averages of the four per-cell values) changed as follows: X source 0.763 → 0.762; W source 0.789 → 0.766; local 0.834 → 0.813."

**25. S:274. Review-process heading.**
"**Defects identified at review.**" becomes "**Limitations of the dose–response analysis.**"

**26. Internal experiment codes in the supplement.**
- S:434–436 (Table S12, Plan column): "v2 (E6)" becomes "v2".
- S:448–462: "v5 (plan_v8)", "v6 (plan_v8)" and "v7 (plan_v9)" become "v5 (v8)", "v6 (v8)" and "v7 (v9)", matching Table S2b.
- S:525: "Hour-level AUPRC on test (E6, mean over seeds)" becomes "Hour-level AUPRC on test (primary analysis, mean over LightGBM seeds)".

### Journal format

**27. M:358. "Code availability" is not a standard BMC declaration heading.** Merge it into "Availability of data and materials" (M:356) and delete M:358. The merged M:356 would read:
"**Availability of data and materials.** The PhysioNet/Computing in Cardiology Challenge 2019 data are available from PhysioNet (https://physionet.org/content/challenge-2019/1.0.0/) under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). The PhysioNet/Computing in Cardiology Challenge 2012 data are available from PhysioNet (https://physionet.org/content/challenge-2012/1.0.0/) under the Open Data Commons Attribution License v1.0. The code used in this study, including the analysis plans, frozen analysis scripts and pinned data splits, is available from the corresponding author on request."

**28. M:348. Abbreviation list.**
- AUPRC and SPRU never appear in the main text, so remove them.
- AUC (domain AUC, M:58, M:282) and BLAS (M:329) are used but not listed, so add "AUC: area under the curve (of the domain classifier); BLAS: Basic Linear Algebra Subprograms".

**29. Abbreviations not defined at first use in the main text.** The abstract definitions do not carry over.
- M:49 "…lower discrimination…": define AUROC at its first body use. "an XGBoost model fell from 0.725 to 0.608 AUROC" becomes "…0.608 in area under the receiver operating characteristic curve (AUROC)".
- M:49 "international ICU databases" becomes "international intensive care unit (ICU) databases".
- M:91 "SOFA score" becomes "Sequential Organ Failure Assessment (SOFA) score".

**30. Supplement abbreviations not defined.**
- KL (S:270): "a symmetric KL-type divergence" becomes "a symmetric Kullback–Leibler (KL)-type divergence".
- MAE (S:222): add to the Table S6b caption: "MAE, mean absolute error."
- ATC and DoC (S:118): "ATC and DoC" becomes "average thresholded confidence (ATC) and difference of confidences (DoC)".
- WBC, HR, Temp, MAP (S:518): add a note under the missingness table: "WBC, white blood cell count; MAP, mean arterial pressure; Temp, temperature; HR, heart rate."
- eICU-CRD (S:47): "eICU-CRD" becomes "eICU Collaborative Research Database (eICU-CRD)".

**31. Reference style (Vancouver-like).** The entries are inconsistent:
- Journal names are mixed between full and abbreviated forms. Use NLM abbreviations throughout:
  - "Critical Care Medicine" (refs 6, 10, 28) becomes "Crit Care Med".
  - "American Journal of Epidemiology" (11) becomes "Am J Epidemiol".
  - "Journal of Clinical Epidemiology" (12, 19, 43) becomes "J Clin Epidemiol".
  - "Statistics in Medicine" (14, 15) becomes "Stat Med".
  - "PLoS ONE" (13) becomes "PLoS One".
  - "Journal of the American Medical Informatics Association" (24, 41) becomes "J Am Med Inform Assoc".
  - "Critical Care Explorations" (23) becomes "Crit Care Explor".
  - "Operations Research" (16) becomes "Oper Res".
  - "npj Digit. Med." (4, 32, 40, 42) becomes "NPJ Digit Med".
- Ref 28 (M:401): stray asterisk in the title. "…intensive care unit database*." becomes "…intensive care unit database."
- Ref 2 (M:375): the page range is incomplete ("183(6):611"). Complete it from the publisher record (e.g. 611–612).
- Ref 33 (M:406): the volume is missing. "BMJ. 2018:k1479" becomes "BMJ. 2018;361:k1479".
- Ref 30 (M:403): the article number is missing. "NEJM AI. 2024;1(3)." becomes "NEJM AI. 2024;1(3):AIoa2300032."
- Titles are mixed between Title Case (Crossref) and sentence case. Optionally convert all to sentence case.

**32. S:37–39. A nested list renders flat in Word/PDF.** The reference PDF shows the three encoding items as top-level bullets. Indent them with two spaces:
"  - age was stored with decimals in A and as integers in B;" (and the same for the next two lines).

**33. S:49–60. The "Sequence of plans" table omits plan v12, and v1, v8 and v9 as rows.** Add at least:
"| v12 | After the authors' review of interim results: training- and test-patient bootstrap (H19), spline-additive model (H20), per-hospital quantile scaling (H21), alert-rate operating point (H22), descriptive interaction |"

**34. S:500–509. Table S14 formatting.**
- "**Table S14.** **Flow**" becomes "**Table S14. Cohort flow, characteristics by cell, hourly missingness and hour-level AUPRC.**" with the sub-blocks headed "Flow", "Characteristics by cell (all splits)" and so on.
- Use thousands separators as in the main text: 20336 becomes 20,336; 10814 becomes 10,814; 9522 becomes 9,522; 13905 becomes 13,905; 6095 becomes 6,095; 20000 becomes 20,000. In the characteristics table, use for example "3,218/1,070/1,056".
- Capitalise header and label cells: "hospital" becomes "Hospital", "cell" becomes "Cell", "model" becomes "Model". In the model column, "lgbm" becomes "LightGBM" and "lr" becomes "LR".

**35. S:563 and S:576 (TRIPOD+AI checklist).**
- 5b: "the source publications (main refs for Reyna 2020 and Saeed 2011) describe the collection periods; not restated here" becomes "the source publications [6,28] describe the collection periods".
- 12e: "Main, Methods (AUROC, AUPRC, calibration, operating points)" becomes "Main, Methods (AUROC, calibration, operating points); Table S14 (AUPRC)". AUPRC is not in the main Methods.

---

## OPTIONAL

**36. Decimal places are mixed for the same kind of quantity.**
- Table 3 (M:198–214) and Table S17: within-plan Holm p appears as 0.018, 0.0015, 0.0060, 0.064, 0.248, 0.040. Study-wide p appears as 0.207 vs 0.2070 (S12) and 0.2200. Suggest 3 significant decimals for p ≥ 0.01 and 4 for p < 0.01 throughout (e.g. 0.0180 vs 0.018, 0.220 vs 0.2200).
- S12 shows p_raw 0.00025 as "0.0003" while its footnote cites the floor as 0.00025. Consider writing "0.00025".

**37. S:448–474. Hyphen-minus is used for negative numbers in Table S12** ("-0.1523" and others), while U+2212 "−" is used everywhere else. Replace with "−".

**38. Figure 2 legend order (M:225–227) differs from the plotted row order.** The figure shows H19, H21, H20. Either reorder the legend list to "H19…; H21, quantile scaling; H20, spline-additive model;" or reorder the figure rows.

**39. M:76. Odd phrasing.**
"Hypotension early warning has a clinical precedent in this journal [29]." becomes "Hypotension early warning has clinical precedent [29]."

**40. M:315. Meta phrasing.**
"The values are given in its abstract; we did not re-extract them. Our findings agree on all four." becomes "Our findings agree with all four of its reported results (as given in its abstract)."

**41. C:17. Ambiguous wording.**
"…cost more discrimination than the ICU-unit change: 0.063 AUROC for logistic regression and 0.026 for gradient boosting." becomes "…cost more discrimination than the ICU-unit change, by 0.063 AUROC for logistic regression and 0.026 for gradient boosting."

**42. M:29–43. "Key messages" and "Glossary" blocks.** These are Markdown blockquotes, so they render as indented quotes. Critical Care does not require a Glossary. Consider moving the Glossary definitions into Methods ("Design and estimand"), or keep it and check that the editorial office accepts it.

**43. Declarations.** Some BMC journals now ask for "Clinical trial number: Not applicable." Add it after "Consent for publication" if the submission system asks.

**44. S:290.** "In exploration it was 0.18." becomes "In exploration it was 0.18 (KL-type) and 0.19 (domain AUC)." (`tables/v5_explore.md`)

**45. S:344–345 (Table S9b).** The H10 exploration values exist (LightGBM −0.0054 [−0.0100, −0.0012]; LR −0.0281 [−0.0360, −0.0199]; `tables/v6_explore.md`) but are shown as "—". Fill them in or note "not computed in exploration". They were in fact computed.

**46. S:476 (S12 footnote).** Add the one-sided floor for H19 to match the table: "…and 0.0200 (one-sided 0.0100) for the 50-replicate training-patient bootstrap (H19)…".

**47. Ref 37 (M:410).** Check the DOI prefix "10.64898/…". medRxiv DOIs have historically used 10.1101.

**48. "Table S2b" exists without a "Table S2a".** Consider renaming Table S2 to S2a.

**49. Figure 1.** There is no arrow from the XX source, although the legend says each target is evaluated with the XX model. This is acceptable because D does not use XX, but you could add a dashed arrow for completeness.

**50. M:133.** "before its own jobs ran" becomes "before its own models were fitted". Avoids job-queue wording.

---

## Items checked and found correct

**Title.** Identical in M:1, S:3 and C:9.

**Authors, affiliations and e-mails.** Consistent across files:
- P. N. Bhargav Teja, bhargavteja.pn2023@vitstudent.ac.in (M:11);
- Ragavan K, ragavan.k@vit.ac.in, School of Computer Science and Engineering, Vellore Institute of Technology, Vellore 632014, Tamil Nadu, India (M:7, M:9; C:1–5, C:29–31).
- The reference PDF does not yet show the first-author e-mail, which is expected (it is one version behind).

**Citations.**
- [1]–[47] are cited in the main text in sequential order of first citation.
- [48]–[52] are cited only in the supplement (S:31), after all main-text references, which is acceptable.
- Every reference is cited, and no citation number exceeds 52.

**Hypothesis labels.** H1–H22 are consistent across Figure 2, Table S2b, S12 and S17. H11 is explicitly unassigned.

**Supplement sections.** S1–S17 are sequential and match the Contents list. All main-text references to S-sections and S-tables exist.

**Process traces.** None found for agents, pipelines described as such, "simulated" (except a reference title), TODO, [VERIFY], placeholders, file paths or response-letter mentions. The AI-use disclosure (M:159–161) and the declarations are intact. Commit hashes and plan or script names in Table S2 were left as methods documentation, as instructed.

**Language.**
- Spelling is consistently British in the text; American spellings occur only in reference titles.
- No duplicated words. No unbalanced brackets, except the intentional half-open interval "(t, t+6]" at S:329.
- The reference PDFs show no stray `**`, `\` or `#`.

### Number spot-checks (60 values, all matching unless listed above)

| # | Location | Value in text | Source | OK |
|---|---|---|---|---|
| 1 | M:21, M:174, Table 2, C:17 | LR D 0.063 [0.031, 0.098] | E6_confirm_test_transport.md | yes |
| 2 | M:21, M:175, Table 2, C:17 | LGBM D 0.026 [0.005, 0.049] | same | yes |
| 3 | M:174 | LR Holm 0.0015 | same, Holm family | yes |
| 4 | M:175 | LGBM Holm 0.018 | same | yes |
| 5 | Table 2 | LGBM unit gap 0.045 [0.027, 0.061] / site gap 0.071 [0.053, 0.090] | same | yes |
| 6 | Table 2 | LR unit gap 0.052 [0.027, 0.077] / site gap 0.116 [0.087, 0.146] | same | yes |
| 7 | Table 2 | LGBM patient 0.039 [0.010, 0.067], p 0.0150 | same | yes |
| 8 | Table 2 | LR patient 0.048 [0.014, 0.081], p 0.0025 | same | yes |
| 9 | M:177 | LGBM local 0.834 / W 0.789 / X 0.763 | per-cell table; v10_confirm (0.7892, 0.7628) | yes |
| 10 | M:177, M:21 | LR W 0.737 / X 0.674; local 0.759–0.808 | v10_confirm (0.7369, 0.6736); per-cell | yes |
| 11 | M:177 | D per cell 0.026–0.097 (LR), 0.016–0.036 (LGBM) | per-cell table | yes |
| 12 | M:190 | I LR 0.046 [0.004, 0.086]; LGBM 0.017 [−0.006, 0.041] | v12_confirm | yes |
| 13 | M:21 | wider grid 0.044; spline 0.032 | v11/v12_confirm | yes |
| 14 | Table 3 | Route LGBM 0.023 [0.008, 0.038], Holm 0.0060, study-wide 0.0290 | v3_confirm, global_holm | yes |
| 15 | Table 3 | Route LR 0.081 [0.056, 0.107], 0.0035, 0.0103 | same | yes |
| 16 | Table 3 | Age LGBM 0.058 [0.045, 0.072]; LR 0.091 [0.069, 0.113] | v3_confirm | yes |
| 17 | Table 3 | Size-matched LGBM 0.023 [0.002, 0.045], 0.064, 0.336 | v3_confirm, global_holm | yes |
| 18 | Table 3 | Size-matched LR 0.062 [0.030, 0.095], 0.0035, 0.0103 | same | yes |
| 19 | Table 3 | Pre-onset LGBM 0.019 [−0.005, 0.042], 0.248, 0.930 | v10_confirm, global_holm | yes |
| 20 | Table 3 | Pre-onset LR 0.059 [0.025, 0.093], 0.0030, 0.0155 | same | yes |
| 21 | Table 3 | Encoding LR 0.063 [0.029, 0.096], 0.0015, 0.0103 | v11_confirm | yes |
| 22 | Table 3 | Widened LGBM 0.037 [0.017, 0.060], 0.0020, 0.0155 | v11_confirm | yes |
| 23 | Table 3 | Widened LR 0.044 [0.013, 0.077], 0.0050, 0.0700 | v11_confirm | yes |
| 24 | Table 3 | Bootstrap LR 0.057 [0.018, 0.098], 0.040, 0.2200 | v12_confirm | yes |
| 25 | Table 3 | Spline 0.032 [0.009, 0.055], 0.024, 0.0810 | v12_confirm | yes |
| 26 | Table 3 | Quantile 0.071 [0.040, 0.101], 0.0025, 0.0103 | v12_confirm | yes |
| 27 | Table 3 | Static 0.023–0.054, ≥ 0.060, ≥ 0.1800 | v4_confirm, global_holm | yes |
| 28 | Table 3, M:241 | Primary LGBM study-wide 0.207 | global_holm | yes |
| 29 | M:234 | C = 0.01 in 20/20 primary fits, 198/200 bootstrap fits | E6/E17 result JSONs | yes |
| 30 | M:235 | C = 0.001 in 3 of 4 cells | v11_confirm | yes |
| 31 | M:241, S:191 | leaves = 4 in 12 of 20 fits (7 in four, 15 in four) | v11_confirm | yes |
| 32 | M:239 | age gap 0.003 (LR), 0.004 (LGBM) | v3_confirm | yes |
| 33 | M:247, Table 4 | LGBM sens 0.8009 vs 0.7342; 0.0668 [0.0297, 0.1053] | v10_confirm | yes |
| 34 | M:247, Table 4 | LR alerts 41.75 vs 56.86; −15.11 [−16.23, −13.92] | v10_confirm | yes |
| 35 | M:247, Table 4 | LR CITL 0.0029 vs 0.0162 | v10_confirm | yes |
| 36 | Table 4 | LR Brier 0.0176 vs 0.0226, −0.0051 [−0.0076, −0.0031] | v10_confirm | yes |
| 37 | Table 4 | Calibration slopes 0.816/0.713, 0.603/0.408 | v10_confirm | yes |
| 38 | M:250–251, Table 4 | Rule (b): LGBM 0.3518/0.3206, PPV 0.0997/0.0815; LR 0.2777/0.3361, alerts 5.69/11.12, PPV 0.0850/0.0582 | v12_confirm | yes |
| 39 | M:253 | local slopes 0.62–1.11 (LGBM), 0.52–0.85 (LR) | E6 result JSONs (0.623–1.108; 0.524–0.851) | yes |
| 40 | M:282, M:58 | domain AUC 0.49–0.97; ≥ 0.9993 | v5_confirm shift ranges | yes |
| 41 | M:21, M:282 | LOS 0.198 vs 0.062 | v5_confirm H8b | yes |
| 42 | M:74 | 9,522/20,336 (992 septic); 6,095/20,000 (324); 24,719 | descriptives.json | yes |
| 43 | Table 1 | test patients/septic 1,056/115; 1,088/48; 1,400/75; 1,384/85 | descriptives.json | yes |
| 44 | Table 1 | prevalence 2.71/1.16/1.33/1.52% | E6 result JSON `prev` | yes |
| 45 | M:287, S6b | label-free share 0.77–1.00; MAEs | E5_E6_confirm_test.md | yes |
| 46 | S6a | shares −0.07, 0.48, 0.85 with CIs | E6 transport table | yes |
| 47 | S6c | 0.16/0.23/0.32/0.41; 0.14/0.20/0.29/0.37 | E5_E6_confirm_test.md | yes |
| 48 | S7 | route gaps 0.026 [0.014, 0.039], 0.035 [0.021, 0.049]; pooling 0.012 | v3_confirm | yes |
| 49 | S8a/S8b | residuals and partition gaps | v5_confirm/explore | yes |
| 50 | S9a | hypotension cohort counts | v6_cohort.csv | yes |
| 51 | S9b | D9 LR 0.0159 [0.0111, 0.0207], Holm 0.0010; B–M 0.0296 | v6_confirm | yes |
| 52 | S10a/b | SPRU table and H12–H14 tests | v7_confirm | yes |
| 53 | S11 | exploration operating metrics | v10_explore | yes |
| 54 | S4a/S4b | exploration and confirmation estimates | v3/v10/v11/v12 explore/confirm | yes (claim at S:141 wrong, item 9) |
| 55 | S12 | all 41 rows | global_holm.md | yes |
| 56 | S:428 | two-sided variant changes only the LGBM route verdict | recomputed from per-plan p | yes |
| 57 | S1 | 0.779/0.789, 0.814/0.787, 0.759/0.753, 0.758→0.625, 0.99995, IW 0.731/0.799 | results/diagnosis | yes |
| 58 | S1 | unit vs site 0.039 vs 0.084 | diagnosis/unitshift_s0.json | yes |
| 59 | S14 | age, female %, missingness, AUPRC | descriptives.json | yes |
| 60 | M:243 | static septic stays "about 25–60" | results/v4 events: 29–62 (unit), 57–161 (route) | **no** (item 8) |
