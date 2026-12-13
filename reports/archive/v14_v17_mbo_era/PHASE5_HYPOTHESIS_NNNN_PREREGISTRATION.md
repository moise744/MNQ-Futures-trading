# MNQ — Phase 5 — Hypothesis NNNN Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the fifth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 116 of 135 used before this trial, 19 remaining — 18 remaining after this one.

---

## 1. Mechanism and motivation

**A looser trail (a small give-back cushion beyond exact breakeven) — the symmetric opposite of MMMM's own
tighter trail, testing whether breakeven itself is still slightly too tight, not too loose.**

**Directly motivated by MMMM's own result, not a blind guess**: MMMM tested tightening LLLL's own exact-
breakeven trail to a small locked-in profit (25% of the entry-to-midpoint distance, in the favorable
direction) and found this made the result marginally *worse* — the tighter trail converted some of LLLL's own
favorable-overshoot winners into earlier stop-outs. This result is directly informative about which side of
breakeven is worth exploring next: if tightening hurt, **loosening** (giving the trade slightly more room to
breathe past the midpoint before the trail can stop it out) is the natural, symmetric next test — not a
repeat of MMMM, not a random guess, but the complementary direction MMMM's own result points toward.

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: a stop trail that allows a small give-back
cushion rather than locking in the exact breakeven level is a standard, general risk-management convention
(distinct from, and not a copy of, any specific named BK construction in the corpus) — this hypothesis applies
an original, independently-sized cushion (25% of the entry-to-midpoint distance, symmetric in magnitude to
MMMM's own 25% but in the opposite, adverse direction) to this signal's own already-established trigger event.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses LLLL/MMMM's own already-verified
signal, band, and stop construction exactly.

## 2. Construction, fixed in advance

- **Signal, band, and original stop: byte-for-byte identical to XXX/KKKK/LLLL/MMMM.**
- **The ONLY change, isolated as a single variable**: when the trail triggers (price reaches the signal bar's
  own rolling midpoint), the stop moves not to breakeven (LLLL) nor to a locked-in profit (MMMM), but to
  **entry price − 25% of the (unsigned) entry-to-midpoint distance, in the ADVERSE direction** (i.e., the
  position is allowed to give back up to a quarter of the distance already covered toward the midpoint before
  the trail stops it out) — the exact mirror-image magnitude of MMMM's own 25% offset, applied in the opposite
  direction, symmetric by design for a clean three-point comparison (MMMM tighter, LLLL exact, NNNN looser).
- **Priority order per bar, otherwise unchanged**: (1) current stop hit — exit there. (2) trail not yet
  triggered and midpoint reached this bar — move the stop to the give-back-cushion level, keep holding. (3)
  neither — continue holding, up to the existing 10-bar cap.
- **Hold**: maximum 10 minutes, unchanged.
- **Sample/split**: development block first (2020-2023), validation block (2024) only if both dev gates pass.

## 3. Decision rule (matching this signal family's own established structure exactly)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean`, PASS requires p<0.05 AND correctly signed (positive).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: identical frozen construction on 2024, PASS
requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The trail-trigger event, the give-back-cushion fraction
(25%, symmetric to MMMM's own magnitude), and every other parameter are frozen as of this document.
