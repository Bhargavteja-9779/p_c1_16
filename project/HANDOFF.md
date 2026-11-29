# HANDOFF — read this first

_Last updated: 2026-11-29 (cycle 4 → 5, session 6)_

## Where we are
- **Cycle 4 complete; cycle 5 starting.** MAX_CYCLES 12. Branch `claude/great-hopper-ge5xdc`. Nothing running except (possibly) `scripts/repro_check.sh` (log: logs/repro_check.log).
- **User goal:** "make it more novel and improved, don't stop until 25/25" — interpreted within the rules (D31): the score is whatever the blind reviewer gives. **Reported novelty: 11/25** (cycle 3 blind 11 vs self 15 → lower; cycle 4 blind 11 vs self 12). G3 needs ≥ 20.
- **Review rounds:** round 1 (R1 5, R2 4, R3 5; all major) → revision; round 2 (R1 5, R2 5, R3 5; all major). G10 needs two clean rounds. Triage: review/round_1.md, review/round_2.md; response letter paper/response_to_reviewers.md (round 1).
- **NEXT ACTION (cycle 5):**
  1. plan_v12 (write BEFORE running): H19 LR training-patient bootstrap; H20 spline-additive LR; H21 LR with per-hospital quantile scaling; H22 fixed-alert-rate operating point; descriptive hospital × unit interaction. Explore on val → freeze → confirm on test.
  2. Manuscript round-2 revision (review/round_2.md "Action" column): credit preprint [4]; restate claims (not "any within-hospital change"); label v3–v11 as specified after unblinding; TRIPOD+AI checklist; drop 80%-sensitivity claim from abstract; key-messages box.
  3. repro_check.sh: remove `|| true`, add v11; re-run; commit results/repro_check.json.
  4. Round 3 panel + blind score. If still major revision → FINAL_REPORT.md (honest exit draft exists below as the plan) — the blocking items need humans (credentialed multi-hospital data; authorship/ethics).
- Fresh container: `pip install -r requirements.txt`; data per README (2019 download repeat until bad=0; 2012 sets a–c); `python3 scripts/prepare_data.py` (md5 0883ae5b…); `python3 scripts/prepare_v6.py`.

## Confirmed results (test split) — all numbers in tables/ and results/analysis/
- Primary H1 (hourly sepsis, D = AUROC(W) − AUROC(X)): LightGBM 0.026 [0.005, 0.049] (Holm 0.018; study-wide one-sided Holm 0.180 — fails); LR 0.063 [0.031, 0.098] (Holm 0.0015; study-wide 0.0090).
- Controls H4 (age, route) 4/4 confirmed; H6 LR yes, LightGBM no; H5 mechanism no; H7 static task 0/4; H8 dose–response not supported; H9 hypotension LR yes, LightGBM no; SPRU H12 worse than baselines (both tasks).
- Cycle 4: H15 censored label — LightGBM 0.0187 (not confirmed), LR 0.0593 (confirmed); H16 sensitivity at source 80% threshold — LightGBM 0.0668 (confirmed), LR no; H17 LR + encoding repairs 0.0626 (confirmed); H18 widened grids LightGBM 0.0373, LR 0.0440 (confirmed; LR fails study-wide).
- Study-wide Holm (m = 36): tables/global_holm.md.

## Compute
- Global 10.58 h of 120 h; per cycle: c1 1.21 h, c2 2.27 h, c3 6.72 h, c4 0.38 h (state/budget.json). 4 CPU cores, no GPU.

## Gate status
| Gate | Status | Evidence |
|---|---|---|
| G1 Journal | PASS on ≤72 d + publisher; JCR Q1 UNVERIFIED | journal_selection/selected_journal.md |
| G2 Prior art | PASS (count): 166 queries, 87 papers; refs rebuilt from Crossref (52) | state/novelty_ledger.json, literature/ |
| G3 Novelty | **FAIL**: reported 11/25 (blind) | review/blind_score_cycle4.json |
| G4 Baselines | PASS (published protocol reproduced) | results/g4_reproduce.json |
| G5 Main result | PASS for H1 per-plan (both models); LightGBM fragile (study-wide, censoring); SPRU method claim FAIL | results/analysis/E6_confirm_test.json, v10/v11 |
| G6 Ablation | PASS-partial | tables/E6_confirm_test_transport.md |
| G7 Generalization | PASS with limitations (task/model dependent; 2 hospitals) | v3/v6/v11 confirm |
| G8 Leakage | PASS | results/leakage_check.json |
| G9 Reproducibility | PASS for E6 (byte-identical, Δpred 0.0); extended check (v6, v10) running/pending | results/repro_check.json |
| G10 Review | **FAIL**: rounds 1–2 all major revision | review/round_1.md, round_2.md |
| G11 Integrity | PASS: audit 0 unmatched (manuscript, supplement) | scripts/audit_numbers.py |

## Last decisions / failures
- D42 SPRU fails; D43 blind 11/25; D44 round 1 + global Holm revised + v10; D45 cycle 4 opened; D46 v11 confirmed. Journal 023–025.
- What a human must do: PhysioNet credentialing for eICU-CRD/MIMIC-IV (replication across many hospitals is the only route to G3/G10), authorship, ethics statement, 2012 licence check, verification of every reference, public deposit of plans (OSF/Zenodo).
