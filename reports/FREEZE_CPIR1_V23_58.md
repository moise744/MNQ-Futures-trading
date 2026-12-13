# CPIR1 freeze + one-shot S3 test (written 2026-10-02, BEFORE running on S3)

**Origin.** v23.58, C3 (post-hoc sign: the prediction was negative, the data showed positive).
- On CPI release days, MNQ's RTH session (09:30→15:59) moves WITH the core-CPI surprise against the Cleveland Fed nowcast, i.e. it reverses the pre-open reaction.
- Discovery 2020-25: rho +0.253 (n=70; halves +0.24 / +0.52; Holm .105). Family size 4.
- Status: EXPLORATORY / MECHANISM UNRESOLVED (anomaly).
- Prior caution: the NFPR1 pre-open-fade analogue failed S3 (v23.18).

**Rule (frozen):** on each CPI release day, go LONG at the RTH open (09:30) if s_core = actual core CPI − the nowcast the day before > 0, SHORT if < 0, flat if = 0. Exit at 15:59. Cost 1.5 pt / 0.942 bp.

**S3 test.**
- Dukascopy USATECH CFD 2013-2019 RTH (price only); release dates and surprises from the same Cleveland file.
- The family never computed on S3.
- One-sided t-test, mean net bp > 0, α .05.
- Expected n ≈ 84; power ≈ 60-70% for the discovery effect.
- **PASS** → confirmation #1 (anomaly: a second confirmation is needed, S2 2026, only 5 releases, so forward data). **FAIL** → REJECTED.
- S3 is USED for CPIR1 either way. Years and a placebo (the same rule on the day AFTER CPI) are reported.


## S3 RESULT (run once, 2026-10-02, `scripts/cpir1_confirm_s3.py`): FAIL -> **REJECTED**
- 76 CPI days 2013-2019: net **-8.91 bp**, median -13.7, win 41%, one-sided p .84.
- Years +9.0 / -27.6 / -15.3 / +2.0 / +5.7 / -23.7 / -0.6.
- Placebo (the day after CPI) +5.95.
- The 2020-25 "RTH reverses the CPI reaction" pattern is absent in 2013-19. The sixth 2020s-only pattern (after HVM, NFPR1, NDC2, VXO1, HVMOM). S3 is now USED for CPIR1.
