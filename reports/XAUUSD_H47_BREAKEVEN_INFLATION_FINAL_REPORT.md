# XAU/USD Breakeven-Inflation Strategy (H47) — Final Research Report and Frozen Design

**⚠ CRITICAL CORRECTION, 2026-08-14 — READ `reports/XAUUSD_HYPOTHESIS_H47_CRITICAL_SEQUENTIAL_BACKTEST_
CORRECTION.md` FIRST.** Every cost-clearance figure below (§3, §6) was computed by summing every qualifying
day's return independently — silently assuming overlapping positions a real single-position account cannot
hold. A corrected sequential (single-position) backtest shows the achievable mean edge (+0.60 pts/trade
validation-block, +0.52 pts/trade full-series) is well BELOW the cost threshold (1.8629) in both scopes —
**this design does not clear realistic transaction costs once correctly computed.** Unlike the analogous MNQ
correction (Hypothesis JJJ), the result does not reverse sign — it remains gross-positive, just not
cost-viable as specified. The underlying correlation is not falsified by this correction; the cost-clearance
claim is.

**Status: Research concluded, then CRITICALLY CORRECTED on cost-viability.** Consolidates the full H43→H47
research arc (`XAUUSD_BREAKEVEN_INFLATION_CONSOLIDATED_STATUS.md` and its 12 linked reports) into one frozen
design specification. Read this document for the design; read the consolidated status doc for the full
evidentiary trail including this correction.

---

## 1. The mechanism

Gold's classic inflation-hedge relationship: when the market's breakeven inflation expectation (10-year
Treasury yield minus 10-year TIPS yield, DGS10−DFII10) rises, gold appreciates as an inflation hedge; when it
falls, gold depreciates. This is the first XAU/USD-track hypothesis to isolate this specific mechanism from
adjacent, already-falsified candidates (nominal-yield-curve slope, real-yield level).

## 2. The frozen design

```
ENTRY SIGNAL:  |breakeven_change| >= 0.0300  (breakeven = DGS10 - DFII10, daily change)
               direction = sign(breakeven_change)
               [breakeven_change > 0  ->  LONG gold   (rising inflation expectation)]
               [breakeven_change < 0  ->  SHORT gold  (falling inflation expectation)]

ENTRY:         at that day's close, once the day's breakeven_change is known
HOLD:          1 trading day (confirmed optimal vs 2/3/5-day holds -- the effect is
               front-loaded, not slow-diffusing)
EXIT:          at the next day's close, UNLESS a stop is hit first (see below)
STOP (OPTIONAL): 2.0x the trailing-20-day realized volatility of daily gold returns,
               measured from the entry close. Mildly improves risk-adjusted return
               (Sharpe 0.142->0.147) but this specific choice is only weakly
               validated (PBO=20%, see section 4) -- treat as optional, not required.
```

**Threshold value (0.0300) is fixed from the 2008-2018 development block's own 75th percentile of
|breakeven_change| — never re-derived on later data.** This is a real number, not a round one, carried forward
exactly throughout every out-of-sample test.

## 3. What has been validated, and how strongly

| Check | Result | Strength |
|---|---|---|
| Correlation (validation block, fixed threshold) | r=+0.2418, p=0.0000, n=345 | Strong |
| Correlation (full assembled series) | n=1,155, p=0.0000 | Strong |
| Cost-clearance (subset-specific actual spread) | edge 3.4693 vs. cost 1.8629 = **1.86x margin** | Strong, clears comfortably |
| CPCV path stability (28 combinatorial paths) | 25/28 (89.3%) positive | Strong, one disclosed weak regime (2015-2019) |
| PBO — entry-threshold selection | **5.71%** (well below 20% comfort level) | Strong — not an overfitting artifact |
| DSR — validation block only | **0.7448** | Strong (though below the strict 0.95 comfort level) |
| DSR — full assembled series | 0.4064 | Moderate (dev-block years dilute the average) |
| PBO — stop-design (no-stop vs 2.0x) selection | 20.0% (right at the comfort boundary) | **Equivocal** |
| Direction asymmetry (long vs short) | Long consistently stronger, both legs significant | Real, not yet exploited |
| Holding-period optimality | 1-day decisively best vs 2/3/5-day | Strong |

**Honest bottom line**: this is a real, mechanism-grounded, multiply-cross-validated effect — the strongest
candidate this project has produced on the XAU/USD track by a clear margin. It is **not** unqualified
"Category C, fully validated" by RESEARCH_RULES.md 0.5's own standard, because the DSR/PBO picture is mixed rather
than uniformly clean (moderate full-sample DSR, equivocal stop-design PBO). It should be treated as a
strong, real, but not bulletproof edge — appropriate for cautious, monitored deployment with realistic
expectations, not as a guaranteed money-maker.

