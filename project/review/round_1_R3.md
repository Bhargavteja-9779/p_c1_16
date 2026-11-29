# Round 1 — Reviewer 3 (clarity, reproducibility, journal fit, ethics, limitations)

**Manuscript:** "Hospital or patient population? A crossed site × ICU-unit design to locate the transport loss of sepsis early-warning models on open PhysioNet data" (Research, *Critical Care*)

**Inputs read:** paper/manuscript.md, README.md, requirements.txt, scripts/, src/, results/repro_check.json, tables/, results/analysis/ (plus directory listings of configs/ and experiments/ to check that the paths the paper cites exist).

**Overall score:** 5 / 10
**Recommendation:** Major revision

## Summary judgement

The scientific core is sound and unusually honest. The crossed hospital × unit contrast is simple, it is pre-registered, it is confirmed on held-out data with fresh seeds, and the authors report their negative results (H2 reframed, H5, H7, H8, H9-LightGBM, SPRU) clearly. The engineering supporting reproducibility is well above average for this journal: splits are pinned with a checksum, analysis scripts are frozen, prediction files are committed for every plan (v3/v4/v6/v7 included), and a fresh-clone check reproduced the E6 table byte for byte, with a re-trained model matching the committed predictions exactly (results/repro_check.json: `E6_table_identical: true`, `retrain_max_abs_dpred: 0.0`).

As a *Critical Care* submission, though, it is not ready. It reads like an internal research log written in the structure of a machine-learning conference paper. The abstract is about 565 words, against a 350-word limit. There are no figures, no characteristics table for the patients and no flow diagram. Much of the text points to internal artefacts (journal entries, decision IDs, protocol gates G4/G5/G9, self- and blind novelty scores). Several stale or inconsistent statements survive from earlier drafts. One construct issue about the third database (MIMIC-II versus hospital A) needs to be addressed rather than footnoted. Most problems are presentational and fixable. Concerns 1, 2, 4, 5 and 8 need real rewriting or new material.

---

## Numbered concerns

### 1. MAJOR — Structure and register do not fit a clinical journal
The section order (Related work → Problem formulation and the failed first attempt → Methods → Experimental setup → Results → Analysis → Threats to validity) is a CS conference layout, and there is no Discussion heading. The narrative is autobiographical ("What we tried first, and why it did not stand", "What happened next", "A blind reviewer objected…"). It relies on internal shorthand a clinical reader cannot follow or check: "journal 007/009/012/019/020", "decision D16/D19/D21/D25/D35/D40", "G4/G5/G9/G11", "cycle 2/3", "plan_v3b/v4b/v8/v9", "E5/E6/E10". Section 2.5 ("Honest novelty assessment", with self- and blind scores out of 25 citing state/novelty_ledger.json) and Section 5.5/Declarations' compute-ledger accounting are process artefacts, not manuscript content. Numbering skips from 2.1 to 2.4.
**What would resolve this:** Restructure to the journal's Background / Methods / Results / Discussion / Conclusions. Fold Sections 1.2–1.4 and 3.2 into two or three Background sentences plus a short Methods paragraph ("preliminary analyses showed near-complete separation of hospitals by a domain classifier, which rules out overlap-based decomposition"). Move the history of the work to a supplement. Delete Section 2.5 and the protocol-gate labels. Replace journal and decision IDs with supplement section numbers, or drop them. Rename hypotheses with plain labels in one table (primary, secondary, exploratory). Fix the section numbering.

### 2. MAJOR — Abstract exceeds the limit and is overloaded
The structured abstract is about 565 words (Background to Conclusions), against *Critical Care*'s 350-word maximum. The Methods paragraph lists eleven secondary analyses, and the Results paragraph reports about 15 estimates, which hides the primary finding. Seed numbers (100–104) and "SPRU" (never defined in the abstract) do not belong there.
**What would resolve this:** Cut to ≤350 words. Keep the design, the primary D for both models with CIs, one sentence on the unlabelled fixes, one on label-free estimation, one sentence summarising the not-confirmed or null secondary results, and the practical conclusion. Check whether the journal currently requires a "Key messages" / take-home box, and add one if so.

