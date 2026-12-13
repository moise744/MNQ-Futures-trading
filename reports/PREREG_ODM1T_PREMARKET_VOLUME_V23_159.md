# PREREG v23.159: ODM1-T × pre-market volume (overnight loop, angle 20; the volume half of the queued item)

**Written 2026-10-18 ~02:48 Kigali, before running.**

**State:** V = total volume 04:00-09:29 NY, divided by the mean of the same window over the prior 20 valid sessions (causal).
- **HEAVY:** V ≥ its causal rolling median (prior 250 trades, at least 60).
- **LIGHT:** below the median.

**Volume source by era:**
- era B uses MNQ exchange volume;
- era A uses the Dukascopy CFD quote-volume proxy (broker-specific, labelled as such, §6).
- The window needs at least 60 distinct closes.

**Prediction:** none; the test is two-sided.
- Heavy pre-market activity often means news, and ODM1 is weaker on news mornings (v23.105).
- It can also mean more participation.

**Pass:** the difference (HEAVY − LIGHT) has the same sign in all 4 sub-periods, and the two-sided Welch p < .05.

**Reporting:** counted in the overnight family. Forward-only if it passes.

**No rescue.**
