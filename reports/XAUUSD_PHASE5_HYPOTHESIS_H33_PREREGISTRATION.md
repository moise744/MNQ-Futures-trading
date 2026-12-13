# XAU/USD Phase 5 — Hypothesis H33 Pre-Registration: Weekly Return Short-Term Reversal

**Track:** XAU/USD. **Phase:** 5 — a genuinely new timeframe for this track's own-price-action research:
weekly, not intraday/session-level (H1, H2, H27, H28, H31, H32) or daily (H3, H4, H21, H23, H29). Per the
owner's own standing instruction to follow the mechanism to whatever timeframe it naturally lives at, not
default to intraday. **Status:** FROZEN before any result is seen (RESEARCH_RULES.md 0.20). Uses only already-owned
XAU/USD Dukascopy data (resampled to weekly), no new acquisition.

## 1. Source, mechanism, and named loser

Short-term return reversal is one of the most extensively documented empirical regularities in the academic
market-microstructure/behavioral-finance literature at short (weekly-to-monthly) horizons — distinct from, and
in the opposite direction to, the intermediate-term (3-12 month) momentum literature (Jegadeesh & Titman 1993).
The classic short-horizon finding (e.g. Lehmann 1990, Lo & MacKinlay 1990) is that large short-term price moves
tend to partially reverse over the following short period, attributed to transitory liquidity/order-flow
pressure being corrected as informed, patient capital responds, rather than the move reflecting a permanent
repricing. This is mechanistically distinct from every already-tested XAU/USD candidate: H4 tested large-move
reversion at a short (intraday/next-bar) horizon on 1-minute data (falsified); H3 tested 12-month/1-month
time-series momentum at the classic academic convention (falsified); no XAU/USD hypothesis has yet tested
return behavior at the weekly resampled horizon specifically.

**Named loser**: participants who chase or extrapolate a large single-week move (in either direction) without
accounting for how much of it likely reflects transitory order-flow/liquidity pressure rather than a genuine,
permanent repricing — the counterparty to those who fade an outsized weekly move and are compensated as it
partially corrects.

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

A liquidity/order-flow-pressure-correction mechanism, per the cited literature's own natural operating horizon:
days to weeks — explicitly the "liquidity provision/consumption" and "market microstructure" rows of 0.16's
illustrative table, at the specific horizon (weekly) that literature studies it, not chosen for convenience.
Data: canonical 1-minute XAU/USD corpus, resampled to weekly bars via `engine.xauusd_corpus.resample(df,
"1W")` — never a separate vendor pull, per RESEARCH_RULES.md 0.3.

## 3. Signal definition — fixed before any result is computed

**Data**: `engine.xauusd_corpus.load_range` + `resample(df, "1W")`, **2003-05-05 to 2018-12-31** — the full
development block (not a shorter sub-period), justified because short-term reversal is a general
market-microstructure regularity with no specific regime-dependence this project has reason to assume in
advance; using the full ~15.5-year development block maximizes power for a weekly-frequency test, which by
construction has far fewer observations per calendar year than any intraday or daily construction already
tested. Does not touch the 2019-2022 validation block or the 2023+ one-shot holdout.

`week_ret[w] = close(last bar of week w) - close(first bar of week w)` (weekly resampled close-to-close return).

`lag1_ret[w] = week_ret[w-1]` (the immediately prior week's return, paired with the current week's return).

## 4. Statistical test and decision rule — sign-gated for REVERSAL

**Gate 1 (primary)**: `block_bootstrap_correlation(lag1_ret, week_ret, block_size=4, n_bootstrap=5000,
seed=0)` — block_size=4 (roughly one month of weekly observations per block) chosen to capture any
monthly-scale serial dependence in the resampled series, not a fitted or searched parameter. The mechanism
predicts **reversal**: a **negative** correlation between last week's return and this week's return. Decision
requires **both** p<0.05 **and** a negative correlation.

**Gate 2** (only if Gate 1 passes): mean of a directly tradeable construction — `signed_edge_return[w] =
-sign(lag1_ret[w]) × week_ret[w]` (fade the prior week's direction, measure the current week's result) — vs.
mean worst-case round-trip spread cost at weekly holding-period entry/exit bars (`round_trip_spread_cost_points`,
`WORST_CASE_INFLATION=1.0`).

- **Gate 1 fails → FALSIFIED.**
- **Gate 1 passes, Gate 2 mean ≤ cost → Category B.**
- **Gate 1 passes, Gate 2 mean > cost → Category C.**

**DSR check mandatory**, against the full cumulative trial population (33 trials once logged).

## 5. Variant-budget logging

`hypothesis_id="XAU_H33_weekly_short_term_reversal"`, phase 5, trial 33 of the declared 50 — 17 remain after
this one.

## 6. What would make this a new hypothesis rather than a variant (0.19)

A different resampling convention (e.g. weekly bars anchored to a different weekday), a different block size,
testing 2-week or monthly horizons instead, or extending to the validation block would each be a new,
separately-logged variant — not pursued here without a fresh, independent justification.
