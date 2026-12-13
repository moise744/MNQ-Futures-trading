# PREREG v23.107: ODM1 deep dive (practical anatomy; rule frozen, descriptive)

**Written 2026-10-11, before running.** All on the frozen ODM1 signal: the first 5 minutes in the causal top tercile → follow; entry at the 09:35 open; exit at the 15:59 close.

**Data:**
- MNQ 2020-25 (era B, points and $ per micro) for the practical items;
- the 2012-19 Nasdaq CFD (era A, bp) where noted.

Nothing here changes ODM1. Any better variant is a NEW idea needing forward data.

## A1 When is the profit made?
Average cumulative P&L (follow direction) at 10:00, 10:30, 11:00, 12:00, 13:00, 14:00, 15:00 and 15:59, for both eras. Share of the final P&L earned by each checkpoint.

## A2 Entry-delay curve
Entry at 09:35 (frozen) and at 09:36, 09:37, 09:40, 09:45, 10:00, 10:30, each with the 15:59 exit. Manual trading from Kigali means 15:35-16:00 local time.

## A3 Exit alternatives (descriptive)
- **Fixed time exits:** 12:00, 13:00, 14:00, 15:00, 15:59.
- **Breakeven stop** once the trade is up by the first-5-minute range.
- **Trailing stop:** after +1× the first-5-minute range, trail at 1× that range.
- **Target exit** at +2× the first-5-minute range, else 15:59.

## A4 Opening volume (era B only; the CFD has no exchange volume)
First-5-minute volume ÷ its prior 20-day mean, split into terciles. Prediction (order-flow persistence): higher volume → stronger continuation.

## A5 Shape of the first 5 minutes
- **Close location** of the 09:34 close within the 5-minute range, along the signal direction: top third, middle, bottom third.
- **Path:** whether the 5 minutes made one clean push (high and low near the two ends) or reversed inside the window.

## A6 Streaks and drawdowns (era B, 1 micro)
- Longest losing streak; drawdown duration; worst 20-trade window.
- Expected and worst month at 1 micro.

## A7 Small-account version
The same rule on a Nasdaq-100 CFD sized at about $0.10 per point (100× smaller than 1 MNQ micro is about $0.02/pt; check broker minimums). Report $ per trade, worst trade and max drawdown in $ at that size, and the account size needed to keep the worst drawdown ≤ 20%.
