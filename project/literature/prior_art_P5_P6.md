# Prior-art check for P5 and P6 (2026-11-28)

**Scope.** This is a new search on top of the P5 and P6 queries logged on 2026-11-25 (9 for P5, 10 for P6) and the P1 check in `claim_table_v2.md`. None of the new query strings duplicates an earlier one.

**Logging.** Every query and every paper opened is appended to `state/novelty_ledger.json`, under `queries` and `papers_opened`, dated 2026-11-28.

**Sources.**
- OpenAlex `works?search=` (top 15 hits recorded)
- arXiv API (`all:` terms joined with AND, top 15 recorded)
- WebSearch
- Europe PMC full-text XML, for 4 papers

**Verification.** Each DOI below was checked against Crossref (HTTP 200), and each arXiv ID against the arXiv API. "Abstract" means that only the OpenAlex or arXiv abstract was read.

**Note on the arXiv searches.** A first batch of arXiv queries with 6–8 AND-ed terms returned 0 results in every case. Those queries were too restrictive, so they were rerun with 3–5 terms. Only the rerun versions are logged. Some of these still return 0, and those zeros are logged as they came back.

**Close prior work already known.** These items were not re-opened, but they are used in the comparison tables below:
- doi:10.1002/sim.9817
- DISDE (doi:10.1287/opre.2023.0217; the arXiv version is 2303.02011, which this search surfaced again)
- arXiv 2210.10769 and 2402.14254
- doi:10.1097/ccm.0000000000006359
- doi:10.1177/0962280215626466
- doi:10.1186/s12874-022-01801-8
- doi:10.64898/2026.04.05.26350209, observation-process features and the MIMIC-IV→eICU sepsis-mortality shift (already in the ledger)
- arXiv 2609.30781
- doi:10.1109/jbhi.2023.3253208
- doi:10.1109/bigdata50022.2020.9378058

---

## P5: crossed site × ICU-unit transport design, plus a within-hospital dose-response control

### Queries (26 new; the 9 P5 queries from 2026-11-25 are not repeated)

| # | Source | Query | Hits |
|---|---|---|---|
| 1 | OpenAlex | hospital by unit crossed design external validation ICU prediction model | 19,644 |
| 2 | OpenAlex | separating site effect from case mix ICU early warning model transportability | 1,457 |
| 3 | OpenAlex | cross-hospital versus cross-unit performance degradation sepsis prediction | 8,806 |
| 4 | OpenAlex | MIMIC-II PhysioNet 2012 transfer to PhysioNet 2019 sepsis external validation | 169 |
| 5 | OpenAlex | hypotension prediction mean arterial pressure below 65 ICU machine learning external validation | 1,620 |
| 6 | OpenAlex | within-hospital subgroup shift versus between-hospital shift machine learning performance gap domain classifier | 8,211 |
| 7 | OpenAlex | dataset shift magnitude domain classifier AUC performance drop relationship clinical | 3,103 |
| 8 | OpenAlex | emory BIDMC sepsis prediction generalizability medical surgical ICU | 5 |
| 9 | arXiv | hospital shift subpopulation clinical | 1 |
| 10 | arXiv | sepsis PhysioNet generalization hospitals | 0 |
| 11 | arXiv | hypotension prediction ICU | 5 |
| 12 | arXiv | ICU unit type distribution shift | 0 |
| 13 | arXiv | performance gap decomposition shift hospital | 0 |
| 14 | OpenAlex | failing loudly detecting dataset shift domain classifier | 1,485 |
| 15 | OpenAlex | predicting performance degradation from distribution shift magnitude classifier two-sample test clinical | 20,969 |
| 16 | OpenAlex | leave-one-hospital-out leave-one-unit-out ICU deterioration prediction generalization | 706 |
| 17 | OpenAlex | ICU type mismatch external validation medical versus surgical intensive care machine learning performance | 1,244 |
| 18 | arXiv | diagnosing model performance distribution shift | 46 |
| 19 | arXiv | eICU hospital generalization | 11 |
| 20 | OpenAlex | ICU sepsis early warning performance differs by unit type medical surgical same hospital | 2,125 |
| 21 | OpenAlex | hypotension prediction transfer MIMIC eICU HiRID external validation machine learning | 13 |
| 22 | OpenAlex | negative control random split placebo shift performance gap external validation clinical machine learning | 1,056 |
| 23 | OpenAlex | vasopressor onset prediction measurement indicator generalization across hospitals and units | 203 |
| 24 | WebSearch | sepsis prediction PhysioNet 2019 hospital A hospital B MICU SICU unit generalization site versus population | 10 links |
| 25 | WebSearch | dataset shift size domain classifier AUC versus external validation performance drop dose-response within-hospital partitions | 10 links |
| 26 | WebSearch | eICU "unit type" and hospital crossed external validation separate hospital effect from patient population ICU prediction model | 10 links |

