# Strategy: Breakeven-Inflation Effect (Hypothesis H47)

**⚠ CRITICAL CORRECTION, 2026-08-14 — DO NOT TRADE THIS AS SPECIFIED. Read
`reports/XAUUSD_HYPOTHESIS_H47_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` before reading anything else in
this document.** Every performance figure below was computed by summing every qualifying day's return
independently, silently assuming overlapping positions a real single-position account cannot hold (this
signal fires on ~33% of days, dense enough for real overlap). A corrected, genuinely sequential (single-
position) backtest shows the achievable mean edge (+0.60 pts/trade validation-block, +0.52 pts/trade
full-series) is well BELOW the realistic cost floor (1.8629) in every scope checked — **this design does not
clear costs.** Unlike the analogous MNQ correction (Hypothesis JJJ), the result does not reverse sign — it
stays gross-positive — but it is not currently known to be a cost-viable trading strategy.

**Status: CORRECTED — cost-clearance claim does not survive.** Originally documented as the XAU/USD track's
best-evidenced candidate; that assessment rested on a P&L computation that does not correspond to a real,
tradeable account's achievable cost-net edge. The underlying correlation between breakeven-inflation changes
and gold's same-day return remains real and multiply-cross-checked — what is now known to be false is that
trading it naively (daily signal, 1-day hold) clears realistic transaction costs. This document is preserved
for its own historical/diagnostic value, not as a live recommendation.

**Instrument**: XAU/USD spot gold. **Tested period**: 2008-01 through 2022-12 (dev block 2008-2018 +
validation block 2019-2022). The 2023+ period is a deliberately untouched one-shot holdout — no number below
uses it. Full research trail: `reports/XAUUSD_BREAKEVEN_INFLATION_CONSOLIDATED_STATUS.md` and
`reports/XAUUSD_H47_BREAKEVEN_INFLATION_FINAL_REPORT.md`.

---

## 1. The edge, explained in plain language

Gold has a decades-old reputation as an inflation hedge. This strategy tests that reputation directly, rather
than assuming it: it measures the **breakeven inflation rate** — the 10-Year Treasury yield minus the 10-Year
Treasury Inflation-Protected Securities (TIPS) yield, a standard bond-market measure of what investors expect
inflation to average over the next decade — and checks whether a large daily move in that expectation predicts
gold's own move the same day.

**The specific edge tested**: on days where the breakeven rate moves by an unusually large amount (in the top
25% of all daily moves, a fixed threshold derived once from 2008-2018 data and never re-tuned), go long gold
if breakeven rose, short gold if it fell. Hold for one trading day.

**Who is on the other side of this trade, structurally**: this is less a "someone loses" microstructure story
and more a market-efficiency-timing story — the bet is that gold's own market doesn't fully and instantly
reprice a large shift in inflation expectations, leaving a small, short-lived, capturable lag. The genuinely
important caveat (§6) is that this project cannot fully confirm the lag is real versus partly measuring two
markets reacting to the same news at slightly different reporting times.

## 2. Exact rules

