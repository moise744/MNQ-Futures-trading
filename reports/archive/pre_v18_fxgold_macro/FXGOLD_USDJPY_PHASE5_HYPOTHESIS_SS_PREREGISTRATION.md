# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis SS Pre-Registration: JOLTS Job Openings Rate (JTSJOR) — Employer-Side Labor-Demand/Discount-Rate Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_ss_jolts_job_openings.py` is run. Neither the development nor the
validation block has been examined.

## Background

Fifth USD/JPY trial this stretch, completing the cross-pair replication of EUR/USD's own already-closed JOLTS
family. Job Openings Rate (JTSJOR) was already tested on EUR/USD (Hypothesis NN, that pair's own absolute
final trial under its then-declared 40-trial budget) and on GBP/USD (also Hypothesis NN) — both **NOT
SUPPORTED**. Confirmed via full-text log search that JTSJOR has never been tested for USD/JPY, closing out the
last real-economy discount-rate-channel gap identified this stretch (alongside OO/PP/QQ/RR, all already NOT
SUPPORTED) before this track moves to a genuinely different mechanism type.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

JOLTS Job Openings Rate measures the EMPLOYER side of labor demand (unfilled positions as a share of total
employment plus openings) — genuinely distinct from JTSQUR's own worker-side confidence measure (already
tested, Hypothesis QQ, NOT SUPPORTED): a firm posting more openings reflects its own demand for labor
independent of whether workers feel confident enough to quit into it. Via the standard discount-rate channel:
rising job openings → tighter, more demand-driven labor market → less Fed rate-cut urgency → dollar strength →
USD/JPY rises (JPY-per-USD convention, predicted positive, matching this stretch's own established sign
convention). Named loser: a trader ignoring employer-side labor demand who is structurally slower to reprice
USD/JPY's own policy-path expectations.

## Data

`data/external_macro/fred_jtsjor.csv` (already owned — RESEARCH_RULES.md 0.11 reuse). Monthly resolution, level
change (matching EUR/USD-NN's own exact convention).

## Construction

Mirrors EUR/USD-NN's own exact construction (RESEARCH_RULES.md 0.11), substituting `symbol="usdjpy"` and flipping the
predicted sign to POSITIVE (USD/JPY's own JPY-per-USD quoting convention).

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): level change POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): level change
  POSITIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new for USD/JPY — first test of this predictor for this pair (confirmed via full-text log search).
Not a reopening of EUR/USD-NN or GBP/USD-NN (different pairs, each tested on its own merits per 0.12).
