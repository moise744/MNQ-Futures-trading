# PREREG v23.153: ODM1-T × where the 5-minute opening bar closes (overnight loop, angle 14)

**Written 2026-10-18 ~01:37 Kigali, before running.**

**Measure:** the 09:30-09:34 bar is built from the 1-minute bars: high = max of the highs, low = min of the lows, close = the 09:34 close.
- Close location CL = (close − low) / (high − low), mirrored for shorts. CL = 1 means the bar closed at its extreme in the trade direction.

**Groups:**
- **STRONG:** CL ≥ 0.75 (threshold fixed now, no tuning).
- **FADED:** CL < 0.75.
- Days with a zero range are dropped.

**Different from v23.147:** that angle measured path efficiency. This one asks whether the opening move was already being given back at 09:34.

**Prediction:** STRONG > FADED (no pullback = buyers or sellers still in control).

**Pass:** the difference (STRONG − FADED) is > 0 in all 4 sub-periods, and the one-sided Welch p < .05.

**Reporting:** counted in the overnight family. Forward-only if it passes.

**No rescue.**
