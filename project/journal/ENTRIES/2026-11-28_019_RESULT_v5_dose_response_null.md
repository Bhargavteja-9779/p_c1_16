# 2026-11-28 — RESULT (exploration, val): the dose–response control does not separate site from shift size

Source: results/analysis/v5_explore.json, tables/v5_explore.md (scripts/analyze_v5.py, nboot 2000; 11 partitions, 44 within-hospital and 44 cross-hospital transfers).

The blind reviewer's main concern (D28) was that the site gap may only reflect a larger shift. plan_v5 tested this with a curve of gap vs shift size fitted on within-hospital partitions.

Result: H8 is not supported. The residual of cross-hospital gaps above the within-hospital line is −0.076 [−1.52, 0.03] on KL and +0.016 [−0.065, 0.059] on domain AUC; the isotonic fits are also null. H8b fails: the mean cross-hospital gap is 0.069, but the length-of-stay partition (≥ 48 h vs < 48 h) has a within-hospital gap of 0.197.

Two things limit this design, and both are visible in the data rather than inferred:
1. **No overlap in shift size.** Within-hospital KL is −0.02 to 8.4 and domain AUC 0.49–0.97; every cross-hospital pair has KL 20–23 and AUC ≥ 0.9993. Any "residual" is an extrapolation, which explains the CI of width 1.5 on the KL scale.
2. **LOS is not only a covariate shift.** Stays shorter than 48 h have a different time structure for the sepsis label (onset relative to admission, censoring). That gives a gap of 0.197 that no covariate-shift curve would predict. The within-hospital relationship between gap and S is weak (r = 0.18).

Honest reading: the reviewer's concern cannot be refuted with this control. The site gap (0.069) is larger than every within-hospital partition except LOS. But the hospitals are also much more different than any within-hospital partition, and this design cannot tell "site" apart from "large shift". The paper must say so.

The confirmation run (plan_v8) goes ahead as pre-registered, and analyze_v5.py is frozen at this commit.
