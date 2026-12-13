# XAU/USD Phase 7 — H43 Vol-Scaled Position Sizing: Result

**Result: vol-scaling does not resolve the DSR tension — it makes the risk-adjusted Sharpe slightly worse, not
better.** Executed exactly as pre-registered in `reports/XAUUSD_PHASE7_HYPOTHESIS_H43_VOL_SCALING.md`. Script:
`scripts/xauusd_phase7_h43_vol_scaling.py`.

## 1. Result

Full 2008–2022 combined period, fixed 0.0200 threshold, n=1,968 qualifying days.

| Series | Sharpe |
|---|---|
| Unscaled (equal-size every qualifying day) | +0.0885 |
| Inverse-vol-scaled (target = sample-mean trailing-20d realized vol) | +0.0602 |

DSR on the vol-scaled series: 0.000000 (fails, same as the unscaled series).

## 2. Interpretation

Downweighting high-realized-volatility days and upweighting low-volatility days made the risk-adjusted return
*worse*, not better. This is informative: it rules out the specific diagnosis that the low Sharpe is an
artifact of unscaled exposure diluting the edge on noisy high-vol days. A more likely explanation, consistent
with H45's own finding that larger |breakeven_change| magnitudes carry a stronger correlation: bigger
breakeven-inflation moves plausibly co-occur with higher-realized-volatility days (both driven by the same
underlying macro-surprise events), so vol-scaling systematically downweights exactly the days carrying the
strongest signal — the opposite of what would help. This is offered as a plausible mechanism, not proven here.

## 3. What this does and does not resolve

Does not resolve the DSR tension — confirms it is not a simple position-sizing artifact fixable by standard
vol-targeting. The tension appears to be a genuine property of this candidate's Sharpe magnitude relative to
the track's own now-large (47+) trial count, not a construction flaw.

## 4. Variant budget

XAU/USD trial 47 of 50 (3 remaining after this trial).
