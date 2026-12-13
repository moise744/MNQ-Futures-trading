# Strategy: Dollar Strength Effect (Hypothesis JJJ)

**⚠ CRITICAL CORRECTION, 2026-08-14 — DO NOT TRADE THIS. Read
`reports/MNQ_HYPOTHESIS_JJJ_CRITICAL_SEQUENTIAL_BACKTEST_CORRECTION.md` in full before reading anything
else in this document.** Every performance figure below (§3, §9) was computed by summing every qualifying
day's return independently, silently assuming overlapping positions a real single-position account cannot
hold. This signal fires on ~80% of trading days, so positions overlap constantly in the original computation.
**A corrected, genuinely sequential (single-position) backtest — matching exactly what the Pine Script itself
already correctly implements — shows this strategy is net NEGATIVE** (−5,362 pts / Sharpe −0.032 over the
full 2020-2025 history, vs. the +66,744 pts / Sharpe +0.1999 figures reported below). This directly explains
the TradingView discrepancy investigated earlier in this document's own §9 — the Pine Script was correct all
along; the Python research was not. **This is no longer a candidate strategy.**

**Status: CORRECTED TO NOT VIABLE.** Originally documented as research-validated on its own frozen decision
rule with exceptional CPCV stability; that assessment is now known to rest on a P&L computation that does not
correspond to any real, tradeable account. The underlying correlation between dollar strength and MNQ's
same-day return remains a real, evidenced statistical fact — what is now known to be false is that trading it
naively (daily signal, 1-day hold) is profitable. This document is preserved for its own historical/diagnostic
value, not as a live recommendation.

**Instrument**: MNQ (Micro E-mini Nasdaq-100 futures), 1 contract (research size). **Tested period**:
2020-01 through 2025-12 (dev block 2020-2023, validation block 2024, and the 2025 one-shot holdout — used
once, here, to explain an owner-reported TradingView discrepancy, appropriate given JJJ's design was already
fully frozen at that point; see §9). Full research trail: `reports/MNQ_HYPOTHESIS_JJJ_CONSOLIDATED_STATUS.md`
and `reports/MNQ_JJJ_DOLLAR_STRENGTH_FINAL_REPORT.md`.

---

## 1. The edge, explained in plain language

The Nasdaq-100 is unusually concentrated in large multinational technology companies — many derive a
substantial share of revenue from outside the United States. When the US dollar strengthens against a broad
basket of trading-partner currencies, that overseas revenue is mechanically worth fewer dollars once
translated back for reporting, and US exporters can also lose price competitiveness abroad. This strategy
tests whether that well-known analyst narrative shows up as a genuine, tradeable same-day relationship
between the dollar's own daily move and MNQ's own daily return — using the Federal Reserve's own Broad
Trade-Weighted Dollar Index (DTWEXBGS), not a proxy.

**The specific edge tested**: on any day the dollar index rises, short MNQ; on any day it falls, go long.
Hold one trading day.

**Who is on the other side of this trade, structurally**: less a specific forced-seller population and more
a systematic earnings-estimate lag — analysts and algorithmic strategies slow to reprice multinational tech
valuations for a same-day currency move. This is honestly a weaker "named loser" story than some of this
project's other findings (a timing-based edge, not a forced-liquidation one) — disclosed as such, not
overstated.

## 2. Exact rules

**Entry**: at the close of any daily bar, using that day's own dollar-index change (no magnitude threshold —
every day trades). Direction: dollar index rises → short MNQ; falls → long MNQ.

**Hold**: exactly 1 trading day — tested against 2, 3, and 5-day holds; 1 day is decisively best.

**Exit**: at the next daily close.

**Stop**: none. Every tested stop-loss design (1.0x, 1.5x, 2.0x trailing realized volatility) slightly
*worsened* performance in testing — the opposite of what was found for the analogous XAU/USD candidate (H47),
where a wide stop helped. Do not add one without independently re-testing.

## 3. Historical performance (dev block, 2020-2023)

| Metric | Value |
|---|---|
| n trades | 995 |
| Total return | +45,770.00 points |
| Win rate | 57.8% |
| Sharpe (per-trade) | +0.2371 |
| Profitable months | 89.6% (43 of 48) |
| Worst single month | −1,022.50 points (2022-01) |
| Max cumulative (peak-to-trough) monthly drawdown | −1,368.75 points |

**On the untouched 2024 validation block**: n=249, r=−0.1793, p=0.0060 — independently, cleanly significant,
not a near-miss. Mean edge +35.01 points, clearing the transaction-cost floor by roughly 17x.

## 4. Capital requirements

Worst single historical trade: −532.25 points (≈ −$1,064.50 at 1 contract, MNQ's own $0.50-per-0.25-point
tick value). No price stop is used (confirmed the better design) — size any position against this
worst-historical-trade figure and the disclosed monthly drawdown, not just the average trade.

## 5. What has and hasn't cleared this project's full validation toolkit

