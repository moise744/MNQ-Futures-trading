# PREREG v23.143: ODM1-T × pre-open move alignment (overnight loop, angle 4)

**Written 2026-10-18 ~01:08 Kigali, before running.**

**State:** PRE = the return from the 08:30 open to the 09:29 close (New York), i.e. the hour that holds the 08:30 releases and early cash-equity orders.
- **ALIGN:** sign(PRE) = ODM1 direction.
- **AGAINST:** otherwise.

**Data:**
- era A: raw Dukascopy USATECH minutes (the pre-market exists on the CFD); the hour is kept only with at least 20 distinct closes between 08:30 and 09:29, and frozen sessions are dropped;
- era B: MNQ 24-hour cache.

**Prediction (one-sided): ALIGN > AGAINST.** The opening auction continues flow that was already building before the open.

**Pass:** ALIGN − AGAINST > 0 in all 4 sub-periods, and one-sided Welch p < .05 (pooled).

**Reporting:** counted in the overnight family. Forward-only if it passes.

**No rescue.**
