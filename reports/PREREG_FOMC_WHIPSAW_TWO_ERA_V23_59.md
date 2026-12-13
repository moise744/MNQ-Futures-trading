# FOMC whipsaw, two-era discovery (pre-registered 2026-10-02, before computing)

**Protocol (RESEARCH_RULES.md v23.35, first use of two-era discovery):** the family is evaluated on BOTH eras at discovery.
- S3 (Dukascopy USATECH CFD 2012-2019, price only) is spent for this family.
- MNQ 2020-2025 is the other era.
- S2 (2026) has only 3 FOMC days, so a selected candidate would be VALIDATION PENDING (S1).

**Mechanism (two-sided, named):**
- the knee-jerk reaction to the 14:00 statement **reverses** during and after the 14:30 press conference (over-reaction / clarification);
- **or** it continues (information diffusion).

**Event:** scheduled FOMC statement days (`data/external_macro/fomc_meeting_dates.csv`; PIT, scheduled in advance), 2012-2025.

**Variables:**
- K = close(14:02) − close(13:59): the knee-jerk.
- Y1 = close(14:02) → close(14:30): the pre-press-conference drift.
- Y2 = close(14:30) → close(15:59): the press conference and after.
- Y3 = close(14:02) → close(15:59).
- Returns in bp, trade net 0.942 bp (CFD) / 1.5 pt (MNQ).

**Tests (family of 3, two-sided), per era:** Spearman(K, Y1), Spearman(K, Y2), Spearman(K, Y3).

**Selection bar (two-era):** the same sign in BOTH eras, |rho| ≥ 0.2 in each, and a trade version (follow or fade K by the common sign) net-positive in both eras.


## RESULT (2026-10-02, `scripts/fomc_whipsaw_two_era.py`): NULL (nothing selected)
- 64 FOMC days 2012-19 (CFD) and 47 in 2020-25 (MNQ).
- **K -> Y1** (to 14:30): +0.240 / +0.159. Same sign, but below |rho| .2 in 2020-25. Follow trade +3.65 / +1.13 bp net -> not selected.
- **K -> Y2** (press conference onward): +0.124 / **-0.170**. **The classic "fade after the press conference" exists only in 2020-25** (+18.5 bp) and is negative in 2012-19 (-1.3).
- **K -> Y3:** +0.132 / -0.147. Same flip.
- **Reading:** the FOMC whipsaw is another 2020s-only pattern. The two-era protocol caught it at discovery, without spending a one-shot confirmation. S3 is now used for this family.
