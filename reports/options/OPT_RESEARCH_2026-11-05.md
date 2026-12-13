# Options with a $10 maximum loss: research report (OPT program, 2026-11-05)

Owner brief: defined-risk options only, maximum loss $10 per trade including fees, potential gain $30-$100+, evidence over excitement.

## Data and method
- **Real chains:** Cboe free delayed quotes at the 2026-11-04 close (`data/options_snapshots/2026-11-05/`): QQQ, SPY, XSP (Mini-SPX, $100 multiplier, cash-settled), Nanos (Mini-SPX, **$1 multiplier**), IWM. Underlying = the parity-implied forward (the snapshot's "current price" was a stale after-hours print).
- **Fees (IBKR, open to Rwanda residents):** US options $0.25 / $0.50 / $0.65 per contract by premium band, $1 minimum per order, plus about $0.05 third-party; **Nanos $0.065 + about $0.05**. Cash-settled index options need no closing trade.
- **Probability and EV, two ways:** (1) risk-neutral, from the market's implied vol; (2) empirical: 2006-2026 Nasdaq-100 / 2016-2026 S&P 500 daily paths (FRED), view A = returns scaled by the vol index (VXN / VIX) to today's level, view B = raw returns from days with the vol index within ±15% of today. Exit fees are counted when a trade pays.
- **Systematic test (OPT-2, pre-registered):** near-ATM 1-day S&P options priced from CBOE VIX1D (2023-04 → 2026-11), development 2023-24, test 2025-26.

## Main findings
1. **Most cheap options are bad bets.** Of 15,628 qualifying ≤$10 trades on 4 November, only 2-3% had positive empirical EV. Cheap **puts** and put spreads lose about 80-97% of the premium on average (the volatility risk premium sits in puts). **QQQ** lottery calls/puts lose about 86-96%.
2. **Near-ATM one-day options are about fairly priced, so they are not an edge.** VIX1D matches realised 1-day S&P moves (RMS ratio 1.02), but realised moves are fat-tailed (mean |move| 0.90 of the normal value), so ATM buyers lose on ordinary days. OPT-2: all 8 systematic rules (always call / put / straddle, "cheap short-dated vol", after a down day, trend, after a big day) are negative in both periods: −5% to −21% of the premium per trade at the price calibration that matches the real 4 November quote (κ ≈ 0.92; the pre-registered κ 1.16 was a 365- vs 252-day convention error, also negative). **FAIL, 0/8.**
3. **The one positive pocket is today's far-OTM S&P call wing (1-3 days).** Calls about 1.1-2.2% out of the money are priced at about 11-12% implied vol, below what this VIX regime has historically delivered on up days. EV is positive under both history views (about +50% to +130% of cost), with **win probability 4-9%**. This is **one snapshot after an election-day VIX collapse (20.8 → 16.6)**; whether it is repeatable cannot be tested without historical real chains → **DATA-LIMITED**. The daily free collector (`scripts/options/collect_chains.py`) builds that history from now on.
4. **Nanos** let near-ATM S&P options fit the $10 cap (about $2-4 each) with tiny fees, but on 4 November **no Nanos series was quoted after hours and only 20 series traded at all**: liquidity is the binding constraint.

## Shortlist (concrete contracts, 2026-11-04 close; these expire within days, so they are examples of the method, not live advice)
| Rank | Trade | Max loss | Max gain | Breakeven / move needed | P(profit) market / history | EV per trade (history A / B) | Liquidity |
|---|---|---|---|---|---|---|---|
| 1 | **XSP +C779 / −C783 call spread, exp 5 Nov** | $8.10 | $392 | 779.06 / +1.12% | 9.4% / 5.5-7.1% | +$6.6 / +$4.2 | OI 74, vol 143 |
| 2 | XSP C779 long call, exp 5 Nov | $8.05 | unlimited | 779.07 / +1.13% | 9.4% / 5.5-7.1% | +$10.6 / +$6.8 | OI 74, vol 308 |
| 3 | SPY +C785 / −C795 call spread, exp 9 Nov | $9.10 (+$1.40 exit fees if it pays) | $989 | 785.07 / +2.18% | 4.2% / 4.4% | +$7.9 / +$6.6 | OI 863, vol 947 |
| 4 | Nanos C770 × 2, exp 6 Nov | $7.80 | unlimited | 773.8 / +0.41% | 37% / 38-41% | about $0 | **no quotes, about no volume** |
| Avoid | any cheap put / put spread; QQQ lottery options; straddles | — | — | — | — | −80% to −97% | — |

**P&L at expiry for an index move of** −2% / −1% / 0 / +0.5% / +1% / +1.5% / +2% / +3%:
- #1 spread: −8 / −8 / −8 / −8 / −8 / **+287** / +392 / +392
- #2 call: −8 / −8 / −8 / −8 / −8 / +288 / +673 / +1,443
- #3 SPY spread: −9 at every move up to +2%, then +626 at +3%
- #4 Nanos ×2: −8 / −8 / −7 / +1 / +9 / +17 / +24 / +40

**Time decay and IV:** these 1-3-day options lose almost all of their value if the move does not come; a further IV drop hurts, and an IV spike helps. Max loss is the premium plus the entry fee; it cannot exceed $10.

## Risk of the lottery profile ($500 account, $10 per trade)
With a 5-7% win chance: P(10 losses in a row) 48-60%, P(30 in a row) 11-21%, and on average 14-20 trades before the first win. A real positive edge can still empty a $500 account before it pays. Never size up after losses.

## Status and next steps
- Systematic options buying (near-ATM): **NULL** (OPT-2).
- OTM S&P call wing: **EXPLORATORY, DATA-LIMITED**. Collect real chains daily (free) and test the frozen rule "buy the ~1.2σ OTM 1-3-day XSP call spread costing ≤ $10" on real prices after about 120 trading days; paper-trade meanwhile.
- MNQ options (multiplier $2): a $10 MNQ option is about 5 points, i.e. a far wing, the same lottery profile as the QQQ wings (strongly negative); not shortlisted.