| Check | Result |
|---|---|
| Correlation (dev block) | r=−0.2991, p=0.0000, n=995 — strong |
| **Correlation (validation block)** | **r=−0.1793, p=0.0060, n=249 — independently significant** |
| Cost-clearance | Clears by 17-23x on both blocks |
| **CPCV (28 combinatorial dev-block paths)** | **28/28 (100%) correctly signed and independently significant — the strongest stability result this project has produced on either track** |
| DSR (corrected benchmark) | Sharpe 0.16-0.24, DSR≈0.003-0.009 — **decisive fail** |
| Vol-scaled position sizing | Does not resolve the DSR tension |
| **Intraday-only translation (RTH-only, properly lagged signal)** | **Effect collapses to noise (r=+0.04 dev, p=0.24; r=+0.01 validation, p=0.85) — settled negative** |

**Honest summary**: the entry signal's statistical strength and stability are exceptional — the best this
project has produced. Two specific, disclosed gaps keep this from an unqualified "validated" claim: DSR fails
decisively, and the effect has been confirmed to live in the overnight session rather than during MNQ's own
regular trading hours.

## 6. The MNQ-specific deployment gap — read this before considering live use

**Unlike this project's XAU/USD track (where overnight exposure is a disclosure item, not a gate), RESEARCH_RULES.md's
own standing rule for the MNQ track requires the *final deployed* strategy to be intraday-only** — flat every
day, no overnight exposure. This strategy's edge was directly tested for an intraday-only translation
(shifting the signal to use only pre-session-known information, restricting the captured return to MNQ's own
regular trading hours) and the relationship **collapsed to statistical noise**. This strongly suggests the
edge is expressed overnight — plausible, since currency markets trade continuously while MNQ's own regular
session is a comparatively narrow daily window — leaving nothing for a same-day-only execution to capture.
**This strategy is not currently eligible to become the MNQ track's final deployed strategy**, exactly the
same status this project's own H_S strategy holds, for an entirely different underlying reason.

## 7. Other known limitations

- Same-day contemporaneous construction: part of the measured relationship could reflect the dollar index and
  MNQ both reacting to the same macro news on the same day, not one genuinely anticipating the other.
- No PBO check was run — this was a single, frozen, non-adaptive construction with no competing variant set
  to test for overfitting in that specific sense.

## 9. Full trade-by-trade record, including the 2025 holdout (day/week/month) — why the holdout was used

While investigating an owner-reported TradingView discrepancy (a live test showed a net loss, contradicting
this design's own research), a direct Python check found the 2020-2025 relationship was NOT primarily driven
by a 2025 reversal — the frozen design remained net positive through 2025 in this project's own properly
roll-adjusted data (+11,994 pts, though the correlation itself weakened to non-significant that year). Because
JJJ's design was already fully frozen at that point (no further tuning possible), checking it against the
2025 holdout to answer this specific question was judged the appropriate, one-time use of that data — not a
Discovery-phase peek that could bias the design.

**Full-history summary (2020-2025, 1,494 trades, daily/weekly/monthly all included in this folder's own CSVs
— `daily_trade_log.csv`, `weekly_performance.csv`, `monthly_performance.csv`)**:

| Metric | Value |
|---|---|
| Total trades | 1,494 |
| Total return | +66,832.75 pts |
| Win rate | 57.0% |
| Best single trade | +2,320.75 pts (2025-04-09) |
| Worst single trade | −956.50 pts (2025-04-10) |
| **Profitable weeks** | **69.1% of 314** |
| **Profitable months** | **84.7% of 72** |
| Best week / worst week | +2,320.25 / −1,313.75 pts |
| Best month / worst month | +3,012.00 / −1,812.00 pts |
| Max cumulative (peak-to-trough) monthly drawdown | −2,012.75 pts |
| Max cumulative (peak-to-trough) weekly drawdown | −2,998.00 pts |

**Notable**: the single best AND single worst trades occurred on consecutive days (2025-04-09/10) — squarely
inside this project's own already-documented "2025 March-April tariff-policy shock" macro episode
(RESEARCH_RULES.md 0.8). A reminder that even a statistically strong, stable signal can produce very large single-day
swings during genuine macro shocks — relevant to setting realistic risk expectations, not a flaw in the
signal itself.

**Why this doesn't explain the TradingView discrepancy**: this full-history check used this project's own
roll-adjusted MNQ data and remains solidly net positive throughout, including 2025 — consistent with, not
contradicting, the dev/validation-block findings above. The TradingView discrepancy remains most plausibly
explained by a continuous-contract roll-adjustment difference between data vendors (see the final report's
own discussion) — not a weakening or reversal of the underlying relationship in this project's own data.

## 10. Files in this folder

- `jjj_dollar_strength_mnq.pine` — the Pine Script implementation.
- `INSTRUCTIONS.md` — step-by-step TradingView setup, verification, and paper-trading guidance.
- `daily_trade_log.csv` — every individual trade, 2020-2025 (date, side, signal, entry/exit price, return).
- `weekly_performance.csv` — weekly aggregated P&L, win rate, trade count.
- `monthly_performance.csv` — monthly aggregated P&L, win rate, best/worst trade.
