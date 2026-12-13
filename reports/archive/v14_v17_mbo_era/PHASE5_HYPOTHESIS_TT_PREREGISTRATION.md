# Phase 5 — Hypothesis TT Pre-Registration: Real Yield Change, 5-Day Horizon, Tested on the 2024 Validation Block

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, this freezes Hypothesis
SS's own secondary, non-gating 5-day observation into a genuine, independently-testable decision rule, evaluated
on data SS never touched — following the exact precedent of Hypothesis T and Hypothesis QQ (both elevated a
Discovery-phase observation to a frozen Phase 5 rule tested specifically on the 2024 validation block to avoid
cherry-picking).

## 1. What this is and is not

Not a re-run or reinterpretation of SS. SS is closed, NOT SUPPORTED at its own pre-registered primary (1-day)
horizon. This is a new hypothesis (RESEARCH_RULES.md 0.19) testing the specific secondary pattern SS's own data happened
to show (5-day horizon), on a sample SS never used.

## 2. Construction, fixed in advance

Identical to SS's own 5-day construction, applied to the 2024 validation block only: MNQ 1-minute continuous
front-month, 2024-01-01 to 2024-12-31, resampled to daily close; `real_yield_change[t] = DFII10[t] - DFII10[t-1]`;
`fwd_ret_5d[t] = MNQ_close[t+5] - MNQ_close[t]`.

## 3. Statistical test

- `block_bootstrap_correlation(real_yield_change, fwd_ret_5d)`, block_size=5, n_bootstrap=5000, seed=0.
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND correlation is negative (matching SS's own observed
  sign). Otherwise NOT SUPPORTED.
- **Small-sample caveat, stated up front**: 2024 contains roughly one-quarter the trading days of SS's own
  2020-2023 sample — a real power limitation, disclosed before the result is seen.

## 4. Variant budget

MNQ trial 74 of the 75-trial budget (5 remaining before this trial; 4 after). Logged via `log_trial()`
regardless of outcome.
