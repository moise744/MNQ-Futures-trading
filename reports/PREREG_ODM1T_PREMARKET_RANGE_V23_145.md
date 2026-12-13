# PREREG v23.145: ODM1-T × pre-market range width (overnight loop, angle 6)

**Written 2026-10-18 ~01:13 Kigali, before running.**

**State:** PMR = (high − low between 04:00 and 09:29 New York) / the prior RTH close, in bp, divided by ADR20 (the median RTH range of the prior 20 sessions, in bp).
- **QUIET** = PMR below the causal median of the prior 250 trade-eligible sessions.
- **BUSY** = otherwise.

**Data:**
- era A: raw Dukascopy USATECH minutes; the window is kept only with ≥ 60 distinct closes; frozen RTH sessions dropped;
- era B: MNQ 24-hour cache.

**Prediction (one-sided): QUIET > BUSY.** After a quiet pre-market, the opening auction is the day's first real price discovery, so its move carries further. After a busy one, the news is already priced.

**Pass:** QUIET − BUSY > 0 in all 4 sub-periods, and one-sided Welch p < .05 (pooled).

**Reporting:** the number of days kept per era. Counted in the overnight family. Forward-only if it passes.

**No rescue.**