### Papers opened (19; 4 are shared with P6)

| Paper | Year, venue | ID | Read | What it does | What it does NOT do (relative to P5) |
|---|---|---|---|---|---|
| Generalization in Clinical Prediction Models: The Blessing and Curse of Measurement Indicator Variables | 2021, Crit Care Explor | doi:10.1097/cce.0000000000000453 | **full text** (PMC8238368) | Vasopressor-onset logistic regression on three cohorts: BIDMC ICU (MIMIC-III), MLH ICU and MLH floor. It compares physiology features, measurement-recency indicator features and both. Indicator features transfer **between locations inside the same hospital** (MLH ICU↔floor: the combined model beats physiology-only in 21/24 cases) but **not across hospitals** (BIDMC→MLH: 2/24). The authors explain this by hospital-specific practice. | The crossing is incomplete: there are 3 of 4 cells, because BIDMC has no floor cohort. It estimates no site or population components and does no dose-response against shift size. It uses one task, a different outcome, and logistic regression only. |
| Why do probabilistic clinical models fail to transport between sites | 2024, npj Digit Med | doi:10.1038/s41746-024-01037-4 | **full text** (PMC10907678) | A perspective piece. It argues that site-specific practice imprints the data and proposes splitting a site-specific Process Model from a stable Disease Model. | It has no empirical design and gives no estimate of site vs population components. |
| Retrospective evaluation of transportability and uncertainty in ICU mortality prediction across MIMIC-IV and eICU | 2026, Research Square | doi:10.21203/rs.3.rs-11173088/v1 | abstract | Reciprocal MIMIC-IV↔eICU mortality transport. Uses hospital-disjoint eICU partitions, overlap weighting and measurement thinning. A domain classifier separates the databases with AUROC 0.957. | It has no unit × hospital crossing and no within-hospital dose-response curve. The task is mortality. Its details are UNVERIFIED because only the abstract was read. |
| Transportability, calibration, and alert burden of an hourly model for documented continuous vasopressor initiation | 2026, Front Med | doi:10.3389/fmed.2026.1993720 | abstract | Predicts vasopressor initiation within 6 h. Trained on MIMIC-IV and tested on eICU-CRD and SICdb, with AUROC 0.770, 0.849 and 0.695 respectively. Runs 100 local-update splits with logistic recalibration. | It has no decomposition into site and population, and no unit control. |
| ICU readmission and mortality risk prediction: Generalizability of a multi-hospital model | 2025, J Intensive Med | doi:10.1016/j.jointm.2025.03.007 | abstract | Three Dutch hospitals. The gap between internal and external performance shrinks when cardiac-surgery patients are excluded, which is a case-mix effect. Also uses an autoencoder OOD detector. | Case mix is handled by excluding patients after the fact, not by design. No site component is estimated. |
| Improving External Prediction in New Clusters with Mixed-Effects Models | 2026, arXiv | arXiv:2611.24929 | abstract | Decomposes the error at a new centre into fixed-effect, between-centre and residual parts, using held-out eICU hospitals. | It uses linear models and a variance decomposition. It does not split a transport gap into site and case mix. |
| Calibration Drift Under Cross-Institutional Deployment (MIMIC-IV→eICU) | 2026, Research Square | doi:10.21203/rs.3.rs-9602675/v1 | abstract | AUROC falls from 0.847 to 0.819. Calibration drift is attributed to label shift. | It reports only the total gap and has no unit control. |
| Evaluating Sepsis Watch generalizability through multisite external validation | 2025, npj Digit Med | doi:10.1038/s41746-025-01664-5 | abstract | Validation at 4 emergency-department sites, AUROC 0.906–0.960. | Emergency department rather than ICU. No decomposition. |
| Machine-learning prediction models for different clinical risks in different hospitals: live performance | 2022, JMIR | doi:10.2196/34295 | abstract | Cross-hospital AUROC drops about 8 points (sepsis, AKI, delirium). | Reports the total drop only. |
| Generalization, Cross-ICU Transfer, and Explainability of PADS | 2026, J Clin Med | doi:10.3390/jcm15186957 | abstract | Four ICU databases. Mortality transfers between them; discharge does not, which the authors attribute to local organisation. | It has no crossed design, and the mortality evaluation uses a terminal window rather than early warning. |
| Failing Loudly: detecting dataset shift | 2018/2019, arXiv/NeurIPS | arXiv:1810.11953 | abstract | Domain classifiers and two-sample tests, applied to synthetic shifts of varying magnitude. Also judges how harmful a shift is. | It does not relate the domain-classifier AUC to the transport gap across natural clinical partitions. |
| Benchmarking Distribution Shift in Tabular Data with TableShift | 2023, NeurIPS D&B | doi:10.52202/075280-2324 | abstract | Shows a strong relationship between the size of the shift gap and label shift across 15 tasks. | The gap is measured against label shift across tasks, not against classifier-estimated shift across partitions within a hospital. |
| WILDS | 2020/21, arXiv/ICML | arXiv:2012.07421 | abstract | A taxonomy separating domain shift from subpopulation shift, including a cross-hospital dataset. | It does not cross the two kinds of shift within one dataset. |
| Prediction of hypotension events with physiologic vital sign signatures in the ICU | 2020, Crit Care | doi:10.1186/s13054-020-03379-3 | abstract | Hypotension random forest on MIMIC-III, validated temporally. | No cross-site validation. |
| Machine learning for early prediction of circulatory failure in the ICU | 2019, arXiv (Nat Med 2020) | arXiv:1904.07990 | abstract | HiRID circulatory-failure early warning, externally validated. | Reports the total external performance only. |
| Towards actionable hypotension prediction: catecholamine initiation | 2025, arXiv | arXiv:2510.24287 | abstract | MIMIC-III XGBoost compared against a MAP<65 baseline. | Single database. |
| Early prediction of hemodynamic interventions in the ICU (HSI) | 2021, Crit Care | doi:10.1186/s13054-021-03808-x | abstract | HSI trained on eICU-RI, with subgroup generalisation. | No crossed transport design. |
| External validation of the HSI hemodynamic instability model | 2022, Crit Care | doi:10.1186/s13054-022-04088-9 | abstract | External AUROC 0.76 at a Taiwanese hospital. | Reports the total gap only. |
| Continuous evaluation frameworks for clinical ML models | 2026, Crit Care | doi:10.1186/s13054-025-05725-9 | abstract | New evaluation metrics for sepsis models on two public datasets. | No transport analysis. |

