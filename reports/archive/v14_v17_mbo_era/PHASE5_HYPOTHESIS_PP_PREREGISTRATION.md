# Phase 5 — Hypothesis PP Pre-Registration: Monday (Weekend) Effect

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_pp_monday_effect.py` is run.

## 1. Mechanism and named loser (RESEARCH_RULES.md 0.6)

The classic "weekend effect" (French 1980): equity returns on Monday are, on average, anomalously negative
relative to other weekdays. Several candidate mechanisms have been proposed in the literature — negative
corporate/macro news disproportionately released over weekends and after Friday close (avoiding same-day market
reaction), accumulated weekend investor pessimism/risk reassessment among individual investors, and settlement-
cycle artifacts specific to earlier decades of cash-equity markets. Named loser: retail/individual-investor flow
that trades on accumulated weekend sentiment or weekend news without the same scrutiny/liquidity institutional
flow provides during the week, systematically pressuring Monday prices down before the rest of the week's more
informed flow corrects it.

**Confirmed genuinely untested in this project's archive** (checked via direct search): day-of-week has
previously appeared only as one feature among many inside an unrelated multivariate ML feature search
(`EXTERNAL_SIGNALS_MULTIVARIATE_SEARCH.md`), never as its own pre-registered, single-mechanism hypothesis with
this project's own block-bootstrap significance-testing discipline. This is also explicitly distinct from the
already-closed "monthly OpEx volatility" finding, which was a Friday-specific *volatility* (not directional
return) confound.

**Scope, to avoid an implicit multiple-comparisons fishing expedition across all 5 weekdays**: this hypothesis
tests specifically and only the literature's own headline claim — Monday's own mean return — not a scan across
all weekdays for whichever looks best. Testing only the pre-specified, literature-motivated day avoids exactly
the kind of undirected day-of-week mining RESEARCH_RULES.md 0.5's "theory before statistics" principle warns against.

## 2. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 to 2023-12-31 (development block only).
- **Trading-day construction**: `build_fully_corrected_profile`, reused directly — its own corrected
  trading-date sequence already correctly folds the Sunday-evening Globex reopen into "Monday" (the first
  trading day of the week), which is the economically correct treatment for a near-24-hour futures market, not
  a modification made for this hypothesis.
- **Daily return**: `close[d] − close[d-1]` using the corrected full-session daily close series, one bet per
  Monday trading day.
- **Day-of-week label**: Python `.weekday()` of the corrected `trading_date` (0 = Monday).

## 3. Statistical test

- `block_bootstrap_mean` on Monday daily returns, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points (session standard single-day floor).
- **Alpha**: 0.05, one-sided **negative** (the literature's own claimed direction — Monday returns below zero).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` (one-sided negative) AND `mean < −2.0`. Otherwise NOT
  SUPPORTED.

## 4. Pre-registered descriptive comparison (not part of the primary decision rule)

- Mean daily return for each other weekday (Tue–Fri), reported descriptively only, to give context for whether
  Monday looks different from the rest of the week — not a second formal hypothesis test, and not used to
  justify testing any other specific day after the fact.
- Year-by-year breakdown of Monday returns, descriptive.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

A calendar/session-cadence, sentiment-accumulation mechanism has a natural timeframe of a single day (RESEARCH_RULES.md
0.16's "session dynamics" row spans minutes to hours; this is the coarsest, most literal reading of that
literature's own claim — a whole-day effect). No new data source needed.

## 6. Variant budget

Trial 70 of the 75-trial MNQ budget (9 remaining before this trial; 8 after). Will be logged via `log_trial()`
regardless of outcome.
