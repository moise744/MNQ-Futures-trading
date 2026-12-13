# MNQ Phase 5 — Hypothesis WWWWWW Pre-Registration: Real, Tradable ICE US Dollar Index (DXY) Same-Day Effect on MNQ

**Pre-registered BEFORE any result is seen (RESEARCH_RULES.md 0.7/0.20).** This document freezes the mechanism,
predictor, target, statistical test, and decision rule. Nothing below may be adjusted after the result is
computed.

## 0. Context and novelty

Hypothesis JJJ established a real, robust, independently-significant same-day relationship between the
Federal Reserve's *broad* trade-weighted dollar index (DTWEXBGS, ~26 currencies) and MNQ's own same-day
return (★ SUPPORTED ★). Hypothesis RRRRR (5 R's) then tested a component-composition sensitivity check
against the Fed's own *G10-only* sub-index (DTWEXAFEGS) — NOT SUPPORTED, but only on validation-block power,
not sign or magnitude (a reassuring, not concerning, result). **This hypothesis is a third, genuinely distinct
construction-sensitivity check**: does the relationship hold against the **real, tradable ICE US Dollar Index
(DXY)** — the actual market-traded index (a narrower 6-currency basket: EUR ~57.6%, JPY, GBP, CAD, SEK, CHF),
distinct from both Fed academic constructions and directly relevant to any eventual Stage 2/3 execution
question (a real vehicle trades DXY futures/ETFs; neither DTWEXBGS nor DTWEXAFEGS is directly tradable).

The corrected, boundary-verified real-DXY dataset (`data/dxy/dxy_daily_full_history.csv`, rebuilt earlier
today after a genuine date-mislabeling bug was found and fixed — `reports/DXY_DATE_MISLABELING_BUG_
CORRECTION_2026-08-30.md`) is reused directly (RESEARCH_RULES.md 0.11 data reuse) — this is the first time it has
been tested against MNQ specifically (confirmed via grep: no prior MNQ hypothesis references "DXY").

## 1. Mechanism (identical to JJJ/RRRRR, RESEARCH_RULES.md 0.6 named loser)

A strengthening dollar reflects tightening global USD liquidity and/or a risk-off rotation of capital toward
the US — a headwind for risk assets generally, and for a growth-heavy, valuation-sensitive index like the
Nasdaq-100 specifically. **Predicted sign: NEGATIVE** (identical direction to JJJ and RRRRR — dollar strength
predicts a same-day MNQ decline). Named loser: an MNQ participant not accounting for real-time dollar-
liquidity conditions as a same-day risk-sentiment input.

## 2. Construction

Reuses JJJ's/RRRRR's own exact machinery (RESEARCH_RULES.md 0.11): MNQ's own daily close (via
`engine.corpus.load_continuous_front_month`, roll-adjusted, resampled to daily), paired same-day with the
real DXY's own daily close, both differenced to day-over-day changes. `block_bootstrap_correlation` for Gate
1/3 (correlation), `block_bootstrap_mean` on the `-sign(dxy_change) * mnq_return` series for Gate 2 (the
economic materiality/cost-floor check, MATERIALITY_FLOOR=2.0 points, matching RRRRR's own convention exactly).

- **Split**: dev = 2020-01-01 to 2023-12-31; validation = 2024-01-01 to 2024-12-31 (2025 remains the
  permanently-spent one-shot holdout, not touched).

## 3. Decision rule (frozen)

**Gate 1 (dev correlation)**: r < 0 AND p < 0.05. **Gate 2 (dev cost floor)**: mean edge (in the
`-sign(dxy_change)` trading direction) > 2.0 points. Both dev gates must pass before validation is touched.
**Gate 3 (validation correlation)**: same rule as Gate 1, on the untouched 2024 block. **Overall SUPPORTED**
requires all three gates to pass.

## 4. What would falsify this

A null, wrong-signed, or economically immaterial dev-block result decisively falsifies this hypothesis. A
dev-pass/validation-power-limited-near-miss (matching RRRRR's own already-observed pattern) would be a
reassuring, though still NOT SUPPORTED, outcome under the frozen three-gate rule.
