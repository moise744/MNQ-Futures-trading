# Phase 8 — Hypothesis S Strategy Engineering: Stop Methodology and Position Sizing

**Not a new hypothesis test.** Stage 2 strategy engineering (RESEARCH_RULES.md §0.14) on the already-SUPPORTED
Hypothesis S: derives a stop from the mechanism itself (never an arbitrary distance), tests how it actually
interacts with the trades already measured, and computes the resulting position sizing — an output of the
mechanism's own characteristics, not a precondition (v16.0's capital-neutral-until-Stage-2 principle).

## 1. Stop methodology, derived from the mechanism

H_S's thesis: a close below the prior session's Value Area Low is an *unconfirmed* probe that gets rejected. The
natural invalidation condition — the fact that means "the reason I entered is no longer true" — is price making
a **new, deeper low than the breakout day's own session low**: that would mean the breakdown continued
(confirmed), not that it was rejected. Candidate stop: the breakout day's own low, minus one Value Area bucket
(5.0 points) as a noise buffer — not an arbitrary number, reusing the mechanism's own bucket granularity.

**Resulting stop distance**: median 51.25 pts ($102.50/contract), mean 69.94 pts, ranging from 7.50 to 285.50
pts. **This is a wide stop** — directly the kind of situation RESEARCH_RULES.md v16.0's revised §0.1 was written for:
under the old, removed $400/6-point Stage 1 filter, this mechanism's stop would have been rejected before its
statistical validity was ever assessed, for a reason unrelated to whether the edge is real.

## 2. Does this stop actually help? Checked, not assumed (RESEARCH_RULES.md §0.2 — trade management is discovered, not assumed)

| | Value |
|---|---|
| Bets stopped out before day+5 | 135 of 171 (**78.9%**) |
| Of those stopped-out bets, fraction that would have finished positive anyway by day+5 | **54.8%** |
| Mean return, no-stop (H_S's own tested result) | +84.96 pts |
| Mean return, with this stop | **+24.29 pts** |
| Worst single trade, no-stop | −1,387.00 pts |
| Worst single trade, with this stop | −285.50 pts |

**This specific stop is a net negative on average return**: nearly 80% of trades get stopped out before the
5-day exit, and more than half of those would have recovered to a positive outcome if left alone. This is
mechanism-consistent, not a coincidence: the thesis itself is that an unconfirmed probe often continues probing
lower *before* reverting — a stop placed right at the initial low is triggered by exactly the kind of normal,
expected continued-probing behavior the mechanism describes, not a sign the thesis has failed. **It does control
tail risk substantially** (worst trade improves from −1,387 to −285.50 pts) — a real, standard risk/return
tradeoff, not a clean win or loss either way. Whether the resulting risk-adjusted (not just raw mean) profile is
actually better with or without this stop has not been computed here and is a legitimate open question, not
asserted in either direction.

**This candidate stop is not adopted or rejected here** — per RESEARCH_RULES.md §0.2, trade management is determined by
head-to-head testing, and only one candidate (breakout-day-low minus one bucket) has been tested. A wider stop,
a volatility-scaled stop, or no stop at all (relying on position sizing alone for risk control) are untested
alternatives, not ruled out by this single check.

## 3. Position sizing, derived from the stop distance (RESEARCH_RULES.md §0.1/0.14, v16.0)

| Capital | Risk/trade | Risk budget | Contracts at median stop (51.25 pts) | Tradeable at 1-contract minimum? |
|---|---|---|---|---|
| $400 | 3% | $12.00 | 0.12 | **No** |
| $2,000 | 3% | $60.00 | 0.59 | **No** |
| $10,000 | 2% | $200.00 | 1.95 | **Yes** |

**This mechanism, as engineered so far, does not fit a $400 account at 1 contract** — a real, honestly-reported
consequence of its own wide, mechanism-determined stop, computed here as an output (per v16.0), not used to
reject the mechanism itself (which was already validated at Stage 1 before this question was ever asked).
Meaningfully more capital (roughly $10K+ at a conservative risk percentage, using the untested naive stop above)
would be required for this specific stop/sizing combination to clear 1 contract — this is a live example of
exactly the scenario v16.0's revision log anticipated: a mechanism whose correct stop is wide "may simply
require more capital... a fact to be discovered and reported at Stage 2, not a reason to have never tested it."

## 4. Disposition

Diagnostic/strategy-engineering, not logged against the variant budget. Genuinely useful, mixed findings: the
mechanism's natural stop is wide (as expected, and no longer disqualifying under v16.0); the one specific stop
candidate tested actively hurts average return due to a high, mechanism-consistent false-stop-out rate, though
it meaningfully caps tail risk; and $400 capital does not currently fit this mechanism at 1 contract under
either config tested. **None of this reopens H_S's own Stage 1 result** — it is exactly the kind of Stage 2
information the v16.0 framework exists to surface honestly, separate from whether the edge itself is real.

**Untested Stage 2 follow-ups, not pursued here**: a wider or volatility-scaled stop (e.g., a multiple of ATR,
per RESEARCH_RULES.md §0.18's still-open ATR research question); risk-adjusted (Sharpe-based, not just raw-mean)
comparison of stop vs. no-stop; and formal Operational Deployment Readiness checks (RESEARCH_RULES.md §0.14) beyond
this cost/stop arithmetic.
