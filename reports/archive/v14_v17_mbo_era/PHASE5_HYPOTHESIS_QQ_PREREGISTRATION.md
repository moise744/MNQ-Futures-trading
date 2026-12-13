# Phase 5 — Hypothesis QQ Pre-Registration: Reverse Monday Effect, Tested on the 2024 Validation Block

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, this hypothesis freezes a
Discovery-phase observation from Hypothesis PP (`reports/PHASE5_HYPOTHESIS_PP_RESULTS.md` §3) into a genuine,
independently-testable decision rule, deliberately evaluated on data not used to generate the observation —
following the exact precedent of Hypothesis T (`reports/PHASE5_HYPOTHESIS_T_PREREGISTRATION.md`), which elevated
a Discovery-phase candidate to a frozen Phase 5 rule tested specifically on the 2024 validation block to avoid
cherry-picking risk.

## 1. What this is and is not

This is **not** a re-run or reinterpretation of Hypothesis PP's own 2020–2023 result. PP is closed, as
pre-registered, NOT SUPPORTED under its own (negative-direction) frozen rule. This is a **new hypothesis**
(RESEARCH_RULES.md 0.19 — a conceptual change, not a parameter tweak) with its own trial, testing the *opposite*
direction that PP's own data happened to show, on a sample PP never touched.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

A "reverse weekend effect" — positive, not negative, average Monday returns — has some precedent in more recent
finance literature for growth/tech-heavy, institutionally-dominated indices, where the classic 1980s-era retail
weekend-pessimism story is argued to have weakened or reversed as markets have grown more institutionally
dominated and pre-market/overnight information processing has improved. A plausible (not established — RESEARCH_RULES.md
§6 category 4, reasonable hypothesis, not evidence) candidate mechanism for Nasdaq-100 specifically: weekend
accumulation of buy-side conviction / dip-buying flow among institutional and systematic participants,
re-entering at the first opportunity (Sunday evening Globex reopen, corrected into "Monday" per this project's
own trading-day convention), outweighing any residual retail-pessimism effect for this particular, growth-tilted
instrument. Named loser (tentative): whoever is short or flat over the weekend and gets run over by this
Monday-concentrated buy flow — plausibly market-makers/dealers who built short/hedged inventory into Friday's
close and must cover into Monday's reopen.

**Honesty about the evidentiary status**: this mechanism story is speculative, offered because RESEARCH_RULES.md 0.6
requires every candidate to have *a* stated, falsifiable reason, not because it is independently supported. The
actual evidentiary weight here rests entirely on PP's own observed pattern (a Discovery-phase finding) — this
pre-registration's purpose is precisely to test whether that pattern is real or a 2020–2023-specific artifact.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, **2024 validation block only** — genuinely out-of-sample
  relative to PP's 2020-2023 development-block observation. This is the block's first use for a Monday-effect
  test; no prior peek at 2024 Monday returns occurred before this pre-registration was written.
- **Trading-day construction**: `build_fully_corrected_profile`, identical to PP, reused directly — same
  Sunday-evening-into-Monday convention.
- **Daily return**: `close[d] − close[d-1]`, one bet per Monday trading day in 2024.
- **Day-of-week label**: identical to PP — `.weekday()` of the corrected `trading_date`.

## 4. Statistical test

- `block_bootstrap_mean` on 2024 Monday daily returns, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points (session standard).
- **Alpha**: 0.05, one-sided **positive** (the direction PP's own data showed — this is the hypothesis under
  test here, not an assumption).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND `mean > 2.0`. Otherwise NOT SUPPORTED.
- **Small-sample caveat, stated up front**: 2024 contains only ~52 Mondays. This is acknowledged explicitly as a
  real power limitation before the result is seen, not raised only if the result is disappointing.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to PP — a session/calendar-cadence mechanism, natural timeframe of a single day.

## 6. Variant budget

Trial 71 of the 75-trial MNQ budget (8 remaining before this trial; 7 after). Will be logged via `log_trial()`
regardless of outcome. Logged as a distinct hypothesis ID from PP, per 0.19 (a new direction, not a parameter
variant of the same trial).
