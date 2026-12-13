# H47 Breakeven-Inflation Strategy — TradingView Deployment Instructions

Pine Script: `h47_breakeven_inflation_gold.pine`
Full research: `reports/XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_REPORT.md` (read this first — it states honestly
what is and isn't validated, including a real data-timing caveat that affects how much to trust this)

## 1. Loading the script

1. Open TradingView, go to a **XAU/USD chart** (spot gold — e.g. `OANDA:XAUUSD`, `FOREXCOM:XAUUSD`, or your
   broker's own gold symbol).
2. **Set the chart timeframe to 1D (Daily).** This is not optional — the script's entry/hold/exit logic is
   defined entirely in daily-bar terms. The script will show a red on-chart warning if you're on any other
   timeframe.
3. Open the Pine Editor (bottom panel), paste in the full contents of `h47_breakeven_inflation_gold.pine`,
   and click "Add to chart."

## 2. Verifying the FRED data feed works before trusting anything

The script pulls `FRED:DGS10` (10-Year Treasury yield) and `FRED:DFII10` (10-Year TIPS yield) via
`request.security()`. **Before trusting any backtest result:**

1. Look at the plotted orange "breakeven change" line in the script's own pane. It should show small,
   mostly-daily values roughly in the range of −0.10 to +0.10 (occasionally larger during volatile periods),
   NOT a flat line at zero and NOT `na`/blank.
2. If it looks wrong (flat, blank, or obviously implausible), open TradingView's own symbol search and type
   "DGS10" and "DFII10" to confirm the exact ticker names available on your account/data plan — FRED ticker
   naming can vary slightly by TradingView plan tier. If you find different tickers, use the script's own
   "10-Year Treasury yield ticker" / "10-Year TIPS yield ticker" input fields (under the "Data" group) to
   correct them — you do not need to edit the code itself.
3. **Read the blue "DIAGNOSTIC" label** that appears at the bottom-right of the chart (added specifically to
   make feed problems visible rather than silently producing a meaningless backtest). It shows the total bar
   count, how many bars had a missing (`NA`) breakeven reading, how many bars actually fired a signal, and the
   latest DGS10/DFII10 values. **If "NA breakeven bars" is a large percentage, the FRED feed is not resolving
   correctly on this chart/symbol — do not trust any Strategy Tester result until that percentage is low
   (close to 0%).** This is the single fastest way to tell a genuine data-feed problem apart from a real (if
   disappointing) result.

## 2a. IMPORTANT — the signal does not depend on which chart symbol you use

`breakevenChange` comes entirely from the FRED tickers via `request.security()` — it has nothing to do with
whichever chart symbol the script is drawn on. **This means running the script on an unrelated instrument
(MNQ, SPY, anything) fires the exact same signal days as running it on gold — the only thing that changes is
what asset gets traded with that signal.** If you see a good-looking backtest on an instrument other than
gold, **that is not evidence the strategy works there** — there is no research behind that pairing, and a
strongly trending instrument (e.g. an equity index in a multi-year bull run) can make almost any sufficiently
frequent signal look profitable by riding general upward drift, not a real edge. Only a gold/XAU-USD result is
actually informative about this strategy.
3. If no FRED data is available on your plan at all, this strategy cannot function as written — there is no
   built-in fallback.

## 3. Running the backtest

1. Open the "Strategy Tester" tab at the bottom of TradingView.
2. Set the chart's date range to include as much daily gold history as your data plan provides.
3. Check the **List of Trades** and **Performance Summary** tabs. Compare the broad shape (win rate near
   ~55%, a meaningful but not huge per-trade edge) against the research figures in the final report — exact
   numbers WILL differ (different data vendor, different exact historical window, TradingView's own execution
   assumptions, and the data-timing caveat below), but the general shape should be directionally similar. If
   it looks wildly different (e.g., win rate under 40% or a strongly negative expectancy), stop and
   investigate before trusting the script — do not assume the code is correct just because it runs without
   errors.

## 4. Before considering ANY live capital

**Read `reports/XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_REPORT.md` section 5 in full — especially item 6, the
data-timing/causality caveat.** In short: the historical research measured a same-day (contemporaneous)
relationship between breakeven-inflation changes and gold's own daily return. US Treasury yield data
typically publishes mid-afternoon US time, while gold's own "daily close" in this research falls several
hours later — meaning part of the measured relationship may reflect both series reacting to the same
same-day news, not a cleanly tradeable "see the signal, then capture the whole day's move" effect. **This
means live/paper results may show a smaller edge than the historical backtest.** This is exactly why the
recommended next step is:

1. **Paper trade first**, for at least several months, ideally spanning a range of market conditions.
2. Track the ACTUAL fill you get relative to when the breakeven signal became visible on your own chart/data
   feed — this will directly tell you whether the timing caveat above is a small or large effect in practice.
3. Only after paper results look reasonably consistent with (even if smaller than) the historical figures,
   consider small live size — and even then, treat §5 of the final report's other disclosed limitations
   (moderate full-sample DSR, weakly-evidenced stop design, unresolved capital sizing) as live constraints,
   not solved problems.

## 5. What the inputs mean

| Input | Default | Notes |
|---|---|---|
| Breakeven-change threshold | 0.0300 | The frozen research value — do not casually change this; it was derived once on 2008-2018 data and never re-tuned. Changing it turns this into an untested variant. |
| Use stop-loss | on | Optional. Research found only weak support (PBO=20%) for this specific choice over no stop at all — reasonable to leave on for risk management, but not a research mandate. |
| Realized-vol lookback | 20 | Matches the research exactly. |
| Stop multiple | 2.0 | Matches the research exactly. **Do not reduce this** — tighter stops (1.0x, 1.5x) were tested and found to actively hurt performance (they get whipsawed out before the move completes). |
| Treasury/TIPS yield tickers | FRED:DGS10 / FRED:DFII10 | Only change if your TradingView plan uses different ticker names for these series. |

## 6. Position sizing

The script trades a fixed 1 unit for visibility only — this is **not** a sizing recommendation. The research
report's §4 gives the actual risk profile in raw price points (mean stop distance ~27 points, worst historical
single trade ≈ −72 points, max cumulative drawdown ≈ −829 points across the full backtest). Converting this
to an actual position size requires knowing your specific broker/vehicle's own point value and account size —
this research deliberately did not assume one (RESEARCH_RULES.md 0.9's own standing principle: capital/vehicle
selection follows validation, it never precedes or shapes it). Size conservatively and account for the
disclosed drawdown figures, not just the average trade.
