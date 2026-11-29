# Review round 3 — merged concerns and triage (2026-11-29)

R1 6/10 major (narrow; review/round_3_R1.md); R2 5/10 major (round_3_R2.md); R3 6/10 minor (round_3_R3.md).
Blind novelty 9/25 (review/blind_score_cycle5.json) vs self 12/25 written first → within 3; reported 9. **G10 not met (round 3 not clean).**

| # | Concern (MAJOR) | Cat. | Action |
|---|---|---|---|
| R1-1 | H19 study-wide verdict is an artefact of 50 replicates (p floor 1/50) | a | Disclose floor; verdict "indeterminate"; abstract claim removed |
| R1-2 / R3-1 / R2-1 | LR excess depends on tuning/specification (smallest C; widened grid and spline fail study-wide); abstract conclusions selective (omit LOS 0.198 > 0.062, shift magnitude) | a | Claims rewritten; "clearly" dropped; LOS result and shift-magnitude caveat in abstract conclusions |
| R1-3 | Estimand error: D = α − β does not involve the interaction; additivity not needed for D; DiD is the interaction I | a | Corrected in Methods/Results/Discussion |
| R2-2 | Missing literature (Lyons 2023, Kamran 2024, Ding 2021, Nestor 2019, Sperrin 2022, Van Calster 2023, Fleuren 2020, Song 2020, Finlayson 2021) | a | Added; verified via Crossref/arXiv by the lead before commit |
| R2-3 | Single hospital pair; replicate in eICU-CRD | h | Needs PhysioNet credentialing (human) — FINAL_REPORT |
| R3-2 | Journal fit: methods-heavy main text | a | Secondary analyses moved to supplement; Table 2 split; plain-language paragraph; shorter title |

Decision D49: honest exit after this text-only revision (see FINAL_REPORT.md).
