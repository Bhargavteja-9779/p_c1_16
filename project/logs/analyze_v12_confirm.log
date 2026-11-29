# plan_v12 confirm (test, nboot 2000)

| test | estimate [95% CI] | p (boot) | p (Holm) | note |
|---|---|---|---|---|
| H19 | 0.0565 [0.0183, 0.0983] | 0.0200 | 0.0400 | LR, train+test double bootstrap (50 training resamples) |
| H20 | 0.0319 [0.0094, 0.0551] | 0.0060 | 0.0240 | spline-additive logistic model |
| H21 | 0.0709 [0.0403, 0.1009] | 0.0005 | 0.0025 | LR, per-hospital quantile-scaled features |
| H22_lgbm | 0.0312 [-0.0022, 0.0642] | 0.0680 | 0.0680 | sensitivity W − X at 5% alert rate, LightGBM; W 0.3518, X 0.3206 |
| H22_lr | -0.0584 [-0.1007, -0.0154] | 0.0100 | 0.0300 | sensitivity W − X at 5% alert rate, LR; W 0.2777, X 0.3361 |

Descriptive:

| quantity | estimate [95% CI] | W | X |
|---|---|---|---|
| ppv_lgbm | 0.0182 [0.0085, 0.0324] | 0.0997 | 0.0815 |
| alerts_per_100h_lgbm | -0.1798 [-0.7206, 0.3774] | 6.0954 | 6.2752 |
| interaction_lgbm | 0.0169 [-0.0060, 0.0412] | nan | nan |
| ppv_lr | 0.0268 [0.0148, 0.0424] | 0.0850 | 0.0582 |
| alerts_per_100h_lr | -5.4217 [-6.1568, -4.7135] | 5.6937 | 11.1154 |
| interaction_lr | 0.0458 [0.0043, 0.0861] | nan | nan |

H19 CI from training resampling only (no test resampling): [0.0316, 0.0934]
