# Round 3 — Reviewer 2 (Novelty and Related Work)

**Manuscript:** "Hospital change versus within-hospital population change in sepsis early-warning models: a crossed hospital × ICU-unit case study of two hospital systems on open PhysioNet data" (revised, Critical Care)

**Materials read:** paper/manuscript.md, paper/supplement.md, paper/response_to_reviewers.md, literature/claim_table_v2.md, literature/prior_art_P5_P6.md, literature/reported_results.md. I checked 18 DOIs and arXiv identifiers against Crossref and the arXiv API, read the Crossref abstract of the same-data preprint by Aaron et al., and ran targeted searches for missing related work.

**Overall score:** 5 / 10

**Recommendation:** Major revision

---

## Summary of my assessment

The revision is much more candid than earlier versions. It is now framed as a two-hospital case study. D is defined as a difference-in-differences contrast with its identifying conditions stated. The paper admits that both conditions fail (additivity fails for LR, and shift sizes are not comparable). The abstract leads with model dependence. The comparison with the same-data preprint [5] is now explicit. Futoma et al. [19] is correctly described as a partial three-cell layout, and the local-evaluation recommendation is presented as existing guidance. I welcome these changes.

**Novelty as the paper now stands.** I found no study that crosses hospital with ICU unit in a complete 2 × 2 layout and reports the W − X contrast. A search for PhysioNet 2019 MICU/SICU stratified transport analyses again returned nothing. The design contribution is therefore real but small:
- It is a contrast between two transported AUROCs in a 2 × 2 table, with two hospitals.
- By the authors' own analysis, it cannot be read as a hospital component (non-additivity for LR, and shift-size confounding: domain AUC ≥ 0.9993 across hospitals vs 0.49–0.97 within).
- The robust part of the empirical finding is model-class dependent. LR gives about 0.06, which halves to 0.03 with a spline-additive model and loses study-wide significance once training uncertainty is propagated. LightGBM gives about 0.03, and this does not survive study-wide correction or pre-onset censoring.
- There was no confirmed excess on the static task, which is the only task where a direct comparison with the closest prior work [5] is possible.

The secondary findings are, as the paper itself says, replications of known results: unlabelled fixes fail, label-free estimators fail without overlap, and pooling beats restricted updating.

The paper therefore makes a modest, honestly reported methodological observation in a narrow setting. My remaining concerns are about (i) whether the headline and clinical messages are proportionate to this, (ii) related work that is still missing even though it can easily be verified, and (iii) generalisability, which limits significance for a clinical journal.

---

## Concerns

### 1. [MAJOR] Headline conclusions are selective relative to the paper's own results

The Abstract Conclusions, the first Key message, the Principal findings and the Conclusions all say that a hospital change cost more than "ICU-unit, age-band and admission-route changes within a hospital". They also say that "good transfer between a hospital's own ICUs does not show that a model will transfer to another hospital" / "transfer within a hospital is not a proxy for transfer to another hospital".

Three problems with this:
- **The LOS split is left out of the conclusion.** The pre-specified within-hospital length-of-stay split cost *more* than the hospital change (0.198 vs 0.062). This appears in the abstract Results but not in any conclusion.
- **One of the listed controls is weak.** The age-band control is admitted to be weak: the within-hospital gap is 0.003–0.004.
- **The LightGBM version of the claim is not robust.** For LightGBM, the main contrast is not confirmed study-wide or pre-onset.

Read without these qualifications, the "not a proxy" message is stronger than the data allow. With two hospitals and non-additive effects, the data show that in this pair of hospitals, for LR, cross-unit transfer underestimated cross-hospital loss. The data also show that some within-hospital shifts (LOS) cost more than the hospital change. The two observations together say that the size of within-hospital transfer loss depends on which partition is chosen, and that it does not predict cross-hospital loss in either direction. That is a different message from "hospital change costs more".

