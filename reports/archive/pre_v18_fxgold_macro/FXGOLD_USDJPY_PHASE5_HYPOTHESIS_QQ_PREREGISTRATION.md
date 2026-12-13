# FX & XAU/USD Track — USD/JPY Phase 5 — Hypothesis QQ Pre-Registration: JOLTS Quits Rate (JTSQUR) — Labor-Market-Confidence/Discount-Rate Channel

**Status: PRE-REGISTERED, BEFORE ANY RESULT IS COMPUTED.** Fixed before
`scripts/phase5_hypothesis_fxgold_usdjpy_qq_jolts_quits_rate.py` is run. Neither the development nor the
validation block has been examined.

## Background

Third USD/JPY trial this round (following OO/Housing Starts and PP/Durable Goods, both NOT SUPPORTED),
continuing to complete deliberately-deferred cross-pair replications now that the budget has been raised.
JOLTS Quits Rate (JTSQUR) was already tested on EUR/USD (Hypothesis HH, **NOT SUPPORTED**, wrong-signed and
weak both gates) with that pre-registration explicitly disclosing it was "tested EUR/USD-first given USD/JPY's
own critically scarce budget." Confirmed via full-text log search that JTSQUR has never been tested for
USD/JPY.

## Mechanism (RESEARCH_RULES.md §0.6 — name the loser)

JOLTS Quits Rate — the fraction of employed workers who voluntarily leave their jobs each month — is a
labor-market CONFIDENCE/tightness measure, genuinely distinct from ICSA's own layoff-flow (already tested on
USD/JPY, Hypothesis EE, NOT SUPPORTED) measure: workers quit voluntarily specifically when they are confident
of finding a comparable or better position, making this a forward-looking gauge of labor-market strength from
the worker's own side, not merely the absence of layoffs. Via the standard discount-rate channel: a rising
quits rate → tighter, more confident labor market → less Fed rate-cut urgency → dollar strength → USD/JPY
rises (JPY-per-USD convention, predicted positive). Named loser: a trader ignoring this specific
labor-confidence signal who is structurally slower to reprice USD/JPY's own policy-path expectations.

## Data

`data/external_macro/fred_jtsqur.csv` (already owned — RESEARCH_RULES.md 0.11 reuse). Monthly resolution. Predictor is
the month-over-month LEVEL CHANGE (not log growth), since JTSQUR is already a bounded percentage — matching
EUR/USD-HH's own exact convention.

## Construction

Mirrors EUR/USD-HH's own exact construction (RESEARCH_RULES.md 0.11), substituting `symbol="usdjpy"` and flipping the
predicted sign to POSITIVE (USD/JPY's own JPY-per-USD quoting convention, the mirror-opposite of EUR/USD's own
USD-per-EUR convention).

## Decision Rule (frozen, two gates)

- **Gate 1** (dev block, 2008-2021): level change POSITIVE and p < 0.05.
- **Gate 2** (validation block, 2022-2024, reported regardless of Gate 1 for transparency): level change
  POSITIVE and p < 0.05.
- **Overall**: SUPPORTED only if both gates pass.

## Novelty (RESEARCH_RULES.md 0.19/0.22)

Genuinely new for USD/JPY — first test of this predictor for this pair (confirmed via full-text log search).
Not a reopening of EUR/USD-HH (a different pair, tested on its own merits per 0.12).
