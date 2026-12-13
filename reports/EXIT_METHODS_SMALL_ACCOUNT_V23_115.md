# v23.115 result: small losses, bigger winners? (pre-registered `PREREG_EXIT_METHODS_SMALL_ACCOUNT_V23_115.md`)

Scripts: `scripts/exit_methods_small_account.py` (Part A) and `scripts/btc_us_open_momentum.py` (Part B).

**Boundary check:** the baseline reproduces ODM1 exactly (+8.75 bp two-era).

## Part A: 21 exit methods on frozen ODM1 entries
- Era A = USATECH CFD 2012-19, 662 trades (development).
- Era B = MNQ 2020-25, 444 trades (validation).
- All results are net bp per trade.

**Ranking on era A:**
- The **baseline (no stop, exit 15:59) ranks first**: +9.26 bp on A, +7.98 bp on B.
- The best alternative on era A was a 13:30 time exit. On era B it scored +7.58 vs +7.98 for the baseline (paired difference −0.40 bp, p .55) → **FAIL**.

**Every stop, target, trailing and partial rule lowers the mean in both eras:**

| Exit | Era B mean | Era B win rate |
|---|---|---|
| Fixed 1R-3R targets | +1.5 to +5.6 | — |
| Trailing stops | +0.8 to +5.0 | — |
| Half off at 1R, rest to breakeven | +3.0 / +4.1 | — |
| Tight stop only | +5.1 | 31% |

**Risk view (descriptive, post-hoc, not the pre-registered criterion):**
- A 0.25 × ADR stop caps the worst trade at −81 bp (baseline −383) and roughly halves the max drawdown (−672 / −606 vs −1,524 bp).
- The tight stop + 1R trail (B1 s0.25) has the highest per-trade Sharpe in both eras: 0.114 / 0.088 vs the baseline's 0.101 / 0.060. This is 1 of 21 variants chosen after seeing the results, so it is **logged for forward data only**.

**Path anatomy (R = 0.5 × ADR20; median R 49 bp on A, 74 bp on B):**

| Measure | Value |
|---|---|
| Median MFE | about 1.0R |
| Median MAE | about −0.8R |
| Time to the best point | about 135 minutes |
| Giveback | about 0.85R |
| First touched | +1R 43-46%, stop 34-38%, neither 19% |
| +2R reached before the stop | 17-18% |

Winners grow slowly and with deep dips. That is why tight stops and early targets cut the edge.

## Part B: BTC US-open momentum ($100-account route)
**Development 2020-22:** 333 trades, gross −0.08 bp, **net −22.08 bp** (spot fees and slippage 22 bp), win 42%, rho −0.028 → **FAIL**. Validation not run.

## $100 feasibility (ODM1 + tight-stop variant)
The 0.25 × ADR stop is about 68 NQ points in 2025.

| Vehicle | Risk per trade | Verdict |
|---|---|---|
| MNQ micro | about $136 | Impossible with $100 |
| NQ CFD at $0.10/pt | about $7 | The $20 loss cap allows about 3 stops; the era B worst losing streak was 7 → reject |
| NQ CFD at $0.01/pt | about $0.70 | Expected profit about $0.11 per trade, about $8 per year before CFD spread; broker access from Rwanda unverified |

## Conclusion
- **Letting winners run with stops: REJECTED.** A stop-first approach does not improve net results on our one surviving intraday entry. Holding the session is better.
- **BTC spot route: REJECTED** at development.
- **No strategy is both validated and executable with $100.**
