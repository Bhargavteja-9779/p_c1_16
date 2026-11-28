# plan_v5 dose-response — confirm

| test | residual [95% CI] | p (boot) |
|---|---|---|
| H8_kl_ols | -0.152 [-1.621, -0.051] | 0.0060 |
| H8sens_auc_ols | 0.003 [-0.076, 0.049] | 0.7380 |
| H8sens_kl_iso | -0.036 [-0.139, 0.048] | 0.7080 |
| H8sens_auc_iso | 0.008 [-0.039, 0.049] | 0.5030 |

H8b: mean site gap 0.062 vs largest within-partition mean gap 0.198 (los); holds=False; partition-bootstrap P = 0.348

Shift-size ranges: {"within": {"kl": [-0.019563074878623188, 8.397192718317736], "auc": [0.48884874083978425, 0.9677916009393881]}, "site": {"kl": [19.957609864122126, 22.815826740572287], "auc": [0.9993494630067321, 0.9999647749449222]}}
Within-hospital corr(gap, S): {"kl": 0.2862589830167628, "auc": 0.24582073520196657}

| partition | within mean gap | site mean gap |
|---|---|---|
| age | 0.004 | 0.062 |
| age50 | 0.010 | 0.078 |
| age75 | 0.015 | 0.059 |
| los | 0.198 | 0.056 |
| rand1 | -0.006 | 0.059 |
| rand2 | 0.005 | 0.065 |
| rand3 | 0.003 | 0.063 |
| route | 0.026 | 0.050 |
| route6 | 0.025 | 0.058 |
| sex | -0.004 | 0.060 |
| unit | 0.045 | 0.071 |