### 3. MAJOR — Missing figures and essential descriptive tables (TRIPOD+AI 20a/20b, 13)
The paper has 13 tables and no figures. Several items a clinical reader expects are absent:
- (a) A participant flow diagram. The four T1 cells contain 24,719 patients (Section 4.1), whereas PhysioNet 2019 has about 40,000. Roughly 15,000 stays (≈39%) were therefore excluded for lacking a unit indicator (src/train_eval.py drops `unit == "UNK"`). The number excluded per hospital is never reported, although Section 8.3 concedes this "may select differently in each hospital".
- (b) A table of patient characteristics by cell: age, sex, ICU length of stay, hours of data, patient-level sepsis prevalence, missingness of key variables.
- (c) A figure of the design: a 2×2 schematic showing W, X and XX transfers. This would do more for clinicians than the notation in Section 3.1.
- (d) A figure of the primary result: per-cell AUROC by source role, or a forest plot of D with CIs across all controls and models.
- (e) Section 5.4 cites a "Table 11" (G4 verification) that does not exist in the manuscript.

**What would resolve this:** Add a flow diagram with exclusion counts per hospital and per task. Add a "Table 1" of baseline characteristics per cell (train/val/test). Add a design schematic and a forest plot of D across H1/H4/H6/H7/H9. Either add Table 11 or remove the reference. Move secondary tables (Table 8 partitions, Table 9 exploration, Table 9b exploration) to the supplement.

### 4. MAJOR — Outcome and prediction-target definition is under-specified for clinicians (TRIPOD+AI 6a, 6b)
For T1 the paper says only that the challenge's hourly SepsisLabel was "used as provided". In the challenge, the label is set to 1 from 6 hours before the clinical onset time onward. The code keeps every hour of every stay (src/features.py: `y = SepsisLabel`, with no truncation after the first positive hour). Hour-level AUROC therefore pools hours that precede onset with hours at and after onset (detection rather than early warning). The paper never states the prediction horizon, whether post-onset hours were scored, or how the Sepsis-3 onset was derived. The hourly prevalence of 1.2–2.7% is given, but not the number of septic patients per test cell for T1.
**What would resolve this:** In Methods, define the label timing explicitly (onset definition, 6-hour shift, whether post-onset hours are included). Report septic patients per cell. Either add a sensitivity analysis that censors hours after the first positive label, or state clearly that the AUROC mixes early warning with recognition and discuss the effect on D. Report AUPRC alongside AUROC, given the low prevalence (it is already computed in the result files).

### 5. MAJOR — Site M versus hospital A: an internal inconsistency that affects H9/H10
Section 4.1 names hospital system A as Beth Israel Deaconess Medical Center, taken from the challenge paper. It then says that whether MIMIC-II (site M) and hospital A are the same hospital "is not verified in the sources we opened". MIMIC-II is widely documented as drawn from BIDMC ICUs, so A and M are very probably the same institution in different eras and possibly different record systems. That changes how H9/H10 should be read: the small A–M excess and the A↔M < B↔M pattern are what one would expect if M is "same hospital, other era". It also raises the possibility of the same patients appearing in both A and M, which the leakage audit does not check.
**What would resolve this:** Cite the MIMIC-II source paper for its provenance. Re-label M as "BIDMC, earlier era / different extraction" rather than an independent site. Recompute or reframe H9 with B–M and A–B as the only clearly cross-institution pairs, and treat A–M as a temporal or extraction shift. Either check for overlapping patients (admission years, if available) or state as a limitation that overlap cannot be excluded.

### 6. MAJOR — Stale and contradictory statements
Several sentences contradict the completed state of the work:
- Section 4.1: T2 is "(plan_v6, exploration so far)", yet confirmation (plan_v8) is reported in Section 6.7.
- Sections 6.6–6.8 open with an italic disclaimer, "These results are from validation data … not confirmatory", directly under headings that say "exploration and confirmation", with the confirmation appended as a trailing paragraph.
- Section 8.4 says the exploration results "(H8, H9, H12–H14) should be expected to change on confirmation", but all of them have been confirmed.
- Sections 4.12 and Code availability list "plan_v2.yaml to plan_v8.yaml", but plan_v9 exists and governs the SPRU confirmation.
- Section 8.5 says the variant ledger "was not maintained after cycle 1", whereas Section 5.7 says it was not updated during cycles 2–3 and was then backfilled.
- Section 1.5 item 4 and Section 2.4 cite SPRU's exploration ("Section 6.8 … in exploration") as if it were final.
- The status note under the title ("Status of this draft…") should not appear in a submission.
- Data availability says the 2012 download commands are "in HANDOFF.md", but they are in README.md (HANDOFF.md is an internal file).

