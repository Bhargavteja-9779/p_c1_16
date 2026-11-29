# Round 1 review: Reviewer 2 (novelty and related work)

**Manuscript:** "Hospital or patient population? A crossed site × ICU-unit design to locate the transport loss of sepsis early-warning models on open PhysioNet data"
**Target journal:** Critical Care
**What I read:** paper/manuscript.md, literature/ (claim_table_v2.md, prior_art_P5_P6.md, reported_results.md), tables/E6_confirm_test_transport.md. I also checked every DOI and arXiv ID in the reference list against Crossref and the arXiv API, and ran targeted web searches.

**Overall score: 4 / 10**
**Recommendation: major revision**

## Summary of the contribution

The authors cross hospital (PhysioNet 2019 systems A and B) with ICU unit (MICU and SICU). The site excess is defined as D = AUC_t(other unit, same hospital) − AUC_t(same unit, other hospital). The main result is a positive D on the hourly sepsis task: 0.026 for LightGBM and 0.063 for logistic regression (LR), each Holm-significant. I verified these numbers against tables/E6_confirm_test_transport.md. The rest of the paper is a large set of secondary results, mostly negative or null:
- unlabelled fixes do not improve cross-site AUROC;
- label-free AUROC estimators are unreliable;
- the H5, H7 and H8 tests do not confirm;
- the hypotension result depends on the model;
- the proposed updating method (SPRU) fails.

The paper is unusually candid about its own limits, and its negative results are honestly reported. My concerns are the size of the novel increment over prior work, how a few prior works are described, the completeness of the bibliography, and whether the significance claims are proportionate.

## Novelty assessment

1. **The design idea is modestly new, but its precursors are underplayed.** Reading a within-hospital shift as a "control" for a between-hospital shift is a natural extension of three existing literatures:
   - case-mix versus "incorrect coefficients" benchmarks (Vergouwe 2010; Debray 2015; Nieboer 2016);
   - leave-one-hospital-out and internal–external validation with heterogeneity across clusters (Riley 2016; Austin 2016);
   - the qualitative within- versus across-hospital comparison of Futoma et al. 2021 [14], which the authors rightly name as the closest precedent.

   I found no prior paper that formally crosses hospital × unit and reports a contrast of the D type. The specific estimator therefore appears new. The *finding* is less new. "Moving to a different hospital costs more than moving within one" is the expected direction, and it is already implied by [13], [14] and by Zech et al. 2018 (hospital system identifiable from the data with near-perfect accuracy, and worse performance across sites).
2. **The design cannot isolate what it is named for.** The authors concede this in Section 8.1 and in the H8 confirmation. Every within-hospital control is a smaller shift than the hospital change: domain AUC is at most 0.97 within a hospital and at least 0.9993 between them. So D estimates "hospital change minus a smaller population change", not a site component. This weakens the design itself, which is the main claimed contribution (Contribution 1, and the title). It is not merely a limitation of one experiment.
3. **The secondary contributions are largely confirmations of known results in a new setting.**
   - Unlabelled domain generalisation and adaptation fail under clinical shift [17–19].
   - Label-free performance estimation is unreliable without overlap [20–22]. This follows directly from the domain AUC of about 1.
   - Pooled retraining with local data beats source-only or local-only models. This is the main finding of Wiens et al. 2014, and it agrees with Moor et al. 2023 and Yang et al. 2022. None of these three is cited.
   - The few-label precision result (Table 6) is largely a binomial or sampling property of AUROC at low prevalence. It is not specific to transport.

## Numbered concerns

### 1. MAJOR: The significance claim in the title and abstract outruns the identified quantity

The title asks "Hospital or patient population?". Contribution 1 says the design "estimates the excess transport loss attributable to the site". The authors' own analyses (H8 and Section 8.1) show that site cannot be separated from shift magnitude on these data. The Conclusions already hedge, but the Background and Methods sentences of the abstract, and Contribution 1, do not.

