# MNQ — Phase 5 — Hypothesis LLLL Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the third hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 114 of 115 used before this trial — **this is the MNQ track's own final trial under the
currently declared ceiling, regardless of outcome.**

---

## 1. Mechanism and motivation

**Breakeven-trail-at-midpoint for the already-validated Bollinger-touch reversion signal — a principled
synthesis of this family's own two most recent, sequential, real findings, not a blind guess.**

**Directly built from two consecutive results on the SAME signal, in order**:
1. **Hypothesis XXX** (Bollinger-touch reversion + 1.5×ATR stop, fixed 10-minute time exit): a real,
   statistically significant signal (p=0.003) whose mean edge (+0.493pt) missed the 0.5-point materiality
   floor by only 0.007 points — this family's own single closest near-miss.
2. **Hypothesis KKKK** (the identical signal/band/stop, with an added early exit at the band's own rolling
   midpoint): made the result materially *worse*, not better — mean edge collapsed to +0.1817pt, p rose to
   0.190. The disclosed interpretation in `reports/PHASE5_HYPOTHESIS_KKKK_RESULTS.md`: genuine reversion moves
   frequently **overshoot past the midpoint** rather than stopping there, and XXX's own fixed 10-minute clock
   was inadvertently capturing that overshoot — cutting the trade the instant it first touches the mean gives
   up exactly the upside that made XXX's own near-miss as strong as it was.

**This hypothesis is the direct, principled next step KKKK's own results named explicitly** (§3 of that
report: "a target set some distance beyond the midpoint... are... distinct, untested constructions"). Rather
than exiting at the midpoint (KKKK, which hurt) or ignoring it entirely (XXX, which left the trade fully
exposed to giving the whole move back), this hypothesis tests a **breakeven trail**: once price reaches the
midpoint during the hold — the same observable event KKKK already showed fires often (31.7% of trades) and is
a genuine signal that the reversion thesis is playing out — move the stop to breakeven (the entry price)
instead of exiting, and let the trade continue toward the *original* 1.5×ATR-implied target/clock, now capable
of capturing the overshoot KKKK's own hard exit sacrificed, while protecting against the position round-
tripping all the way back to a loss after the thesis has already partially validated.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: moving a stop to breakeven once a trade's
own thesis has partially validated is a well-established, principled risk-management technique the corpus
repeatedly echoes in different specific forms (a two-unit scale-out to breakeven at a partial profit level,
seed #42/#103; an explicit breakeven-on-regime-flip discipline, seed #224) — **this hypothesis reuses none of
those specific constructions** (no partial scale-out, no regime-flip trigger) — it is an original, independent
rule keyed specifically to this signal's own already-tested midpoint event, built from this project's own two
immediately-preceding results, not copied from any named BK system.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: unchanged from WWW/XXX/KKKK — momentum-chasing participants who
buy/sell into a short-term price extension are the structural losers once that extension mean-reverts. This
hypothesis tests whether the *execution* of that already-real signal can better capture the reversion's own
full extent (including overshoot) while limiting the downside of trades that reach the midpoint but then
reverse back against the position.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses XXX/KKKK's own already-verified
signal, band, and stop construction exactly.

## 2. Construction, fixed in advance

- **Signal, band, and original stop: byte-for-byte identical to XXX and KKKK**, reused verbatim (RESEARCH_RULES.md
  0.11) — 1-minute bars, 20-period rolling Bollinger Bands (2×std), signal = a bar's close touching/exceeding
  either band, entry at the next bar's own open, original stop = 1.5×ATR(20) (computed causally), predicted
  direction = reversion (fade the touch).
- **The ONLY change, isolated as a single variable (matching this family's own established isolated-variable
  precedent)**: on each bar of the hold, checked in this fixed priority order: (1) has the *current* stop
  (original, or breakeven if already triggered) been hit this bar? — exit there. (2) if the current stop is
  still the *original* stop (breakeven not yet triggered) and price reaches the signal bar's own rolling
  midpoint this bar — do **not** exit; instead, move the stop to breakeven (the entry price) for all
  subsequent bars in this same hold, and continue holding. (3) neither condition — continue holding, up to the
  existing 10-bar cap, at which point exit at the close of the 10th bar exactly as XXX/KKKK already do.
- **Hold**: maximum 10 minutes, unchanged from XXX/KKKK.
- **Sample/split**: development block only first (2020-2023), with the validation block (2024) reached only if
  both dev gates pass — matching XXX/KKKK's own exact 3-gate structure.

## 3. Decision rule (matching XXX/KKKK's own two-gate structure exactly, plus the validation gate if reached)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean` on the signed trade return, PASS requires p<0.05 AND
correctly signed (positive, reversion direction).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed this family's own standing 0.5-point
materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: the identical, frozen construction applied
unchanged to the 2024 validation block, PASS requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.** Any single failure means NOT SUPPORTED, and validation is not touched
if either dev gate fails.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The signal, band, original stop, breakeven-trigger level
(the midpoint), breakeven level (entry price, not any other offset), and maximum hold window are all frozen
as of this document. **This is the MNQ track's own final trial under the currently declared 115-trial
ceiling — 0 will remain after this one, regardless of outcome. Any further new MNQ hypothesis beyond this
trial requires the owner's own explicit authorization to raise the ceiling again.**
