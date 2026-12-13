# Demo forward record for ODM1-T: step by step (2026-10-18)

**Goal:** trade ODM1-T on a free demo account on days nobody has seen before. This record is the only way to confirm the edge. It costs nothing.

## Part A: what you do once (about 30 minutes)

1. **Open a free futures demo account** that gives:
   - (a) live CME futures prices for **MNQ**;
   - (b) a way to **export 1-minute bars to a file**;
   - (c) a demo account for placing practice orders.

   **NinjaTrader** (free simulation account, ninjatrader.com) is the usual choice and its exports are supported here. Its 1-minute export is under *Tools → Historical Data → Export*. Any platform with a CSV export works too, for example TradingView's *Export chart data*.
   - **Never Yahoo.**
   - Check during sign-up that the account shows CME futures data (some demos give equities only).

2. **First export: 1 June 2026 to today.**
   - Use MNQ front month, 1-minute bars, the **full 24-hour session** (not regular hours only).
   - Our own data stops on 29 May 2026, and the tracker needs an unbroken history.
   - Save the file into: `MNQ-Futures-trading\data\forward_bars\inbox\`
   - If your platform only keeps a few weeks of 1-minute history, tell me what it offers and I will adapt the tracker.

3. **Check the import:** double-click **`RUN_FORWARD_DAY.bat`** in the project folder.
   - It should say `no gaps longer than 4 days since May 2026: OK` and print the plan for the next session.
   - If it shows a gap warning, export the missing days.
   - If the times look shifted, your platform exports in another time zone. Run it with `--tz America/Chicago` (CME time) or `--tz UTC`, or send me one line of the file.

## Part B: every trading day (about 10 minutes)

**The evening before (any time after 22:00 Kigali):**
1. Export today's MNQ 1-minute bars into the inbox. Overlap with earlier files is fine.
2. Double-click `RUN_FORWARD_DAY.bat`. It prints the next session's plan, for example:
   - `Trade only if the 5-minute opening move is bigger than 19.3 bp`
   - `LONG if 09:34 close > P x 1.00193 · SHORT if 09:34 close < P x 0.99807`
   - `Risk unit R = 33.7 bp (about 102 MNQ points)`

   Write down the two multipliers and R.

**At the open** (15:30 Kigali; 16:30 when New York is on winter time, from early November to mid-March):

3. Note the **09:30 open price P** of the first 1-minute bar.
4. At the **close of the 09:34 bar** (15:34:59 Kigali):
   - **Above P × the long multiplier:** buy 1 MNQ micro at market (on the demo).
   - **Below P × the short multiplier:** sell 1 at market.
   - **Otherwise:** no trade today. That happens on about 2 days in 3, which is normal.
5. **Set the stop** 1R away from your fill (R in points is printed).
6. **After each 1-minute close**, move the stop to *best close − R* (longs) or *best close + R* (shorts). **Only tighten it, never loosen it.** If the platform has a trailing stop, set it to R points.
7. If the trade is still open at **15:59 NY (21:59 Kigali)**, close it at market.
8. Write your actual fill prices in a notebook. They are the execution check.

**The next evening:** export and run `RUN_FORWARD_DAY.bat` again.
- The tracker records the completed trade itself in `reports/forward_ledger_odm1t.csv` (it never overwrites).
- It shows the running average in R and the kill switch.

## Rules that protect the test

- **Take every signal.** The profit comes from a few long winners (v23.138). Skipping days ruins the test.
- **Don't change the rule.** Ideas go to the notes for later.
- **Kill switch, fixed in advance:** stop if the average result per trade falls below −0.263R after 40 trades, −0.166R after 80, −0.123R after 120, or −0.080R after 200. Also stop if fills are much worse than the stop price.
- **Contract roll:** in March, June, September and December, switch to the new front month (e.g. MNQZ26 → MNQH27) when the platform does. Keep two days of the new contract before trusting a signal.
- **Patience:** about 6 trades a month, about 40% winners, and long flat stretches are normal. The first months check that signals and fills behave like the backtest. Proof takes years.

## Optional

`RUN_FORWARD_DAY.bat --all` also records CAA1, ODM1 and OER1 signals (records only, kept separate).
