# plan_v12 explore (val, nboot 500)

| test | estimate [95% CI] | p (boot) | p (Holm) | note |
|---|---|---|---|---|
| H19 | 0.0562 [-0.0008, 0.0933] | 0.1000 | 0.1000 | LR, train+test double bootstrap (20 training resamples) |
| H20 | 0.0279 [0.0065, 0.0497] | 0.0160 | 0.0480 | spline-additive logistic model |
| H21 | 0.0622 [0.0351, 0.0887] | 0.0020 | 0.0100 | LR, per-hospital quantile-scaled features |
| H22_lgbm | 0.0561 [0.0166, 0.1008] | 0.0040 | 0.0160 | sensitivity W − X at 5% alert rate, LightGBM; W 0.3619, X 0.3059 |
| H22_lr | -0.0563 [-0.1023, -0.0083] | 0.0320 | 0.0640 | sensitivity W − X at 5% alert rate, LR; W 0.2779, X 0.3342 |

Descriptive:

| quantity | estimate [95% CI] | W | X |
|---|---|---|---|
| ppv_lgbm | 0.0319 [0.0189, 0.0479] | 0.1073 | 0.0754 |
| alerts_per_100h_lgbm | -1.1005 [-1.7481, -0.3577] | 6.8307 | 7.9312 |
| interaction_lgbm | 0.0153 [-0.0082, 0.0393] | nan | nan |
| ppv_lr | 0.0383 [0.0206, 0.0565] | 0.0898 | 0.0515 |
| alerts_per_100h_lr | -6.7220 [-7.5838, -5.9679] | 6.4688 | 13.1909 |
| interaction_lr | 0.0553 [0.0065, 0.0978] | nan | nan |

H19 CI from training resampling only (no test resampling): [0.0062, 0.0875]