*What would resolve this:* Rewrite the Abstract Conclusions, the first Key message, the first sentence of Principal findings and the Conclusions so that:
- (a) the LOS result is stated alongside the unit, age and route controls;
- (b) the age-band control is either dropped from the list or flagged as uninformative;
- (c) the claim is limited to LR and the hourly label, with LightGBM described as not robust;
- (d) the clinical message is reframed as "within-hospital transfer results, whichever partition is used, did not predict cross-hospital loss in either direction". This is better supported, and it is a more useful point for clinicians.

No new experiments are needed.

### 2. [MAJOR] Related work that is directly relevant, and easy to verify, is still missing

In round 2 the authors declined to add several references because "full metadata could not be verified". I verified the following via Crossref or arXiv in a few minutes. Several of them bear directly on the paper's central question.

- **Lyons PG et al.** Factors associated with variability in the performance of a proprietary sepsis prediction model across 9 networked hospitals in the US. *JAMA Intern Med* 2023. doi:10.1001/jamainternmed.2022.7182.
  - This is the closest clinical evidence on *hospital-level* heterogeneity of a sepsis early-warning model within one health system, using one record system and one vendor model. It is the natural real-world complement to the "hospital vs population" question. It is a significant omission.
- **Kamran F et al.** Evaluation of sepsis prediction models before onset of treatment. *NEJM AI* 2024. doi:10.1056/AIoa2300032.
  - It shows that including hours after clinical recognition inflates the apparent performance of sepsis models. This is directly relevant because the primary endpoint includes post-onset hours, and LightGBM's excess disappears when those hours are removed. It should be cited in the Outcome section and in the Limitations.
