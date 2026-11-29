# Round 2 — Reviewer 2 (Novelty and related work)

**Manuscript:** "Hospital change versus within-hospital population change: a crossed hospital × ICU-unit analysis of the transport loss of sepsis early-warning models on open PhysioNet data" (revised)

**Overall score:** 5 / 10

**Recommendation:** Major revision

---

## Summary of the submission

The authors cross hospital system (PhysioNet 2019 A = BIDMC, B = Emory) with ICU unit type (MICU, SICU). They define D as the AUROC of a same-hospital, other-unit source minus that of an other-hospital, same-unit source, averaged over four target cells. D is 0.063 for logistic regression (LR) and 0.026 for LightGBM. The LR result survives many robustness checks. The LightGBM result does not survive study-wide correction or pre-onset censoring. The secondary analyses are mostly negative: unlabelled fixes, label-free estimation, a restricted updating method (SPRU), a dose–response control, and a static task. A three-database hypotension task gives a small LR-only excess.

## Assessment of the revision from a novelty and related-work standpoint

The revision deals honestly with most of my round-1 points:
- The causal "site effect" framing has been withdrawn.
- The pooled-training and updating literature is now cited (Wiens, Yang, Moor, Janssen), and the negative updating result is presented as a replication.
- The atrial fibrillation example is now described correctly.
- The "15 papers" claim has been softened.
- Label-free failure is now presented as expected under near-zero overlap.
- Calibration and operating metrics have been added.

I checked a sample of 20 references against Crossref and the arXiv API: refs 1, 3, 4, 7, 9, 11, 12, 13, 16, 17, 18, 19, 26, 27, 29, 30, 37 and 39, plus the DOIs listed in the literature files. Every identifier resolved. Titles, first authors, journals, volumes and pages matched the reference list, including the new-prefix medRxiv DOI (10.64898/…) and the 2026 *Operations Research* volume and pages for DISDE. Reference accuracy is now good.

My remaining concerns fall into three groups:
1. The closest same-data study [4] is characterised too narrowly. Several elements presented as this paper's own already appear in it.
2. Some directly relevant prior work is still missing.
3. Novelty and significance are still somewhat overstated. With the causal reading withdrawn, the contribution is mainly a design idea plus a descriptive contrast. That contrast is estimated on two hospitals, depends on model class, and does not answer the clinical question posed in the Background.

---

## Concerns

### 1. MAJOR — The closest same-data study [4] is mischaracterised by omission, and its overlap with this paper's secondary contributions is not acknowledged

The manuscript cites Aaron et al. [4] in two places. One is for a single number (XGBoost AUROC 0.725 → 0.608 for A→B). The other is as the source of the static-task protocol (Methods; S13). The preprint's abstract shows that it also did the following on the same PhysioNet 2019 A/B data:
- It trained classifiers to identify the hospital system and found that observation indicators alone separate the hospitals with AUROC 0.998. The manuscript's Background presents domain AUC ≥ 0.9993 as the authors' own motivating observation, with no attribution.
- It used a frozen source threshold chosen for 80% sensitivity. This is the operating-metric design of the manuscript's H16 and Table 4.
- It reported external calibration slopes, 0.431 and 0.700. These are comparable to Table 4.
- It ran an ablation without observation indicators and found that removal changed external AUROC by less than 0.01. This anticipates the negative result for "removal of measurement-process features" among the unlabelled fixes, and the descriptive finding that process-only models carry the largest site excess.

A reader of the Background and Discussion would not learn that the operating-threshold design, near-perfect hospital separability and the null indicator ablation were already reported on these data. The Discussion compares the negative unlabelled-fix result with Yamamoto et al. [27] but not with [4], which is closer: same data, same direction.

*What would resolve this:* In the Background, attribute the near-perfect hospital separability on PhysioNet 2019 to [4], and present the authors' value as a replication on the unit-annotated subset. In the Discussion, add a short paragraph comparing the results with [4] on three points:
- the frozen-threshold operating metrics, saying that the threshold rule was adopted from or matches [4];
- calibration slopes after transfer;
- the indicator ablation, where both studies found removal does not help cross-hospital AUROC.

