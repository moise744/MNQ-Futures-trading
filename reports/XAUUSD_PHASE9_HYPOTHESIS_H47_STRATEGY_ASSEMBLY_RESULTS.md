# XAU/USD Phase 9 — H47 Strategy Assembly: Monthly Consistency, Day-Trading Feasibility, and Capital Estimate

**Frozen design assembled**: enter at prior close on days where `|breakeven_change| ≥ 0.0300` (direction =
sign of the change), hold 1 day, exit at close unless a 2.0x-realized-vol intraday stop is hit first. Combines
H47's own validated entry with the two Stage 2 execution-layer results (holding period, stop-loss) already
established this session. Script: `scripts/xauusd_phase9_h47_strategy_assembly.py`. Not a new statistical
claim — an assembly/disclosure exercise satisfying RESEARCH_RULES.md 0.23's standing Phase 9/10 reporting
requirements.

## 1. Aggregate stats (full 2008–2022 combined sample)

| Metric | Value |
|---|---|
| n trades | 1,155 |
| Total return | +2,809.24 pts |
| Mean per trade | +2.4322 pts |
| Win rate | 54.7% |
| Sharpe (per-trade) | +0.1469 |

## 2. Day-trading (same-day closeout) feasibility — RESEARCH_RULES.md 0.23

**NOT same-day closeable as currently constructed.** The design enters at the prior day's close and exits at
the following day's close (or an intraday stop) — it crosses one full overnight session boundary by
construction, carrying gap risk. Per RESEARCH_RULES.md 0.23, this is a **disclosure requirement only for the XAU/USD
track**, not a gate — the hard intraday-only final-deployment requirement (v17.5) is explicitly scoped to the
MNQ track and does not apply here. Stated plainly rather than left implicit.

## 3. Monthly P&L consistency — RESEARCH_RULES.md 0.23

| Metric | Value |
|---|---|
| Months with ≥1 trade | 171 |
| Profitable months | 54.4% |
| Best month | +293.95 pts (2020-03) |
| Worst month | −99.96 pts (2019-08) |
| Mean monthly P&L | +16.43 pts |
| Max single-month drawdown | −99.96 pts |
| **Max cumulative (peak-to-trough) monthly drawdown** | **−828.54 pts** |

**The cumulative peak-to-trough drawdown (−828.54 pts) is materially larger than any single worst month
(−99.96 pts)** — a real, disclosed distinction: several moderately-losing months in sequence compound into a
much deeper drawdown than any one month alone suggests. This is exactly why RESEARCH_RULES.md 0.23 requires both
figures, not just the worst single month. **54.4% profitable months is a real, disclosed figure, not a
"most months are winners" claim** — consistent with a genuine positive-expectancy edge that does not win every
month, per 0.23's own explicit statement that no minimum profitable-month percentage is required or assumed.

## 4. Stage 2 capital / position-sizing estimate — RESEARCH_RULES.md 0.1/0.14

| Metric | Value |
|---|---|
| Stop distance (mean / median / max) | 27.30 / 24.00 / 84.17 pts |
| Worst single historical trade | −71.51 pts |

**The stop distance is derived entirely from the mechanism's own realized volatility, not chosen to fit a
budget** (RESEARCH_RULES.md 0.1's core principle, applied here exactly as required). At an illustrative 2% risk-per-
trade, this stop distance implies real capital, but **the dollar conversion is deliberately left undetermined**
— XAU/USD's spot/CFD nature means point value depends entirely on the eventual deployment vehicle's own lot
convention, which RESEARCH_RULES.md's v17.0 rewrite explicitly declined to assume in advance (no Stage 3 vehicle is
named for this track). The point-based figures above are the correct Stage 2 output; a specific dollar
capital estimate is a Stage 3 question once a vehicle is actually researched.

## 5. DSR on the exact assembled series (closes the caveat below)

Computed against the same corrected benchmark used throughout this session's DSR-correction work (sr0=0.15364,
excluding the 3 non-P&L H12/H30/H36 trials): **assembled-series Sharpe=+0.14688 (n=1,155), DSR=0.4064.**

**Important, honestly-disclosed nuance**: this is meaningfully lower than H47's own reported DSR of 0.7448.
The difference is not a contradiction — H47's own figure was computed on the validation block ONLY (n=345,
2019-2022), the specific sub-sample where the effect is strongest (per H46/H47's own genuine OOS-growth
finding). The full assembled series spans the ENTIRE 2008-2022 period (n=1,155), including the weaker
dev-block years, which dilutes the average Sharpe back down. **Both numbers are correct and consistent** —
they simply answer different questions: "how strong is this on the specific data where it was shown to
replicate" (0.7448) vs. "how strong is this averaged across the entire history including years where the
effect concentration was weaker" (0.4064). Neither is cherry-picked as *the* number; both are reported
together, honestly, per this project's own communication standards (§6).

## 6. Honest overall disposition

This assembly satisfies 0.23's disclosure requirements and closes the DSR caveat above. **Still not
unilaterally declared Category C or a finished, deployable strategy**: the full-sample assembled DSR (0.4064)
is below even a loose 0.5 comfort level, and PBO has not yet been re-run on the assembled (entry+stop) series
specifically (only on the entry-threshold escalation, H43-H45). Eventual position-sizing/capital research once
a XAU/USD deployment vehicle is chosen remains a separate, open Stage 3 item.

## 6. Variant budget

Not logged against the variant budget — Phase 9 assembly/disclosure exercise on an already-validated
candidate's already-tested execution-layer components, no new statistical claim.
