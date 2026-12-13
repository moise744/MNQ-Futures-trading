# XAU/USD Phase 5 — Hypothesis H41 Results: Extreme Commercial Positioning vs. Gold — FALSIFIED, Both Directions

**Result: FALSIFIED in both directions — a clean, undirected null.** Executed exactly as pre-registered in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H41_PREREGISTRATION.md`. Script: `scripts/xauusd_phase5_h41_commercial_positioning.py`.
Data extraction verified: 470 weekly rows extracted from the same raw CFTC archives H26 used, matching row
counts exactly — confirms correct parsing before trusting any downstream result.

## 1. Result

| Group | n | mean | p |
|---|---|---|---|
| Extreme net-long commercial | 107 | −1.63 pt | 0.5340 |
| Extreme net-short commercial | 108 | −2.59 pt | 0.2290 |

Neither group is significant. Both point estimates are small and negative — no support for either the
informed-contrarian framing (which would predict opposite signs for the two extremes, a genuine forward-
predictive relationship) or any directional pattern at all.

## 2. Interpretation

**Established fact**: extreme Producer/Merchant (commercial) positioning, in either direction, does not predict
the following week's gold return. This favors the pure-hedging-pressure framing (commercial positioning
reflects physical hedging need, not a forward-looking market view) over the informed-contrarian framing, for
this specific category and this specific one-week horizon. Consistent with H26/H34's own prior findings for the
Managed Money category (also both falsified) — this track's own COT-positioning work is now comprehensive
across both major Disaggregated-report categories, with no predictive signal found in either.

## 3. Disposition

**Closed as FALSIFIED (RESEARCH_RULES.md 0.17 Category A), both directions.** Completes the COT-positioning family for
gold (Managed Money level H26, Managed Money change H34, commercial level H41) — all three now closed, none
independently confirmed. New data resource created (`data/cot_gold/gold_cot_commercial_2010_2018.csv`) available
for any future candidate needing the commercial category without re-parsing the raw archives again.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H41_commercial_positioning_extreme"`, phase 5. XAU/USD trial count now **41 of
50, 9 remaining.**