The WebSearch summary of the PhysioNet 2019 challenge paper (doi:10.1097/ccm.0000000000004145, already in the ledger) again found no MICU vs SICU analysis.

### Claim → closest prior work → exact difference

| P5 component | Closest prior work | Exact difference |
|---|---|---|
| A crossed hospital × unit design as an overlap-free control that separates the site component from the population component | doi:10.1097/cce.0000000000000453 (full text). It is an incomplete 2 hospitals × {ICU, floor} layout. Practice-driven features transfer within a hospital across settings but not across hospitals. | That paper has 3 cells, not a full cross. It reports these contrasts in its discussion, not as estimated components. It is not presented as a control design, and it is not replicated across tasks or databases. P5 uses a complete 3 databases × {MICU, SICU} design, on 2 tasks, with explicit contrasts of the same hospital with a different unit against a different hospital with the same unit. |
| Separating case mix from site using statistical methods | doi:10.1002/sim.9817, DISDE, arXiv 2210.10769 / 2402.14254 (known) | All of these need overlap or positivity, through reweighting or density ratios. P5 needs no overlap. |
| Dose-response control: within-hospital partitions give transport gap against classifier-estimated shift size, and cross-hospital transfers are tested as lying above the curve | arXiv:1810.11953 (domain classifier on shifts of varying magnitude); doi:10.52202/075280-2324 (gap vs label shift); doi:10.21203/rs.3.rs-11173088/v1 (domain AUROC 0.957, hospital-disjoint partitions) | None of these fits a gap-vs-shift-size curve on natural clinical partitions (sex, age, admission route, LOS, random halves) or tests whether hospital transfers are outliers above that curve. |
| Tasks and data (sepsis on PhysioNet 2019 A/B and on PhysioNet 2012/MIMIC-II; MAP<65 within 6 h) | doi:10.3389/fmed.2026.1993720 (vasopressor initiation, 3 databases); doi:10.1186/s13054-020-03379-3 and arXiv:2510.24287 (hypotension, single database) | No cross-database hypotension-transport study uses a unit control. |

