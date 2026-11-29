# 2026-11-29 — REVIEW round 1, a blind score of 11/25, and two results that weaken the LightGBM headline

**What the reviewers said.** Three fresh-context reviewers all asked for a major revision (R1 5/10, R2 4/10, R3 5/10). The blind novelty assessor gave 11/25. Our own score, written down before we saw theirs, was 15. The gap is 4 points, so by our rule the lower score stands.

Their shared core objection is one we have carried since cycle 2: the hospital change is a much bigger shift than any within-hospital change we can build. The dose–response control did not settle it, and the confirmation made that worse. R1 found two more problems with that control:
- the KL measure saturates near 27.6 because of probability clipping;
- the H8b "p = 0.3485" is simply (10/11)^11, the chance that the length-of-stay partition drops out of a bootstrap resample.

R1 also pointed out that LR gives identical predictions for every seed. Our "five fresh seeds" therefore means nothing for LR.

**Two results that cut against us (plan_v10, written before running; frozen script 09a040d).**
1. The reviewers noted that hour-level AUROC mixes hours before sepsis onset with hours after it. We kept only each septic patient's first 6 positive hours (the pre-onset window).
   - LightGBM: D fell to 0.0187 [−0.0053, 0.0421] and is **not confirmed** (Holm 0.248).
   - LR: D held at 0.0593 (Holm 0.003).
2. A study-wide Holm correction, revised after R1 to use one-sided p-values in the pre-registered direction, does not keep H1 for LightGBM (0.180). It does keep H1 for LR (0.0083) and the age and route controls.

**What survives, and how it should be stated.** For LR, the site excess is robust across:
- the per-plan correction and the study-wide correction;
- label censoring;
- the age and route controls;
- the hypotension task.

For LightGBM, the AUROC excess on the hourly sepsis task is fragile. Its clinically readable form is stronger, though: at a threshold fixed in the source unit (80% sensitivity), a model from the other hospital caught 6.7 points fewer septic hours than one from the other unit of the same hospital (Holm 0.002).

For LR the picture flips. Sensitivity did not differ (0.0062). But models from the other hospital produced 15 more alerts per 100 patient-hours, and their calibration was worse (calibration-in-the-large +0.0133; Brier +0.0051).

**Next (cycle 4, plan_v11, written before any job).** Two of R1's major concerns can be answered with data:
- LR with the encoding repairs;
- widened, equal-size tuning grids (the selected values sat at the grid edge).

Everything else in the review is a writing fix, or needs a human to obtain credentialed multi-hospital data.