**Entry**: at the close of any daily bar where `|breakeven_change| >= 0.0300` (breakeven_change = that day's
DGS10-DFII10 value minus the previous day's). Direction: breakeven rising → long gold; breakeven falling →
short gold.

**Hold**: exactly 1 trading day. Tested against 2-day, 3-day, and 5-day holds — 1 day is decisively best; the
effect is front-loaded, not slow-diffusing.

**Exit**: at the next daily close, or a stop, whichever comes first.

**Stop** (optional): 2.0x the trailing-20-day realized volatility of gold's own daily returns, measured from
the entry price. Gives a small Sharpe improvement over no stop (0.142→0.147) but this specific choice is only
weakly evidenced (see §5) — treat as optional risk management, not a research mandate. Tighter stops (1.0x,
1.5x the same volatility measure) were tested and found to actively hurt performance.

## 3. Historical performance (full 2008-2022 sample, assembled design)

| Metric | Value |
|---|---|
| n trades | 1,155 |
| Total return | +2,809.24 price points |
| Mean per trade | +2.43 points |
| Win rate | 54.7% |
| Sharpe (per-trade) | +0.147 |
| Profitable months | 54.4% (of 171 months) |
| Worst single month | −99.96 points |
| **Max cumulative (peak-to-trough) monthly drawdown** | **−828.54 points** |
| Same-day closeout | **No** — the position crosses one overnight session |

The cumulative drawdown figure (−828.54 pts) is materially larger than any single worst month and matters
more for realistic risk expectations — several moderately-losing months can compound.

**On the specific validation-block subset (2019-2022) where this was independently re-tested on data never
used to derive the threshold**: n=345, mean edge +3.4693 points, clearing the actual measured round-trip
spread cost (1.8629 points, a 1.86x margin) — a stronger and more recent-regime result than the full-period
figures above.

## 4. Capital requirements

Stop distance (2.0x realized vol): mean 27.30, median 24.00, max 84.17 points. Worst single historical trade:
−71.51 points. **Dollar capital is deliberately not estimated** — XAU/USD is a spot/CFD instrument with no
single, exchange-fixed point value; the correct conversion depends entirely on whichever broker or vehicle is
eventually used (RESEARCH_RULES.md's own standing principle: capital/vehicle selection follows validation, it never
precedes or shapes it). Size any position using the point-based figures above and your own broker's specific
point-value convention.

## 5. What has and hasn't cleared this project's full validation toolkit

| Check | Result |
|---|---|
| Correlation (validation block) | r=+0.2418, p=0.0000 — strong |
| Cost-clearance (actual subset-specific spread) | 1.86x margin — clears comfortably |
| CPCV path stability (28 combinatorial sub-periods) | 25/28 (89.3%) positive — strong |
| PBO — was the entry threshold itself overfit? | 5.71% — well below the ~20% comfort level, strong |
| DSR — validation block only | 0.7448 — strong, though below the strict ~0.95 comfort level |
| DSR — full assembled series | 0.4064 — **moderate, not strong** |
| PBO — was the stop-loss design choice overfit? | 20.0% — **right at the comfort boundary, equivocal** |

**Honest summary**: the entry signal itself is the best-evidenced finding this project has produced on the
XAU/USD track. The execution-layer refinements (specifically the stop-loss design) and the full-history DSR
figure are meaningfully weaker than the entry signal's own numbers — disclosed here rather than smoothed
over. This is not "Category C, fully validated" by this project's own strict standard; it is a strong,
real, multiply-cross-checked candidate with some genuinely open questions remaining.

## 6. The data-timing caveat — read this before trusting the backtest above

This strategy pairs a given day's breakeven-rate change with that SAME day's gold return, with no time shift.
US Treasury yield data typically publishes mid-afternoon US Eastern time; this research's gold "daily close"
falls several hours later. On the surface that looks favorable for tradability — but the captured gold return
spans the ENTIRE trading day, most of which already happened before the breakeven reading was published. Part
of the measured relationship may reflect both markets reacting to the same intraday news, not a cleanly
tradeable "see the signal, then capture the whole next move" effect. **This is an open, unresolved question,
not a disproven claim** — this project does not have the intraday, publication-timestamped data needed to
settle it. Live/paper results may show a smaller edge than the backtest above. This is the single biggest
reason to paper trade before considering live capital.

## 7. Other known limitations

- A real, replicating **direction asymmetry** exists — long (rising-breakeven) trades are consistently
  stronger than short (falling-breakeven) trades in both the full-period and validation-block cuts, though
  both remain individually significant. Not exploited in this design (would need its own fresh, pre-registered
  test) — the strategy as specified trades both directions.
- The one-shot 2023+ holdout has never been touched by any of this research.
- No fresh out-of-sample confirmation beyond 2022 exists yet.

## 8. Files in this folder

- `h47_breakeven_inflation_gold.pine` — the Pine Script implementation.
- `INSTRUCTIONS.md` — step-by-step TradingView setup, verification, and paper-trading guidance.
