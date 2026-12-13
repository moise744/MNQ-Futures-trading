# Phase 5 — Hypothesis Y: Mechanism Development + Pre-Registration
## Weekly Return Short-Term Reversal on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.** Fourth
new MNQ Phase 5 hypothesis under the v17.3-raised 55-trial budget. Reuses XAU/USD Hypothesis H33's own
construction (classic academic short-horizon reversal literature, weekly-resampled), applied to MNQ for the
first time.

## 0. Why this candidate, honestly, including the prior XAU/USD result

XAU/USD's own H33 (`reports/XAUUSD_PHASE5_HYPOTHESIS_H33_RESULTS.md`) tested this exact mechanism on gold and
found a clean, unremarkable null (r=+0.0364, p=0.4104, nominally wrong-signed). Per RESEARCH_RULES.md 0.12, this is
**never assumed to transfer** to MNQ — a structurally different asset class (a US equity-index derivative vs.
a commodity/OTC-quote-driven metal), tested here entirely fresh on its own evidence. This is also genuinely
distinct from MNQ's own already-closed Hypothesis N ("Long-Horizon Sign-Based Time-Series Momentum," falsified
after full evaluation): H_N tested **intermediate-term momentum** (63/126/252-trading-day lookbacks — the
Jegadeesh-Titman side of the momentum/reversal literature); this hypothesis tests the **short-horizon reversal**
side of the same broader literature (Lehmann 1990, Lo & MacKinlay 1990) at the weekly resample — a
mechanistically different, complementary academic prediction operating at a different, shorter horizon, not a
redundant retest of H_N's own claim.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Identical to XAU/USD H33: large short-term price moves tend to partially reverse over the following short
period, attributed to transitory liquidity/order-flow pressure being corrected as informed, patient capital
responds, rather than the move reflecting a permanent repricing.

**Named loser**: participants who chase or extrapolate a large single-week move (in either direction) without
accounting for how much of it likely reflects transitory order-flow/liquidity pressure — the counterparty to
those who fade an outsized weekly move and are compensated as it partially corrects.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Identical to XAU/USD H33 — a liquidity/order-flow-pressure-correction mechanism at its own literature-specified
horizon (days to weeks). Data: already-owned MNQ 1-minute continuous front-month OHLCV, resampled to weekly,
no new data required.

## 3. Signal definition — fixed before any result is computed, reusing XAU/USD H33's exact construction

**Data**: `engine.corpus.load_continuous_front_month`, resampled to weekly bars (`"1W"`), **2020-01-01 to
2023-12-31** — the full MNQ development block (not a shorter sub-period), for the same reason stated in
XAU/USD H33: short-term reversal is a general market-microstructure regularity with no specific
regime-dependence this project has reason to assume in advance, and weekly-frequency tests are already
inherently lower-n than daily/intraday ones, so the full available development block is used to maximize
power.

`week_ret[w] = close(last bar of week w) - close(first bar of week w)`.
`lag1_ret[w] = week_ret[w-1]`.

## 4. Statistical test and decision rule — sign-gated for REVERSAL, identical machinery to XAU/USD H33

**Gate 1 (primary)**: `block_bootstrap_correlation(lag1_ret, week_ret, block_size=4, n_bootstrap=5000,
seed=0)` — block_size=4 (roughly one month of weekly observations), matching XAU/USD H33's own choice exactly,
not re-selected. The mechanism predicts **reversal**: a **negative** correlation. Decision requires **both**
p<0.05 **and** a negative correlation.

**Gate 2** (only if Gate 1 passes): mean of `signed_edge_return[w] = -sign(lag1_ret[w]) * week_ret[w]` vs.
MNQ's own established **2.0-point materiality floor** (the MNQ track's own standard economic-significance bar,
per Phase 7's negligible-transaction-cost finding — matching Hypothesis X's own Gate 2 convention).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ 2.0pt floor → NOT SUPPORTED.**
- **Gate 1 passes, Gate 2 mean > 2.0pt floor → SUPPORTED.**

## 5. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial` as `H_Y_weekly_short_term_reversal`. Genuine count 49/55
once logged, 6 remaining.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different resampling anchor, block size, or testing 2-week/monthly horizons instead would each be a new,
separately-logged variant — not pursued here without a fresh, independent justification.