State plainly that the new element relative to [4] is the within-hospital unit contrast, and only that.

### 2. MAJOR — The novelty rests on the design, but the design's identifying assumptions are not stated, are violated in the data, and are not shown to recover anything interpretable

With the causal claim withdrawn, the contribution claimed relative to the literature is: "a contrast with a confidence interval that needs no covariate overlap" (Discussion, Comparison with prior work). For a design to be a methodological contribution, readers need to know what D estimates under stated assumptions. At present:
- The cancellation argument assumes additive source-quality and target-difficulty effects (Methods, Design). The LR per-cell results violate that additivity: the XX source beats the X source in both MICU targets (Discussion; S5).
- The dose–response control, which was meant to separate a hospital component from shift magnitude, failed for structural reasons that the authors acknowledge.
- D's interval is conditional on two hospitals and the fitted models (Methods, Statistical analysis). It is therefore not an estimate of any hospital-population quantity.

"Needs no overlap" is true of the arithmetic but not of the interpretation. The within-unit comparison is only informative if a within-hospital unit change and a between-hospital change are commensurable, and the paper shows they are not (domain AUC 0.49–0.97 vs ≥ 0.9993). Compared with the decomposition literature [6–13], which states its identifying assumptions, the crossed design is presented without any. That weakens the novelty claim.

*What would resolve this:*
- (a) Formalise D as an interaction or difference-in-differences contrast in a 2 × 2 (or h × u) layout. State the conditions under which D equals a "hospital component": additivity, no hospital × unit interaction, and comparable shift magnitude. Report the interaction directly, for example as the XX − X contrast per target cell, as a test of the additivity assumption.
- (b) Add a simulation study with known hospital-level (measurement/encoding/labelling) and population-level (case-mix) shifts of controlled magnitude. Show when D recovers the hospital component, and when it is driven by shift magnitude alone or by model misspecification.

Without (a) and preferably (b), the design is an idea rather than a validated method, and the novelty should be described in those terms.

### 3. MAJOR — Breadth: two hospitals, one primary task, and an LR-dominated result do not support the general claim at the level of a Critical Care research article

The reason given for not replicating ("credentialed access … was not available"; Limitations, S1) is not a scientific justification. PhysioNet credentialing for eICU-CRD and MIMIC-IV is free and routine. eICU-CRD records unit type (MICU, SICU, Med-Surg ICU, CCU-CTICU, …) for more than 200 hospitals. Analysis there would address three problems at once:
- D could be estimated across many hospital pairs, so between-hospital variance would become estimable.
- Many eICU hospitals are far less separable than BIDMC vs Emory, which would let the dose–response control place cross-hospital transfers inside the within-hospital shift range.
- Generalisation beyond one challenge dataset could be checked.

MIMIC-IV (six care units within BIDMC) would add a richer within-hospital arm. Ricu/YAIB-style harmonisation (Rockenschaub [16]) already gives a sepsis label across these databases. The current secondary replications do not fill this gap. The hypotension task gives D9 = 0.016 for LR and essentially zero transport loss of any kind for LightGBM, and one of its three "sites" is the same institution as hospital A. The static task is null on four tests.

*What would resolve this:* Replicate the primary contrast on eICU-CRD (hospital × unit type, restricted to hospitals with ≥ 2 unit types and enough events), and if possible on MIMIC-IV care units. Report the distribution of D across hospital pairs and its between-pair variance, and re-run the dose–response control where shift ranges overlap. If this cannot be done, retitle and reframe the paper explicitly as a two-hospital case study, and move the general statements in the Background and Conclusions accordingly.

### 4. MAJOR — Significance claims are not proportionate to a result that is robust only for the weaker model class

The abstract leads with LR robustness ("persisted under study-wide Holm correction, pre-onset censoring, … and on the hypotension task"). For LightGBM, which is the better-performing and more commonly deployed class, the excess:
- fails study-wide correction;
- fails pre-onset censoring;
- fails size matching;
- is absent on the hypotension task.

