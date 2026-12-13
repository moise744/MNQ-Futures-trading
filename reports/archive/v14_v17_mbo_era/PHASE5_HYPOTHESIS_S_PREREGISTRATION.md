# Phase 5 — Hypothesis S: Mechanism Development + Pre-Registration
## Market Profile Value Area Breakdown Rejection on MNQ, 5-Day Horizon Only

**Status: mechanism developed and stated below; decision rule fixed BEFORE this formal trial is run.** A new
hypothesis (RESEARCH_RULES.md §0.22 — "mechanism refinement... should in most cases be registered as a new hypothesis
rather than a reopening"), not a reopening of Hypothesis R, which is closed as NOT SUPPORTED
(`PHASE5_HYPOTHESIS_R_RESULTS.md` §6-7). This narrows R's claim to specifically the component that survived
R's own bet-independence correction, and fixes the methodological error found in R from the start rather than
repeating it.

## 0. Why this candidate, honestly, including exactly what changed from Hypothesis R

R pre-registered a **joint** 1-day-AND-5-day requirement. The formal trial initially appeared to support both
(DSR briefly the highest in this project's history), but a bet-independence check found the 394 raw
`breakout_down` occurrences used as the bet count were not independent (76% of consecutive pairs had
overlapping 5-day windows) — corrected to 172 effective non-overlapping bets, the 1-day arm lost significance
(p=0.068) while **the 5-day arm held, and its p-value strengthened (p=0.0044) under the more honest,
non-overlapping bet count.** This hypothesis tests only that surviving component, as its own claim, with the
correct bet-counting methodology built in from the start — not discovered as a post-hoc fix.

**Two risks flagged in R's own results doc are carried forward explicitly, not dropped:**
1. **2022 regime weakness**: R's year-by-year breakdown showed a near-zero/negative (non-significant) 5-day
   point estimate in 2022 specifically, the only year that did not support the effect. A stated, falsifiable,
   *not yet tested* partial explanation: 2022 was a sustained, trending bear/rate-hiking regime — a mechanism
   premised on downside probes typically lacking follow-through participation would be expected to weaken
   specifically in a year where the dominant trend genuinely was lower, since downside breakdowns in a real
   bear trend are more likely to have genuine follow-through, not less. This is stated as a reasonable
   hypothesis for *why* 2022 differs (RESEARCH_RULES.md §6 category 4), not as an established finding — it is not
   tested as a conditioning variable here, since doing so would itself be a new variant (RESEARCH_RULES.md §0.19), not
   part of this pre-registration.
2. **Staleness** (RESEARCH_RULES.md §0.7): Market Profile is a decades-old, well-known professional futures-trading
   framework, not an obscure discovery. This does not disqualify the candidate — a well-known technique still
   earns exactly this project's normal evidentiary treatment, neither a free pass nor an automatic rejection —
   but it is named explicitly here, before the result is seen, so it cannot be raised only if convenient later.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Unchanged from Hypothesis R §1: a session's Value Area (the ~70%-of-volume price range around the session's
Point of Control) represents where genuine two-sided participation agreed on fair value. Price closing below
the *prior* session's Value Area Low without confirming follow-through participation is an unconfirmed probe;
the auction's own price-discovery process tends to pull price back toward the range where real transaction
agreement already occurred, over a multi-day (not single-day) horizon. Named loser: participants who sell or
short into an unconfirmed Value Area breakdown without checking whether genuine, broad participation supports
the new level.

**Why 5-day specifically, not 1-day**: R's own corrected result suggests the auction-rejection process, if
real, plays out over several sessions rather than resolving by the next single day — consistent with the
mechanism itself (correcting a mispriced probe is a process, not an instantaneous correction) and with
Discovery's own original 20-day check showing nothing (the correction has a middle horizon, neither
immediate nor month-long).

## 2. Mechanism-timeframe compatibility check (RESEARCH_RULES.md §0.16)

Unchanged from Hypothesis R §2: session-dynamics-scale mechanism, multi-day resolution window, already-owned
1-minute OHLCV data, no new data required.

## 3. Signal definition — fixed before this trial is run

**Data, session definition, Value Area construction**: identical to Hypothesis R §3 — 1-minute continuous
front-month OHLCV, 2020-2023 development block, full calendar-day sessions, 5.0-point buckets, 70% Value Area,
`compute_value_area` reused unchanged.

**Signal**: on trading day *t*, classify `breakout_down` if close(*t*) < VAL(*t*-1) (prior session's Value Area
Low), exactly as in R.

**Bet definition — corrected from the start, per R's own finding**: `breakout_down` days are NOT each treated
as independent bets. Bets are constructed via **greedy non-overlapping selection**: scan `breakout_down` days
in chronological order; a day qualifies as a new bet only if at least 5 trading days have elapsed since the
previously selected bet's day (i.e., its 5-day forward-return window does not overlap the prior bet's). This
is the exact method validated in R's correction (`scripts/hypothesis_r_effective_bet_correction.py`), reused
unchanged, and additionally maps onto a realistic one-position-at-a-time execution assumption.

**Trade specification**: LONG entry at close(*t*) for each selected bet; exit at close(*t*+5).

## 4. Baseline and significance testing

`block_bootstrap_mean` on the effective (non-overlapping) bet return series, block size = 1 (the effective
bets are already non-overlapping by construction, so no further block-autocorrelation adjustment is needed —
a genuine methodological simplification earned by the corrected bet definition, not a weakening of rigor).
5,000 bootstrap resamples, seed=0, two-sided, α=0.05.

## 5. Decision rule, fixed in advance

**H_S (5-day Value Area breakdown rejection) is supported if:**
1. The effective-bet mean return is statistically significant (α=0.05, positive) **and**
2. Exceeds the 2.0 MNQ point materiality floor.

**Single condition, unlike R's joint two-arm requirement** — this hypothesis makes only the 5-day claim, so
only the 5-day arm is evaluated. **Not supported** if either sub-condition fails.

**Regime reporting (descriptive, not part of the decision rule, per established project convention)**: report
by year and ex-2020, exactly as R did. The 2022-weakness hypothesis stated in §0 is **not** resolved by this
report regardless of outcome — confirming or reproducing 2022's weak point here does not test *why* it occurs,
only documents whether it recurs under the corrected bet definition.

## 6. What would NOT count as a fair test

- Adjusting the bucket size, Value Area percentage, session definition, bet-clustering gap (5 trading days),
  or materiality floor after seeing results.
- Reintroducing the 1-day arm from Hypothesis R as an alternative path to "supported" if the 5-day arm alone
  fails — R already closed that joint claim as not supported; this hypothesis stands or falls on the 5-day
  arm alone.
- Adding 2022 as an excluded or down-weighted year in the primary decision rule after seeing an unfavorable
  result — the full-sample effective-bet result is the primary test; regime breakdown is descriptive only.
- Using 2024 or 2025 data.

## 7. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to **45/45** of the
declared Phase 5-9 budget — the last trial under the number declared in `PHASE2_SPLIT_DESIGN_AND_VARIANT_BUDGET.md`
§3. Per that document, this is a planning discipline, not a hard technical stop, but reaching the declared
ceiling on this trial is noted plainly, not silently exceeded without comment.
