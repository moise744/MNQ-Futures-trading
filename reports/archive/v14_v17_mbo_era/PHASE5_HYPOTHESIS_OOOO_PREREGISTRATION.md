# MNQ — Phase 5 — Hypothesis OOOO Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the sixth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 117 of 135 used before this trial, 18 remaining — 17 remaining after this one.

---

## 1. Mechanism and motivation

**Efficiency-ratio extension reversion — a genuinely fresh entry signal, not a further refinement of the
Bollinger-touch construction.** This deliberately closes out the trail-parameter-search axis on the LLLL/MMMM/
NNNN signal (NNNN's own result explicitly closed that axis, RESEARCH_RULES.md v17.278) and pivots to a new base
mechanism, per the owner's own explicit "extensive research, keep finding edges" mandate (plural edges, not
endless refinement of one signal).

**Mechanism**: a Kaufman-style efficiency ratio — net price displacement over a rolling window, divided by the
sum of that window's own bar-by-bar absolute ranges (a measure of how "efficiently," i.e. directly, price has
moved versus how much back-and-forth it took to get there) — computed continuously over a 20-bar rolling
window (matching this family's own established band-window convention for comparability, not cherry-picked).
**When this ratio reaches an extreme (top-decile) value, indicating the market has just completed an unusually
efficient, one-directional run**, this hypothesis predicts **reversion** against that run's own direction —
directly analogous in *theme* to the already-validated Bollinger-touch reversion (an "extension predicts
reversion" mechanism), but using a **materially different measure of extension**: net-displacement-over-path-
length, not distance-from-a-rolling-mean-in-standard-deviation-units. A Bollinger band and an efficiency ratio
can and do diverge — a band touch requires only the *current price level* to be extreme relative to its own
mean, while an efficiency ratio requires the *entire recent path* to have been efficient, penalizing choppy
back-and-forth moves that also happen to end at an extreme price level. These are genuinely different
populations of "extreme" events, not two labels for the same one.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: inspired by, not copied from, the corpus's
own efficiency-ratio trend/chop-classifier seed (a Kaufman-style construction, distinct from every named BK
system) — this hypothesis is an original, independently-specified reversion rule, not a reimplementation of
any specific BK construction.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: momentum-chasing participants who extrapolate a recent, unusually
directional run (mistaking genuine efficient movement for a durable trend rather than a short-term liquidity
imbalance) are the structural losers once that run's own momentum exhausts and price reverts — the same
general loser population already established for the Bollinger-touch signal, tested here via a structurally
different detection mechanism.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11).

## 2. Construction, fixed in advance

- **Bars**: 1-minute, RTH only (09:30–16:00 ET), matching this family's own established convention.
- **Efficiency ratio, computed causally over a 20-bar rolling window**: `ER = |close[i] - close[i-20]| / sum(|close[j] - close[j-1]| for j in i-19..i)`. Bounded in [0, 1]; 1 means the window moved in a straight line, near-0 means heavy back-and-forth with little net progress.
- **Threshold**: the **90th percentile** of the development block's own ER distribution, frozen from dev-block
  data only, applied unchanged to validation (matching this family's own established freeze-then-filter
  convention, e.g. HHHH's own 99th-percentile trade-size threshold, WWW/XXX's own fixed band parameters).
- **Signal**: a bar where ER first crosses above this frozen threshold (the moment the extreme-efficiency
  condition is first met, not re-triggering on every subsequent bar while ER remains elevated).
- **Direction**: reversion against the sign of the net displacement over the same 20-bar window (i.e., fade
  the direction the efficient run has just been moving in).
- **Entry**: the next bar's own open.
- **Stop**: a small, mechanism-derived, bar-based stop — the signal bar's own opposite extreme (matching this
  family's own original small-stop convention, e.g. SSS/WWW's own tight bar-extreme stop, not yet an
  ATR-scaled stop, since this is a genuinely new signal and the ATR-widening question is itself a distinct,
  separately-testable follow-up per this family's own established isolated-variable precedent).
- **Hold**: maximum 10 minutes, matching this family's own established convention; time-exit at the close of
  the 10th bar if neither stop nor an early exit is hit.
- **Sample/split**: development block (2020-2023), validation block (2024) only if both dev gates pass —
  matching this family's own established 3-gate structure.

## 3. Decision rule (matching this family's own established structure)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean` on the signed trade return, PASS requires p<0.05 AND
correctly signed (positive — reversion direction).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: identical frozen construction on 2024, PASS
requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The ER window (20 bars), threshold (90th percentile,
dev-frozen), stop (signal bar's own opposite extreme), and hold window (10 minutes) are all frozen as of this
document.