LR's larger excess comes with large calibration-in-the-large errors and a 36% rise in alerts at the transported threshold (Table 4), which is the signature of a linear model extrapolating features whose scale or encoding differs between hospitals. The authors applied encoding repairs, but they did not run the variant without source-percentile clipping or with pooled or rank-based scaling (Response R1-2). A plausible reading of the present data is therefore that "hospital change costs more than unit change" is substantially a property of how LR handles hospital-specific feature scales. That is a narrower and more technical finding than the Background's motivating question (patients vs hospital).

In addition, the clinical conclusion ("Imported models need local labelled evaluation") is long-established: targeted validation, TRIPOD+AI, recalibration guidance [21], and the external validations of commercial sepsis models. It should not be presented as following specifically from this design.

*What would resolve this:*
- (a) Run LR with rank or quantile transforms, or pooled robust scaling, fitted per hospital on unlabelled data. Alternatively, use a spline or binned LR that is less sensitive to scale extrapolation. Report D. If D for LR shrinks towards the LightGBM value, say so in the abstract.
- (b) Rewrite the abstract and Conclusions to lead with the model dependence ("a robust excess for LR, a fragile one for gradient boosting").
- (c) Present the local-evaluation recommendation as consistent with existing guidance (cite Sperrin et al. 2022, *Diagn Progn Res*, doi:10.1186/s41512-022-00136-8, and the Epic sepsis model external validation, Wong et al. 2021, *JAMA Intern Med*, doi:10.1001/jamainternmed.2021.2626) rather than as a new implication.

### 5. MINOR — Missing directly relevant prior work on within- vs between-hospital shift and care-unit heterogeneity

The literature files show that the authors found, but did not cite, several works that bear directly on the novelty statement "no study has crossed hospital with ICU unit":
- **arXiv:2609.30781** (Missingness-aware conformal prediction under cross-hospital shift, 2026). It evaluates across eICU hospitals and across six care units within one MIMIC-IV hospital, side by side. It is not a crossed design, but it is the closest paper to place both shift types together.
- **Eickelberg et al. 2023, *JAMIA*** (doi:10.1093/jamia/ocad174). Transport between tertiary and community ICUs within one health system, and to MIMIC. This is a within-system vs between-system contrast for ICU infection prediction.
- **Suresh et al. 2018, KDD** (doi:10.1145/3219819.3219930), and the MIMIC "ICU types as domains" work. These cover care-unit heterogeneity within one hospital, which is the W arm of this design.
- **Johnson, Pollard, Naumann 2018** (arXiv:1812.02275, "Generalizability of predictive models for ICU patients"). Leave-hospital-out evaluation in eICU.
- **Nestor et al. 2019** (arXiv:1908.00690). A within-hospital record-system change (CareVue → MetaVision in MIMIC-III), where concept aggregation reduces the shift. This is exactly the kind of matched within-hospital "hospital-like" change the Discussion says is unavailable. Note that MIMIC-III contains it, so the statement "Neither is available in open data" depends on treating credentialed PhysioNet data as unavailable.
- **Ding et al. 2021** (arXiv:2106.10352, "Semi-supervised optimal transport with self-paced ensemble for cross-hospital sepsis early detection"). Unsupervised and semi-supervised cross-hospital adaptation on PhysioNet 2019 A/B. This is directly relevant to the "unlabelled fixes did not help" claim, on the same data.
- **Song et al. 2020, *Nat Commun*** (doi:10.1038/s41467-020-19551-w). Cross-site transportability of an AKI model across six hospitals, with feature-level attribution of the shift.
- **Zech et al. 2018, *PLoS Med*** (doi:10.1371/journal.pmed.1002683). Hospital identifiable from the data, and site confounding of generalisation. This is the canonical reference for the "hospital is almost perfectly identifiable" premise.
- **Finlayson et al. 2021, *NEJM*** (doi:10.1056/NEJMc2104626), on dataset shift for clinicians, and **Fleuren et al. 2020, *Intensive Care Med*** (doi:10.1007/s00134-019-05872-y), a meta-analysis of sepsis ML. These are clinically framed references expected by this journal's readership.

*What would resolve this:* Cite these in the Background (novelty statement), in What D can and cannot show (record-system change), and in Comparison with prior work (unlabelled adaptation on the same data). Qualify the novelty statement accordingly: "no study has crossed hospital with ICU unit *in a complete factorial and estimated the contrast*; Futoma et al. [17] used an incomplete 2-hospital × ICU/floor layout and arXiv:2609.30781 reported both shift types side by side."

