# HANDOFF — read this first

_Last updated: 2026-11-29 (STOPPED after cycle 5 — honest exit)_

## Where we are
- **STOPPED — honest exit (D49, journal 027). Read FINAL_REPORT.md first.** 5 cycles, 3 simulated review rounds (R1/R2/R3: 5/4/5 → 5/5/5 → 6/5/6), blind novelty 13 → 11 → 11 → 9; **reported 9/25**. G3 and G10 FAIL; all other gates pass (G1 JCR Q1 unverified).
- **To reopen (cycle 6):** only worthwhile with new data. After a human completes PhysioNet credentialing: obtain eICU-CRD (unit type for 200+ hospitals) and/or MIMIC-IV; write plan_v13 BEFORE touching the data (register on OSF); re-run the crossed design across many hospital pairs with a random-effects summary of D and a matched-shift-size test; then re-run the panel.
- Fresh container: `pip install -r requirements.txt`; data per README; `python3 scripts/prepare_data.py` (md5 0883ae5b…); `python3 scripts/prepare_v6.py`; set OMP_NUM_THREADS=2.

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
| G3 Novelty | **FAIL**: reported 9/25 (blind, cycle 5) | review/blind_score_cycle5.json |
| G4 Baselines | PASS (published protocol reproduced) | results/g4_reproduce.json |
| G5 Main result | PASS for H1 per-plan (both models); LightGBM fragile (study-wide, censoring); SPRU method claim FAIL | results/analysis/E6_confirm_test.json, v10/v11 |
| G6 Ablation | PASS-partial | tables/E6_confirm_test_transport.md |
| G7 Generalization | PASS with limitations (task/model dependent; 2 hospitals) | v3/v6/v11 confirm |
| G8 Leakage | PASS | results/leakage_check.json |
| G9 Reproducibility | PASS: E6, v6, v10, v11 byte-identical on fresh clone; retrains Δ 0.0 (LR with 2 threads) | results/repro_check.json, results/repro_thread_note.json |
| G10 Review | **FAIL**: rounds 1–3 not clean (round 3: R1 major, R2 major, R3 minor) | review/round_1.md, round_2.md, round_3.md |
| G11 Integrity | PASS: audit 0 unmatched (manuscript, supplement) | scripts/audit_numbers.py |

## Last decisions / failures
- D42 SPRU fails; D43 blind 11/25; D44 round 1 + global Holm + v10; D45–D46 cycle 4 (v11); D47 cycle 5 (v12); D48 repro thread note; D49 honest exit. Journal 023–027.
- What a human must do: PhysioNet credentialing for eICU-CRD/MIMIC-IV (replication across many hospitals is the only route to G3/G10), authorship, ethics statement, 2012 licence check, verification of every reference, public deposit of plans (OSF/Zenodo).
