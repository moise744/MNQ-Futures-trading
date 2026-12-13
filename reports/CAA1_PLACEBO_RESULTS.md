# CAA1 placebo tests (market entry, cost 1.5, 15-bar hold, 2020-2025)

| Construction | n | Mean net pt | 2020-22 | 2023-25 |
|---|---|---|---|---|
| REAL prior-day levels | 449 | +5.18 | +3.97 | +6.26 |
| P1 levels shifted -0.50 x range | 327 | -0.42 | -1.67 | +0.70 |
| P1 levels shifted -0.25 x range | 409 | -2.47 | -0.51 | -4.31 |
| P1 levels shifted +0.25 x range | 435 | -4.18 | -3.10 | -5.04 |
| P1 levels shifted +0.50 x range | 391 | +0.78 | -0.33 | +1.75 |
| P2 random timing (same days and directions), 200 perms | 449 | mean -0.76 (95th pct +1.13) | | |
| P3 generic heavy-volume minute (bar direction) | 916 | -1.69 | -1.52 | -1.84 |

PASS checks: P1 (beats every shifted level in both halves) True | P2 (above the 95th pct of random timing) True | P3 (beats generic heavy volume) True
Real by side: SHORT +10.33 (n190), LONG +1.40 (n259)
Shift -0.25 by side: SHORT -4.96 (n143), LONG -1.13 (n266)
Shift +0.25 by side: SHORT -1.48 (n232), LONG -7.25 (n203)