### Verdict for P5: **the design and dose-response control appear novel; the underlying insight is partly done**
- We found **no paper** with a complete hospital × ICU-unit crossed design used to separate site from population, on any ICU data. We also found **no paper** that places cross-hospital transfers against a within-hospital dose-response curve of shift size versus gap.
- **What threatens the novelty.** The CCE 2021 paper (doi:10.1097/cce.0000000000000453) already shows, informally and in an incomplete crossing, the qualitative result that P5's site story rests on: measurement-practice features transfer across units within a hospital but not across hospitals. The npj 2024 perspective states the "practice imprint" idea. P5 must cite both and present itself as the formal, complete-cross, multi-task quantification.
- **Preprints read only from the abstract.** The 2026 Research Square transport preprint (doi:10.21203/rs.3.rs-11173088/v1) uses hospital-disjoint partitions, measurement thinning and a domain classifier. It is the nearest in machinery, and its full text should be checked for any unit-type analysis.

---

## P6: SPRU (source-anchored, practice-restricted residual updating)

### Queries (31 new; the 10 P6 queries from 2026-11-25 are not repeated)

| # | Source | Query | Hits |
|---|---|---|---|
| 1 | OpenAlex | residual boosting on offset of existing model updating new hospital LightGBM | 117 |
| 2 | OpenAlex | model updating restricted to missingness indicators measurement frequency new site | 51,515 |
| 3 | OpenAlex | measurement frequency features site-specific clinical practice transferability prediction model | 62,707 |
| 4 | OpenAlex | few labelled target patients domain adaptation sepsis early warning hospital | 973 |
| 5 | OpenAlex | MIMIC to eICU transfer learning sepsis prediction small target sample | 351 |
| 6 | OpenAlex | partial model updating selected predictors versus full refit local data clinical prediction | 1,359 |
| 7 | OpenAlex | pooled source and target data versus fine-tuning clinical prediction model new hospital | 16,256 |
| 8 | OpenAlex | healthcare process variables timing of laboratory tests prediction model bias generalization | 4,744 |
| 9 | OpenAlex | stacked generalization offset model extension local data prediction model updating gradient boosting | 2,296 |
| 10 | arXiv | gradient boosting transfer learning source model | 19 |
| 11 | arXiv | boosting residual pretrained model adaptation tabular | 1 |
| 12 | arXiv | missingness shift hospitals prediction | 2 |
| 13 | arXiv | sepsis transfer learning hospitals | 7 |
| 14 | arXiv | fine-tuning few labels electronic health records hospital | 0 |
| 15 | OpenAlex | informative presence electronic health records measurement process prediction | 29,200 |
| 16 | OpenAlex | biases in electronic health record data due to processes within the healthcare system | 274,565 |
| 17 | OpenAlex | blessing and curse of measurement indicator variables generalization | 884 |
| 18 | OpenAlex | TrAdaBoost transfer boosting clinical prediction small target data | 86 |
| 19 | OpenAlex | adapted tree boosting transfer learning | 162,889 |
| 20 | OpenAlex | offset model gradient boosting prior model base margin update local data clinical | 1,362 |
| 21 | arXiv | clinical presence shift | 48 |
| 22 | arXiv | TrAdaBoost | 3 |
| 23 | OpenAlex | missing indicators prediction model development implementation measurement practice changes between settings | 169,391 |
| 24 | OpenAlex | domain adaptation intensive care eICU hospitals few labelled target samples fine-tuning | 145 |
| 25 | OpenAlex | transfer learning gradient boosting early warning score new hospital limited data | 3,914 |
| 26 | OpenAlex | updating only a subset of model components local data site-specific practice features clinical prediction | 34,562 |
| 27 | OpenAlex | stacking ensemble old and new gradient boosting machine transfer learning clinical prediction drift | 550 |
| 28 | WebSearch | model updating restricted to missingness indicators measurement frequency features new hospital prediction model residual | 10 links |
| 29 | WebSearch | "clinical presence" shift hospitals prediction model measurement process adaptation | 10 links |
| 30 | WebSearch | LightGBM init_score source model transfer learning new hospital residual boosting clinical prediction small local sample | 10 links |
| 31 | WebSearch | site-specific process model local relearning measurement process features stable disease model transport clinical prediction implementation | 10 links |

