# How to start the CAA1 forward test (free, no data purchase)

**Goal:** record CAA1's live signals on genuinely new data, day by day, using the code already built and tested. This is the only way left to confirm CAA1 (it cannot be tested on older years without buying data).

## What you need
1. **A free futures demo account with 1-minute MNQ history export.** Examples: NinjaTrader (free simulation), or a broker demo that can export bar data to CSV. Any source works if it gives real exchange MNQ prices **and volume**. Not Yahoo (owner rule).
2. **This project folder**, with Python as already set up.

## Daily routine (about 5 minutes, after 16:00 New York time)
1. In the demo platform, open **MNQ (front month, e.g. MNQZ26), 1-minute bars**, and export today's bars (more days is fine) to CSV with the columns:
   `timestamp, open, high, low, close, volume` (timestamp = the bar's open time).
2. Save the file in `data/forward_bars/inbox/` (any name ending in `.csv`).
3. Run:
   ```
   python scripts/build_forward_bars.py --tz America/New_York
   python scripts/paper_daily_run.py --bars-csv data/forward_bars/combined.csv
   ```
   Use `--tz America/Chicago` if your platform exports in Chicago (CME) time, or `--tz UTC` for UTC.
4. The runner appends each signal to `reports/paper_ledger.csv` (append-only; it never overwrites). It tells you the exact order. For example:
   `CAA1 LONG signal at 10:43 ET bar close 30308.00; LIMIT BUY 30307.75 (1 tick better), cancel if unfilled after 1 min; exit 15 min after fill`.

## If you also place the orders in the demo (recommended)
- Place exactly the order printed. If it did not fill within 1 minute, cancel it and record "not filled".
- Exit 15 minutes after the fill with a market order. No stop.
- Write down the actual fill prices. This is the execution check the backtest cannot do.

## Important notes
- **Automation matters.** CAA1's edge fades within 1-2 minutes. Doing it by hand at the end of the day only RECORDS signals; it does not trade them in time. To trade them live you would later need an automated order (the code is ready; connecting it to a broker is a separate step).
- **Contract rolls (March/June/September/December):** switch to the new front month; keep at least 2 days of the new contract before trusting a signal.
- **Gaps:** if you miss days, export the missing days too. CAA1's filters need the **most recent 90 trading days with no gap** (volume over the prior 40 sessions; the quiet-overnight filter over 90 days). The owned history ends 2026-05-29, so **your first export must cover from June 2026 to today** (about 5 months of 1-minute bars, 24-hour session, not just regular hours). After that, daily exports are enough. (Corrected 2026-10-11: the earlier text said the May 2026 history was enough, which is only true for a start in early June.)
- **Kill switch** (fixed in advance, `reports/CAA1_KILL_SWITCH_RULE.md`): stop if the average result per trade is below -7.1 / -4.0 / -2.8 / -1.5 points after 40 / 80 / 120 / 200 trades.
- **Expect about 6-7 CAA1 signals a month.** Proving a +3-point edge takes years. The first months mainly check that signals and fills behave as modelled.

Self-test (2026-10-02): the combined history (2025 corpus plus Jan-May 2026) runs end to end and produced a correct CAA1 order instruction for 2026-05-29.

## ODM1 and OER1 (added 2026-10-12)
After building the combined bars (step 3 above), also run:
```
python scripts/odm1_oer1_daily.py
```
- **ODM1 (intraday):** decide at 09:35 NY (**15:35 Kigali**). If there is a signal, enter in the printed direction (by about 15:45 Kigali at the latest) and exit at the 15:59 NY close (21:59 Kigali).
- **OER1 (overnight):** decide at 15:59 NY (21:59 Kigali); enter at 16:00 NY (22:00 Kigali); exit at the next day's 09:30 NY open (15:30 Kigali).
- **Ledger:** completed trades from June 2026 onward go to `reports/forward_ledger_odm1_oer1.csv` (append-only).
- **Kill switches** are printed automatically; they were fixed on 2026-10-12, before any forward trade.
- **For ODM1 you need the first 5 minutes of today's bars before 09:35 NY:** export (or read off the demo chart) the 09:30-09:34 bars. The script can then be run again after the close to record the result.
