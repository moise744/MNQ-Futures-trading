# PREREG v23.151: ODM1-T × entry beyond the pre-market extreme (overnight loop, angle 12)

**Written 2026-10-18 ~01:31 Kigali, before running.**

**State:** the pre-market window is 04:00-09:29 NY. It needs at least 60 distinct closes, as in v23.145.
- **OUTSIDE:** the 09:35 entry open is above the pre-market high (long trades) or below the pre-market low (short trades).
- **INSIDE:** everything else.

**Why it is new:** v23.140 used the prior RTH range; this angle uses the overnight auction's extremes.

**Prediction:** OUTSIDE > INSIDE. Breaking the overnight extremes releases resting stop orders.

**Pass:** the difference (OUTSIDE − INSIDE) is > 0 in all 4 sub-periods, and the one-sided Welch p < .05.

**Boundary check:** the RTH session open must match the 24h-file 09:30 bar open. Print the median absolute difference.

**Reporting:** counted in the overnight family. Forward-only if it passes.

**No rescue.**