**What would resolve this:**
- Reframe D throughout, including the title, the abstract Methods sentence and Contribution 1, as "the excess loss of a hospital change over the largest within-hospital population change available". Drop the phrase "attributable to the site".
- Better still, add a within-hospital control of comparable shift size, so that shift magnitudes overlap. Two options:
  1. An encoding-only change within one hospital, as in Gong et al. 2017 (the MIMIC CareVue→MetaVision transition), on any credentialed data the authors can reach.
  2. Within the 2019 data, constructed partitions whose domain AUC approaches that between hospitals, for example combined unit × route × length-of-stay strata. Then test D only among transfers with matched shift size.

### 2. MAJOR: Closest prior work on few-label updating and pooled training is missing, so the updating conclusion looks newer than it is

The Conclusions and abstract end on "simple pooled retraining was the strongest updating strategy we tested". This is a long-established finding, and the following verified works are not cited:
- Wiens, Guttag, Horvitz 2014 (multi-hospital transfer, where target data are combined with source data);
- Yang, Soltan, Clifton 2022 (site-specific customisation by threshold readjustment and fine-tuning);
- Moor et al. 2023 (multi-site ICU sepsis; pooled training and fine-tuning on target data);
- Janssen et al. 2008 (classical updating methods).

Section 2.4 cites [26]–[29] for updating but does not make this connection.

**What would resolve this:**
- Cite these works and place the pooled-retraining result as a replication, not a new finding.
- Present SPRU as a negative result in the supplement, or shorten it, since it adds no positive contribution.

### 3. MAJOR: Mischaracterised motivating evidence

Section 1.1 cites a set of external drops with the framing "when it is validated elsewhere, its discrimination often falls". It lists the atrial-fibrillation model [4] (0.891 → 0.769) among them. The authors' own extraction (literature/reported_results.md, row Guan C. 2024) records that external set as "same hospital, earlier era", which is a temporal validation, not another hospital.

The paper also states, "In a review of 15 recent machine-learning papers in *Critical Care* we found no study that separated these sources." This is used as evidence that published validations "rarely" localise the loss. A convenience sample of 15 papers from one journal cannot support that general claim. The wider literature includes attempts to explain cross-hospital loss by shifts in specific variables, for example Singh, Mhasawade and Chunara 2022 (eICU; causal discovery analysis of which shifts drive the lack of generalisability), and Rockenschaub et al. [13].

**What would resolve this:**
- Remove [4] from the cross-hospital examples, or describe it correctly as temporal.
- Limit the "15 papers" statement to what it is: a scoping sample of one journal.
- Cite and discuss Singh et al. 2022 and Austin et al. 2016 as prior attempts to explain heterogeneity in performance across hospitals.

### 4. MAJOR: Incomplete reference list, not in journal format

All 41 DOIs and arXiv IDs resolve, and I checked them all. However, the bibliography is not fit for submission:
- About 25 references have no authors (refs 2, 9–25, 30–41).
- Three carry the note "title to be verified" (7, 12, 20).
- Volume and page details are missing throughout.
- Publication years disagree with Crossref in places. For example, [8] is Debray et al., J Clin Epidemiol 2015 (issue 68(3)) on Crossref, and [10] is Operations Research 2026 on Crossref.

The verified correct titles for the flagged entries are:
- **[7]** Vergouwe Y, Moons KGM, Steyerberg EW. External validity of risk models: use of benchmark values to disentangle a case-mix effect from incorrect coefficients. Am J Epidemiol. 2010. doi:10.1093/aje/kwq223
- **[12]** Feng J, Singh H, Xia F, et al. A hierarchical decomposition for explaining ML performance discrepancies. arXiv:2402.14254
- **[20]** Garg S, Balakrishnan S, Lipton ZC, et al. Leveraging unlabeled data to predict out-of-distribution performance. arXiv:2201.04234 (ICLR 2022)

