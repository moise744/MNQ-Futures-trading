# XAU/USD Phase 5 — Hypothesis H42 Results: Extreme Swap-Dealer Positioning vs. Gold — FALSIFIED, Both Directions

**Result: FALSIFIED in both directions — a clean, undirected null, completing the COT-category family.**
Executed exactly as pre-registered in `reports/XAUUSD_PHASE5_HYPOTHESIS_H42_PREREGISTRATION.md`. Script:
`scripts/xauusd_phase5_h42_swap_dealer_positioning.py`. Data extraction verified: 470 weekly rows, matching
H26/H41's own row counts exactly.

## 1. Result

| Group | n | mean | p |
|---|---|---|---|
| Extreme net-long swap dealer | 105 | +2.32 pt | 0.2310 |
| Extreme net-short swap dealer | 78 | −3.33 pt | 0.3590 |

Neither group significant. No support for the "swap-dealer extremes signal speculative exhaustion" framing.

## 2. Interpretation

**Established fact**: extreme Swap-Dealer positioning, in either direction, does not predict the following
week's gold return. This is the third CFTC Disaggregated-report category tested for gold — Managed Money
(H26 level, H34 change) and commercial/Producer-Merchant (H41) were both also falsified. **All three major
participant categories now show no forward-predictive positioning signal at the one-week horizon** — a
consistent, well-powered null across the entire available COT taxonomy for this instrument, not a series of
isolated failures. This is itself informative: it argues against "some COT category must contain a signal, we
just haven't found the right one" as a productive direction for this track, absent a genuinely different horizon
or construction (not merely the fourth remaining "Other Reportables" residual category, which was explicitly
named in advance as not warranting its own trial without new motivation).

## 3. Disposition

**Closed as FALSIFIED (RESEARCH_RULES.md 0.17 Category A), both directions.** Per RESEARCH_RULES.md 0.21, the COT-positioning
mechanism class for gold is now considered thoroughly explored at the weekly/one-week-forward resolution tested
across this track's three trials — deprioritized for further category variants, not declared impossible.

## 4. Variant budget

Trial logged: `hypothesis_id="XAU_H42_swap_dealer_positioning_extreme"`, phase 5. XAU/USD trial count now **42
of 50, 8 remaining.**
