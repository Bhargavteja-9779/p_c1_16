# 2026-11-29 — FAILURE (confirmation, test, seeds 100–104): SPRU is not a useful method; the exploration's mechanism hints do not replicate

Frozen analysis scripts/analyze_v7.py (frozen at 5d62ba2, unchanged), `--phase confirm --nboot 2000`, best baselines fixed in exploration (results/analysis/v7_best_baseline.json: T1 pooled, T2 source). Files: tables/v7_confirm.md, results/analysis/v7_confirm.json, logs/analyze_v7_confirm.log. 210 jobs (T1 60, T2 150), all done.

**Primary H12 (SPRU vs best baseline, n = 100, X transfers)**
- T1 sepsis: SPRU − pooled = −0.0122 [−0.0234, −0.0010], Holm p 0.036. SPRU is significantly **worse** than pooled retraining.
- T2 hypotension: SPRU − source = −0.0065 [−0.0078, −0.0051], Holm p 0.001. SPRU is significantly **worse** than not updating at all.

**Secondary**
- H13 T1 (practice restriction vs physiology / random subset): +0.0055 [−0.0025, 0.0140] (Holm 0.483) and +0.0026 [−0.0031, 0.0083] (Holm 0.770). The exploration signal for H13-phys (+0.0132, Holm 0.032) **did not replicate**.
- H13 T2: −0.0004 (Holm 0.770); −0.0014 [−0.0025, −0.0002] (Holm 0.080).
- H14 (gain on X − gain on W): T1 +0.0064 [−0.0018, 0.0145], not significant; T2 +0.0009 [0.0000, 0.0018] (p 0.043, descriptive, negligible size).

**Descriptive pattern (tables/v7_confirm.md).** On T1, pooled retraining was at or above every residual method at every n and transfer type. On X transfers, SPRU only exceeded the unchanged source model at n ≥ 200 (0.7633 and 0.7724 vs 0.7628). On T2, no updating method beat the source model at n ≤ 200 for X transfers.

**What this means.** The method claim (G5 for a method) fails cleanly and is dropped from the contribution list. SPRU stays in the paper as a pre-registered negative result. It is consistent with the factorial findings: where transport loss is small (T2), updating only adds variance. Where it is larger (T1), simply pooling the few local patients with the source data works better than a source-anchored residual. The practice-linked mechanism story gets no support from the updating experiment.
