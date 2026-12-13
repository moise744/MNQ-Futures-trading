# Phase 5 — Hypothesis AAA Pre-Registration: Is the Monday Effect About Weekends, or About Any Multi-Day Closure?

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/phase5_hypothesis_aaa_postclosure_nonmonday.py` is run.

## 1. Novelty check and motivation

Full-text search confirms no prior trial has isolated non-Monday, post-multi-day-closure trading sessions
(e.g., the Tuesday after a Monday holiday, or the day after a midweek holiday) as their own candidate. This
hypothesis directly probes the Monday-RTH effect's own mechanism (`MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md`):
**is it specifically about Monday/the weekend (day-of-week seasonality, accumulated weekend information), or
more generally about any RTH session that is the first one following a 2+ calendar-day market closure**
(a liquidity-reopening / fresh-positioning mechanism that would generalize beyond weekends)? These two stories
make different, testable predictions about **non-Monday** post-closure days specifically.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

If the effect is a general "first session back after any real closure" phenomenon (not weekend-specific), the
same named-loser story already established for Monday (participants whose positioning reflects stale
pre-closure information get repriced once full liquidity returns) should also apply to the Tuesday after a
long weekend, or the day after any multi-day holiday closure. If the effect is instead specifically tied to the
weekend/day-of-week (e.g., a genuine behavioral Monday-specific pattern, not a generic closure-reopening one),
non-Monday post-closure days should show no comparable effect.

## 3. Construction, fixed in advance

- **Data**: MNQ 1-minute continuous front-month, 2020-01-01 through 2024-12-31 (matching the Monday thread's own
  combined dev+validation window). 2025 holdout untouched.
- **Trading-day construction**: identical corrected sequence (`build_corrected_trading_date`), reused directly.
- **Selection**: for each trading day, compute the calendar-day gap since the immediately preceding trading day
  (using the corrected sequence's own dates). Select days where this gap is **≥ 2 calendar days** (at least one
  full day of closure beyond an ordinary overnight gap) **AND** the day is **NOT a Monday** (Mondays are already
  covered by the existing PP→QQ→RR→UU thread and explicitly excluded here to keep this a genuinely distinct
  sample, not a re-test).
- **`rth_component`** = RTH close − RTH open (09:30–16:00 ET), identical to UU's own construction.

## 4. Statistical test

- `block_bootstrap_mean` on `rth_component`, block_size=1, n_bootstrap=5000, seed=0.
- **Materiality floor**: 2.0 MNQ points.
- **Alpha**: 0.05, one-sided positive (matching the direction the "general closure-reopening" story predicts,
  and the direction already found for Monday).
- **Decision rule, fixed**: SUPPORTED iff `p < 0.05` AND mean `> 2.0`. Otherwise NOT SUPPORTED. A small-sample
  caveat is disclosed up front: non-Monday multi-day closures are inherently much rarer than Mondays (perhaps
  15–25 occurrences over 5 years), a real power constraint stated before the result is seen.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Identical to the Monday thread — session-reopening/liquidity mechanism, natural timeframe of a single RTH
session. No new data source needed.

## 6. Variant budget

MNQ trial 78 of the 85-trial budget (8 remaining before this trial; 7 after). Logged via `log_trial()`
regardless of outcome.
