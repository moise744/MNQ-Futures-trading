# PRE-REGISTRATION v24.44: buy-the-dip in an uptrend on the Nasdaq-100, daily (Connors-style RSI-2), always with a stop (FRED NASDAQ100; discovery 1987-2005, one-shot check 2006-2025) (2026-11-29)

**Owner:** "research everywhere, books"; always a stop, any stop size; a 40% win rate is fine.

**Source (book):** Connors and Alvarez, *Short Term Trading Strategies That Work* (2008). Buy when the index is above its 200-day average and the 2-day RSI is very low; sell on strength. One of the most widely taught retail rules.

**Novelty:** tested here only as intraday 1-minute rules (v23.94 RSI-2; v24.28 C4, a 3-close fade) and on FX daily 2015-20 (FXI-35 E4). **Never on the Nasdaq-100 daily** with its classic parameters.

**Staleness gate:** published 2008. The check years 2006-2025 are mostly post-publication: a pass there is strong, a fail is expected for a stale effect.

**Instrument:** the Nasdaq-100 index (tradable as QQQ, a CFD or NQ/MNQ futures). This is not a Databento MNQ study; the owner's Databento-only rule covers MNQ intraday research, and this is a daily index test on a free FRED series (disclosed).

**Data:** FRED NASDAQ100 daily close 1986-2026, validated:
- 10,658 days;
- one gap > 5 days (2001-09);
- the largest moves are real events;
- year-end returns matched in v24.26.

Written before any result.

## §37 counterparty block

| Question | Answer |
|---|---|
| Statistical | Do short, sharp dips inside an uptrend recover within days, net of costs, beyond random entries in the same uptrend? |
| Economic | Liquidity provision: short-term sellers (margin calls, panic, de-risking funds) push prices below value; buyers who supply liquidity are paid by the rebound |
| Counterparty | Forced or impatient sellers in a short dip |
| What makes them right | A genuine regime break (2000, 2008) where dips keep falling: the 200-day filter and the stop exist for this |
| Prediction a noise pattern would not make | The dip entries beat random entries on uptrend days with the same exit rules; the deeper the dip (RSI 5 vs 10), the better the rebound (dose) |
| Execution | Buy at the close on the signal day (a market-on-close order); sell at the close |

## Rules (frozen; classic parameters)

**Trend filter:** close > its 200-day simple average.

**Entry:** RSI(2) (Wilder) < 10 at the close → buy at that close.

**Exits (the first to happen):**
1. close > its 5-day average (the Connors exit);
2. **stop:** a close ≤ entry − k × N20 (N20 = the 20-day mean absolute daily change), exit at that close;
3. 10 trading days.

**Stops:** k ∈ {2, 3, 4}, **primary k = 3**. No overlapping trades.

**Costs:** 0.03% per side + financing 2.5%/yr while held.

**Unit:** R = net return ÷ the stop distance (k × N20 / entry).

## Tests (discovery 1987-01 → 2005-12)

**T1 passes if all hold:**
- mean R > 0, one-sided p < .05;
- above the 95th percentile of **random uptrend entries** (the same count, days with close > the 200-day average, the same exits; 500 seeds);
- positive in at least 60% of years with trades;
- k 2 / 4 the same sign.

**Dose (reported, part of the mechanism check):** RSI < 5 vs 5-10 mean R.

**Check 2006-2025 (if T1 passes; one shot):** mean R > 0, one-sided p < .10, above the random 95th.

**Reported:**
- trades per year;
- win rate, average win/loss, the worst trade;
- the longest losing run;
- $/yr at $15 risk;
- time in market.

## No rescue

RSI(2) < 10, the 200-day and 5-day averages, the 10-day cap, k and costs are frozen.
