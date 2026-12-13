# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis X Pre-Registration: US Presidential Election-Year Seasonality

**Track:** FX & XAU/USD, pair: **USD/JPY**. **Phase:** 5, trial 24 of the declared 40. **Status:** FROZEN
before any result is seen (RESEARCH_RULES.md 0.20).

## 1. Candidate and mechanism family — a genuinely new calendar dimension: year-identity, distinct from month-identity and day-of-month-position

Hypotheses E/S/S tested calendar-*month*-identity seasonality (is April specifically different). Hypotheses
M/T/T/V tested day-of-month-*position* seasonality (turn-of-month). **This hypothesis tests a third,
structurally distinct calendar dimension: year-*identity*** — is a US presidential election year specifically
different from a non-election year, independent of which specific month or day-of-month it is. A genuinely
new construction per RESEARCH_RULES.md 0.19, using zero new data (US presidential election years are a fixed, publicly
known historical fact requiring no data download).

Sourced from Kathy Lien Research Foundation seed #88 (`FXGOLD_PHASE1_KATHY_LIEN_METHODOLOGY_STUDY.md` §2j):
**"the dollar rallied in 9 of 11 [presidential] election years"** (a companion claim in the same seed — "S&P
has not declined in a reelection year since 1952" — uses a narrower, reelection-specific label and is out of
scope here; explicitly disclosed as a distinct, not-identical calendar label from the "election year" claim
being tested, per the seed's own text conflating the two without fully separating them). Per RESEARCH_RULES.md 0.12/
0.15, this is a rank-6 hypothesis-generation source only — tested fresh on this project's own independently-
verified data, never assumed true because a practitioner cited a historical count.

## 2. Mechanism, named participant, and sign

**Mechanism**: no single decisive causal story is offered, matching the disclosure standard already applied to
this track's other calendar hypotheses (E, M). Plausible candidate explanations include reduced pre-election
policy uncertainty resolution favoring risk assets and the dollar, fiscal/campaign-spending-driven demand
effects, or a purely statistical artifact of a small historical sample (11 election years cited, spanning
decades) with no true underlying mechanism. This is an explicitly weaker, purely empirical/statistical claim
rather than a mechanism-grounded one (RESEARCH_RULES.md 0.15's "neither auto-rejected nor auto-accepted" standard for
calendar claims, applied here exactly as for Hypotheses E and M).

**Named participant**: no single, specific counterparty is named — an explicit, disclosed departure from this
track's usual "name the loser" standard (RESEARCH_RULES.md 0.6), matching Hypotheses E and M's own disclosure.

**Sign, stated in advance**: **positive** — USD/JPY's own daily returns during a US presidential election year
are predicted to be higher, on average (dollar strength), than during non-election years.

## 3. Construction — frozen

For every trading day `t` in the development block, compute `daily_ret[t] = ln(close[t]) − ln(close[t-1])`.
**Group A = election years** — calendar years in which a US presidential election is held: **2008, 2012,
2016, 2020** within the development block; **2024** within the validation block (US presidential elections
occur every 4 years, a fixed, publicly known historical fact, no data download required). **Group B = all
other (non-election) years.**

**Statistical tool**: `block_bootstrap_difference` (`engine/features/significance.py`), the same tool already
used for Hypotheses E and M's own calendar tests — a difference-of-group-means test, not a predictor-vs-
forward-return correlation. `block_size=5` (a trading week), matching this track's own already-established
convention for this test type, disclosed as a judgment call, not a fitted parameter.

## 4. Sample period and split — identical to prior USD/JPY hypotheses, not re-chosen

Development block: 2008-01-01 to 2021-12-31 (4 election years: 2008, 2012, 2016, 2020 — a materially larger
qualifying sample, ~1,000 trading days, than either of this track's own prior calendar hypotheses' own
restricted-group sizes). Validation block: 2022-01-01 to 2024-12-31 (1 election year: 2024 — a genuinely
small sample, disclosed in advance exactly as this track's own established standard requires for any
small-sample validation gate). Holdout: 2025-01-01 to present, reserved, untouched.

## 5. Statistical test and decision rule

Gate 1 (dev block): `block_bootstrap_difference(election_year_returns, non_election_year_returns,
block_size_a=5, block_size_b=5)`, α=0.05, one-tailed positive (election-year mean > non-election-year mean).
Gate 2 (validation block): identical construction, run and reported regardless of Gate 1's outcome for
transparency, decisive only if Gate 1 first passes. **Disclosed in advance**: Gate 2's own election-year group
is drawn from a single calendar year (2024), a genuinely small basis for a seasonal claim — any Gate 2 result
should be read with this caveat explicit, matching Hypothesis E's own established small-sample-validation
disclosure standard.

- Gate 1 fails → NOT SUPPORTED.
- Gate 1 passes, Gate 2 fails → NOT SUPPORTED.
- Both pass → SUPPORTED at the raw-edge level (0.2 — not a strategy; and, given the small Gate 2 sample, any
  SUPPORTED disposition here would itself warrant treating this as weaker evidence than a comparable
  correlation-based hypothesis, matching Hypothesis E's own explicit disclosure).

## 6. Variant-budget logging

`hypothesis_id="FXGOLD_USDJPY_X_election_year_seasonality"`, phase 5, trial 24 of the declared 40.

## 7. What this pre-registration explicitly does not claim

Raw edge only (0.2) — no entry timing, no execution modeling, no cost analysis, no position sizing. No causal
mechanism or named loser is asserted (§2, an explicit, disclosed departure from this track's usual standard,
consistent with RESEARCH_RULES.md 0.15's non-auto-rejection of calendar-pattern claims). RESEARCH_RULES.md 0.7's staleness
gate applies with particular force to any calendar/seasonal finding.
