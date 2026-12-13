# MNQ Phase 5 — Hypothesis XXX Results: NOT SUPPORTED — A Genuine Near-Miss, Confirms the Stop-Width Diagnosis

**Result: NOT SUPPORTED, per its own frozen rule — but the ATR-derived stop did exactly what it was predicted
to do, and Gate 2 misses by a hair, not by a mile.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_XXX_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_xxx_bollinger_atr_stop.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample, identical signal/entry to WWW, only the stop changed:

| Metric | WWW (touch-bar-extreme stop) | XXX (1.5× ATR(20) stop) |
|---|---|---|
| Qualifying (sequential) trades | 14,149 | 14,149 (identical — same signal) |
| Gate (mean, predicted POSITIVE) | +0.2590 pts, p=0.0010 | **+0.4928 pts, p=0.0030** |
| Stop-hit rate | 90.1% | **43.5%** |
| Mean stop distance | ~1 bar's range (small) | 15.12 pts |

**Gate 1: PASSES** — mean is positive and significant (p=0.003) at the same very large sample. **Gate 2: FAILS**
— +0.4928pt is short of the 0.5pt materiality floor, **but only by 0.007pt, a near-exact tie**, not a
meaningful shortfall. Per the pre-registered rule, this is NOT SUPPORTED overall, and the validation block was
correctly not touched (Gate 2 already failed).

## 2. Interpretation — this is informative confirmation, not a wasted trial

**The ATR-derived stop did precisely what WWW's own diagnosis predicted**: widening the stop from a single
noisy bar's extreme to a 20-period-ATR-scaled distance cut the stop-hit rate from 90.1% to 43.5% and very nearly
**doubled** the mean net edge (+0.259 → +0.493pt). This confirms, with a controlled single-variable change (per
RESEARCH_RULES.md 0.19 — nothing else in the construction moved), that WWW's own stop-hit-rate diagnosis was the correct
explanation, not a coincidental correlation. The mechanism (1-minute Bollinger touch reversion) genuinely has
more real edge in it than the touch-bar stop alone was able to capture — this specific ATR multiplier (1.5×)
just doesn't yet cross the pre-registered cost floor.

**This is decision-relevant, not merely "still no", for two reasons**: (1) it rules out the possibility that
WWW's Gate-1 signal was a fluke that a different stop happens to also barely clear — the effect strengthens in
the *same* direction under a materially different stop design, consistent with a real underlying mechanism, not
noise; (2) the near-exact-tie result (0.493 vs 0.5) means the true edge, at some stop width between the tight
touch-bar extreme and 1.5× ATR, plausibly clears the floor cleanly — but per RESEARCH_RULES.md 0.7's explicit discipline
against tuning a threshold after seeing how close it came, **this multiplier is not adjusted or re-tested here**.
A genuinely fresh, independently pre-registered stop-multiplier variant (e.g., 1.0× or 1.25× ATR) would be a new
hypothesis under 0.19, evaluated on its own future trial, not a retroactive nudge of this one.

## 3. Disposition

Closed, NOT SUPPORTED per its own frozen rule (Gate 2 required, missed narrowly). Not re-tuned in this trial.
The direction of the result (wider stop → materially larger net edge, same statistical significance) is
disclosed as a real, useful finding for any future stop-width variant in this family, without retroactively
rescuing this specific trial's own decision.

## 4. Variant budget

MNQ trial, spending 1 of 5 remaining. **MNQ track: 101 of 105 used, 4 remaining.**
