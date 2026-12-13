# PREREG v23.134: ODM1-T improvement levers (owner: "try everything")

**Written 2026-10-18, before running.**

**Baseline:** ODM1-T 1R (v23.132 V2):
- frozen ODM1 entry at 09:35;
- stop 1R, then trail 1R behind the best 1-minute close;
- exit by 15:59;
- R = 0.25 × the median RTH range of the prior 20 sessions.

**Bar rules:** stop first inside a bar; gap-through fills at the open; costs as before (CFD 0.942 bp, MNQ 1.5 pt per unit).

## Levers (10, each a single change to the baseline; fixed now)
| ID | Lever | Exact rule | Prior reason |
|---|---|---|---|
| L1 | Structural stop | Initial stop at the 09:30 open price (the opening-auction price) instead of 1R; the 1R trail applies once best close − 1R is beyond the open | If price returns to the open, the opening thesis has failed (v23.125) |
| L2 | Time exit 11:00 | Same trail; flat at the 10:59 close | About 2/3 of ODM1's profit arrives by 11:00 (v23.107) |
| L3 | Time exit 13:00 | Same trail; flat at the 12:59 close | Same, a later checkpoint |
| L4 | Tighter after 11:00 | Trail distance 0.5R from 11:00 on | Protect profit once most of the move is done |
| L5 | One re-entry | If stopped out before 13:00, re-enter once (same direction) at the next open after a close beyond the best close before the stop-out; same 1R stop and trail | Trends that shake out and resume |
| L6 | Trail on 5-minute closes | The stop is updated only every 5 bars, from the 5-minute closing price | Less noise from single minutes |
| L7 | Equal-risk sizing | Size each trade so 1R costs the same money (P&L measured in R) | Calmer-day trades are not under-sized |
| L8 | Signal-strength sizing | 2 units when \|M\| is above the causal 90th percentile (prior 250), else 1 | Dose-response: the top 20% of moves earned more (v23.105) |
| L9 | Skip news / settlement mornings | No trade on CPI or NFP days, monthly OPEX (3rd Friday) or quad witching | ODM1 lost on these days (v23.105; post-hoc there, flagged) |
| L10 | Add NQES1 | Daily book = ODM1-T + NQES1 pair (equal notional), measured per trading day | A second, partly independent opening signal |

**Data for the news days:** CPI and NFP dates from the BLS-based files (2008-2024) plus the project's 2020-2025 release-day files. OPEX is computed. **Data for L10:** NQES1 trade logs:
- era A: corrected era test, `reports/nqes1_era_s3_trades.csv`;
- era B: `reports/nqes1_trades.csv`.

## Metric and pass
- **Metric:** per-trade Sharpe (mean / sd of net); per trading day for L10.
- **Units:** L7 in R units; L8 in units of risk (bp × size, Sharpe compared).
- **A lever PASSES only if:**
  - its Sharpe beats the baseline in **era A (2012-19) AND era B (2020-25)**;
  - and in era B the paired bootstrap (2,000 resamples) one-sided p, **Holm-corrected across all 10 levers**, is < .05.

**Report:** every lever, both eras: mean, Sharpe, win rate, worst trade, max drawdown.

**Afterwards:** passing levers are combined into "ODM1-T+", reported on 2026 Jan-May (descriptive; that period is not sealed for this family).

**Trials:** ODM1 exits/management now 21 + 12 + 10; a deflated view is reported.

**No rescue.**
