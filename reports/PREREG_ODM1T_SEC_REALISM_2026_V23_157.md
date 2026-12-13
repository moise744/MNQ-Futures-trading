# PREREG v23.157: ODM1-T second-resolution realism on 2026 MBO (overnight loop, angle 18)

**Written 2026-10-18 ~02:08 Kigali, before running.**

**Method:** repeat the v23.138 S3/S4 realism check on 2026 Jan-May ODM1-T trades that have a built 1-second MBO panel (about 26 days so far; the builder was restarted at 02:06 and runs in the background).
- Signal days, directions and R come from the bar engine (the v23.138 S5 construction, with the March roll window excluded).
- The second-level simulation reuses `odm1t_study.sec_sim` unchanged: fill at the next second after the stop trigger, and an entry delay of 0 / 5 / 30 s.

**Reading rule:** the same as v23.138. "Realistic" if the seconds result is within 2 bp of the 1-minute result on the same days.

**Status:**
- Descriptive execution check only, not a discovery or confirmation test. The ODM1 family already touched 2026 prices.
- Only last-trade prices from the MBO feed are used (no book fields beyond the panel's trade price), so no MBO-signal family is opened.
- Small n is expected; the result is reported as-is.

**No rescue.**
