# Phase 5 — Hypothesis YY Pre-Registration: Monday-RTH Effect Conditioned on Prior-Week Trend

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_yy_monday_rth_weekly_trend.py` is run. First trial under the
raised 85-trial MNQ budget (v17.6).

## 1. Novelty check and why a different idea (FOMC press-conference window) was rejected first

Before committing this trial, checked whether a pre/post-FOMC-**press-conference**-specific volatility-regime
test (distinct from the already-tested statement-release window) would be worthwhile. Full-text check found
Hypothesis V already tested pre/post-FOMC volatility regime (13:00–14:00 vs 14:00–15:00 ET) — SUPPORTED,
descriptive only — and Hypotheses W (NFP), Z (CPI), AA (NVIDIA earnings) already replicate the identical
scheduled-information-arrival volatility pattern three further times, all descriptive-only (no options data
owned to monetize a pure volatility view, mirroring the XAU/USD track's own H12/H30/H36 family exactly). A
fifth near-identical variant on a sub-window of the same mechanism would very likely land at the same
non-monetizable ceiling — this mechanism class is now thoroughly explored (RESEARCH_RULES.md 0.21) and was **not**
pursued for this trial.

**Chosen instead**: a genuinely different question — does the already-found, already-characterized Monday-RTH
effect (`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`) concentrate depending on the **prior week's own trend**?
Confirmed via full-text search that no prior MNQ trial has conditioned any signal on a prior-week trend variable
— genuinely novel, and a legitimate multi-timeframe (weekly regime gating a session-level signal) structure
explicitly encouraged by RESEARCH_RULES.md 0.16/the v17.4 revision-log entry.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

The Monday-RTH effect's own mechanism is not yet independently confirmed, so this is explicitly a Discovery-phase
regime-conditioning check (RESEARCH_RULES.md 0.6 category 4/5, not an established mechanism) rather than a claim with
its own separate literature grounding. Two plausible, competing stories, stated honestly rather than picking
one to predetermine a direction: (a) **continuation** — a trending prior week reflects genuine, still-active
institutional conviction that carries into the new week's first session; (b) **reversal** — a strongly-trending
prior week leaves crowded positioning that partially unwinds at the week's first fresh liquidity event (Monday
RTH). Because these predict opposite signs, this hypothesis does **not** presuppose a direction — it is a
two-group comparison (positive vs. negative prior-week trend), each independently assessed, not a single
sign-gated test.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31 (dev + validation combined,
  matching Hypothesis XX's own precedent of using the full non-holdout window for a single-shot trial). 2025
  holdout untouched.
- **Base sample**: identical to UU/XX's own `rth_component` per Monday (reused via `decompose()`, not
  re-derived).
- **Conditioning variable**: `prior_week_trend` = close of the trading day immediately before this Monday
  (i.e., the preceding Friday, or the prior trading day per the corrected sequence) **minus** the close of the
  trading day 5 positions earlier (a 5-trading-day return ending the day before the Monday in question) —
  entirely causal, uses no information from the Monday itself or later.
- **Split**: `prior_week_trend > 0` (up week) vs. `prior_week_trend < 0` (down week), a natural zero-based split,
  not a median split — chosen because zero is a meaningful, non-data-dependent threshold (up vs. down), unlike a
  median split which would be sample-dependent.

## 4. Statistical test

- `block_bootstrap_mean` on `rth_component` within each group, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points per group.
- **Decision rule, fixed**: each group independently classified SUPPORTED iff `p < 0.05` (one-sided, matching
  that group's own observed sign direction) AND `|mean| > 2.0`. This hypothesis is about whether either
  regime shows a materially different, independently-significant pattern — not a single combined decision.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Explicit multi-timeframe structure: weekly regime (A-layer, prior 5-day trend) gating a session-level signal
(B/C-layer, the already-characterized Monday RTH effect) — independently justified at each layer per 0.16's own
three-layer model, not manufactured to improve a backtest (the base signal and its own RTH-scoping were both
already established before this conditioning check was designed).

## 6. Variant budget

MNQ trial 76 of the newly-raised 85-trial budget (10 remaining before this trial; 9 after). Logged via
`log_trial()` regardless of outcome.