### Papers opened (24; 4 shared with P5)

| Paper | Year, venue | ID | Read | What it does | What it does NOT do (relative to SPRU) |
|---|---|---|---|---|---|
| Blessing and Curse of Measurement Indicator Variables | 2021, Crit Care Explor | doi:10.1097/cce.0000000000000453 | **full text** | Measurement-recency indicators carry site-specific practice. The model is trained with indicators, which are then **dropped** at prediction time, and this improves cross-site transfer. | It does not update with local labels and has no residual or booster. It removes process terms where SPRU re-learns them locally, so it takes the opposite approach. |
| Why do probabilistic clinical models fail to transport between sites | 2024, npj Digit Med | doi:10.1038/s41746-024-01037-4 | **full text** | Proposes relearning a site-specific **Process Model** at each site while keeping the **Disease Model** stable. Mentions local fine-tuning or updating as a "lighter" alternative. | Conceptual only, with no implementation or experiments. Its process model is a latent-variable inference model, not a booster with init_score set to the source logit over process features. |
| Transferability and interpretability of the sepsis prediction models in the ICU | 2022, BMC Med Inform Decis Mak | doi:10.1186/s12911-022-02090-3 | **full text** (methods, PMC9798724) | LightGBM is trained on MIMIC-III and then **fine-tuned from the MIMIC parameters on 453 local patients**. Local AUC rises from 0.82–0.86 to 0.94. | It uses **all features**, so it corresponds to SPRU's comparator "residual update on all features". It has no practice restriction, no site diagnosis, no comparison with physiology-only or random-subset restriction, and no sample-size curve. |
| A Transfer Learning Approach to Correct Temporal Performance Drift (TransferGBM) | 2022, JMIR Med Inform | doi:10.2196/38053 | abstract + full-text keyword check | A logistic stack of an old-data GBM and a new-data GBM, for AKI drift over time. | The shift is temporal, not across hospitals. It is a separate GBM on all features, not a residual from an init_score, and has no feature restriction. |
| Prediction across healthcare settings: ED disposition | 2021, npj Digit Med | doi:10.1038/s41746-021-00537-x | abstract | Compares ready-made, uniform, site-specific and locally recalibrated XGBoost models at 3 sites. Site-specific predictors include the number of lab tests ordered. | Recalibration is applied to the output and is not restricted by feature. |
| Stacking multiple prediction models to optimise performance in local settings | 2023, medRxiv | doi:10.1101/2023.06.16.23291489 | abstract | Stacked transfer learning needs about one tenth of the local sample needed to build a model from scratch (10–1000 cases). | Uses LASSO stacking with no process restriction. Not ICU. |
| Prediction of Survival Outcomes under Clinical Presence Shift | 2025, arXiv | arXiv:2508.05472 | abstract | Formalises "clinical presence shift" across hospitals. Uses joint modelling of observation timing and missingness for transportability. | Training-time joint RNN with no target-label updating. Single database (MIMIC-III). |
| DeepJoint: Robust Survival Modelling Under Clinical Presence Shift | 2022, arXiv | arXiv:2205.13481 | abstract | The same idea, tested on weekday vs weekend admissions. | No cross-hospital setting and no updating. |
| Biases in EHR data due to processes within the healthcare system (Agniel) | 2018, BMJ | doi:10.1136/bmj.k1479 | abstract | Lab order presence and timing predict survival, often better than the result values. | Shows that process features carry signal. No transport or updating. |
| Informative presence and observation in routine health data: methods review | 2020, JAMIA | doi:10.1093/jamia/ocaa242 | abstract | Reviews 36 methods. Missing indicators are the most common approach. | Covers no updating method restricted to process terms. |
| Imputation and missing indicators … development and deployment | 2023, Stat Methods Med Res | doi:10.1177/09622802231165001 | abstract | Missing indicators help but can be harmful. | **Assumes** the missingness mechanism is constant from development to deployment, which is exactly what SPRU drops. |
| Updating methods for AI-based clinical prediction models: scoping review | 2024, J Clin Epidemiol | doi:10.1016/j.jclinepi.2024.111636 | abstract | 78 articles. 92% update neural networks; ensemble-specific methods are 2.5%. | From the abstract, it reports no feature-restricted booster updating. |
| Adapted Tree Boosting for Transfer Learning | 2019, IEEE BigData (= arXiv:2002.11982) | doi:10.1109/bigdata47090.2019.9006028 | abstract | Revises a source GBDT for a target domain with few labels (fraud detection). | Not clinical, and does not restrict features. |
| TransBoost | 2022, AAAI | doi:10.1609/aaai.v36i11.21478 | abstract | Boosting-tree transfer with instance reweighting (credit). | No init_score anchoring and no feature restriction. |
| Cross-center Early Sepsis Recognition (SofaNet) for data-scarce hospitals | 2023, arXiv | arXiv:2302.05702 | abstract | Hidden-space alignment with an auxiliary SOFA task, on MIMIC-III and PhysioNet Challenge data. | Representation alignment, not residual boosting. |
| Early Prediction of Sepsis: Feature-Aligned Transfer Learning | 2025, arXiv | arXiv:2505.02889 | abstract | Selects common features and weights models. | No local residual update. |
| Meta-learning for rapid adaptation of sepsis models across ICUs | 2023, J AI Healthc Syst | doi:10.68159/m155506526 | abstract | Few-shot adaptation across ICUs, MAML-style. Cites differences in recording standards. | Needs multiple source ICUs and adapts all parameters. The journal's standing is uncertain. |
| Incremental domain adaptation-based ICU mortality prediction (AdaICU) | 2026, Digital Health | doi:10.1177/20552076261466371 | abstract | Adversarial UDA plus incremental learning within PhysioNet 2012. | Neural, mortality only, no feature restriction. |
| MMD for distribution and missingness shift | 2021, arXiv | arXiv:2111.10344 | abstract | Aligns the missingness mask with an MMD loss. | Unlabelled and applied at training time. |
| Adapting ML diagnostic models to new populations with a small amount of data | 2023, arXiv | arXiv:2308.03175 | abstract | Weighted ERM using 10% of target data (neuroimaging). | Instance weighting, not a residual. |
| MoDN: Modular Clinical Decision Support Networks | 2023, PLOS Digit Health | doi:10.1371/journal.pdig.0000108 | abstract | Neural modules, one per feature, that can be fine-tuned or composed across sites. | Updating is modular, but it is not motivated by measurement practice and does not use an offset. |
| Addressing the "coin flip model" and process-of-care variables in TREWS | 2022, medRxiv | doi:10.1101/2022.09.13.22279688 | abstract | Debates confounding by process-of-care variables. | Not about model updating. |
| Transportability … vasopressor initiation (three databases) | 2026, Front Med | doi:10.3389/fmed.2026.1993720 | abstract | Local logistic recalibration across 100 splits. | Recalibrates the output only, with no feature restriction. |
| PADS cross-ICU transfer | 2026, J Clin Med | doi:10.3390/jcm15186957 | abstract | Retraining from scratch vs from MIMIC weights. Discharge is driven by local organisation. | Uses full neural retraining with large local data. |

