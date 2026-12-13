# VXO1 freeze + one-shot S3 confirmation (written 2026-10-01, BEFORE running on S3)

**Origin.** Post-hoc sign reversal in the pre-registered SOQ family (v23.33; family size 4).
- The prediction was REVERSAL on VIX-expiration mornings. The data showed CONTINUATION.
- Status: EXPLORATORY / MECHANISM UNRESOLVED.

**Rule (frozen).**
- On VIX expiration day (computed by `scripts/soq_settlement_open.py::vix_expiries`, the CBOE rule; 2023 dates verified), take the direction of the 09:30 open → 09:34 close move.
- Trade in that direction at the 09:34 close; exit at the 10:30 close. No stop.
- Cost 1.5 pt (MNQ) / 0.942 bp (S3).

**Discovery (inspected MNQ 2020-2025).**
- n=70, net +18.8 pt (p .048), median +4.9, win 54%.
- Years +10.6 / +9.0 / +10.0 / -3.5 / +16.1 / +70.0. Ex-2025 about +8 pt.
- Placebo, other Wednesdays: -2.5.
- MAE median -32 pt (p10 -100).

**S3 one-shot test (Dukascopy USATECH CFD 2012-2019, RTH, BID quotes).**
- VIX expiries by the same rule, kept if the CFD has the session (≥ 380 RTH bars and the 09:34/10:30 bars present).
- Statistic: one-sided t-test of mean net bp > 0, α .05.
- Power is estimated at 33-69% (discovery effect 5.4-9.5 bp, sd 43.8 bp, n≈96): **a FAIL is weak evidence of absence, and is recorded with that caveat.**
- A PASS counts as confirmation #1 only. As an anomaly it needs a second confirmation (S1) before any deployment.
- **Pass → PROMISING / UNRESOLVED (MECHANISM UNRESOLVED; needs confirmation #2). Fail → REJECTED (low-power caveat).** S3 is recorded as USED for VXO1 either way.
- Also reported: years, and the placebo (the same rule on other Wednesdays in S3).


## S3 RESULT (run once, 2026-10-01, `scripts/vxo1_confirm_s3.py`): FAIL -> **REJECTED** (low-power caveat)
- 91 VIX expiries in 2012-2019 (96 by rule; 5 lacked bars).
- Net **+0.58 bp**, median -0.11, win 49%, one-sided p .44.
- Years -8.9 / +6.5 / +8.9 / -11.8 / +3.9 / +3.5 / +2.4 / +1.1.
- Placebo, other Wednesdays: +2.5 bp. All other days: +1.8.
- The point estimate is about zero, not merely underpowered: the effect is absent in 2012-19. A 2020s-era pattern (the fourth after HVM, NFPR1, NDC2). S3 is now USED for VXO1.
