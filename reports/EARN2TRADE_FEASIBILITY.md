# Can our strategies pass and profit at Earn2Trade? (2026-10-02, engineering on inspected 2020-2025 data)

Scripts: `scripts/earn2trade_prop_sim.py` (historical rolling starts), `scripts/earn2trade_bootstrap.py` (4,000 bootstrapped paths of real weeks per cell), `scripts/earn2trade_breakeven.py` (funded stage + break-even edge). Results: `reports/earn2trade_*.csv`.

## Rules used (earn2trade.com and help.earn2trade.com, read 2026-10-02)
| Account | Target | EOD trailing drawdown | Daily loss limit | Monthly fee |
|---|---|---|---|---|
| TCP25 | $1,750 | $1,500 | $550 | $150 |
| GAU50 / TCP50 | $3,000 | $2,000 | $1,100 | $170 |
| TCP100 | $6,000 | $3,500 | $2,200 | about $250 (estimate) |

- **Hard fails:** the daily loss limit and the drawdown are both checked on real-time equity, including the open trade. Each trade's worst point is modelled.
- **Consistency:** no day may be 30% or more of total profit.
- **No minimum days** (since July 2026).
- **Contracts:** 10 micros = 1 contract.
- **Resets:** free reset on rebill.
- **Funded stage:**
  - 80% split above a buffer equal to the drawdown;
  - $139 activation fee taken from the first withdrawal.
- **Assumptions (not confirmed by the public pages):**
  - the funded floor stops trailing at the starting balance;
  - weekly withdrawal of everything above the buffer.
- **Automation:** not clearly allowed. Trade copiers and "software that provides an unfair advantage" are banned. CAA1 needs near-instant entry: ask Earn2Trade support before anything.

## Results (bootstrap, GAU50 / TCP50, best sizes)
| Strategy (per-trade edge) | Micros | Pass chance | Months to pass (median) | Fees per pass | Funded payout, first year | Value per pass |
|---|---|---|---|---|---|---|
| CAA1 backtest (+5.7 pt) | 5 | 39% | about 4.6 | $2,030 | $1,349 | **-$681** |
| CAA1 backtest | 3 | 71% | about 10 | $2,717 | $930 | -$1,787 |
| CAA1 about realistic (+3.5 pt) | 5 | 28% | about 5 | $2,831 | $973 | **-$1,858** |
| CAA1 realistic + D2N | 2 | 36% | about 5 | $2,071 | (history: about $1,600, account blown 68%) | negative |
| D2N alone, EDLH alone | any | 0-75% | | | | negative everywhere |

**Why it fails:**
- **Sizing squeeze.** Small size survives the $2,000 drawdown but takes 10-20 months to make $3,000, paying $170 every month. Size big enough to be quick and the drawdown or the $1,100 daily limit is hit.
- **Funded accounts don't last.** They usually blow up within a year at the sizes that pass, so payouts stay below what the evaluations cost.

**Break-even:**
- **Merely breaking even** needs about +7.7 pt per trade (about 35% above CAA1's backtest, about 2.5x the realistic +3 pt).
- **A clearly worthwhile result** needs about +10 pt or more per trade, at 4-5 micros.

## Verdict
- **Expected value is negative** with every strategy we have. It is about -$57 to -$160 per month of fees at the best sizes, even before considering that CAA1 is still unconfirmed (Level 1).
- **Not recommended.** It would spend the owner's limited capital on fees.
- **Revisit only if** a forward record shows CAA1 performing near its backtest, and Earn2Trade confirms in writing that automated execution is allowed.
