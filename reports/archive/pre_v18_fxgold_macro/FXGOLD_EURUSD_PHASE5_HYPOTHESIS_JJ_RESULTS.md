# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis JJ Results: US Trade Balance — Trade-Flow/Capital-Account Channel

**Pre-registered as:** `reports/FXGOLD_EURUSD_PHASE5_HYPOTHESIS_JJ_PREREGISTRATION.md`. **Disposition: NOT
SUPPORTED.** Wrong-signed and weak on both gates — not a near-miss in either direction.

## Result

| Gate | Block | n | r | p | Significant? | Correctly signed (negative)? |
|---|---|---|---|---|---|---|
| 1 | Dev 2008-2021 | 167 | **+0.0225** | 0.7732 | No | **No** |
| 2 | Validation 2022-2024 | 35 | **+0.1455** | 0.4042 | No | **No** |

Gate 1 is essentially exact zero — the predicted negative relationship (an improving US trade balance →
dollar strength → EUR/USD falls) is not merely absent, it points the opposite way, though this weak a
correlation is indistinguishable from chance. Gate 2 is wrong-signed too, with a larger point estimate than
Gate 1 (+0.15 vs. +0.02) but still far short of significance at n=35.

## Interpretation

**A clean, unremarkable wrong-signed null — genuinely consistent with, not merely disclosed alongside, the
theoretical ambiguity flagged explicitly in the pre-registration.** The academic literature's own well-known
instability for the trade-balance/currency-level relationship (the "twin deficits" tradition — a widening
deficit can reflect either currency weakness or, via strong-demand/capital-inflow financing, currency
strength) is exactly the kind of relationship that would be expected to show no clean, single-direction
correlation at this monthly resolution — this result is consistent with that literature rather than
surprising. No genuine near-miss on either gate to motivate chasing a different transformation or lag
structure this round (RESEARCH_RULES.md 0.7).

## Cross-pair replication — deliberately NOT pursued this round

Matching the precedent already established for USD/JPY Hypothesis KK and EUR/USD Hypothesis HH: this result is
wrong-signed and weak on both gates, with no genuine near-miss anywhere to motivate a replication. Neither
GBP/USD (6 of 40 remaining) nor USD/JPY (2 of 40 remaining, reserved for very-high-confidence candidates only)
is spent replicating this specific construction this round — a disclosed, deliberate budget-conservation
judgment call (RESEARCH_RULES.md 0.21), not a default.

## Variant budget

`FXGOLD_EURUSD_JJ_trade_balance`, trial_id 36, phase 5. EUR/USD variant budget: **36 of 40 used, 4
remaining.**
