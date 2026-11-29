# Round 3 — Reviewer 3 (clarity, reproducibility, journal fit, ethics, limitations)

**Manuscript:** "Hospital change versus within-hospital population change in sepsis early-warning models: a crossed hospital × ICU-unit case study of two hospital systems on open PhysioNet data" (Critical Care, Research article, revised)

**Overall score:** 6 / 10

**Recommendation:** Minor revision. The two MAJOR items below must be fixed before acceptance, but both are changes to the text and layout. Neither needs a new analysis.

---

## Summary of assessment

The revision is candid and well documented. The study's status is stated plainly: one prospectively specified primary analysis, then secondary analyses specified after the primary result was known (and some after review), all reusing the same test patients. The estimand is now written as a difference-in-differences contrast. The interaction test is reported, and the authors state openly that additivity fails for LR and that the excess cannot be separated from shift size. The Limitations section is unusually honest. Reproducibility is strong for a paper of this kind:
- pinned split with an md5 checksum;
- prediction files committed (about 500 npz files in `results/preds`, plus the per-plan `results/v*/preds`);
- a table-to-command map in the README, and every script and flag in it exists (checked against the argparse definitions);
- a fresh-clone check (`results/repro_check.json`) with byte-identical primary, v6, v10 and v11 tables;
- the BLAS-thread dependence of LR found and pinned (`results/repro_thread_note.json`; `OMP_NUM_THREADS=2` is exported in `scripts/repro_check.sh` and set per job in `run_all.py`).

`scripts/audit_numbers.py` reports one unmatched number only, a DOI prefix in the response letter.

Two problems remain from my angle:
1. The Abstract and Conclusions still read more strongly than the body supports.
2. The main text is still written for a methods audience. For a clinical readership it is very dense: 41 tests, 12 plans, W/X/XX/D notation, and a 31-row Table 2 with three kinds of "confirmed".

Formal checks:
- **Abstract length.** About 345 words of body text, or 349 with the section labels. This is inside the Critical Care limit of 350, but with no margin: any edit asked for below must be offset by a cut.
- **Main text length.** About 3,900 words from Background to Conclusions, excluding tables and captions (about 5,300 including tables). Four tables, two figures and 45 references. Acceptable for the journal.
- **Placeholders.** The author, ethics determination, AI-verification, competing interests, funding, contributions, acknowledgements, repository URL and DOI fields are all clearly marked placeholders for the human authors. I note them and have not marked the paper down for them.

---

## Concerns

### 1. MAJOR — The Abstract and Conclusions overstate the LR result and leave out the main caveat

- **"Clearly for logistic regression" and "confirmed in every hourly-sepsis sensitivity analysis."** The Abstract Conclusions and Results say this, and the Conclusions section repeats "clear for logistic regression". This wording does not match what the body reports:
  - The "confirmations" re-analyse the same test patients (the authors say this in the body, but not in the Abstract).
  - Three of them fail study-wide correction.
  - Additivity fails for LR (I = 0.046 [0.004, 0.086]), so D for LR is "a contrast of main effects that depends on the reference arrangement" (Results, Additivity).
  - The excess halves with a spline-additive model (0.032).
  - LR is the weaker model class. Local AUROC is 0.76–0.81 and X-source AUROC is 0.63–0.73 (Table S5), yet the Abstract gives absolute AUROCs only for LightGBM. A clinician reading the Abstract will not learn that the "clear" result comes from the poorer, mis-calibrated model, or that much of it plausibly reflects linear extrapolation.
- **"Confirmed" means something narrow.** Here it means "within-plan Holm p < 0.05 on a reused test set". A clinical reader will take it to mean "independently replicated".
- **The main caveat is missing from the Abstract Conclusions.** Those conclusions state that a hospital change "cost more" than within-hospital changes. They do not say that this cannot be separated from the far larger size of the between-hospital shift, or that a within-hospital length-of-stay split cost more than the hospital change. The Results paragraph of the Abstract mentions both, and the Key messages box handles this well (bullet 4). The Abstract Conclusions are what gets quoted, so they need it too.

