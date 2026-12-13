# Phase 5 — Hypothesis H: Mechanism Development + Pre-Registration
## Turn-of-the-Month Effect on MNQ

**Status: mechanism developed and stated below; pre-registration fixed BEFORE any result is computed.**
Not from the original Phase 1 catalog — like Hypothesis F, a new candidate motivated by Entry #9's own
methodological caution (a calendar effect needs a stated, scheduled, causal reason, never a scan for the
best day). Developed after Hypotheses A–G exhausted every readily-testable candidate from the original
Phase 4 prioritization (`PHASE4_PRIORITIZED_RESEARCH_QUESTIONS.md` §10).

## 0. Why this candidate, and an honest staleness/power framing upfront

**Mechanism, staleness, and power are all stated before any result exists, following the same discipline as
Hypothesis F**: the "turn of the month" effect (Ariel, 1987, *Journal of Financial Economics*: equity
returns are disproportionately positive across the last trading day of one month and the first few trading
days of the next) is a long-published, well-known academic finding — not an uncrowded discovery. Structurally
similar to Hypothesis F in sample size (a once-per-month event, so a similarly modest sample is unavoidable,
not a design choice) — the same power caveat from `PHASE5_POWER_ANALYSIS.md` applies here in advance, not
discovered after the fact.

## 1. Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

Scheduled, price-insensitive institutional flows — retirement/401(k) plan contributions, pension fund
rebalancing, and month-end/month-start systematic asset-allocation adjustments — concentrate demand for
equity-index-linked instruments specifically around calendar month boundaries, largely independent of any
information about fair value. **Named loser**: liquidity providers and sellers who must absorb this
predictable, concentrated, price-insensitive demand, in effect being compensated (via a less favorable
average execution price during the window) for accommodating flow that carries a scheduling constraint but
no informational content. This is a compensation/structural-flow mechanism, in the same family as Hypothesis
F's risk-premium story, not a behavioral-error one.

## 2. Signal definition (fixed, not tuned)

- **Data**: daily bars, front-month continuous, roll-adjusted, 2020–2023 development block only.
- **Window definition**: Ariel's own original convention — the last trading day of month *M* through the
  third trading day of month *M+1* (a 4-trading-day window), not a variant chosen to fit this data.
- **Signal**: LONG, entered at the close of the trading day immediately before the window starts (the
  second-to-last trading day of month *M*) — one signal per calendar month, 2020–2023 (up to 48 months,
  fewer if the corpus's first/last month doesn't provide a full window).
- **Horizons**: 1, 4, 6, 10 trading days forward. Horizon 4 is the core prediction (the full documented
  Ariel window). Horizons 6 and 10 are a **mechanism-consistency check**, identical in spirit and precise
  definition to Hypothesis F's: if a later horizon's excess over baseline "dwarfs" horizon 4's (exceeds it
  by more than 2× AND is itself ≥ the materiality floor), that indicates a general drift effect, not
  specifically the turn-of-month mechanism, and H is not considered supported even if horizon 4 alone is
  nominally significant.

## 3. Baseline this must beat

Unconditional mean forward return at each horizon across every day in the 2020–2023 window — same
convention as Hypotheses B, E, F, and G.

## 4. Significance testing

`block_bootstrap_mean`, block size = 2 trading days — same reasoning as Hypothesis F: adjacent turn-of-month
events are roughly a month apart and not meaningfully autocorrelated with each other, unlike the
same-trend-burst clustering that motivated a larger block size for the technical signals (A/B/D). Two-sided
test, α = 0.05.

**Power limitation, stated in advance**: at most 48 events exist in the entire development block — a small
sample, comparable to Hypothesis F's 31. This test will have limited statistical power, and a null result is
correspondingly less informative than a null from a larger-sample test, exactly as already demonstrated
quantitatively in `PHASE5_POWER_ANALYSIS.md`.

## 5. Decision rule, fixed in advance

**H_H (turn-of-month effect) is supported if:**
1. Horizon 4 is statistically significant (α=0.05), positive, and exceeds the baseline by the materiality
   floor below.
2. **Economic materiality**: excess over baseline at horizon 4 ≥ **2.0 MNQ points** — the same floor used
   throughout every Phase 5 hypothesis in this project.
3. **Mechanism-consistency check**: neither horizon 6 nor horizon 10's excess over baseline may dwarf
   horizon 4's, using the identical precise definition from Hypothesis F (exceeds by >2× **and** is itself
   ≥ materiality floor).

If not met, **H_H is falsified at this specification** — closed, not queued for a different window
definition (e.g., a 5-day Ariel variant) after seeing results.

## 6. Variant budget

1 trial. Logged via `engine.variant_budget.log_trial`, bringing the cumulative count to 10/45 once run.
