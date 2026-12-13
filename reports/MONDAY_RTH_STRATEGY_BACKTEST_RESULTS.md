# Monday-RTH Minimal Strategy — Descriptive Backtest Results

**Not a hypothesis test, not statistical confirmation, not a deployment claim.** Executed exactly per the frozen
design in `reports/MONDAY_RTH_STRATEGY_FROZEN_DESIGN.md`. Sample: every Monday, 2020-01-01 through 2024-12-31
(dev + validation blocks, already-examined data only — **2025 holdout untouched**). Script:
`scripts/monday_rth_strategy_backtest.py`. Full trade log: `reports/monday_rth_strategy_trade_log.csv`.

## 1. Trade count and exit mechanics

**254 trades** (every Monday with a valid RTH session and a computable prior-day ATR). **Only 1 of 254 trades
exited via the stop** — 253 exited at the scheduled RTH close. This is reported prominently because it is the
single most important structural finding of this exercise, not a footnote (see §6).

## 2. Summary statistics

| Metric | Value |
|---|---|
| n trades | 254 |
| Win rate (net, MEDIUM cost) | 60.2% (153/254) |
| Gross mean / median | +23.81 / +23.38 pt |
| Net mean / median (MEDIUM, 1.0pt RT) | +22.81 / +22.38 pt |
| Net total, LOW (0.5pt RT) | +5,920.79 pt ($+11,841.59/contract) |
| Net total, MEDIUM (1.0pt RT) | +5,793.79 pt ($+11,587.59/contract) |
| Net total, HIGH (2.0pt RT) | +5,539.79 pt ($+11,079.59/contract) |
| Max drawdown (MEDIUM net equity curve) | −1,067.96 pt (−$2,135.91/contract), at trade #59, 2021-03-08 |
| Worst losing streak | 7 consecutive losing trades, ending 2024-03-18 |

Gross mean (+23.81pt) is close to, though slightly below, UU's own dev-block-only RTH-component mean
(+25.82pt) — consistent with blending in 2024, whose own total-Monday result (QQ) was directionally similar but
not identical in magnitude.

## 3. Monthly P&L

60 months with ≥1 trade (every calendar month 2020–2024).

| Metric | Value |
|---|---|
| Profitable months | 41/60 = **68.3%** |
| Worst month | −477.50 pt (2022-03) |
| Best month | +1,012.00 pt (2022-01) |
| Monthly mean / median | +96.56 / +109.38 pt |
| Monthly std dev | 286.18 pt |

**Monthly distribution** (deciles): 10th pctile −331.85, 25th −55.81, 50th +109.38, 75th +260.06, 90th +394.45.
The monthly standard deviation (286pt) is roughly **3× the monthly mean** (97pt) — months are lumpy, not smooth;
a materially negative month (worst: −478pt) is a real, disclosed possibility, not a tail curiosity.

Full month-by-month table is in the script's own console output and `monday_rth_strategy_trade_log.csv`.

## 4. Year-by-year (descriptive)

| Year | n | Sum | Mean/trade | Win rate |
|---|---|---|---|---|
| 2020 | 49 | +1,830.50 pt | +37.36 pt | 71.4% |
| 2021 | 52 | +181.29 pt | +3.49 pt | 59.6% |
| 2022 | 51 | +388.25 pt | +7.61 pt | **47.1%** |
| 2023 | 50 | +2,391.00 pt | +47.82 pt | 72.0% |
| 2024 | 52 | +1,002.75 pt | +19.28 pt | 51.9% |

**2021–2022 are the materially weaker years** — both the worst month (2022-03) and the only sub-50%-win-rate
year (2022, 47.1%) fall here. This echoes a regime pattern that has recurred throughout this project's work on
MNQ (H_S, KK, LL all independently flagged 2022 as their own weak year) — not proof of a shared cause, but a
consistent enough pattern across genuinely different mechanisms to be worth remembering, stated as an honest
observation, not a claim.

## 5. Trade log sample

First and last 10 trades (of 254) — full log in `monday_rth_strategy_trade_log.csv`:

```
      date  entry_price  exit_price  gross_pts  net_pts_MEDIUM exit_reason
2020-01-27     11049.75    11063.75      14.00           13.00   rth_close
2020-02-03     11144.00    11233.75      89.75           88.75   rth_close
2020-02-10     11482.50    11627.75     145.25          144.25   rth_close
2020-02-17     11759.00    11768.50       9.50            8.50   rth_close
2020-02-24     11206.75    11187.50     -19.25          -20.25   rth_close
2020-03-02     10666.50    10979.00     312.50          311.50   rth_close
2020-03-09     10124.50    10035.25     -89.25          -90.25   rth_close
2020-03-16      9430.50     8977.00    -453.50         -454.50   rth_close
2020-03-23      9047.00     9043.00      -4.00           -5.00   rth_close
2020-03-30      9709.00     9914.75     205.75          204.75   rth_close
       ...
2024-10-28    20927.50    20802.25    -125.25         -126.25   rth_close
2024-11-04    20422.50    20388.00     -34.50          -35.50   rth_close
2024-11-11    21585.00    21522.25     -62.75          -63.75   rth_close
2024-11-18    20859.25    20933.50      74.25           73.25   rth_close
2024-11-25    21318.25    21180.25    -138.00         -139.00   rth_close
2024-12-02    21345.00    21519.25     174.25          173.25   rth_close
2024-12-09    21917.25    21788.00    -129.25         -130.25   rth_close
2024-12-16    22201.75    22413.75     212.00          211.00   rth_close
2024-12-23    21619.25    21755.75     136.50          135.50   rth_close
2024-12-30    21408.50    21412.00       3.50            2.50   rth_close
```

## 6. Honest interpretation — where this rule set genuinely works, and where it doesn't

**Where it works**: a maximally simple, non-fitted rule set (every Monday, long at RTH open, exit at RTH close,
0.5–2.0pt cost applied) produces a coherent, computable trade series with positive expectancy (68.3% of months
profitable, positive mean/median trade and month, cost-survives comfortably) and — critically — **zero
overnight exposure by construction**. The raw statistical pattern did not fall apart when converted into an
actual mechanical rule; if anything the monthly-consistency figure (68.3%) is notably better than H_S's own
stale figure (52–69%, itself needing recomputation).

**Where it does not work, stated plainly**: the stop-loss, as designed, is **functionally almost decorative**.
Only 1 of 254 trades ever touched it. This is not evidence the stop was well-calibrated — it is evidence the
stop was borrowed from the wrong context. 2×ATR(14) was sized for H_S's own 5-trading-day hold, where price has
five sessions' worth of room to move against the position before the stop should reasonably matter; applied to
a single RTH session, that same distance is almost never reached, which means **this strategy's real risk
profile is, in practice, unhedged single-session directional exposure**, not the risk-managed design the
frozen design intended. This was not discovered by fitting — the design was frozen before any result was
computed — but it is a genuine mismatch between the stop's origin (a multi-day-hold convention) and this
strategy's own single-session structure, and it should be treated as a concrete, disclosed flaw, not
rationalized away because the aggregate numbers still look decent.

A second honest caveat: this exercise reuses exactly the same 2020–2024 data this whole thread has already
examined multiple times (PP/QQ/RR/UU) — it adds no new independent statistical evidence for the underlying raw
effect. The core open question from `MONDAY_SESSION_EFFECT_CONSOLIDATED_STATUS.md` (no step in this chain is
independently significant at α=0.05 on untouched data) is completely unchanged by this exercise, by its own
explicit design (§10 of the frozen-design document).

## 7. Decision

**(B) — Promising, but requires redesign.**

Not (A): the underlying raw effect still lacks independent statistical confirmation (unchanged by this
exercise, which reuses already-examined data by design), and the stop-loss as designed does not actually manage
risk at the single-session timescale this strategy operates on — both are real, disclosed gaps, not resolved
here.

Not (C): the effect did not fall apart when converted into a mechanical rule. Every core desideratum the owner
asked about came back reasonably: positive expectancy, majority of months profitable, cost-survives at every
tier, genuinely zero overnight exposure. Rejecting this outright would be discarding a design that mostly works,
for a single, specifically-identifiable, fixable reason.

**What "redesign" concretely means, in priority order**:
1. Replace the multi-day-hold-calibrated 2×ATR(14) stop with a stop sized for a single-session timescale — e.g.,
   an intraday-range-derived measure (a fraction of the prior day's or a recent average day's own RTH range),
   chosen and frozen the same way this design was, before looking at what it produces.
2. Independently confirm the underlying raw effect before treating any redesigned version's own performance as
   more than descriptive — this exercise does not, and by design cannot, resolve that question.
3. Re-run this same descriptive exercise with the redesigned stop, on the same already-examined data, before
   considering whether a formal validation trial (using the currently-reserved MNQ budget, or the 2025 holdout
   for an eventual final check) is warranted.

## 8. Variant budget

**Not logged against the variant budget.** Per RESEARCH_RULES.md 0.20, this is Discovery-phase strategy-assembly work,
not a pre-registered hypothesis test with a statistical decision rule — consistent with how H_S's own Phase 7/8
diagnostic work (cost-viability checks, ATR-stop comparisons) was treated. The reserved MNQ trial (1 of 75)
remains untouched.