**What change would resolve this:**
- Rewrite the Abstract Conclusions (and the matching sentence in Conclusions and Principal findings) to say, in substance: "...cost more discrimination than ICU-unit, age-band and admission-route changes, but not more than a length-of-stay split. The excess cannot be separated from the larger size of between-hospital data shift. It was larger for the weaker logistic-regression model, where it was partly explained by linear extrapolation, and small and not robust for LightGBM."
- Drop "clearly".
- Replace "confirmed in every hourly-sepsis sensitivity analysis" with "remained statistically significant in re-analyses of the same test patients".
- Give LR's absolute AUROCs (local about 0.79, other unit about 0.74, other hospital about 0.67) next to LightGBM's.
- Across the paper, replace "confirmed" with a neutral term such as "significant within its analysis family", or define it in the Glossary as "not an independent replication".
- To stay under 350 words, cut the label-free and unlabelled-fix sentence in the Abstract to one clause.

### 2. MAJOR — Journal fit and readability for clinicians: the main text is still a methods paper

The clinical take-home is narrow, and the authors admit this ("The recommendation to evaluate an imported model locally is not new"). The new message is that good transfer within a hospital does not predict transfer between hospitals, and that bedside consequences depend on the threshold rule. To reach it, a clinician has to get through:
- the W/X/XX/D/I notation and an algebraic decomposition (Design and estimand);
- three status classes (P/S1/S2) and two Holm families;
- Table 2, with 31 rows and seven columns, and verdicts that read "Confirmed", "Confirmed within plan only", "Confirmed (weak control)", "Passed as specified; an artefact", "No interpretable test (extrapolation)" and "Not supported (worse)";
- a forest plot whose labels use H-numbers (H1, H4, H15, ...) that are defined only in Supplementary Table S2b. The response letter says these labels were removed from Table 2, but they remain in Figure 2.

Several secondary threads add little for a critical-care reader and spread the message thin: the hypotension task (where LightGBM shows almost no transport loss), the dose–response analysis (no interpretable test), the few-label updating method (negative) and the label-free estimators.

**What change would resolve this:**
- Build the main text around three things: the primary contrast with its interaction; the pre-onset sensitivity analysis; and the operating-point and calibration consequences (Table 4).
- Move the hypotension, dose–response, updating and label-free results to the Supplement, each with a one-line pointer.
- Split Table 2 into:
  - (a) a short main-text table of the hourly-sepsis AUROC contrasts (primary analysis plus sensitivity analyses), with one verdict vocabulary, for example "significant study-wide / within family only / not significant";
  - (b) a supplementary table for everything else.
- In Figure 2:
  - replace the H-labels with plain names;
  - mark status (P / S1 / S2) by row grouping or shading;
  - add a symbol for study-wide survival, so that filled markers (within-plan only) are not over-read.
- Add a two- or three-sentence plain-language box or paragraph, "What this means for an ICU considering an imported sepsis alert". The Key messages go most of the way and could serve this purpose if Critical Care allows them for this article type (please check the current instructions).
- If the authors prefer to keep the full methodological scope, a methods or informatics venue would fit better. That is the authors' call, but the paper should be written for whichever readership it targets.

### 3. MINOR — Response to reviewers is out of date in places

- R2-12 says the README was not updated ("outside the scope"). The README now has the descriptives command and the CURRENT_PLAN note, and no "pre-registered" or "site component" wording remains.
- R2-2 and R1-9 say no run of the extended reproducibility script is recorded. `results/repro_check.json` (commit 05da696) now records v11 as byte-identical, and Supplementary Section S3 reports it.

**What change would resolve this:** Update these items to match the current repository, and state which commit the reproducibility statements refer to (the latest commit is later than 05da696).

### 4. MINOR — Code licence and repository hygiene