**What would resolve this:** Lead every results subsection with the confirmatory (test) result and its table. Move exploration numbers to the supplement or to one sentence. Correct each sentence above, and do a full consistency pass.

### 7. MAJOR — Ethics, licences, authorship and AI-use declarations are incomplete
The ethics statement is "To be completed". Use of de-identified public data typically still needs a sentence on exemption, and on the PhysioNet data use terms, from the authors' institution. The licence for the PhysioNet 2012 challenge data is "to be confirmed" (README: "UNVERIFIED"). Its PhysioNet page lists an open licence (we believe the Open Data Commons Attribution licence); the authors should verify it and state it. Authors, contributions, funding and competing interests are all placeholders. The AI-use declaration says the study was "planned, coded, run, analysed and drafted by an autonomous AI research agent". Springer Nature policy requires that AI tools are not listed as authors and that their use is documented in Methods. Named human authors must take responsibility, and the declaration should say concretely what the humans verified (data, code, every reference). This is especially important because several references are marked "title to be verified" and many lack authors.
**What would resolve this:** Complete the ethics statement, citing institutional exemption or PhysioNet terms. Verify and state the 2012 licence. Complete the authorship declarations. Add a Methods paragraph on AI use, with a specific human-verification statement. Make every reference complete and verified, with authors, title, journal, year and DOI, and with no "title to be verified" entries.

### 8. MAJOR — Clinical relevance is thin: no calibration, thresholds or alert burden (TRIPOD+AI 12e, 23)
All results are about discrimination differences of 0.016–0.063 AUROC. Section 8.6 admits that calibration, alert burden and clinical utility were not analysed, although calibration slope, calibration-in-the-large and Brier score are already stored in every result file (src/train_eval.py). For an ICU readership, the practical question is what happens to sensitivity, PPV and alerts per patient-day at a fixed threshold when a model moves hospital versus unit. The conclusion recommends local evaluation "with enough patients to make the estimate precise", but gives no guidance on how many.
**What would resolve this:** Report calibration (slope, intercept, Brier) for W versus X transfers. Report sensitivity, PPV and alerts per 100 patient-hours at a threshold fixed in the source cell (for example, 80% source sensitivity). Ideally also give the W-versus-X contrast for these. Turn Table 6 (few-label precision) into a concrete recommendation, for example the number of local patients or septic events needed for ±0.03 precision.

### 9. MINOR — Reproducibility: README omits several manuscript analyses
The README is clear, and the paths it cites exist (configs/splits_v1.csv, configs/splits_v6_m.csv, experiments/plan_v2–v9.yaml, every listed analysis script, results/leakage_check.json). Its argument signatures match the scripts. Gaps:
- (a) There is no command for Table 7 (H7, static task), which needs `python3 scripts/static_factorial.py analyse --phase confirm --nboot 2000`.
- (b) There is no command for Table 6 (label-free estimators and few-label checks), which comes from `scripts/e5_estimators.py --experiment E6_confirm --split test`.
- (c) There is no command for Table 11 / G4 (`scripts/g4_reproduce.py`).
- (d) The README sends readers to internal files (HANDOFF.md, state/decisions.md, journal/) for status and licence information.
- (e) The fresh-clone check (G9) verifies only the E6 analysis. The v3–v7 analyses are not covered.
- (f) The full re-run time is not stated in the README (about 6 machine-hours according to the paper).
- (g) The repository URL is "to be completed". Pre-registration is only verifiable if the public repository keeps the commit history with timestamps.

**What would resolve this:** Add the three missing commands, with a table→command map that covers every manuscript table. Move licence information into the README itself. Extend repro_check.sh to re-run at least analyze_v3 and analyze_v6/v7, or document their byte-identity. State the expected run time. Archive the repository with a DOI (for example, Zenodo), keep the full git history, and list the plan-commit hashes and dates in a supplementary table so the pre-registration claim can be checked. A public registry (OSF) would be stronger still.

