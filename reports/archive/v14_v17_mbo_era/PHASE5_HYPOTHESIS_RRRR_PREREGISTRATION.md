# MNQ — Phase 5 — Hypothesis RRRR Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the tenth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 120 of 135 used before this trial, 15 remaining — 14 remaining after this one.

---

## 1. Mechanism and motivation

**A genuinely multi-timeframe raw-edge test (RESEARCH_RULES.md §0.16's A/B/C layering, never yet tried in any form in
this small-stop family) — does a 1-minute bar's own directional move, when it runs COUNTER to the prevailing
60-minute trend, predict reversion more strongly than an equivalent move that runs WITH that trend?**

**Disclosed scope-checks performed before designing this hypothesis**: three other candidates were seriously
considered and explicitly rejected this same round before reaching this one — a late-session (15:45-16:00 ET)
directional-persistence test (rejected: identical statistical shape to the just-closed QQQQ, differing only in
window, a genuine multiple-comparisons risk); a range/volume liquidity-thinness reversion test (rejected: too
close to this family's own already-closed DDDD, "new-extreme-on-weak-volume reversal," and the wider
project's own already-closed H_X, "thin-volume large-move reversion"); and an alternating-bar-exhaustion
breakout (rejected: functionally a fifth attempt at extracting a tradable strategy from the already-four-times-
attempted VVV/YYY/CCCC reversal-after-momentum theme — DDDD, EEEE, FFFF, and JJJJ have all already tried this,
all failed to independently confirm). **This hypothesis is deliberately NOT a wrapper around the now-closed
Bollinger-touch or efficiency-ratio signals, and NOT a further attempt at the reversal-after-momentum theme —
it is a standalone raw-edge test of a genuinely new claim type: whether higher-timeframe trend CONTEXT itself
(not an extension/reversion measure, not a momentum signal) carries information about 1-minute reversion
strength.**

**Mechanism**: a 1-minute bar that moves counter to the prevailing 60-minute trend is more likely to represent
a genuine, short-lived liquidity-driven or profit-taking move against the dominant order flow, structurally
more likely to revert quickly — whereas a 1-minute move that aligns with the 60-minute trend is more likely to
represent the trend's own continued expression, less likely to revert. This tests the CONTEXT (trend alignment)
as the primary variable, independent of the extension magnitude measures already tested and closed (Bollinger
distance-from-mean, efficiency ratio).

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: inspired by, not copied from, the corpus's
own repeated multi-timeframe trend-filter constructions (an hourly trend gating a faster trigger, a general
theme across several named BK systems) — this hypothesis is an original, independently-specified test of
trend-alignment as a *conditioning variable* on plain 1-minute bar direction, not a reproduction of any
specific named system's own construction.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11). The 60-minute trend is computed by
resampling the same canonical corpus, not a separate data source.

## 2. Construction, fixed in advance

- **60-minute trend**: for each 1-minute bar, the sign of a rolling 60-period (60-minute) simple moving-
  average slope (SMA[t] − SMA[t−10], a 10-minute-lagged slope reading to avoid a single-bar-noise slope
  estimate), computed causally.
- **1-minute bar direction**: the sign of each individual bar's own close-to-open change.
- **Alignment classification**: a bar is "counter-trend" if its own direction is opposite the 60-minute
  trend's own sign; "trend-aligned" if the same sign.
- **Predictor/target**: for every 1-minute bar (RTH only), the bar's own signed close-to-open change is the
  predictor; the forward 10-minute return (matching this family's own established hold convention) is the
  target.
- **Test**: two separate `block_bootstrap_correlation` runs — one restricted to counter-trend bars, one
  restricted to trend-aligned bars — each testing correlation between the bar's own signed move and the
  forward 10-minute return. **Predicted**: counter-trend bars show a **negative** correlation (reversion,
  fade the counter-trend move); trend-aligned bars show a **weaker or absent** relationship (no strong
  prediction either way — the trend-aligned group is this hypothesis's own comparison population, not itself
  a directional claim).
- **Primary claim (what SUPPORTED requires)**: the counter-trend group's own correlation.
- **Sample/split**: development block (2020-2023), validation block (2024) only if the dev gate passes.

## 3. Decision rule

**Gate 1 (dev, statistical, counter-trend group only)**: `block_bootstrap_correlation`, PASS requires p<0.05
AND correctly signed (negative).

**Gate 2 (validation, only reached if Gate 1 passes)**: identical frozen construction (counter-trend group) on
2024, PASS requires p<0.05 AND correctly signed.

**SUPPORTED (as a raw edge) requires both gates.** The trend-aligned group's own result is reported for
context/comparison in both blocks but is not itself a pass/fail gate.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The trend window (60 minutes), the slope-lag (10
minutes), the forward horizon (10 minutes), and the predicted sign are all frozen as of this document.