- There is no LICENSE file anywhere in the repository (neither `project/` nor the repository root), so the code cannot legally be reused despite the "code availability" statement.
- The repository holds agent-operation files with no scientific role: `MASTER_PROMPT.md`, `BOOTSTRAP_PROMPT.txt`, `HANDOFF.md`, `scripts/supervisor.bat`, `watchdog.sh`, `install_autostart.sh`, `journal_scan*.py` and `frontiers_scan.py`.
- The README links to `HANDOFF.md` as "Status and next steps".
- The README's `format_refs.py ids.txt` command needs an `ids.txt` that is not supplied.

**What change would resolve this:**
- Add an OSI licence (for example MIT or BSD-3) and a CITATION file.
- Either remove the agent-operation files from the public archive or list them in the README as workflow provenance.
- Drop the HANDOFF link from the README.
- Supply `ids.txt` or remove that row from the table.
- When the authors fill in the repository URL and DOI, archive the exact commit that produced the manuscript numbers (for example on Zenodo).

### 5. MINOR — Reproducibility coverage is partial and should be stated as such

The fresh-clone check covers the primary, v6, v10 and v11 analyses, plus one LightGBM and one LR re-fit. The v3, v4, v5, v7 and v12 analyses have not been re-run from a fresh clone. S3 says this for v12 only. The README's job runner (`CURRENT_PLAN` = plan_v9) re-fits v3–v9 models, but the static task's `static_factorial.py fit` step is missing from the README table, which lists only `analyse`.

**What change would resolve this:**
- In S3, state exactly which plans were reproduced from a fresh clone and which were not.
- Add the `static_factorial.py fit --phase explore|confirm` command to the README.
- Ideally, extend `repro_check.sh` to v3, v7 and v12 (analysis from committed predictions only, which takes minutes).

### 6. MINOR — Licence of the PhysioNet 2012 data still "to be verified"

This has been open for three rounds. To my knowledge the PhysioNet/CinC Challenge 2012 v1.0.0 page lists the Open Data Commons Attribution License v1.0, but the authors must check this themselves.

**What change would resolve this:** Check the PhysioNet project page and state the licence in Declarations and the README.

### 7. MINOR — AI-use statement: add provenance details, and clarify what "external review" means

The statement is transparent and meets Springer Nature policy (no AI authorship; human verification required, still a placeholder). Two points remain:

- **Model, dates and oversight.** The statement does not give the model and version, the dates, or what human oversight (if any) took place while the study was conducted, as opposed to after it.
- **"External review".** Plans v10–v12 are described as specified "after external review", and S1 cites an "internal reviewer" for v5. The commit dates (S2: v10–v12 all on 29 Nov 2026, the whole study run 24–29 Nov) suggest these reviews were not journal peer review. Readers need to know who or what drove these analysis choices, because they bear on the adaptive-analysis limitation.

**What change would resolve this:**
- Name the model and version and the period of use.
- State whether any human reviewed plans or code during the study.
- Define "external review" and "internal reviewer" precisely, for example as human journal reviewers, human colleagues, or AI reviewer agents within the same pipeline.

### 8. MINOR — TRIPOD+AI checklist is mapped at section level, and some items are effectively unreported

S16 says the item wording "should be checked against the official checklist", so it has not yet been checked against the official checklist. Specific gaps:
- **8c / 9c (blinding):** not addressed. Here the outcome was derived algorithmically by the challenge organisers, and the authors should say so.
- **20a (participant flow):** a flow table exists, but no diagram. One is cheap to produce and Critical Care readers expect it.
- **20b:** characteristics of excluded versus included stays are not compared beyond the septic counts.
- **22 (model specification):** this entry points to a repository whose URL is a placeholder.
- **23b:** no subgroup performance (sex, age) is reported, although per-cell results are given.
- **5b (data-collection dates):** the authors can state the years from the source publications instead of only referring to them. For MIMIC-II, Saeed et al. give the collection period.

**What change would resolve this:**
- Verify S16 against the official TRIPOD+AI checklist and give page or line (or subsection) locations.
- Add the blinding statement.
- Add a CONSORT-style flow figure: stays → unit known → cells → train/validation/test.
- Add a brief included-versus-excluded comparison (age, sex, hours of data, septic %) for each hospital.
- State the collection years where the source papers give them.
- Mark items that are genuinely not applicable to a transport study (as opposed to a model-release study) as "N/A — reason".

