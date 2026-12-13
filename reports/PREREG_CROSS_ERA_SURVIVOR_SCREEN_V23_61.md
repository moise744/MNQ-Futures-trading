# Cross-era survivor screen (two-era discovery; pre-registered 2026-10-02, before computing)

**Why.** Seven 2020-25 patterns failed on 2012-19. Instead of finding patterns in 2020-25 and hoping, this screen asks directly **what holds in BOTH eras**.
- S3 (CFD 2012-19, price only) is spent for this family. MNQ 2020-25 is the other era.
- Survivors would still need S1/S2 confirmation (S2 has about 100 sessions).

**States (8, all known before the RTH open; terciles within each era, causal enough at the session level, top vs bottom):**
1. prior RTH return;
2. prior RTH range / 20-day mean range;
3. prior close location in its range (CLV);
4. prior 5-session return;
5. gap = RTH open vs prior RTH close;
6. gap relative to the prior range;
7. Monday vs other days (binary);
8. last 2 trading days of the month vs other days (binary).

**Outcomes (bp):** O1 = RTH open → close; O2 = 09:30 → 10:30; O3 = 15:00 → 15:59.

**Statistic:** the top-minus-bottom (or flag-minus-rest) mean difference.
- Family = 8 × 3 = 24 tests, pooled two-era Welch p, Holm.

**SURVIVOR bar:**
- the same sign in ALL FOUR sub-periods (2012-15, 2016-19, 2020-22, 2023-25);
- Holm p < .05 on the pooled data;
- a trade version (long the favoured bucket / short the other, or long/short the favoured state) net > 0 after cost in all four sub-periods.
- Reported for all 24 regardless.


## RESULT (2026-10-02, `scripts/cross_era_survivor_screen.py`; table `reports/cross_era_survivor_screen.csv`)
- 2,067 sessions in era A (CFD 2012-19) and 1,470 in era B (MNQ 2020-25). 24 tests.
- **One nominal survivor: prior RTH return -> today's RTH (reversal).** Top-minus-bottom tercile -13.7 bp (Holm .04); same sign in all 4 sub-periods (-6.4 / -7.7 / -31.7 / -12.3); the two-sided trade is net > 0 in all 4.
- Everything else fails the bar. Monday O1 (+25 / +22 in 2020-25 but -5 in 2016-19) independently confirms the v23.60 Monday-RTH era failure.
- **Descriptive checks (not pre-registered):**
  - trade +5.86 bp (p .007); 9/14 years positive, concentrated in 2020 (+44) and 2025 (+26);
  - the LONG side (after weak days) is positive in all 4 sub-periods, the SHORT side is about 0 before 2020;
  - halves/quartiles/quintiles all agree; continuous rho -0.02..-0.09.
- **PIT correction (mandatory, Tier 1):** the screen's terciles were within-era (full-sample) cut-offs, a mild lookahead. With CAUSAL cut-offs (the prior 250 sessions) the two-sided trade is +3.12 bp (p .15), still positive in all 4 sub-periods (+0.4 / +2.9 / +5.5 / +4.9). Long-only +5.24 (p .10; 2012-15 -0.3).
- **Classification: MARGINAL.** An era-consistent but small daily RTH reversal that is not significant once point-in-time-correct. Not a candidate.
- **Standing lesson:** cross-era screens must use causal cut-offs from the start.
