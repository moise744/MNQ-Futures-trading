# PREREG v23.101: Intraday forced-flow windows: reversal or continuation? (two-era map)

**Written 2026-10-11, before running.**

**Motivation (OER1 lesson):** the close's forced flow (closing-auction minutes) is undone later. The question is whether forced or crowded flows at other fixed clock times are also undone (or extended) **within the same session**.

The earlier 15-minute opening fade (v22.503, MNQ only) was NULL. This map uses longer, natural horizons and both eras.

## Windows (each a fixed clock window; move M = window close vs its start)
| ID | Window (NY time) | Forced flow / event |
|---|---|---|
| W1 | 09:30 → 09:34 | Opening auction / cash open |
| W2 | 09:59 → 10:04 | 10:00 data releases |
| W3 | 11:25 → 11:34 | European cash close (11:30 ET) |
| W4 | 13:55 → 14:04 | 14:00 (Fed / Treasury announcements) |
| W5 | 14:55 → 15:04 | 15:00 Treasury close / settlement |
| W6 | 15:25 → 15:34 | Run-up to the close (MOC orders accumulating) |

For W1, M = the 09:34 close vs the 09:30 open. For the others, M = the window's last close vs its first close.

## Horizons
Entry at the next bar's open after the window. Exit at:
- **H1:** +30 minutes;
- **H2:** +90 minutes (capped at 15:59);
- **H3:** 15:59 close.

Pairs where the horizon would pass 15:59 are capped at 15:59 (W6 H2 and H3 coincide). That gives 6 windows × 3 horizons = 18 tests.

## Statistic and pass rule
Fade P&L = −sign(M) × forward return. Two-sided: a significantly negative fade means continuation.

A test passes if all of these hold:
- **Rank correlation:** Spearman rho(M, forward) has the **same sign in all 4 sub-periods** (2012-15, 2016-19 CFD; 2020-22, 2023-25 MNQ);
- **Significance:** Holm-adjusted p < .05 across the 18 tests;
- **Tradable version** (fade if rho < 0, follow if rho > 0, only when \|M\| is in the causal top tercile of the prior 250 sessions): net > 0 in all 4 sub-periods.

## Costs
0.942 bp (era A); 1.5 MNQ points (era B).

## No rescue
Windows, horizons and thresholds are fixed now.
