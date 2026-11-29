# 2026-11-29 — RESULT (cycle 5, plan_v12, test): the LR excess is not a modelling artefact, but the operating-point story flips with the threshold

Plan written before any job; analyze_v12.py frozen at dcfba12 after the validation run. Test, nboot 2000. Files: tables/v12_confirm.md, results/analysis/v12_confirm.json.

**Answers to round-2 R1/R2 (is the LR excess an artefact of LR?).**
- **H19:** with 50 refits on resampled training patients, plus test-patient resampling, the LR D is 0.0565 [0.0183, 0.0983] (Holm 0.040). Confirmed. In validation, with only 20 refits, the CI touched 0, so training variability does widen the interval.
- **H20:** an additive spline logistic model (flexible per-feature shapes, no interactions) gives D = 0.0319 [0.0094, 0.0551] (Holm 0.024). Confirmed. The estimate is about half the plain-LR value and close to LightGBM's.
- **H21:** LR on per-hospital quantile-scaled features gives D = 0.0709 [0.0403, 0.1009] (Holm 0.0025). Confirmed. Rescaling features within each hospital does not remove the excess.
- **Descriptive interaction (XX − X − W + local):** LR 0.0458 [0.0043, 0.0861]; LightGBM 0.0169 [−0.0060, 0.0412]. For LR, hospital and unit effects are not additive, which is what R1 and R2 suspected.

**Operating point (H22, 5% alert rate fixed in the source cell, label-free threshold).**
- LightGBM: sensitivity W − X is 0.0312 [−0.0022, 0.0642], Holm 0.068. Not confirmed. PPV is lower for other-hospital sources (−0.0182 W − X sign: W 0.0997 vs X 0.0815).
- LR: sensitivity is *higher* for other-hospital sources (−0.0584, wrong direction). Those models fire about twice as many alerts in the target unit (11.1 vs 5.7 per 100 patient-hours), and their PPV is lower (0.0582 vs 0.0850).

The clinically readable cost of a hospital change therefore depends on the threshold rule:
- at a source-fixed sensitivity, LightGBM loses sensitivity (H16);
- at a source-fixed alert rate, the loss shows up as alert inflation for LR and as lower PPV for both models.

The 80%-sensitivity claim is dropped from the abstract.
