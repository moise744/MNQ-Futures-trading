# Monday-RTH (archived validated strategy) one-shot independent-era test on S3 (pre-registered 2026-10-02, before running)

**Rule (frozen in the archived design; core edge only):** every Monday, long at the RTH open (09:30), exit at the RTH close (15:59). No filter.
- The V3 stop (51.63 pt fixed) is secondary and not tested here: it is MNQ-point-specific, and V2 showed stops rarely bind.
- Discovery: dev 2020-2024 mean +25.8 pt per Monday (Hypothesis UU); 2025 holdout passed per the archive.

**S3:** Dukascopy USATECH CFD 2012-2019, RTH, price only. Never used for this family.
- Holiday Mondays: the session is skipped if there are < 380 RTH bars.

**Test:**
- one-sided t-test of the mean net bp per Monday > 0, α .05 (cost 0.942 bp);
- plus a Welch test, Monday minus other weekdays (same open→close long).
- **Power:** about 400 Mondays, sd about 110 bp. Discovery effect about 20 bp → t ≈ 3.6, power > 95%. A FAIL is therefore strong evidence.

**PASS** → Monday-RTH era-confirmed (the first independent-era confirmation of any MNQ strategy). **FAIL** → its edge is 2020s-specific; owner to be informed (it is described as a live strategy).

Years and day-of-week means are reported.


## RESULT (run once, 2026-10-02, `scripts/monday_rth_confirm_s3.py`): FAIL (high power) -> the edge is 2020s-specific
- 418 Mondays 2012-2019: net **+0.21 bp** (median +3.9, win 53%, one-sided p .48).
- Monday minus other days: -2.49 bp (p .56). Weekday means: Mon +0.2, Tue +5.2, Wed +3.8, Thu +4.1, Fri -2.3.
- Years: +15.9, -3.2, -5.5, +1.0, +8.0, +4.7, -24.5, +5.4.
- With about 95% power for the 2020-25 effect size, this is strong evidence that the Monday-RTH edge did not exist in 2012-19.
- **Implication:** the archived "validated, live" Monday-RTH strategy rests on a 2020s-era pattern. The owner should treat it as era-dependent (it may or may not persist). S3 now USED for Monday-RTH.
