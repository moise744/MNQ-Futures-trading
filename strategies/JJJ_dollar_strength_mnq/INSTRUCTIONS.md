# JJJ Dollar-Strength Strategy — TradingView Deployment Instructions

Pine Script: `jjj_dollar_strength_mnq.pine`
Full research: `reports/MNQ_JJJ_DOLLAR_STRENGTH_FINAL_REPORT.md` (read this first — it states honestly what
is and isn't validated, including that this strategy currently fails this project's own MNQ intraday-
deployment requirement)

## 1. Loading the script

1. Open TradingView, go to an **MNQ futures chart** — e.g. `CME_MINI:MNQ1!` (continuous) or a specific
   contract month. **This is an MNQ-specific strategy — do not run it on gold/XAU-USD, and do not run this
   project's XAU/USD scripts (H47, H_S) on an MNQ chart.** Mixing the two produces meaningless results with
   no research behind them.
2. **Set the chart timeframe to 1D (Daily).** The script's entry/hold/exit logic is defined entirely in
   daily-bar terms — a red on-chart warning fires if you're on any other timeframe.
3. Pine Editor → paste in the full contents of `jjj_dollar_strength_mnq.pine` → "Add to chart."

## 2. Verifying the FRED data feed works before trusting anything

1. Look at the blue "dollar index change" line in the script's own pane — it should show small, mostly-daily
   nonzero values, not a flat line and not blank/NA.
2. Check the blue DIAGNOSTIC label (bottom-right). If "NA dollar-index bars" is a high percentage, the FRED
   feed isn't resolving correctly on your account/plan — search "DTWEXBGS" in TradingView's own symbol search
   to confirm the exact ticker, and use the script's own "Broad dollar index ticker" input field to correct it
   if needed (no code editing required).
3. **Do not trust any Strategy Tester result until the NA percentage is close to 0%.**

## 3. Before considering ANY live capital

**This strategy is not currently eligible for live deployment under this project's own standard.**
Specifically:

- **It requires overnight exposure**, and an intraday-only translation (using only pre-session-known
  information, MNQ regular-hours-only) was directly tested and found not to work — the effect appears to live
  in the overnight session, not during the trading day. This project's own MNQ-track rule requires the final
  deployed strategy to be intraday-only; this one currently fails that requirement.
- **The mandatory statistical multiple-testing check (DSR) fails decisively**, even after this project's own
  research team found and corrected a real accounting bug in the comparison benchmark.

**Recommended use**: paper-test only, purely to observe real-time behavior and to see whether the same-day
contemporaneous-news concern (§6.3 of the strategy details) materially affects live signal timing — not as a
step toward live capital in the near term. If you want a strategy that IS currently intraday-deployable, none
in this project's `strategies/` folder yet qualifies — see `MNQ_INTRADAY_TRADABILITY_ASSESSMENT_2026-08-13.md`
for the full picture.

## 4. What the inputs mean

| Input | Default | Notes |
|---|---|---|
| Use stop-loss | off | Research found every tested stop-loss design *worsened* performance for this specific candidate — leave off unless you have a specific reason and have re-tested. |
| Realized-vol lookback | 20 | Only relevant if the stop is enabled. |
| Stop multiple | 2.0 | Only relevant if the stop is enabled. |
| Broad dollar index ticker | FRED:DTWEXBGS | Only change if your TradingView plan uses a different ticker name for this series. |

## 5. Position sizing

The script trades a fixed 1 contract for visibility only. The strategy details doc's §4 gives the actual risk
profile (worst historical trade ≈ −$1,064.50 at 1 contract, max cumulative monthly drawdown ≈ −$2,737.50) —
size conservatively and account for the disclosed drawdown figures, not just the average trade.
