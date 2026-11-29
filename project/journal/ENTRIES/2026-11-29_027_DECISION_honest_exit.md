# 2026-11-29 — DECISION: honest exit after review round 3

Round 3 of the simulated panel scored R1 6/10 (major, narrow), R2 5/10 (major) and R3 6/10 (minor). The blind novelty score fell to 9/25 (self 12). Across five cycles the blind score went 13 → 11 → 11 → 9. The more precisely we stated what the evidence shows, the lower the score became. That is the correct direction for an honest score, not a failure of presentation.

R1 found a real error in the estimand section we had added in round 2. D = AUROC(W) − AUROC(X) does not involve the hospital × unit interaction, so it is not a difference-in-differences, and additivity is not needed to read it. We corrected this in the final text-only revision. R1 also showed that the training-bootstrap analysis could never have passed study-wide correction, because 50 replicates set a p-value floor. We report its verdict as indeterminate.

Why we stop here, before MAX_CYCLES:
- Every remaining major concern is either a wording fix (done) or needs data from many hospitals (eICU-CRD or MIMIC-IV, which require credentialing by a human).
- More analyses on the same two hospitals reuse one test split, and the reviewers now rightly count that against the study.

FINAL_REPORT.md lists what passed, what failed, the reported score (9/25) and what a human must do next.
