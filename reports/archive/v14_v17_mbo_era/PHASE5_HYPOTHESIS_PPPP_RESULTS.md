# MNQ — Phase 5 — Hypothesis PPPP Results

**Date:** 2026-08-23
**Status:** CLOSED — NOT SUPPORTED, and decisively closes the efficiency-ratio-reversion signal family.

---

## 1. Construction (unchanged from pre-registration)

OOOO's own frozen efficiency-ratio reversion signal (20-bar window, 90th-percentile dev-frozen threshold,
first-crossing signal), reused byte-for-byte, with a 1.5×ATR(20) stop replacing OOOO's own tight bar-extreme
stop. Full frozen pre-registration: `reports/PHASE5_HYPOTHESIS_PPPP_PREREGISTRATION.md`, unmodified.

## 2. Result

- **n = 6,703 qualifying sequential trades** — close to OOOO's own 6,508 (a small difference expected from the
  ATR-window requirement's own additional NaN-filtering at the start of each day).
- **Gate 1 (dev, statistical)**: mean = **−0.1945** points, **p = 0.4060** — wrong-signed, and *weaker* (both
  in magnitude and significance) than OOOO's own already-wrong-signed result. **FAIL.**
- **Gate 2 (dev, materiality)**: not reached in any meaningful sense. **FAIL.**
- **Stop-hit rate: 44.0%** (down sharply from OOOO's own 88.2%) — the ATR stop **did** substantially reduce
  premature stop-outs, exactly as diagnosed.

**Direct comparison to OOOO, the only variable changed:**

| Trial | Stop | Mean edge | p-value | Stop-hit rate |
|---|---|---|---|---|
| OOOO | Tight bar-extreme | −0.1563pt | 0.1940 | 88.2% |
| **PPPP** | **1.5×ATR(20)** | **−0.1945pt** | **0.4060** | **44.0%** |

## 3. Decision and interpretation

**NOT SUPPORTED — and this decisively closes the question OOOO's own results left open.** The stop-width
diagnosis was directionally correct (the stop-hit rate did fall dramatically, exactly as predicted, confirming
the tight bar-extreme stop genuinely was cutting trades off prematurely) — but unlike the WWW→XXX precedent
(where widening the stop nearly doubled a real, underlying positive edge), here widening the stop made the
already-wrong-signed mean edge *worse*, not better. **This rules out "the stop was just too tight" as the
explanation for OOOO's own null result** — the underlying efficiency-ratio-extremity signal itself does not
carry genuine reversion (or, evidently, continuation) predictive content on MNQ's 1-minute data, regardless of
how much room the position is given to develop.

**This closes the efficiency-ratio-reversion signal family at two trials (OOOO, PPPP) — no further isolated-
variable refinement of this specific signal is well-motivated.** Both of this signal's own major execution-
layer dimensions have now been tested (the original bar-based stop, and an ATR-scaled stop), with the wider
stop making things worse, the opposite of what would justify further pursuit. Consistent with this project's
own repeated practice this session (closing the Bollinger-touch trail-parameter axis after NNNN, closing the
MBO large-trade family after JJJJ), this result is disclosed honestly and the thread is closed, not chased
into a third variant.

**MNQ variant budget: 119 of 135 used, 16 remaining.**
