# Phase 5 — Hypothesis EEE Pre-Registration: Does Friday's RTH Move Predict the Following Monday's?

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_eee_friday_monday_followthrough.py` is run.

## 1. Novelty check and motivation

Full-text search confirms genuinely untested. Symmetric, complementary question to Hypothesis DDD (which tested
Monday→Tuesday, within-week): this tests **across the weekend** — does Friday's own RTH move predict the
following Monday's RTH move? Directly relevant to understanding the Monday effect's own likely origin: if
Friday's move predicts Monday's, that suggests systematic weekend information/positioning carryover; if not,
Monday's own effect is more likely freshly generated at the week's open rather than a continuation of
pre-weekend dynamics.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6) — no direction presupposed

Same two competing, undirected stories as DDD, applied across the weekend instead of within the week: (a)
**reversion** — Friday's move partially overshoots into the weekend and Monday's fresh liquidity partially
corrects it; (b) **continuation** — Friday's move reflects information/positioning that persists across the
weekend and continues into Monday. No direction is presupposed (matching H21/DDD's own undirected template).

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31. 2025 holdout untouched.
- **Pairs**: for each Friday with a valid RTH session, the immediately following Monday (positionally, per the
  corrected trading-date sequence).
- **`friday_rth`**, **`monday_rth`**: RTH close − RTH open, identical construction to UU/DDD.

## 4. Statistical test

- `block_bootstrap_correlation(friday_rth, monday_rth)`, block_size=1, n_bootstrap=5000, seed=0, two-sided, no
  sign presupposed.
- **Decision rule, fixed**: FALSIFIED if `p >= 0.05`. If `p < 0.05`, sign determines which story is supported.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Cross-weekend follow-through mechanism, natural timeframe of a single trading day/weekend. No new data needed.

## 6. Variant budget

MNQ trial 82 of the 85-trial budget (4 remaining before this trial; 3 after). Logged via `log_trial()`
regardless of outcome.