### 6. MINOR — Futoma et al. [17] is better described as an incomplete crossed design

The text says Futoma et al. "compared within- and across-hospital transfer qualitatively". Their layout (BIDMC ICU, MLH ICU, MLH floor) is a partial hospital × setting cross. Its qualitative conclusion, that measurement-process features transfer within but not across hospitals, is the same as this paper's descriptive finding that the process-only model has the largest site excess (0.046). It also anticipates the pre-specified mechanism contrast, which was not confirmed here.

*What would resolve this:* Describe [17] as a partial (three-cell) hospital × care-setting layout. State explicitly that the process-feature result here agrees with [17] descriptively but that the formal mechanism test (H5) did not confirm it.

### 7. MINOR — The "scoping sample of 15 papers in this journal" is used to support novelty without a described method

The Background still says that none of 15 Critical Care ML papers separated these sources of loss. The sample's selection criteria, search string and date are not given in the manuscript or supplement (Response R3-15 confirms this). An unreproducible sample of convenience does not support a novelty claim, and it invites the objection that ML papers in a clinical journal are not where such methods would appear.

*What would resolve this:* Either give the search (database, query, date, inclusion criteria) in the Supplement, or delete the sentence. The novelty statement should rest on the methodological literature search in point 5.

### 8. MINOR — Stale statements contradict the new Supplementary Section S14

The Limitations say that "exclusion counts per hospital, patient characteristics per cell and missingness by variable and hospital are not reported here". The Methods, however, refer to Supplementary Table S14, which reports exactly these (flow 9,522/6,095 excluded; characteristics; hourly missingness; AUPRC). Response to reviewers points R1-12, R3-3, R3-4 and R3-10 also still say that these data were not added.

*What would resolve this:* Delete or revise that Limitations bullet and update the response letter. Keep the remaining limitation, which is selection by unit-indicator availability. It matters substantively: 47% of hospital A stays (992 septic) were excluded, against 30% in B.

### 9. MINOR — Characterisation of the motivating examples

The examples in Background paragraph 1 are cross-database or temporal drops in mortality and AF models [1–3]. They are not sepsis early-warning examples, and none involves the hospital-vs-unit question. That is acceptable as motivation, but the sepsis-specific external validation literature is closer to this journal's readers and to the task:
- the Epic Sepsis Model external validation (Wong 2021);
- multi-site sepsis prediction (Moor [33]; Tranchellini [37]);
- the PhysioNet 2019 hidden-site drop [5].

*What would resolve this:* Lead with sepsis-specific transport failures, keep at most one cross-domain example, and move [1–3] to supporting citations.

### 10. MINOR — Preprint dependence of key comparisons

Two comparisons that carry argumentative weight rest on preprints: the closest same-data study [4], and the process-feature study [27]. Refs 12, 13, 28, 29, 39–41 and 43 are also preprints. They are correctly flagged.

*What would resolve this:* Check before submission whether [4], [27], [12] and [13] have peer-reviewed versions (several arXiv decomposition papers have appeared in proceedings), and update the citations. Where the claim used is only in the abstract of a preprint, say so, or verify it against the full text.

---

## Summary for the editor

The revised paper is honest and well referenced. The references I sampled are accurate, and the overclaiming of round 1 has largely been removed. What remains as a novel contribution is a crossed hospital × unit comparison. In its present form, that comparison:
- has no stated identifying assumptions, and its additivity assumption is visibly violated;
- is estimated on two hospitals only;
- is robust only for logistic regression, where it may reflect scale extrapolation rather than anything about hospitals;
- leads to a clinical recommendation (local labelled evaluation) that is already established.

In addition, the closest same-data preprint already reports several of the secondary elements (hospital separability, frozen-threshold operating metrics, indicator ablation) without credit being given. A multi-hospital replication in eICU-CRD, a formal statement and simulation check of what D estimates, and a scale-robust LR analysis would turn this into a clearly novel contribution. Without them, the paper is an informative two-hospital case study whose significance should be stated more modestly.
