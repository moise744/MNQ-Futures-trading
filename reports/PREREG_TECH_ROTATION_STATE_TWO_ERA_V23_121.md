# PREREG v23.121: tech-vs-broad-market rotation state → next-session Nasdaq-vs-S&P pair trade (two-era)

**Written 2026-10-16, before running.** This includes §30 review #6 (overdue since v23.83):
- **New information:** the S&P CFD for 2012-19 is now owned, so Nasdaq-vs-S&P ideas can get a two-era test.
- **Untested horizon:** multi-day relative rotation. The survivors (ODM1, NQES1) are both about the Nasdaq vs the broad market.
- **Manufacturing check:** a two-family design, signs fixed in advance, Holm.

## Signal (known at the prior close)
- Q_k = the Nasdaq-leg return minus the S&P-leg return over the last k sessions, using 15:59 RTH closes (bp).
- **Era B:** MNQ (per-year roll-adjusted) vs the S&P CFD; windows that cross a year boundary are dropped.
- **Era A:** USATECH CFD vs USA500 CFD.

## Tests (signs fixed now; Holm across 2)
| Test | Hypothesis | Lookback | Predicted sign |
|---|---|---|---|
| T1 | Short-term reversal (liquidity / overreaction) | k = 1 | rho(Q_1, next spread) < 0 |
| T2 | Industry momentum (Moskowitz-Grinblatt) | k = 20 | rho(Q_20, next spread) > 0 |

- **Next spread:** the next session's Nasdaq-leg minus S&P-leg return, 09:30 open → 15:59 close.
- **Trade (each test):**
  - Q_k in the causal top or bottom tercile (prior 250 sessions) → pair trade in the predicted direction, equal notional;
  - intraday only;
  - cost: era A 1.94 bp; era B 1.5 MNQ pt (as bp) + 1.0 bp.

## Pass (each test)
- rho of the predicted sign in all 4 sub-periods (12-15 / 16-19 / 20-22 / 23-25);
- Holm one-sided p < .05;
- trade net > 0 in all 4 sub-periods;
- beats the random-direction 95th percentile.

**Overlap check (reported):** the correlation with NQES1's daily P&L.

**2026 stays sealed** (one shot for a frozen survivor). **No rescue:** no other lookbacks.