Authors confirmed on Crossref or arXiv for some of the anonymous entries:
- [2] Aaron, Abir, Newaz et al.
- [9] de Jong, Hoogland, Moons et al.
- [10] Cai, Namkoong, Yadlowsky
- [11] Zhang H, Singh H, Ghassemi M et al.
- [13] Rockenschaub, Hilbert, Kossen et al.
- [14] Futoma, Simons, Doshi-Velez et al.
- [15] Lasko, Strobl, Stead
- [16] Yamamoto, Wu, Sprehe et al.
- [19] Londschien, Burger, Rätsch et al.
- [26] Tranchellini, Farag, Jutzeler et al.
- [30] You, Ou, Shi et al.

Two further issues:
- Several key comparators are unrefereed 2026 preprints: [2], [16], [30], [33], [35]. The closest same-data precedent [2] is one of them.
- The claim table in literature/ cites Nieboer 2016 (doi:10.1371/journal.pone.0148820) and Pfeiffer 2022 (doi:10.1002/sim.9447) as case-mix-separation precedents. Neither appears in the manuscript.

**What would resolve this:**
- Complete every reference in Vancouver/BMC style with all authors (or the first three plus et al.), journal, year, volume and pages.
- Add the two omitted case-mix papers.
- Flag preprint status in the text wherever a preprint carries a novelty comparison.

### 5. MAJOR: The breadth of evidence for a general claim is narrow

Only two hospital systems support the confirmed claim. The effect did not replicate on the second sepsis task (H7). On hypotension it appears for LR but not LightGBM. With n = 2 sites, D is a contrast between two specific institutions, and the site-level uncertainty cannot be estimated (the authors acknowledge this in Section 8.4).

The PhysioNet 2019 challenge itself had a hidden third hospital system on which performance fell (Reyna et al. [1]). Discussing that would set the motivation in context.

**What would resolve this:**
- At minimum, state in the abstract that the finding rests on two hospital systems and one task.
- Ideally, replicate the crossed design on one multi-hospital database with unit-type labels, such as eICU-CRD with credentialed access, or a ricu-harmonised MIMIC-IV/eICU/HiRID/AUMCdb set as in [13]. There, D can be estimated across many hospital pairs with a random-effects summary.

### 6. MINOR: Non-standard material for a clinical journal

Section 2.5 ("Honest novelty assessment"), the self- and blind-scores, internal references to "journal 007", "decision D21" and "state/novelty_ledger.json", and the section numbering that jumps from 2.1 to 2.4 are all unsuitable for Critical Care. Readers cannot check internal journal or decision IDs.

**What would resolve this:** Remove Section 2.5 and the internal IDs. Move the process narrative (Sections 1.2–1.4 and 3.2) to a short "Development of the analysis" supplement. Renumber the sections.

### 7. MINOR: The term "pre-registered" is too strong

Plans were committed to the authors' own repository. They were not registered in a public, timestamped registry such as OSF. There are also internal inconsistencies:
- The Status line refers to plans "v2–v9", but Section 4.12 lists plan_v2.yaml to plan_v8.yaml.
- Section 4.1 still describes T2 as "exploration so far", although confirmation results are reported.

**What would resolve this:** Use "prospectively specified and version-controlled (commit hashes given)", deposit the plans on OSF or Zenodo with the original commit timestamps, and fix the inconsistencies.

### 8. MINOR: The label-free estimation contribution (Contribution 3) is close to tautological

With domain AUC ≈ 1, failure of importance weighting is guaranteed. The few-label result mainly reflects the sampling variance of AUROC at 1–3% prevalence.

**What would resolve this:** Frame Contribution 3 as a practical illustration, not a finding. Compare the observed P(|Δ| ≤ 0.03) with the analytic sampling variance of AUROC (Hanley–McNeil, or DeLong at the observed prevalence), so that readers can see what is specific to transport.

### 9. MINOR: Clinical significance is not addressed

D of 0.026 AUROC for LightGBM is small. The paper gives no calibration results and no alert-burden or utility analysis, although Critical Care readers will want them. Calibration drift is often the larger practical failure (Van Calster et al. 2019).