- **Ding R, et al.** Cross-hospital sepsis early detection via semi-supervised optimal transport with self-paced ensemble. arXiv:2106.10352 (2021).
  - This is a PhysioNet 2019 cross-hospital (A/B) transfer study on the same data. It is presumably the "Ding 2021" the authors flagged. Together with SofaNet (arXiv:2302.05702, cross-centre sepsis recognition on PhysioNet data, already listed in the authors' own prior-art file), it should appear where the paper reviews same-data cross-hospital work. At present [5] is presented as if it were the only such study.
- **Nestor B et al.** Feature robustness in non-stationary health records. MLHC 2019 / arXiv:1908.00690. This is a record-system change within one hospital, with concept aggregation to restore robustness. It is relevant to the "matched-magnitude within-hospital shift" proposal ([22] Gong is cited for the same point) and to the unlabelled-fix results. It is already listed in literature/claim_table_v2.md.
- **Song X et al.** Cross-site transportability of an explainable AI model for AKI prediction. *Nat Commun* 2020. doi:10.1038/s41467-020-19551-w. This is a multi-site transportability study that attributes transport loss to site-specific feature distributions.
- **Finlayson SG et al.** The clinician and dataset shift in AI. *NEJM* 2021. This is the standard clinical framing of dataset shift sources, including changes in practice and record systems.
- **Sperrin M et al.** Targeted validation. *Diagn Progn Res* 2022. doi:10.1186/s41512-022-00136-8. **Van Calster B et al.** There is no such thing as a validated prediction model. *BMC Med* 2023. doi:10.1186/s12916-023-02779-w. Either one is the right citation for "local evaluation is standard guidance". At present that statement rests on a calibration paper [25] and one external validation [1].
- **Fleuren LM et al.** Machine learning for the prediction of sepsis: systematic review and meta-analysis. *Intensive Care Med* 2020. doi:10.1007/s00134-019-05872-y. This is the standard sepsis-ML evidence summary, and it notes the predominance of retrospective, single-database validation.

*What would resolve this:* Add the references above, or a justified subset that must include Lyons 2023, Kamran 2024 and the same-data cross-hospital sepsis works. Integrate them where they change the argument:
- Lyons in the Background and Discussion, as real-world hospital heterogeneity within one system;
- Kamran in the Outcome section and Limitations;
- Ding and SofaNet in the Background as prior same-data cross-hospital work;
- Sperrin and Van Calster in Clinical implications.

### 3. [MAJOR] Significance and generalisability: two hospitals, one primary task, fragile effect

Judged as a case study, the paper is internally honest. Its significance for a clinical readership, however, rests on a single hospital pair. Between-hospital variance cannot be estimated, and with only two hospitals "hospital" is confounded with everything that differs between BIDMC and Emory, including data extraction by the challenge organisers. The authors themselves say that the decisive test needs a within-hospital shift of matched magnitude, or many hospitals with unit labels. eICU-CRD offers exactly the latter: more than 200 hospitals, unit type recorded per stay, and many hospitals with both medical and surgical ICUs. It would allow:
- D to be estimated with its between-hospital distribution;
- additivity to be tested across many 2 × 2 tables;
- D to be examined against domain-classifier shift size across many hospital pairs, so that hospital pairs with modest shift could serve as a natural matched-magnitude comparison.

I understand that credentialing requires a named human, and that the authors have chosen the case-study framing instead. Without that replication, however, the contribution is a proof-of-concept contrast whose main estimate is model-dependent and partly non-robust. In my view that fits a methods or data-science venue better than *Critical Care*.

*What would resolve this:* Preferably, a replication of the primary contrast (with interaction and domain-AUC reporting) in eICU-CRD, using hospitals that have both MICU and SICU stays, or in MIMIC-IV care units paired with eICU hospitals. If that is not feasible in this revision:
- (a) state explicitly in the Discussion what generalisable knowledge a single 2 × 2 case contributes, namely a design template plus one worked example, and no estimate of a "hospital effect";
- (b) give the design's data requirements, so that others can apply it;
- (c) let the editor judge venue fit on that basis.

### 4. [MINOR] Characterisation of Aaron et al. [5]: fair, but incomplete and needs one novelty check

The new Comparison paragraph is fair, and the Supplement (S1, the static re-implementation) handles the preprint transparently. Three points:
- **(a) The values can be verified, and should be quoted.** The response says the preprint's values could not be verified. They appear in the preprint's public abstract (Crossref record for doi:10.20944/preprints202610.1449.v1):
  - hospital identification from observation indicators, AUROC 0.998;
  - external calibration slopes 0.431 (A→B) and 0.700 (B→A);
  - indicator ablation changing external AUROC by < 0.01;
  - B→A drop from 0.702 to 0.636.

  Quote them, so that readers can see the replication is quantitative, not just qualitative.
- **(b) Possible overlap with the novelty claim.** The preprint reports "subgroup performance". The authors must check its full text for any MICU/SICU or unit-type subgroup analysis. If one exists, the novelty statement ("no study has crossed hospital with ICU unit in a complete factorial") still holds, but the unit-subgroup transport result must be acknowledged.
- **(c) The static-task result should be stated where [5] is discussed.** On the static 12-hour task, which is the preprint's own protocol, the paper found **no confirmed excess** (0 of 4 tests). This is the one place where the new contrast can be laid directly over the closest prior work, and it is null. The Comparison with prior work paragraph should say so, not only the Results.

*What would resolve this:* Quote the abstract values with citation, check and report the preprint's subgroup analyses, and add one sentence on the null static-task contrast to the Comparison paragraph.

### 5. [MINOR] Preprints with peer-reviewed versions

Several arXiv references appear to have peer-reviewed versions:
- Zhang et al. [14], ICML 2023;
- Feng et al. [15], NeurIPS 2024;
- Garg et al. [32], ICLR 2022;
- Zhou et al. [43];
- Rockenschaub et al. [42].

The response defers this to the human authors. Correct proceedings citations are expected for a journal submission, and they also strengthen the "established methods need overlap" argument.

*What would resolve this:* Replace with proceedings citations where they exist, and check [5], [20] and [31] for published versions immediately before submission.

### 6. [MINOR] "Design" novelty versus "method" novelty

The paper sensibly no longer claims a validated method, and no simulation was done (round-2 R2.2b). The Background, however, still says that case-mix methods "fail" without overlap and presents the crossed design as "another route". Because additivity fails here and shift sizes differ, the design did not in fact separate the components in this application. The paper says this in "What D can and cannot show", but the Background sets up a stronger expectation.

*What would resolve this:* In the last paragraph of the Background, state up front that the design gives an interpretable hospital component only under additivity and comparable shift size, and that both conditions are tested and found not to hold here. Alternatively, add a small simulation showing when D recovers a known hospital component. That would turn the design into a reusable methodological contribution.

### 7. [MINOR] Novelty-relevant prior work on within- vs between-site shift is under-described

[20] (You et al.) is cited only as reporting within- and between-hospital shifts "side by side". [21] (Eickelberg et al.) compared transport within one system (tertiary vs community ICUs) with transport to MIMIC, and attributed the difference informally to case mix. That is the most similar empirical question to this paper's, and one sentence on how its conclusion compares with the present findings would help readers. Rockenschaub et al. [7] note that unit mix differs across databases and confounds validation. This is a direct motivation for crossing unit with site, but it is cited only for performance drops.

*What would resolve this:* Expand the description of [7], [20] and [21] by one clause each, to show what they found about within- versus between-site loss and how it relates to the present contrast.

### 8. [MINOR] Reference accuracy and housekeeping

All 18 identifiers I sampled resolve to the cited works, with matching authors, titles, venues and years: [3], [4], [5], [6], [12], [13], [14], [19], [20], [21], [22], [23], [30], [31], [33], [41] and others. Small issues:
- [27] Agniel BMJ 2018 lacks a volume (361).
- [5] should give the server as "Preprints.org (Preprints 2026, 2026101449)", or follow the journal's preprint style.
- The Background statement that the proprietary model showed "lower discrimination than reported by its developer" [1] is accurate. Lyons 2023 (concern 2) would strengthen it.
- The response letter (R1 round 2, item 11) says that study-wide Holm was recomputed "with the two-sided p-values". The manuscript (Statistical analysis) and Supplement S1 item 6 say one-sided. Reconcile these.

*What would resolve this:* Correct the metadata and the inconsistency in the response letter.

---

## Assessment of proportionality (summary)

- **Abstract Results:** proportionate. They state the model dependence, the spline halving, the loss of study-wide significance, the LOS result and the shift-size confounding.
- **Abstract Conclusions, Key message 1 and Conclusions:** still somewhat overstated (concern 1).
- **Clinical implications:** appropriately modest about local evaluation. The "not a proxy" message needs the reframing in concern 1.
- **Novelty statement ("to our knowledge, no study has crossed hospital with ICU unit in a complete factorial"):** supported by my searches, subject to the check in 4(b).

## Verified sources (sample)

- Crossref: 10.20944/preprints202610.1449.v1 (Aaron et al., including abstract), 10.1038/s41746-026-02364-4, 10.1186/s13054-026-06034-5, 10.1287/opre.2023.0217, 10.1093/rssdat/udag001, 10.64898/2026.04.05.26350209, 10.1186/s13054-025-05553-x, 10.1016/j.eclinm.2023.102124, 10.1097/cce.0000000000000453, 10.1093/jamia/ocad174, 10.1002/sim.9817, 10.1145/3097983.3098064
- arXiv: 2609.30781, 2609.33279, 2210.10769, 2507.22776
- Suggested additions verified via Crossref: 10.1001/jamainternmed.2022.7182, 10.1056/aioa2300032, 10.1038/s41467-020-19551-w, 10.1186/s41512-022-00136-8, 10.1186/s12916-023-02779-w, 10.1007/s00134-019-05872-y; arXiv 2106.10352 (via web search)
