# XAU/USD Phase 7 — H47 Execution Layer: Does a Longer Holding Period Capture More of the Breakeven-Inflation Effect?

**Status: pre-registered, frozen before any result is computed.** Stage 2 execution-layer research (RESEARCH_RULES.md
0.2/0.14) on the now-validated breakeven-inflation entry signal (H43→H44→H45→H46→H47, consolidated in
`reports/XAUUSD_BREAKEVEN_INFLATION_CONSOLIDATED_STATUS.md`) — not a new claim about whether the entry signal
is real (settled), but the first execution-layer question asked of it: is the 1-day hold, used throughout
H43-H47 purely because it was H43's original arbitrary construction (never itself derived from an execution
study), actually the best exit design?

## 1. Motivation and mechanism

H43-H47 all measure `gold_return` as the SAME-direction 1-day-forward return following a large breakeven-
inflation move. This was never tested against alternatives — it was simply the natural first construction.
Two competing mechanism-grounded possibilities, stated before any result is seen: (a) breakeven-driven
inflation-expectation repricing in a fundamentals-driven asset like gold could plausibly be a **slower-moving
effect** than 1 day fully captures, in which case a 2-3 day hold should show a LARGER cumulative effect; or
(b) the effect could be **front-loaded and mean-reverting** (an initial overreaction that partially unwinds),
in which case a longer hold should show a SMALLER or even negative incremental effect beyond day 1. Both are
plausible and mechanism-consistent — this is a genuine, undirected empirical question, not a search for a
specific answer.

## 2. Construction, fixed in advance

- **Signal**: exactly H47's own frozen construction — `|breakeven_change| ≥ 0.0300` (H45's dev-block
  75th-percentile value), direction = `sign(breakeven_change)`.
- **Data**: the full combined 2008-2022 period (dev + validation together) — the entry signal's own
  significance is already independently established via the proper dev/validation split (H43-H47); this
  execution-layer question uses the full already-touched sample, matching the precedent already set for
  Stage 2 execution-structure research on H_S (MNQ track) — the 2023+ one-shot holdout remains untouched.
- **Holding periods tested**: 1 day (H43-H47's own baseline, for direct comparison), 2 days, 3 days, 5 days —
  cumulative signed gold return from the signal day's close to close N trading days later.
- **What is reported**: mean signed return, Sharpe ratio, and block-bootstrap significance at each holding
  period, compared directly against the 1-day baseline.

## 3. Decision rule

No SUPPORTED/NOT SUPPORTED framing — this is a comparative execution-design question, not a hypothesis test
about whether an edge exists. The holding period with the best risk-adjusted (Sharpe) and cost-adjusted
(mean return per day held, since a longer hold ties up capital longer) profile is reported as the better
execution design, with an explicit acknowledgment that "better in this sample" is not the same as "validated
better" — any adopted change would itself need its own out-of-sample confirmation before being trusted for
deployment, exactly as H46/H47 already did for the entry threshold itself.

## 4. Variant budget

Not logged against the variant budget — Stage 2 execution-structure diagnostic on an already-validated
candidate, matching the precedent set by H_S's own budget-free execution-layer research (delayed-confirmation
entry, early exit, hybrid stop) earlier this session.
