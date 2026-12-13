# MNQ — Phase 5 — Hypothesis PPPP Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7/0.20).
**Trial:** the eighth hypothesis tested under the MNQ Scalping Edge Discovery sub-direction (RESEARCH_RULES.md §0.25).
MNQ variant budget: 118 of 135 used before this trial, 17 remaining — 16 remaining after this one.

---

## 1. Mechanism and motivation

**OOOO's own frozen efficiency-ratio reversion signal, with an ATR-derived stop replacing the tight bar-
extreme stop — isolating the stop-width variable alone, exactly mirroring this family's own established
WWW→XXX precedent (a different signal, the identical single-variable isolation methodology).**

**Directly motivated by OOOO's own disclosed result, not a blind guess**: OOOO (efficiency-ratio extension
reversion, bar-extreme stop) was wrong-signed overall (mean=−0.1563pt, p=0.194), but its own stop-hit rate was
extremely high — 88.2%, more than double the Bollinger-touch family's own ~41.6% — explicitly named in OOOO's
own results doc as a candidate explanation: the tight bar-based stop may be poorly matched to this signal's
own natural volatility at the trigger moment, cutting trades off (at a loss) before the reversion thesis has
any room to develop. This hypothesis tests that specific, named follow-up directly, exactly as XXX tested the
identical question for the Bollinger-touch signal (WWW's own 90.1% stop-hit rate nearly halved to 43.5% once
an ATR stop replaced the tight bar-extreme stop, and the mean edge nearly doubled in the process).

**Boris/Kathy-informed but genuinely original (RESEARCH_RULES.md §0.25)**: unchanged from OOOO — this hypothesis
tests execution-layer design (stop width) on an already-original signal, not a reimplementation of any named
BK construction.

**Data**: MNQ 1-minute OHLCV corpus, no new data (RESEARCH_RULES.md 0.11) — reuses OOOO's own already-verified
efficiency-ratio signal and threshold-discovery construction exactly.

## 2. Construction, fixed in advance

- **Signal, ER window, and threshold: byte-for-byte identical to OOOO**, reused verbatim (RESEARCH_RULES.md 0.11) —
  20-bar rolling efficiency ratio, 90th-percentile dev-frozen threshold, first-crossing signal, predicted
  direction = reversion against the run's own net-displacement direction.
- **The ONLY change, isolated as a single variable**: the stop is now **1.5×ATR(20)** (computed causally,
  identical multiplier and window to XXX's own established convention for direct comparability), replacing
  OOOO's own tight bar-extreme stop.
- **Entry**: unchanged, the next bar's own open.
- **Hold**: maximum 10 minutes, unchanged.
- **Sample/split**: development block first (2020-2023), validation block (2024) only if both dev gates pass
  — matching this family's own established 3-gate structure.

## 3. Decision rule (matching this family's own established structure)

**Gate 1 (dev, statistical)**: `block_bootstrap_mean`, PASS requires p<0.05 AND correctly signed (positive).

**Gate 2 (dev, materiality)**: mean signed trade return must exceed the 0.5-point materiality floor.

**Gate 3 (validation, only reached if Gates 1 and 2 both pass)**: identical frozen construction on 2024, PASS
requires p<0.05 AND correctly signed.

**SUPPORTED requires all three gates.**

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7/0.20). The ATR multiplier (1.5×), window (20), and every other
parameter are frozen as of this document, reused verbatim from OOOO except for the single changed stop
construction.