## 4. Performance summary (assembled design, full 2008-2022 sample)

| Metric | Value |
|---|---|
| n trades | 1,155 |
| Total return | +2,809.24 pts |
| Mean per trade | +2.43 pts |
| Win rate | 54.7% |
| Sharpe (per-trade) | +0.147 |
| Profitable months | 54.4% (out of 171 months) |
| Worst single month | −99.96 pts |
| Max cumulative (peak-to-trough) monthly drawdown | **−828.54 pts** |
| Same-day closeout | **No** — position crosses one overnight session |

**The −828.54 pt cumulative drawdown figure matters more for risk expectations than the single-month figure**
— several moderately losing months can compound. Anyone deploying this should be prepared for extended
stretches of underperformance, not just single bad days.

## 5. Known limitations, stated plainly

1. **DSR is not decisively strong on the full sample** (0.4064) — this project's own standard treats DSR as
   one of several required tools, not decoration; a skeptical reader should weight this appropriately.
2. **The stop-loss design (2.0x vol) is only weakly preferred** (PBO=20%) — a no-stop design is a legitimate
   alternative with similar historical performance.
3. **A genuine long-vs-short asymmetry exists** (long leg stronger) but has NOT been exploited or
   independently re-validated — the frozen design trades both directions as originally specified.
4. **Capital/position sizing in dollar terms is not resolved** — this research reports risk in *price points*
   only; converting to a specific dollar/lot size depends on whatever broker/vehicle is eventually used
   (RESEARCH_RULES.md 0.9 — no XAU/USD vehicle has been researched for this track).
5. **The 2023+ holdout period has deliberately never been touched** by any of this research — every number
   above is from 2008-2022 data. Live/forward performance from 2023 onward is the true out-of-sample test,
   not yet observed.
6. **Data-timing/causality nuance, identified while preparing this report — genuinely important, not
   previously examined this closely.** H43-H47's construction pairs `breakeven_change[date]` (that date's
   Treasury-yield-implied breakeven change) with `gold_return[date]` (gold's own UTC-calendar-day close-to-
   close return for that same date) with NO shift between them — a contemporaneous, same-day pairing. US
   Treasury constant-maturity yield data is typically published on treasury.gov in the mid-afternoon US
   Eastern time (historically ~3:30-4:00pm ET), while this project's gold daily bar closes at the UTC calendar
   boundary (~7-8pm ET, well after Treasury's own publication). **On the surface this looks favorable** — the
   breakeven reading for a given date becomes known several hours before that date's own gold close — but the
   captured `gold_return[date]` spans the ENTIRE UTC day (roughly 00:00-24:00 UTC), most of which (the
   overnight/Asian/European/early-US session, until ~3:30-4pm ET) **already elapsed before the breakeven
   reading was published**. Only the final few hours of that captured return (the US afternoon/evening
   session) genuinely occur after the signal becomes knowable. **This means the strong correlation measured
   throughout this research may be capturing a meaningful contemporaneous co-movement (both series reacting
   to the same intraday macro news) rather than a cleanly tradeable "observe signal, then capture the full
   next return" relationship** — a live strategy that waits until the breakeven reading is actually available
   before entering would only capture whatever gold move remains in the last few hours of that day, not the
   full measured daily return. **This is disclosed as an open, unresolved question, not a disproven claim** —
   testing it properly would require intraday DGS10/DFII10 publication-timestamp data and intraday gold data
   aligned to it, which this project does not have and has not attempted to acquire. Any live implementation
   should treat this as a live risk: actual captured returns may be smaller than the historical figures above
   if a meaningful share of the correlation is contemporaneous rather than a genuine intraday-anticipation
   effect. The Pine Script implementation (below) replicates the research's own daily-bar-close convention as
   faithfully as Pine Script allows — it does not, and cannot, resolve this open question.

## 6. Recommendation — SUPERSEDED

**This recommendation is withdrawn.** Per the critical correction linked at the top of this document, the
achievable (sequential, single-position) mean edge is well below the realistic cost floor in both the
validation-block and full-series scopes — this design does not clear costs as specified. **Do not paper-test
or deploy this exact design.** The underlying correlation (breakeven-inflation vs. gold's same-day return)
remains a real, multiply-cross-checked statistical fact — CPCV's own path-stability finding is a legitimate
statement about the *correlation's* stability, unaffected by this correction — but no version of "trade it
daily, hold 1 day, no magnitude scaling beyond the entry threshold" is currently known to clear realistic
costs for a real account. If revisited in a future session, the natural next step is testing whether a
genuinely sequential design re-optimized on its own terms (larger threshold to reduce overlap further, or an
explicitly position-sizing-scaled version) can clear costs — a different, not-yet-attempted question requiring
its own fresh trial, not a re-interpretation of this document's own now-corrected figures.
