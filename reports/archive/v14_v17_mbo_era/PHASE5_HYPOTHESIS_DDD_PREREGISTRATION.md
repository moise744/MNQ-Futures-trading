# Phase 5 — Hypothesis DDD Pre-Registration: Does Tuesday Reverse or Continue Monday's RTH Move?

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_ddd_monday_tuesday_followthrough.py` is run. Deliberately a
fresh, non-Monday-conditioning-variant question — the third and last regime/follow-on check planned on this
sample this session, to avoid excessive re-slicing of the same underlying Monday events (RESEARCH_RULES.md 0.19).

## 1. Novelty check and motivation

Full-text search confirms genuinely untested: does Monday's own RTH move (`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`)
predict Tuesday's own RTH move, in either direction? Distinct from YY/CCC (which condition Monday's own effect
on variables known *before* Monday) — this asks what Monday's move itself implies for the very next session.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6) — no direction presupposed

Two competing stories, genuinely undirected (matching H21's own precedent for an idea without a single
literature-sourced predicted sign): (a) **reversion** — Monday's move (whatever drives it) partially overshoots,
and Tuesday's more liquid, less calendar-driven session partially corrects it (named loser: participants who
chase Monday's own move); (b) **continuation** — Monday's move reflects real information/flow that continues
into Tuesday (named loser: participants who fade Monday's move expecting reversion).

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31. 2025 holdout untouched.
- **Pairs**: for each Monday with a valid RTH session, the immediately following Tuesday (positionally, per the
  corrected trading-date sequence — correctly skips a Tuesday holiday if one occurs).
- **`monday_rth`**, **`tuesday_rth`**: RTH close − RTH open, identical construction to UU/YY/CCC.

## 4. Statistical test

- `block_bootstrap_correlation(monday_rth, tuesday_rth)`, block_size=1, n_bootstrap=5000, seed=0, two-sided, no
  sign presupposed (matching Hypothesis H21/PP's own undirected-correlation template).
- **Decision rule, fixed**: FALSIFIED if `p >= 0.05`. If `p < 0.05`, the sign determines which story is
  supported (positive = continuation, negative = reversion) — reported honestly whichever way it lands, per
  0.7's confirmation-bias discipline.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Session-to-session follow-through mechanism, natural timeframe of a single trading day. No new data needed.

## 6. Variant budget

MNQ trial 81 of the 85-trial budget (5 remaining before this trial; 4 after). Logged via `log_trial()`
regardless of outcome.
