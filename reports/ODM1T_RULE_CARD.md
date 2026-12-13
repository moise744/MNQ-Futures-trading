# ODM1-T rule card (frozen v23.132; equal-risk sizing v23.134 / v23.138)

**Status:** promising, not confirmed. Trade it on a **demo account first**. Every number below is a backtest estimate.

## Daily routine (Kigali = New York + 6 h in NY summer time, + 7 h in NY winter time, early November to mid-March)
| When (New York) | Kigali, NY summer | Kigali, NY winter | Do this |
|---|---|---|---|
| 09:30:00 | 15:30 | 16:30 | Note the MNQ price at the open (first 1-minute bar's open) |
| 09:34:59 | 15:34:59 | 16:34:59 | Note the close of the 09:34 bar. Move M = (09:34 close ÷ 09:30 open − 1) |
| 09:35 | 15:35 | 16:35 | **Trade only if \|M\| is in the top third of the last 250 days' opening moves.** The tracker prints the threshold and the signal. Direction = direction of M |
| 09:35 | 15:35 | 16:35 | Enter with a **market order** (limit orders miss the best trades, v23.135). Up to 60 seconds late is fine (v23.138) |
| On entry | | | Set the **initial stop 1R** from entry. R = ¼ of the median daily range of the last 20 days (about 90-110 MNQ points in 2026; the tracker prints it) |
| During the trade | | | Trail the stop with one of the three methods below. **Only ever tighten, never loosen** |
| 15:59 | 21:59 | 22:59 | If still open, close the trade |

## Three ways to trail the stop (v24.24; same backtest quality, 2020-25)
| Method | What you do | Result per trade (2020-22 / 2023-25) |
|---|---|---|
| **Research rule** | After every 1-minute close: stop = best close so far − 1R | +0.071 / +0.212 R |
| **Check every 15 minutes** | Every 15 minutes (16:50, 17:05, ... Kigali winter): stop = best close so far − 1R; the resting stop stays in between | +0.044 / +0.194 R |
| **Broker trailing stop 1.25R** (set once at entry, then nothing) | Use the platform's trailing-stop order with a distance of 1.25R (the tracker prints it in points) | +0.066 / +0.174 to +0.197 R; on 1-second data better than the research rule (78 trades) |
- **Do not use a broker trailing stop at 1R:** it trails the best *price*, not the best *close*, so it sits too close and cuts the long winners (2023-25 +0.11 R instead of +0.21 R).
- Checking only every 30 or 60 minutes costs too much in 2020-22 (−0.03 / +0.02 R).
- These are execution choices made after the v24.24 study (forward-only); the signal is unchanged.

## Size (same money at risk every trade)
- Contracts (or CFD size) = risk budget ÷ (R in points × $ per point).
- MNQ micro = $2 per point, so with R = 65 points one micro risks about $130.
- On a Nasdaq-100 CFD at $0.10 per point, risk is about $6.50.
- Never increase size after losses. Never add to a losing trade.

## What to expect (2020-25 backtest, after costs, with a 2 bp realism haircut)
- About **74 trades a year**, about 1 in 3 trading days.
- **Win rate about 40%.** Most trades are small quick losses (a quarter are stopped within 10 minutes).
- The profit comes from the few trades that run for hours: the best 10% of trades made more than all the profit.
- Long flat periods are normal: up to about **14 months** without a new account high in 2020-25.
- **Take every signal:** skipping days risks missing the few big winners.

## Kill switch (fixed before any live trade)
Stop trading ODM1-T if the average result per trade, in R, falls below:

| After | Stop if average below |
|---|---|
| 40 trades | −0.263 R |
| 80 trades | −0.166 R |
| 120 trades | −0.123 R |
| 200 trades | −0.080 R |

Also stop on any execution problem: fills much worse than the stop price, or missed exits.

## Honest limits
- The trailing-stop rule was chosen after looking at the results (1 of 43 variants). ODM1 itself passed two eras; ODM1-T does not have independent confirmation.
- The forward record **cannot prove** the edge quickly: it needs about 550 trades (about 7 years) even at the backtest edge. It mainly catches failure and checks execution.

## Tools
- `python scripts/build_forward_bars.py`: merges demo/broker 1-minute exports from `data/forward_bars/inbox/` (24-hour session, June 2026 onward).
- `python scripts/odm1t_daily.py`: prints the day's signal, entry, R, initial stop and result. It appends forward trades to `reports/forward_ledger_odm1t.csv` and checks the kill switch.
- **Parity:** the tracker reuses the backtest's own functions. It matches the backtest to 0.002 bp on shared 2025 days, and needs at least 250 sessions of history (met from June 2026).

## Optional demo variant: ODM1-T-ADD ("add when already safe"; forward-only candidate, v23.183-v23.188)
- **Risk 3.5% of the account per trade** instead of 5%.
- The first time a 1-minute close is **1R in your favour**, the trailing stop is at your entry, so the trade can no longer lose. **Add a second equal position at the next minute's open.**
- Both positions use the same trailing stop (best close − 1R) and exit together (stop or 15:59).
- Add **only once** per trade. Never add to a losing trade.
- **Evidence:**
  - beat plain ODM1-T at 5% in both eras at equal average exposure (median, worst and best case, lower ruin);
  - robust to the add point (0.75-1.5R);
  - still ahead with up to +3 points of extra cost.
  - Not yet proven forward. The tracker records it as a shadow column (`tadd_R`) next to ODM1-T.

## Prop-firm route (v24.38, 2026-11-27; descriptive)
50K evaluation ($3,000 target, $2,000 EOD trailing floor, best day ≤ 55% of profit): trade **1-2 MNQ micros** (1R ≈ $218 per micro at today's price). Expected value per attempt at the realistic edge ≈ $0-275 depending on fee type; most attempts fail; a pass takes about 2-7 months. Confirm the firm's current rules (and that a semi-automated trade is allowed) before paying.
