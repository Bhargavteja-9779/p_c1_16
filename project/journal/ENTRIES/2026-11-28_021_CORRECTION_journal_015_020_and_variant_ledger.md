# 2026-11-28 — CORRECTION: two misstatements in journal 020, an arithmetic slip in journal 015, and the variant ledger

While drafting the manuscript, cross-checking against the result files found errors in my own entries. I leave the old entries unchanged (Section 8) and correct them here.

1. **Journal 020, "SPRU beats the source model only at n ≥ 200" (T1).** This is wrong for the primary transfer type. On X transfers SPRU at n = 200 is 0.7429, below the source's 0.7485; it is above the source only at n = 400 (0.7562). On XX transfers SPRU is above the source from n = 100 (0.7357 vs 0.7299). Source: logs/analyze_v7_explore.log.
2. **Journal 020, "every updating method loses 0.006–0.03 at n ≤ 100" (T2).** On X transfers the updating methods anchored on, or pooled with, the source lose 0.0066–0.0147 (n = 50 and 100). The local-only model loses more (0.032 at n = 50). The conclusion is unchanged.
3. **Journal 015, Holm count.** The confirmatory tests passing Holm are H1 ×2, H2, H4 ×4 and H6-LR: 8 of 10, not 7 of 10. All 10 point estimates are in the hypothesised direction, not 9 of 10.
4. **Variant ledger (Rule 8).** `state/variants_tried.csv` received no rows after cycle 1; this was an omission. Today I appended 69 rows. They cover:
   - every configuration variant run in cycles 2–3, derived from the job queue as one row per experiment × model × featset/factor × split;
   - the v4 static-task variants;
   - the 14 v7 method × task variants;
   - the hypothesis-level outcomes of v5, v6 and v7 exploration.

   The rows are marked "logged retroactively (D40)". The total is in the file's row count. The paper reports this count and the omission.
