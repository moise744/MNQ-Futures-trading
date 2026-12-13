# PREREG v23.132: ODM1 trade management, i.e. stops that protect and let winners run (owner request 2026-10-18)

**Written before running.** The owner's principle: success comes from management and risk control, not an 80% win rate.

**Entry:** frozen ODM1, unchanged:
- signal: |09:30 open → 09:34 close| above the causal top tercile;
- follow its direction; enter at the 09:35 open.

## Risk unit and rules common to every variant
- **Risk unit:** R = 0.25 × the median RTH range of the prior 20 sessions (causal; about 68 MNQ points in 2025). Every variant starts with a 1R stop unless stated.
- **No lookahead:** stop moves and add triggers are decided on a 1-minute **close** and take effect from the next bar.
- **Fills:** a stop is checked before anything else inside a bar; a stop gapped through fills at the bar open; everything is forced out at 15:59.
- **Costs:** era A 0.942 bp per unit, era B 1.5 pt per unit round trip.

## Variants (12, fixed now; all with 1R initial stop unless stated)
| ID | Rule |
|---|---|
| V0 | No stop, exit at 15:59 (frozen ODM1 baseline) |
| V1 | Fixed 1R stop only |
| V2 | Chandelier: stop = best close − 1.0R, active from entry |
| V3 | Chandelier, 1.5R initial and trailing |
| V4 | Chandelier, 2R initial and trailing |
| V5 | Breakeven then trail: at +1R the stop moves to entry; from +2R it trails 1R behind the best close |
| V6 | Ratchet steps: at +nR (n = 1, 2, 3...), the stop moves to +(n − 1)R |
| V7 | Time tightening: after 60 minutes, if in profit, the stop moves to breakeven; after 120 minutes it trails 0.5R behind the best close |
| V8 | Swing (structure) trail: after +1R, the stop = lowest low (or highest high for shorts) of the last 30 one-minute bars, never loosened |
| V9 | Accelerating trail: trail distance = R × max(0.4, 1 − 0.15 × profit-in-R), behind the best close |
| V10 | Partial + runner: half off at +1.5R; the runner moves to breakeven and trails 1R behind the best close |
| V11 | **Pyramiding** (add to winners, never to losers): +1 unit at +1R and +1 unit at +2R (max 3 units). After each add, the common stop moves so the total open risk is no more than the initial 1R: after add 1 the stop is at entry; after add 2 it is at +1R. Afterwards it trails 1R behind the best close. Results are per initial unit; costs are paid per unit |

## Selection and validation (two eras)
- **Metric (pre-declared, the fair one when stops change risk):** per-trade Sharpe = mean net / sd net, per initial risk unit.
- **Selection:** the best variant on **era A** (USATECH CFD 2012-19, frozen-quote sessions dropped).
- **Validation on era B** (MNQ 2020-25), once:
  - the chosen variant's Sharpe > V0's, with a paired bootstrap (2,000 resamples of trades) one-sided p < .05;
  - **and** its mean net > 0.

## Also reported for every variant, both eras
Mean net (bp), win rate, average win and average loss in R, expectancy in R, worst trade, max drawdown, longest losing streak.

**Notes:**
- This is the owner's "psychology" view: how it feels to trade, beside how it pays.
- Trials = 12 (caution on top of the 21 exits of v23.115).
- Pyramiding is permitted with this justification (§23), with risk capped at 1R. No averaging down, no martingale.

**No rescue:** no new rules after results are seen.
