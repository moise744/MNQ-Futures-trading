# MNQ Phase 5 — Hypothesis EEEE Results: NOT SUPPORTED — Correctly Signed But Weak, a Genuine Null

**Result: NOT SUPPORTED — correctly signed (positive/reversion, as this session's emerging pattern would
predict) but not statistically significant.** Executed exactly as pre-registered in
`reports/PHASE5_HYPOTHESIS_EEEE_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_eeee_fast_move_atr_exhaustion.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (binary signal, no threshold to freeze):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | 5,121 |
| Gate (mean, predicted POSITIVE) | **mean=+0.1475 pts, p=0.2980** |
| Stop-hit rate | 88.4% |
| Mean move magnitude at signal | 3.43× ATR(20) |
| Up-faded-short / down-faded-long split | 2,297 / 2,824 |

**Gate 1: FAILS** — correctly signed (positive, matching the fade/reversion direction) but not significant
(p=0.298) at a moderate sample size. **Gate 2: FAILS**, short of the 0.5pt materiality floor. Per the
pre-registration, both dev gates are required; the validation block was correctly not touched.

## 2. Interpretation

**A genuinely blind test of the pattern suggested by VVV/YYY/CCCC's own three decisive wrong-signed
findings — the result is directionally consistent (the point estimate is positive, in the reversion
direction) but does not itself independently confirm that pattern.** The 88.4% stop-hit rate is, again, a
plausible partial explanation: a stop placed at the signal bar's own extreme is tight relative to the
magnitude of the fast move that triggered the signal (by construction, the signal bar itself just moved
≥3× ATR, so its own extreme is already a large excursion, and price continuing even briefly further in that
direction before reverting is enough to trigger the stop). This is a smaller, less powered sample (n=5,121)
than VVV/YYY/CCCC's own tens-of-thousands, consistent with a genuinely rarer signal (a 3×-ATR 5-minute move
is a much less common event than a 3-consecutive-bar streak, a dominant wick, or an above-average-volume
directional bar).

**Net assessment of the emerging cross-hypothesis pattern**: three independent constructions (VVV, YYY, CCCC)
decisively confirm reversal-after-momentum at high significance; this fourth, genuinely different,
magnitude-based construction is directionally consistent but underpowered to confirm or deny it on its own.
The pattern remains a real, disclosed observation from the three decisive findings — this trial neither
strengthens nor weakens that conclusion, it simply adds one more data point that does not contradict it.

## 3. Disposition

Closed, NOT SUPPORTED. Correctly signed but underpowered — not chased with a different ATR multiplier,
lookback window, or hold time in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 8 remaining. **MNQ track: 108 of 115 used, 7 remaining.**
