# Cohort descriptives (scripts/descriptives.py; PhysioNet 2019, task T1)

## Flow

| hospital | stays | ICU unit known (analysed) | unit unknown (excluded) | of which septic |
|---|---|---|---|---|
| A | 20336 | 10814 | 9522 | 992 |
| B | 20000 | 13905 | 6095 | 324 |

## Characteristics by cell (all splits)

| cell | patients train/val/test | septic train/val/test | age median [IQR] | female % | hours of data, median | septic % |
|---|---|---|---|---|---|---|
| A_MICU | 3218/1070/1056 | 349/112/115 | 62 [48, 75] | 49.5 | 39 | 10.8 |
| A_SICU | 3276/1106/1088 | 129/45/48 | 67 [58, 76] | 33.7 | 37 | 4.1 |
| B_MICU | 4101/1422/1400 | 222/93/75 | 63 [50, 74] | 46.8 | 38 | 5.6 |
| B_SICU | 4240/1358/1384 | 266/77/85 | 63 [52, 72] | 40.3 | 39 | 6.1 |

## Hourly missingness (% of hours with no value), by cell

| cell | Lactate | WBC | Creatinine | MAP | Temp | HR |
|---|---|---|---|---|---|---|
| A_MICU | 97.7 | 93.5 | 93.3 | 14.6 | 73.6 | 9.7 |
| A_SICU | 95.5 | 91.7 | 93.4 | 4.4 | 49.7 | 3.6 |
| B_MICU | 99.2 | 94.9 | 94.3 | 13.1 | 73.6 | 9.3 |
| B_SICU | 96.0 | 94.0 | 94.1 | 10.4 | 50.9 | 9.0 |

## Hour-level AUPRC on test (E6, mean over seeds), by source role

| model | target | local | W (other unit, same hospital) | X (same unit, other hospital) |
|---|---|---|---|---|
| lgbm | A_MICU | 0.1263 | 0.0954 | 0.0716 |
| lgbm | A_SICU | 0.0976 | 0.0806 | 0.0669 |
| lgbm | B_MICU | 0.0618 | 0.0644 | 0.0568 |
| lgbm | B_SICU | 0.1119 | 0.0884 | 0.0596 |
| lgbm | mean | 0.0994 | 0.0822 | 0.0637 |
| lr | A_MICU | 0.1327 | 0.1099 | 0.0699 |
| lr | A_SICU | 0.0835 | 0.0570 | 0.0497 |
| lr | B_MICU | 0.0511 | 0.0403 | 0.0326 |
| lr | B_SICU | 0.0740 | 0.0758 | 0.0628 |
| lr | mean | 0.0853 | 0.0708 | 0.0538 |
