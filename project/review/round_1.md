# Review round 1 — merged concerns and triage (2026-11-29)

Panel (fresh context each): R1 methods/statistics 5/10 major revision (review/round_1_R1.md); R2 novelty/related work 4/10
major revision (review/round_1_R2.md); R3 clarity/reproducibility/fit 5/10 major revision (review/round_1_R3.md).
Blind novelty re-score 11/25 (review/blind_score_cycle3.json) vs lead self-score 15/25 (review/self_score_cycle3.json),
written before the blind score: difference 4 > 3, so the LOWER score (11) is the reported score. **G10 not met (round 1 not clean).**

Triage categories: (a) writing/claim fix; (b) needs evidence → new plan version; (c) rebuttal; (h) needs a human (data access, authorship, ethics).

| # | Concern (MAJOR) | Category | Action |
|---|---|---|---|
| R1-1 / R2-1 / blind | D cannot separate "hospital" from "bigger shift"; H8 control cannot fix it; KL ceiling at ~27.6 (clipping); 44 site points are 2 hospitals; H8b P = (10/11)^11 artefact | a + h | Reframe D everywhere as "excess loss of a hospital change over the within-hospital population changes available"; drop "attributable to the site"; disclose KL ceiling, non-independence and H8b artefact; matched-shift test needs a multi-hospital credentialed database (human) |
| R1-2 | Encoding repairs applied only to LightGBM; LR result rests on unrepaired features | b | plan_v11 E15: LR with fixes=harm (H17) |
| R1-3 | Uncertainty understated: training variance not resampled; LR seeds identical; between-hospital variance not estimable | a | State explicitly; LR "five seeds" claim corrected (deterministic); two-hospital limitation in abstract |
| R1-4 | LightGBM primary result fragile (global Holm fails; H6 fails) yet presented as confirmed; global Holm used two-sided p | a | global_holm.py revised (one-sided, D44); abstract/contributions/7.1 rewritten so the LightGBM result is "per-plan confirmed, not robust to study-wide correction or label censoring (H15)" |
| R1-5 | Equal tuning budget nominal: optimum at grid boundary | b | plan_v11 E16: widened equal grids (H18) |
| R2-2 | Missing prior work on pooled training / updating (Wiens 2014; Yang 2022; Moor 2023; Janssen 2008) | a | Cite (DOIs verified via Crossref), present pooled result as replication |
| R2-3 | Ref [4] is temporal, not cross-hospital; "15 papers" overgeneralised; Singh 2022, Austin 2016 missing | a | Fix |
| R2-4 | Reference list incomplete | a | Complete from Crossref metadata (scripted) |
| R2-5 / blind | Breadth narrow (two hospitals, one task) | a + h | State in abstract; replication on eICU/MIMIC-IV/HiRID needs credentialed access (human) |
| R3-1 / R3-13 | CS-style structure; internal IDs; too long | a | Remove Section 2.5, self/blind scores, internal IDs from main text; move process narrative to supplement (partial in this round) |
| R3-2 | Abstract > 350 words | a | Rewrite ≤ 350 |
| R3-3 | No figures / flow diagram / Table 1 | a | Forest plot of D and design schematic generated from result files; flow counts and Table 1 from processed data |
| R3-4 / R1-11 | Post-onset hours in hour-level AUROC | b | plan_v10 H15 (done): censored D LightGBM 0.0187 [−0.0053, 0.0421] NOT confirmed; LR 0.0593 confirmed |
| R3-5 | Site M is very likely the same institution as A (BIDMC, earlier era) | a | Reframe A–M as temporal/extraction shift; B–M and A–B as cross-institution pairs; overlap of patients cannot be excluded (limitation) |
| R3-6 | Stale statements | a | Consistency pass |
| R3-7 | Ethics/licence/authorship/AI-use incomplete | a + h | AI-use paragraph drafted; ethics/authorship need humans |
| R3-8 / R2-9 | No calibration / alert burden | b | plan_v10 H16 (done) + descriptive calibration/alerts |
