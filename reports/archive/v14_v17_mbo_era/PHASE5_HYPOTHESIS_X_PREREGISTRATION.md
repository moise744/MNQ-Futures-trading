# Phase 5 — Hypothesis X: Mechanism Development + Pre-Registration
## Thin-Volume Large-Move Reversion on MNQ (Amihud Illiquidity)

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Third
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget. Reuses XAU/USD Hypothesis H29's own
construction (Amihud 2002 illiquidity-ratio-motivated thin-volume large-move reversion), applied to MNQ for
the first time — with a genuine data-quality advantage XAU/USD's own version could not claim.

## 0. Why this candidate, honestly, including the prior XAU/USD result

XAU/USD's own H29 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H29_RESULTS.md`) tested this exact mechanism and found a
correctly-signed but **underpowered, not decisively null** result (p=0.391, n=51 events) — the joint
large-move-and-thin-volume condition was genuinely rare in that sample, and Dukascopy's own volume figure is
explicitly a feed-specific, indicative measure (RESEARCH_RULES.md 0.3), not consolidated market-wide volume, since
XAU/USD is OTC. **MNQ's own volume data does not carry that caveat**: MNQ is a centralized, exchange-listed CME
future, and this project's own `engine.corpus.load_continuous_front_month` volume column is genuine,
consolidated exchange trading volume, not a single feed's own indicative activity. This makes the MNQ version
of this test a genuinely higher-quality instrument for evaluating the underlying Amihud mechanism than the
XAU/USD version was — not a redundant retest, but a materially different-quality test of the same idea, on the
track where the mechanism's own required input (a trustworthy volume signal) is actually available without
caveat.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical to XAU/USD H29: Amihud's (2002) illiquidity ratio — a large price move on thin trading volume
indicates a temporary liquidity shock (few participants absorbing the move, high price impact per unit traded)
rather than a genuinely information-driven repricing, and should be more likely to partially revert than an
equally large move on heavy volume (which more plausibly reflects real information being incorporated).

**Named loser**: reactive traders who respond to a large price move without checking whether it was backed by
real participation (volume) — they buy into or sell into a thin-volume dislocation that a liquidity-aware
trader recognizes as more likely to partially revert.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Identical to XAU/USD H29 — daily-bar, trailing-window liquidity mechanism (matching the "liquidity
provision/consumption" row of 0.16's table). Data: already-owned MNQ 1-minute continuous front-month OHLCV
(resampled to daily), no new data required.

## 3. Signal definition — fixed before any result is computed, reusing XAU/USD H29's exact construction

**Data**: `engine.corpus.load_continuous_front_month`, resampled to daily bars, **2020-01-01 to 2023-12-31**
(the standard MNQ development block — no liquidity-ramp exclusion needed, unlike XAU/USD's pre-2008
adjustment, since MNQ's own corpus starts in 2020 and the front-month continuous series is liquid throughout).

1. `daily_return[t] = close[t] - close[t-1]`.
2. `abs_return_pct[t]` = trailing 252-trading-day **causal** percentile rank of `abs(daily_return[t])`.
3. `volume_pct[t]` = the same trailing-252-day causal percentile rank of `volume[t]`.
4. **Group A (thin-volume large move)**: `abs_return_pct[t] >= 0.75` AND `volume_pct[t] <= 0.25`.
5. **Group B (heavy-volume large move, descriptive comparison only)**: `abs_return_pct[t] >= 0.75` AND
   `volume_pct[t] >= 0.75`.
6. `signed_edge_return[t] = -sign(daily_return[t]) * daily_return[t+1]` for Group A events.
7. No bet-independence filtering needed (identical reasoning to H29 and MNQ's own H23: each event's forward
   window is exactly one trading day, non-overlapping by construction between adjacent-day events).

## 4. Statistical test and decision rule — sign-gated, identical to XAU/USD H29

**Gate 1 (primary, Group A)**: `block_bootstrap_mean(signed_edge_return, block_size=3, n_bootstrap=2000,
seed=0)` vs. null=0. Requires **both** p<0.05 **and** a positive mean.

**Descriptive-only, non-gating**: the same construction applied to Group B — reported to check the predicted
asymmetry, not itself a second gated test.

**Gate 2** (only if Gate 1 passes): mean `signed_edge_return` (Group A) vs. mean materiality floor — MNQ's own
established **2.0-point materiality floor** (used throughout every prior MNQ Phase 5 hypothesis), the MNQ
track's own equivalent of XAU/USD's cost-net check (MNQ transaction costs are already established as
negligible relative to this floor per Phase 7's H_S cost-viability finding, so the materiality floor — not a
per-trade spread-cost model — is the MNQ track's own established economic-significance bar).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ 2.0pt floor → NOT SUPPORTED (statistically real, not materially significant).**
- **Gate 1 passes, Gate 2 mean > 2.0pt floor → SUPPORTED.**

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_X_thin_volume_reversion`. Genuine count 48/55 once
logged, 7 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different percentile threshold, lookback window, forward horizon, or promoting the Group A/B difference
itself to a gated statistic would each be a new, separately-logged variant — not pursued here without a fresh,
independent justification.
