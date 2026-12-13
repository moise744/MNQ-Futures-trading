# MNQ — Phase 5 — Hypothesis MMMM Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the fourth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25),
the first under the newly-raised 135-trial ceiling (RESEARCH_RULES.md v17.276). MNQ variant budget: 115 of 135 used
before this trial, 20 remaining — 19 remaining after this one, regardless of outcome.

---

## 1. Mechanism and motivation

**Partial-profit trail (locking in a small positive gain, not exact breakeven) for the already-near-miss
Bollinger-touch reversion signal — directly built from LLLL's own disclosed exit-reason breakdown, not a
blind guess.**

**Directly motivated by LLLL's own numbers**: LLLL (Bollinger-touch reversion + breakeven trail at the
midpoint) missed the materiality floor by only 0.0042 points — its own exit-reason breakdown showed
`breakeven_stop` = 7.9% of all trades: reversal trades that reached the midpoint, triggered the breakeven
trail, then retraced back and exited at **exactly zero** (entry price). Every one of those trades contributes
**precisely nothing** to the mean, whether positive or negative. **If that same trigger event (price reaching
the midpoint) instead moved the stop to a small positive offset beyond breakeven, rather than exactly
breakeven, every trade in that 7.9% bucket would contribute a small positive amount instead of zero** — a
direct, quantifiable, evidence-based lever LLLL's own results make visible, not an arbitrary parameter search.

**The genuine, honest trade-off, explicitly acknowledged in advance**: tightening the trail to a level closer
to current price (a small positive offset above breakeven, rather than exactly at the entry price) could also
cause some trades from LLLL's own `time_breakeven_armed` bucket (23.8%, the trades that continued favorably
past the midpoint and rode out to the clock) to instead be stopped out earlier on an intermediate, temporary
pullback that would **not** have hit a pure breakeven-level stop but **would** hit a tighter, closer trail.
This is a real, two-sided question — not an assumed-favorable change — which is exactly why it is being
tested, not assumed.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: locking in a partial profit once a trade's
own thesis partially validates, rather than only protecting to breakeven, is a well-established general
risk-management principle the corpus echoes in various specific forms (a two-unit scale-out banking a partial
gain at a stated level, seed #42/#103) — **this hypothesis does not copy that or any other named BK
construction** — it is an original, independently-specified single-stop-trail rule (not a scale-out, not a
partial-size exit — the full position's own single stop simply trails to a level beyond breakeven), sized as
a fraction of THIS signal's own already-established entry-to-midpoint distance, never previously tested in
this family.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses LLLL's own already-verified signal,
band, and stop construction exactly.

## 2. Construction, fixed in advance

- **Signal, band, and original stop: byte-for-byte identical to XXX/KKKK/LLLL**, reused verbatim.
- **The ONLY change, isolated as a single variable**: when the trail triggers (price reaches the signal bar's
  own rolling midpoint during the hold — the identical trigger event LLLL already uses), the stop moves not to
  breakeven (LLLL) but to **entry price + 25% of the (unsigned) entry-to-midpoint distance, in the favorable
  direction** (i.e., a small locked-in profit, sized as one-quarter of the distance the trade had already
  covered to reach its own trigger point). 25% is a round, non-cherry-picked fraction, chosen and frozen
  before any result is seen, deliberately modest (not close to the midpoint itself, to preserve most of the
  room for the already-confirmed favorable overshoot).
- **Priority order per bar, otherwise unchanged from LLLL**: (1) current stop (original, or the partial-profit
  trail once triggered) hit — exit there. (2) trail not yet triggered and midpoint reached this bar — move the
  stop to the partial-profit level, keep holding. (3) neither — continue holding, up to the existing 10-bar
  cap, exit at the close of the 10th bar if reached.
- **Hold**: maximum 10 minutes, unchanged.
- **Sample/split**: development block first (2020-2023), validation block (2024) only if both dev gates pass
  — matching XXX/KKKK/LLLL's own exact 3-gate structure.

## 3. Decision rule (matching XXX/KKKK/LLLL's own structure exactly)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean`, PASS requires p<0.05 AND correctly signed (positive).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: the identical, frozen construction applied
unchanged to the 2024 validation block, PASS requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The trail-trigger event (midpoint), the partial-profit
fraction (25% of entry-to-midpoint distance), and every other parameter are frozen as of this document, reused
verbatim from LLLL except for the single changed trail level.