### Claim → closest prior work → exact difference

| P6 component | Closest prior work | Exact difference |
|---|---|---|
| Source-anchored residual boosting with few local labels (init_score = source logit) | doi:10.1186/s12911-022-02090-3: LightGBM continued from MIMIC-III on 453 local sepsis patients. Also doi:10.2196/38053 (TransferGBM), doi:10.1109/bigdata47090.2019.9006028 (adapted tree boosting), doi:10.1177/0962280215626466 (model extension/revision) | **Already done** for all features, including for ICU sepsis. SPRU's anchoring step alone is not new. |
| Restricting the update to measurement-process features (hours since last measurement, counts per 24 h) plus context | doi:10.1038/s41746-024-01037-4 proposes relearning a site-specific "Process Model" with a stable "Disease Model" (concept only). doi:10.1097/cce.0000000000000453 does the opposite: it drops indicators at deployment. arXiv:2508.05472 builds training-time joint models of clinical presence. | We found **no paper** that implements a labelled-target update confined to measurement-process features, and none that tests it against physiology-only or random-subset restricted updates of the same size. |
| A restriction motivated by an upstream diagnosis that the site component lives in measurement practice | The npj 2024 perspective (conceptual); doi:10.64898/2026.04.05.26350209 (process features go with a larger cross-database shift; known) | Neither links a design-identified site component to the choice of which features to update. |
| Comparators across 50–400 local patients (no update, local-only, pooled, full residual, restricted variants) | doi:10.1101/2023.06.16.23291489 (stacking, 10–1000 cases); doi:10.1038/s41746-021-00537-x (ready-made, pooled, site-specific, recalibrated) | Those studies compare global strategies. None includes feature-restricted residual variants or negative-control restrictions. |