### 9. MINOR — Limitations: a few gaps

The list is honest and covers most of what matters. Missing:
- **(a) Clinical input.** The study was designed, coded and interpreted by an AI agent over about five days. No clinical expert input on feature construction, label handling or interpretation is reported. Human verification is pending, but this belongs in Limitations as well as in the AI statement.
- **(b) Power of the static task.** The static 12-hour task has one row per stay and wide CIs (for example LR unit control [−0.03, 0.08] in Figure 2). "No confirmed excess" there is largely a power limitation, and should not be read as evidence of absence.
- **(c) Weighting of hourly AUROC.** Hour-level AUROC weights long stays more heavily. Patient-level results are given in Table 3, but this is not discussed.
- **(d) Hypotension task.** The near-zero transport loss for LightGBM on the hypotension task may reflect a task dominated by persistence of current MAP. This limits its value as a second-task check.

**What change would resolve this:** Add one bullet for each of (a)–(d).

### 10. MINOR — Table and number presentation

- **Table 3 p column.** The column labelled "p (bootstrap)" holds unadjusted two-sided p-values (LR 0.0005), while the text quotes Holm p (0.0015) for the same row. Label it "p, unadjusted (two-sided)" and add the Holm column, or point to Table 2.
- **Decimal places.** These are mixed: 0.063 alongside 0.0593, 0.0565 and 0.0319; 0.7342 for sensitivity. Use three decimals for AUROC differences and two or three for sensitivity and PPV throughout.
- **Units of the calibration-in-the-large values.** Values such as 0.0162 vs 0.0029 are on the probability scale. Against a prevalence of 1–3% this is a large relative over-prediction. Say so (for example "about 1.6 percentage points, against a prevalence of about 1.7%"), so that clinicians can judge the size.
- **Abbreviations.** BMC/Critical Care expects an "Abbreviations" section. There is none (AUROC, AUPRC, LR, MICU, SICU, PPV, BIDMC, LightGBM...).
- **Title.** The title is 31 words. Consider shortening, for example: "Hospital change versus ICU-unit change in the transport of sepsis early-warning models: a two-hospital crossed case study."

### 11. MINOR — Figures

- **Figure 1** is clear and readable. Adding the per-cell test sizes, or a mini-panel with one numeric example (for example the LightGBM A_MICU AUROCs: local 0.806, W 0.726, X 0.699), would make D concrete for clinicians.
- **Figure 2.** See concern 2 for the H-labels, the status marking and the study-wide marker. In addition, the x-axis label is three lines of formula text. Shorten it to "Site excess D (AUROC)" and move the definition into the caption.
- **Missing figure.** The operating-point and calibration findings, which are the most clinically relevant part of the paper, appear only as a dense table (Table 4). A small panel showing alerts per 100 patient-hours and PPV for W versus X sources under rules (a) and (b), or a calibration plot for W versus X sources, would carry the clinical message better than Table 4.

---

## Items checked and found satisfactory

- **Abstract:** structured as Background/Methods/Results/Conclusions and within 350 words.
- **Declarations:** all journal-required sections are present, with clear placeholders.
- **Hospital identities:** Hospital A = BIDMC and site M = MIMIC-II (also BIDMC) are disclosed, and A–M is correctly treated as a same-institution pair.
- **Leakage audit:** reported and scripted (`scripts/leakage_check.py`).
- **README commands:** all scripts and arguments in the README exist. Bootstrap sizes in the result JSONs (nboot = 2000) match the Methods.
- **Software versions:** pinned in `requirements.txt` and matching S3.
- **Cohort counts:** consistent across the Methods text, Table 1 and Table S14 (24,719 analysed; exclusions 9,522 and 6,095; differential septic exclusion in A of 10.4% versus 7.4% among analysed patients, correctly described).
- **Limitations:** candid about analytic flexibility, reuse of the test set, failure of additivity, the shift-size confound, the unrealistic rule (a), and thresholds set on test labels.
