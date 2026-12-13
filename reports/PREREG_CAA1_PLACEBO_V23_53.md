# CAA1 placebo tests: does the REAL prior-day level matter? (pre-registered 2026-10-02, before computing)

**Question.** Is CAA1's return specific to the real prior-day high/low, or would any comparable level or any heavy-volume minute do?
- If the real level clearly beats the placebos, the level itself carries information (supporting the mechanism: stops and liquidity resting at a known extreme).
- If the placebos do as well, CAA1 is "generic heavy-volume continuation" and the level story is wrong.

**Common machinery** (the same causal engine and parameters as frozen CAA1: tolerance 0.10 × prior range, heavy-volume 2/3 quantile over 40 days, overnight LOW-tercile filter, continuation, first test per side per day, exit 15 bars, cost 1.5 pt market; MNQ 2020-2025):
- **REAL:** prior-day RTH high/low (the frozen rule).
- **P1 shifted levels:** both levels shifted by s × prior-day range, s ∈ {−0.5, −0.25, +0.25, +0.5}. Same range, so the same tolerance. Each is a fake "prior-day high/low" pair.
- **P2 random timing:** on each REAL signal's day and direction, entries at random RTH minutes at least 30 minutes away from the real signal, 200 permutations → the distribution of the mean.
- **P3 generic heavy volume:** every heavy-volume RTH minute on filter days, direction = that bar's own direction (close vs open), first per side per day, at least 30 minutes from any REAL signal.

**Pass (the level matters):**
- REAL mean > every P1 mean, with the REAL-minus-placebo difference positive in both halves (2020-22 / 2023-25);
- REAL above the 95th percentile of the P2 distribution;
- REAL > P3.
- Reported regardless of outcome; nothing is adopted from this test.


## RESULT (2026-10-02, `scripts/caa1_placebo.py`; table `reports/CAA1_PLACEBO_RESULTS.md`): PASS on all three checks
- REAL +5.18 pt (n=449; +3.97 / +6.26).
- P1 shifted levels -0.42 / -2.47 / -4.18 / +0.78 (s = -0.5 / -0.25 / +0.25 / +0.5). REAL beats every one in both halves.
- P2 random timing (same days/directions): mean -0.76, 95th pct +1.13. REAL is far above.
- P3 generic heavy-volume minutes: -1.69 (n=916).
- **Reading:** CAA1's return is specific to heavy volume at the REAL prior-day extreme at that moment. It is not generic heavy-volume continuation, not the day's direction, and not any arbitrary level. This is strong internal support for the mechanism (liquidity/stops resting at a known extreme).
- Caveat: internal comparison on inspected 2020-25 data. It shows the effect is level-specific; it does not show it persists outside 2020-25.
- By side: REAL SHORT +10.33 (n=190) vs LONG +1.40 (n=259). The placebos are negative on both sides.