### Verdict for P6: **partly done; the specific restriction appears novel**
- **Already done (with citations):**
  - Source-anchored boosting or fine-tuning of LightGBM/GBDT on a few hundred local ICU patients (doi:10.1186/s12911-022-02090-3).
  - The ingredients of SPRU's comparator set, in model-updating reviews.
  - The idea that site-specific practice should be modelled separately from stable disease relationships (doi:10.1038/s41746-024-01037-4, conceptual).
- **Not found:**
  - An implemented update confined to measurement-process and context features, on top of a fixed source logit.
  - Negative-control restrictions (physiology-only or random subsets of matched size).
  - Use of a design-based site diagnosis to choose the restriction.
- **Threats to novelty:**
  1. Reviewers may see SPRU as model revision restricted to a subset of predictors (the classic "selective re-estimation" of Su et al. 2016 and Steyerberg), carried over to boosting. The contribution has to rest on the *diagnosis-driven choice* of the subset and the negative controls, not on the mechanics.
  2. The Lasko et al. perspective (npj 2024) states the process/disease split explicitly. SPRU should be presented as a lightweight empirical instantiation of it.
  3. The CCE 2021 paper reaches the opposite practical recommendation: drop the indicators. SPRU should discuss why it updates them locally instead.

---

## Uncertain points
- doi:10.21203/rs.3.rs-11173088/v1 and doi:10.21203/rs.3.rs-9602675/v1 are 2026 Research Square preprints read from the abstract only. Whether the first has any unit-type analysis is UNVERIFIED.
- doi:10.1016/j.jclinepi.2024.111636 was read from the abstract only. A feature-restricted booster update might sit among its 78 included articles (UNVERIFIED).
- doi:10.68159/m155506526 is in a journal whose peer-review status we could not establish.
- arXiv:2311.04787 is the preprint of doi:10.1038/s41746-024-01037-4. It was seen in WebSearch results but not opened separately.
