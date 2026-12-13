# Phase 5 — Hypothesis CCCCCC Pre-Registration: First Touch of the Prior Trading Day's Own RTH High/Low Predicts CONTINUATION Through the Level

**Status: PRE-REGISTERED, frozen before any validation-block data is examined.** Nothing in this document may
be changed after Gate 2 (validation) is run (RESEARCH_RULES.md 0.7/0.20). MNQ variant budget before this trial: 157
of 175 used, 18 remaining.

## 0. A genuinely new mechanism family, and a disclosed Discovery-phase sign reversal (RESEARCH_RULES.md 0.7, 0.20)

**Novelty**: this is the FIRST hypothesis in this project's entire history to use the **prior trading day's own
RTH high/low** as a reference/reaction level. Confirmed via a full keyword search of
`reports/variant_budget_log.jsonl` (162 prior entries) for `prior_day_high`, `prior_day_low`, `yesterday`,
`reference_level`, `support_resistance`, and related terms — zero hits. Every already-tested "level-touch"
construction in this project uses either a statistical band (H_WWW/H_XXX's own Bollinger Bands), a
psychological round number (H_BBBB), a volume-weighted average (H_TTT's own VWAP), or a range formed on the
SAME day (H_GGGGG's/the closed Hypothesis C's own opening-range breakout) — none uses a level tied to a
specific PRIOR day's own actual price action. Directly inspired by, **not** a reimplementation of, the Kathy
Lien Research Foundation corpus's own "previous-day high/low as a day-trading reference level" concept
(RESEARCH_RULES.md 0.24/0.25 — an original, independently-specified construction: first-touch identification, a fixed
30-minute forward-reversion measurement, and a year-by-year robustness check, none of which were specified in
the source material).

**Disclosed Discovery-phase sign reversal, matching the already-established H_UUUUU precedent exactly**: the
original mechanism hypothesis (`scripts/prior_day_high_low_reversion_evidence_gathering.py`) predicted
**REJECTION** (mean reversion away from the level, on the reasoning that a concentration of resting orders at
a memorable prior-day extreme would absorb and reverse the first approach). The Discovery-phase result
decisively rejects this predicted direction and instead finds the **opposite** — a first touch of the prior
day's own high or low predicts **CONTINUATION** through the level, not rejection:

| Scope | n | mean aligned move (predicted REJECTION direction) | p |
|---|---|---|---|
| Full dev block (2020-2023) | 1,009 | **−27.92pt** | 0.0000 |
| Resistance touches only | 552 | −27.66pt | 0.0000 |
| Support touches only | 457 | −28.24pt | 0.0000 |
| 2020 | 245 | −31.57pt | 0.0000 |
| 2021 | 246 | −24.65pt | 0.0000 |
| 2022 | 265 | −33.96pt | 0.0000 |
| 2023 | 253 | −21.26pt | 0.0000 |

**This is not a near-miss or an ambiguous pattern — it is a decisive, remarkably consistent reversal of the
originally predicted sign**: both level types (resistance and support) agree, and all four individual years
are independently significant at p=0.0000 in the SAME (continuation) direction, with a tight, consistent
magnitude (−21 to −34pt per year) — none of this session's own already-documented single-year-artifact
signatures (e.g., H_WWWWW's own 2020-driven decay) are present here. Per RESEARCH_RULES.md 0.7's discipline, this
Discovery-phase reversal is disclosed explicitly and is what motivates the CORRECTED predicted sign below —
it is not presented as if continuation had been the original prediction.

## 1. Mechanism (RESEARCH_RULES.md 0.6, corrected direction)

A concentration of resting orders naturally accumulates just beyond yesterday's own RTH high/low — stop-loss
orders from traders who faded that level yesterday (placed just beyond it, where a fresh breach would trigger
them), and momentum/breakout traders' fresh entries triggered specifically by price reaching a level with
visible historical significance. Rather than absorbing the first approach and causing a rejection, this
concentration of *stop* orders (as opposed to passive limit orders) mechanically FUELS continuation once
triggered — a "stop-run into continuation" dynamic, distinct from, and the opposite mechanism story to, a
level acting as a passive support/resistance wall. **Named loser**: a trader assuming yesterday's high/low is
a stable level that will cause a bounce, fading the first touch, when in fact the concentration of resting
STOP orders just beyond it gets triggered and mechanically fuels further continuation once reached.

## 2. Data and construction (frozen, RESEARCH_RULES.md 0.7)

- **Sample**: MNQ 1-minute continuous front-month, dev block 2020-01-01 → 2023-12-31 (already examined during
  Discovery, per RESEARCH_RULES.md 0.20's explicit allowance), validation block 2024-01-01 → 2024-12-31 (genuinely
  blind, untouched until Gate 2).
- **Prior-day levels**: the prior trading day's own RTH (09:30–16:00 ET) high and low, strictly causal (known
  in full before today's own RTH open) — `build_daily_levels` in
  `scripts/prior_day_high_low_reversion_evidence_gathering.py`, reused verbatim.
- **Touch event**: the FIRST 1-minute RTH bar each session whose own high reaches the prior day's own high
  (a resistance touch) — and, separately, the first bar whose own low reaches the prior day's own low (a
  support touch). Both event types are pooled into a single test (as already examined during Discovery, where
  both types independently showed the same effect).
- **Target**: the touch price minus (for resistance) or the forward close minus the touch price (for support)
  — i.e., `aligned_move` as already defined in the Discovery script, but with the **predicted sign now
  corrected to NEGATIVE** (continuation through the level) instead of the originally-hypothesized positive
  (rejection) — reusing the identical `find_first_touches` function, only the predicted sign in the decision
  rule changes.
- **Horizon**: 30 minutes forward from the touch bar (`HORIZON_MINUTES=30`), matching the already-examined
  Discovery construction exactly — not re-tuned.
- **Statistical test**: one-sample t-test against 0 (`scipy.stats.ttest_1samp`), matching the Discovery
  script's own already-used test exactly — reused, not changed, for direct comparability with the
  already-examined dev-block result above.

## 3. Decision rule (frozen)

- **Predicted sign: NEGATIVE** (continuation through the level — the corrected direction, per §0 above).
- **Gate 1 (dev block, already examined during Discovery — RESEARCH_RULES.md 0.20's explicit allowance)**: mean
  `aligned_move < 0` **AND** `p < 0.05`. **Already known: mean=−27.92pt, p=0.0000 — PASS, decisively.**
- **Gate 2 (validation block, 2024, genuinely blind)**: apply the identical, unmodified construction (same
  30-minute horizon, same touch-detection logic, no re-derived threshold of any kind) to the 2024 data. Within
  the resulting touch-event population: mean `aligned_move < 0` **AND** `p < 0.05`.
- **Overall SUPPORTED only if both Gate 1 and Gate 2 pass.**

## 4. Variant budget

To be logged as `H_CCCCCC_prior_day_high_low_continuation_mnq` once run. MNQ variant budget before this
trial: 157 of 175 used, 18 remaining.