**What would resolve this:** Report calibration slope and intercept, and alerts per true positive at a fixed sensitivity, for the W, X and XX transfers. The authors state these are already recorded.

## Missing prior work (each verified on Crossref; content checked by web search or my own reading)

1. Wiens J, Guttag J, Horvitz E. A study in transfer learning: leveraging data from multiple hospitals to enhance hospital-specific predictions. J Am Med Inform Assoc. 2014;21(4):699–706. doi:10.1136/amiajnl-2013-002162
2. Gong JJ, Naumann T, Szolovits P, Guttag JV. Predicting clinical outcomes across changing electronic health record systems. Proc 23rd ACM SIGKDD. 2017:1497–1505. doi:10.1145/3097983.3098064. A within-hospital encoding change, directly relevant to concern 1.
3. Zech JR, Badgeley MA, Liu M, Costa AB, et al. Variable generalization performance of a deep learning model to detect pneumonia in chest radiographs: a cross-sectional study. PLoS Med. 2018;15(11):e1002683. doi:10.1371/journal.pmed.1002683
4. Singh H, Mhasawade V, Chunara R. Generalizability challenges of mortality risk prediction models: a retrospective analysis on a multi-center database. PLOS Digit Health. 2022;1(4):e0000023. doi:10.1371/journal.pdig.0000023
5. Yang J, Soltan AAS, Clifton DA. Machine learning generalizability across healthcare settings: insights from multi-site COVID-19 screening. npj Digit Med. 2022;5:69. doi:10.1038/s41746-022-00614-9
6. Moor M, Bennett N, Plečko D, Horn M, et al. Predicting sepsis using deep learning across international sites: a retrospective development and validation study. eClinicalMedicine. 2023;62:102124. doi:10.1016/j.eclinm.2023.102124
7. Riley RD, Ensor J, Snell KIE, Debray TPA, et al. External validation of clinical prediction models using big datasets from e-health records or IPD meta-analysis: opportunities and challenges. BMJ. 2016;353:i3140. doi:10.1136/bmj.i3140
8. Austin PC, van Klaveren D, Vergouwe Y, Nieboer D, et al. Geographic and temporal validity of prediction models: different approaches were useful to examine model performance. J Clin Epidemiol. 2016;79:76–85. doi:10.1016/j.jclinepi.2016.05.007
9. Nieboer D, van der Ploeg T, Steyerberg EW. Assessing discriminative performance at external validation of clinical prediction models. PLoS One. 2016;11(2):e0148820. doi:10.1371/journal.pone.0148820
10. Pfeiffer RM, Chen Y, Gail MH, Ankerst DP. Accommodating population differences when validating risk prediction models. Stat Med. 2022;41(24):4756–4780. doi:10.1002/sim.9447
11. Janssen KJM, Moons KGM, Kalkman CJ, Grobbee DE, et al. Updating methods improved the performance of a clinical prediction model in new patients. J Clin Epidemiol. 2008;61(1):76–86. doi:10.1016/j.jclinepi.2007.04.018
12. Wong A, Otles E, Donnelly JP, Krumm A, et al. External validation of a widely implemented proprietary sepsis prediction model in hospitalized patients. JAMA Intern Med. 2021;181(8):1065–1070. doi:10.1001/jamainternmed.2021.2626. A clinical motivation for local evaluation.
13. Van Calster B, McLernon DJ, van Smeden M, Wynants L, Steyerberg EW. Calibration: the Achilles heel of predictive analytics. BMC Med. 2019;17:230. doi:10.1186/s12916-019-1466-7

## DOI and identifier check

- I checked all 28 DOIs and 13 arXiv IDs in the reference list. All resolve, and the titles match the cited works.
- Year mismatches: [8] is 2015 in its journal issue; [10] is 2026 on Crossref.
- Wrong or placeholder titles: [7], [12] and [20]. The correct titles are given in concern 4.
- No reference appears fabricated. The main problem is incomplete metadata, not unverifiable sources.
