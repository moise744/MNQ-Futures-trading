# PREREG v23.155: ODM1-T on sessions next to market holidays (overnight loop, angle 16)

**Written 2026-10-18 ~01:43 Kigali, before running.**

**State:** HOLADJ = the session is next to a weekday with no session in our data.
- In practice: the previous or the next session is more than one business day away.
- This catches holidays. Data gaps would also count; frozen-quote sessions are already dropped in era A.
- Using the *next* session's date is legitimate: the exchange holiday calendar is published in advance.
- **OTHER** = all remaining sessions.

**Prediction:** HOLADJ < OTHER. Thin, half-attended sessions give less follow-through.

**Pass:** the difference (OTHER − HOLADJ) is > 0 in all 4 sub-periods, and the one-sided Welch p < .05.

**Reporting:** counted in the overnight family. Forward-only if it passes.

**No rescue.**
