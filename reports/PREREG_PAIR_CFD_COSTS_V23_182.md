# PREREG v23.182: ODM1-T + NQES1 pair (P2: 4% + 2%) under CFD cost stress (tactics loop, tick 8)

**Written 2026-10-19 01:29 Kigali, before running.** Engineering on era B (2020-25), with the same units as v23.181.

**Extra cost per trade beyond the already-modelled costs:**
- ODM1-T: c_o = 0 / 1 / 2 / 3 index points (in R: c_o / R_pts);
- NQES1: c_q = 0 / 2 / 4 / 6 bp per pair trade (two CFD legs).

**Compare:** P2 vs P0 (ODM1-T 5% alone), each at its own cost level, on the 36-month median and P(≤ $50) from $200 (10,000 paths).

**Report:** the full grid. Also the largest c_q at which P2 still beats P0's median at the same c_o (the NQES1 cost tolerance).

No pass rule (engineering decision table).