### 10. MINOR — Sample-size and missing-data reporting (TRIPOD+AI 9, 11)
There is no statement on how sample size or power was considered for the primary contrast. Given the fixed open data, a precision-based justification would do. Missing-data handling is described only for logistic regression (median imputation plus indicators). LightGBM's native handling is implicit, and the amount of missingness per variable and per site is not reported, although it is central to the site argument.
**What would resolve this:** Add a sentence on sample size or precision. Report missingness by variable and site (in the supplement). State explicitly how LightGBM handles missing values.

### 11. MINOR — The H3 test is not specified in Methods
Section 6.4 says "H3 was supported for every estimator", but Methods never states H3's decision rule (presumably that the share with |error| > 0.03 exceeds some value).
**What would resolve this:** State the pre-specified H3 criterion in Section 4.5.

### 12. MINOR — Limitations: largely complete and honest, with gaps
Section 8 is commendably candid: site may be confounded with shift size, there are only two sites, encoding differences remain, the label depends on practice, and the B_MICU split defect is disclosed. Missing points:
- (a) The A/M same-institution issue (concern 5).
- (b) Inclusion of post-onset hours (concern 4).
- (c) The large unit-indicator exclusion (concern 3a).
- (d) The data are old, and the challenge's sepsis label may not match current Sepsis-3 operationalisations in practice.
- (e) Only two model classes were tested, with a small tuning grid (three configurations). Deep sequence models, which are common in this field, were not tested, so generalisation to them is unknown.
- (f) Fairness and subgroup performance (sex, age) are not reported (TRIPOD+AI 14/23).

**What would resolve this:** Add these points to the limitations, concisely.

### 13. MINOR — Length and table density
The manuscript is about 10,700 words including tables and references, with 13 main tables. The journal does not enforce a hard main-text limit, but this is roughly twice a typical *Critical Care* research article. Table 9 and the exploration half of Table 9b duplicate confirmation numbers given in prose. Tables 3, 3b, 5, 7 and the v6/v7 confirmations are what readers need.
**What would resolve this:** Aim for about 4,000–5,000 words of main text, five or six main tables or figures, and an online supplement for the rest. Put confirmation results (v6/v7/v8 test) in tables rather than in long prose paragraphs.

### 14. MINOR — Clarity of terminology
"Transport", "site excess", "D", "W/X/XX", "share removed", "fix levels" (harm/noproc/norm) and "SPRU" are jargon. "Site" mixes institution, record system and era. Hypothesis labels H1–H14 skip H11. Table captions depend on plan names ("Plan_v3 confirmation").
**What would resolve this:** Add a short glossary box. Define "site" operationally once. Caption tables by content ("Other within-hospital controls (test split)") rather than by plan version. Explain or remove the gap at H11.

### 15. MINOR — Claims about "this journal" literature
Section 1.1 cites an internal file ("literature/reported_results.md") for a review of 15 *Critical Care* papers that found no seed variance and only two papers with missingness indicators. That review is not described or reproducible as presented.
**What would resolve this:** Either describe the review's search and selection in a supplement and cite it, or soften the sentence and drop the internal file path.

---

## TRIPOD+AI checklist (selected items)

| Item | Status |
|---|---|
| 1 Title identifies prediction-model evaluation | Partial: identifies the design, not the outcome or timing |
| 2 Structured abstract | Present, but over the length limit and overloaded |
| 5 Data sources, dates | Partial: no data collection periods |
| 6 Outcome definition and timing | Insufficient (concern 4) |
| 8 Predictors | Adequate |
| 9 Sample size | Missing (concern 10) |
| 10 Missing data | Partial (concern 10) |
| 12 Performance measures (discrimination, calibration) | Discrimination only (concern 8) |
| 13/20 Participant flow and characteristics | Missing (concern 3) |
| 14 Fairness | Missing |
| 18 Code/model availability | Good, but the URL is pending |
| 19 Patient and public involvement | Not stated; add a sentence |
| 22 Registration | Internal git only (concern 9g) |
| 25–27 Ethics, funding, conflicts | Placeholders (concern 7) |

## What is good and should be kept
- The clear primary contrast, which needs no covariate overlap, and the honest reframing of the H2 "share removed" as an artefact (Table 4 with source-role AUROCs is exemplary).
- Separate exploration and confirmation phases, with fresh seeds and a held-out test split; the validation-to-test shrinkage is reported openly.
- Pre-registered negative results (SPRU, H8, H9-LightGBM) reported plainly.
- A reproducibility package that actually works for the primary analysis (byte-identical table, identical re-trained predictions).
