# MNQ Phase 5 — Hypothesis DDDD Results: NOT SUPPORTED — Correctly Signed But Weak, a Genuine Null

**Result: NOT SUPPORTED — correctly signed (positive) but weak and not statistically distinguishable from
zero.** Executed exactly as pre-registered in `reports/PHASE5_HYPOTHESIS_DDDD_PREREGISTRATION.md`. Script:
`scripts/phase5_hypothesis_dddd_weak_volume_extreme_reversal.py`.

## 1. Result

Dev block (2020-2023), full 4-year RTH sample (binary signal, no threshold to freeze):

| Metric | Value |
|---|---|
| Qualifying (sequential, non-overlapping) trades | 6,335 |
| Gate (mean, predicted POSITIVE) | **mean=+0.0485 pts, p=0.6780** |
| Stop-hit rate | 86.6% |
| Mean volume ratio at signal | 0.70× trailing average |
| New-high-faded-short / new-low-faded-long split | 4,238 / 2,097 |

**Gate 1: FAILS** — the mean is correctly signed (positive, matching the predicted "failed breakout" fade
direction) but tiny and not remotely significant (p=0.678). **Gate 2: FAILS**, far short of the 0.5pt
materiality floor. Per the pre-registration, both dev gates are required; the validation block was correctly
not touched.

## 2. Interpretation

**A genuine, uninformative-in-the-predicted-direction null — a materially different outcome from this
session's three decisive wrong-signed findings (VVV, YYY, CCCC).** The 86.6% stop-hit rate (similar in
magnitude to WWW's own tight-stop issue) is a plausible partial explanation: the signal bar's own just-made
extreme is a very tight stop relative to typical continuation noise, so most trades are cut quickly regardless
of whether the underlying "failed breakout" thesis has any merit. Notably, the new-high/new-low split is
imbalanced (4,238 vs. 2,097) — weak-volume new highs are roughly twice as common as weak-volume new lows in
this sample, an asymmetry not investigated further here (plausibly reflecting the dev block's own overall
upward drift across 2020/2021/2023, per the already-completed 2022 regime-characterization work).

**This specific "new extreme + weak volume" divergence construction does not join the emerging reversal-after-
momentum pattern observed in VVV/YYY/CCCC** — it is simply a clean null, neither confirming nor contradicting
that pattern, since its own predicted direction (reversion) was never distinguishable from noise in either
direction.

## 3. Disposition

Closed, NOT SUPPORTED. A clean null in the predicted direction — not chased with a different volume threshold,
extreme window, or hold time in the same trial.

## 4. Variant budget

MNQ trial, spending 1 of 9 remaining. **MNQ track: 107 of 115 used, 8 remaining.**
