# PREREG v23.171: small stop → breakeven → trail, tested on all four candidates (owner request 2026-10-18)

**Written before running.** Owner: "always enter and put a small stoploss... if the market didn't go against me at the start... directly put the stop to breakeven and then trail... if I lose, it's small".

Entries are frozen for every strategy. Only the exit management is tested.

## The recipe (one family, identical for every strategy)
- **Initial stop:** s × R from entry, s ∈ {0.25, 0.5, 1.0}.
- **Breakeven:** when the best 1-minute close reaches entry + b × R, the stop moves to entry (b ∈ {0.5, 1.0}).
- **Trail:** after breakeven, stop = best close − t × R, never loosened (t ∈ {0.5, 1.0}).
- Mechanics:
  - The stop is checked intrabar, stop-first.
  - The fill is at the stop, or at the bar open if it gapped through.
  - Updates happen on 1-minute closes.
  - NQES1 is a spread with closes only: its stop triggers on a close and exits at the next minute's open, as in v23.163.
- **Time exit:** each strategy's frozen exit time. CAA1 is also run with the time limit extended to 90 minutes, "let winners run" (reported as its own row).
- 3 × 2 × 2 = **12 cells per strategy**.

## Risk unit R (fixed by one rule; no tuning)
- R = 0.25 × the 20-session median RTH range × √(horizon / 390 min).
- **ODM1:** horizon about 385 min, so R = 0.25 × ADR20, the existing ODM1-T R.
- **CAA1:** 15 min, so R = 0.049 × ADR20.
- **OER1:** R = 0.25 × ADR20.
- **NQES1:** its own spread unit U from v23.163.
- All of these are causal (prior sessions only).

## Data, costs and split (as in each strategy's own tests)

| Strategy | Selection set | Validation set | Cost | Baseline |
|---|---|---|---|---|
| ODM1 | era A 2012-19 CFD | era B 2020-25 MNQ | 0.942 bp (A), 1.5 pt (B) | ODM1-T (1R chandelier) and no-stop ODM1 |
| NQES1 | era A (VALID50) | era B | 1.942 bp (A), 1.5 pt + 1 bp (B) | frozen no stop |
| CAA1 | 2020-22 | 2023-25 | 1.5 pt (market at the signal close) | frozen 15-minute exit, no stop |
| OER1 | 2020-22 | 2023-25 | 2.0 pt | frozen no stop |

## Rule
For each strategy:
- pick the cell with the highest per-trade Sharpe on the selection set;
- **PASS** if, on the validation set, its Sharpe beats the baseline's **and** its mean net > 0 with one-sided p < .05;
- Holm is applied across the 4 strategies (and CAA1's 90-minute row) for reporting.

## Reported for the owner (validation set; chosen cell vs baseline)
- win rate; average win and average loss; worst trade;
- longest losing streak;
- share of trades closed at about breakeven;
- money per trade (1 micro).

**No rescue. A passing cell becomes a forward-only management candidate; no frozen rule changes.**
