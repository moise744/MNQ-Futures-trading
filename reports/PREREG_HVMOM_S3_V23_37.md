# HVMOM (v22.512 frozen rule) one-shot S3 test (pre-registered 2026-10-02, before running)

**Rule (frozen at v22.512, unchanged).**
- If the prior-day VIX close (FRED VIXCLS, the value dated strictly before the session) is > 20, trade the sign of open(09:30) → close(11:59), from 11:59 to the 15:59 close.
- Cost 0.942 bp on the CFD (= 1.5 pt / mean MNQ open).

**Status before the test:** MARGINAL.
- Mechanism: Gao et al. 2018 high-volatility intraday momentum, plus short-gamma and volatility-targeting hedging with the move.
- The VIX > 20 threshold was a post-hoc choice (disclosed at v22.512).
- S2 is unusable: the family computed on 2026.

**S3:** Dukascopy USATECH CFD 2012-2019, RTH, price only. The family never computed on it.

**Test:** one-sided t-test, mean net bp > 0, α .05.
- **Power ≈ 32%** (discovery effect 9.0 bp, sd 111.5, about 217 VIX > 20 days). A FAIL is weak evidence and is recorded as such. A PASS is a meaningful independent-era confirmation.
- Also reported: years, and the placebo (the same rule on VIX ≤ 20 days, where the mechanism predicts a smaller effect).
- **PASS → PROMISING (era-confirmed, needs robustness/execution work). FAIL → REJECTED for the era question (low-power caveat).**
- S3 is USED for this family either way.


## RESULT (run once, 2026-10-02, `scripts/hvmom_confirm_s3.py`): FAIL -> REJECTED for the era question (low-power caveat)
- 212 VIX > 20 days in 2012-2019. Net **+0.30 bp** (one-sided p .48), median +6.26, win 53%.
- Years: 2012 +18.5 (n=35), 2013 -43.1 (3), 2014 -8.6 (11), 2015 -33.9 (44), 2016 +1.1 (44), 2018 +15.0 (59), 2019 +12.5 (16). 2017 had no VIX > 20 days.
- Placebo (VIX <= 20): -1.27 bp.
- Reading: no detectable high-volatility intraday momentum in 2012-19 for this rule. Power was only ~32%, and the median and 4/7 years are positive, so this is weak evidence of absence. But the pre-set pass criterion was not met. S3 now USED for HVMOM.
