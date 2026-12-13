# MNQ_CAA1 and XAUUSD_ARLB1 — Economic Viability and Scaling Analysis

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.232)
**Status:** Owner-directed (2026-09-08): "the calendarized results are encouraging for robustness, but I am concerned that the absolute economic return is too small." Not a new hypothesis test, does not change either candidate's own classification (both remain PROMISING/EXPLORATORY). Every claim below is labeled by kind per Part VI's own five-category standard. Primary focus: the FILTERED (current recommended) execution design for each candidate; the BASE (unfiltered) design is shown throughout for direct comparison, since several of the questions below are best answered by comparing the two.

## 1. Headline answer, stated plainly

**Your concern is correct and the numbers confirm it directly: the annualized return on the capital this project's own 1%-risk convention implies is genuinely small — 2.6%/year for `MNQ_CAA1` filtered, 3.4%/year for `XAUUSD_ARLB1` filtered.** Scaling up the position size does not change this — it is mathematically incapable of changing this, for a reason explained in §9. The edge is also real but thin and, for both candidates, meaningfully concentrated in a small number of trades and one standout year (§8). None of this is a new discovery — it is the same evidence already gathered, read through the lens the question asks for.

## 2. Total net P&L, per trade, per period (statistical evidence — direct computation from the already-simulated trade logs)

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| Trades | 459 | 1,408 | 861 | 1,934 |
| Period | 2020-06 – 2025-12 (6.0 yr) | 2020-01 – 2025-12 (6.0 yr) | 2020-05 – 2026-08 (6.6 yr) | 2020-01 – 2025-12 (6.0 yr) |
| **Total net P&L** | **$5,636.00** | $7,146.84 | **$5,089.80** | $7,240.85 |
| Mean P&L/trade | $12.28 | $5.08 | $5.91 | $3.74 |
| Median P&L/trade | $10.00 | $3.00 | $2.70 | $3.12 |
| P&L/calendar day | $2.78 | $3.26 | $2.23 | $3.31 |
| P&L/calendar week | $19.46 | $22.85 | $15.61 | $23.15 |
| P&L/calendar month | $84.64 | $99.38 | $67.89 | $100.69 |
| P&L/year | $939.33 | $1,191.14 | $771.18 | $1,206.81 |
| Trades/active day (mean, max) | 1.17, 2 | 1.19, 2 | 1.31, 2 | 1.25, 2 |
| Trades/active week (mean, max) | 2.29, 7 | 4.50, 8 | 2.63, 8 | 6.16, 9 |
| Trades/active month (mean, max) | 7.06, 14 | 19.56, 26 | 11.33, 30 | 26.86, 34 |

**Reading this honestly**: filtering roughly a third the trade count for MNQ (1,408→459) actually raised the mean P&L per trade (2.4x) and the per-day/week/month rate fell by less than the trade-count cut alone would suggest — genuine quality concentration, not just fewer coin-flips. For XAU/USD, filtering did the same directionally (fewer, better trades) but the mean-per-trade improvement is smaller and the per-period rate fell roughly in proportion to the trade-count cut.

## 3. Drawdown and losing streaks (statistical evidence)

Computed on the actual trade-by-trade cumulative equity curve — a finer, more conservative measure than the daily/weekly/monthly bucketed drawdown already shown on the dashboard, since a large loss can be understated when bucketed into a day alongside an offsetting win.

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| **Max drawdown (trade-level, peak-to-trough)** | **−$567.50** | −$1,474.00 | **−$824.64** | −$806.45 |
| Longest losing streak | 5 trades (−$302.00 over the run) | 8 trades (−$778.00) | 9 trades (−$273.14) | 8 trades (−$118.41) |
| Deepest-$ losing streak | −$382.50 over 3 trades | −$1,404.66 over 6 trades | −$524.57 over 7 trades | −$449.93 over 4 trades |

Filtering roughly halves MNQ's own max drawdown ($1,474→$568) and shortens its worst streak. XAU's own max drawdown is essentially unchanged by filtering (in fact marginally worse in raw dollars, though on far fewer trades) — consistent with §2's finding that XAU's filter cuts volume more than it improves quality.

## 4. Profit factor and expectancy (statistical evidence)

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| **Profit factor** (gross wins ÷ gross losses) | **1.523** | 1.156 | **1.381** | 1.269 |
| **Expectancy/trade** | **$12.28** | $5.08 | **$5.91** | $3.74 |
| Win rate | 56.2% | 51.3% | 53.8% | 54.8% |
| Avg win / avg loss | $63.64 / −$54.18 | $73.06 / −$67.07 | $39.85 / −$33.57 | $32.18 / −$30.78 |
| Win/loss ratio | 1.17 | 1.09 | 1.19 | 1.05 |

Both filters improve profit factor meaningfully (MNQ: 1.16→1.52; XAU: 1.27→1.38) — a genuine statistical improvement in trade quality, not merely a smaller sample coincidence, consistent with everything already established about why these filters were adopted. None of the four profit factors is in territory (>2.0) that would read as a strong, unambiguous edge — all four sit in the "real but modest" range.

## 5. Return on the project's own 1%-risk implied capital (statistical evidence + one disclosed engineering-judgment input)

Per-run implied account, computed the same way as this project's own existing convention (1% of equity risked against the run's own actual worst-case single-trade loss):

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| Worst single trade | −$357.00 | −$552.08 (catastrophic-capped) | −$224.60 | −$224.27 |
| Implied account (1% risk) | $35,700 | $55,200 | $22,460 | $22,427 |
| **Annualized ROI** | **2.63%/yr** | 2.16%/yr | **3.43%/yr** | 5.38%/yr |

**This is the section that most directly answers your concern.** Filtering improves MNQ's own ROI (2.16%→2.63%) because its own worst-case loss shrinks proportionally more than its own total P&L. Filtering *reduces* XAU's own ROI (5.38%→3.43%) because its own worst-case loss barely changes (both runs happened to have a similar single worst trade) while total P&L falls by ~30% — the filter improves monthly/yearly smoothness (§8, and the dashboard's own year-by-year table) but at a direct cost to capital-efficiency. **Read plainly: none of these four returns would be considered an attractive return on capital by ordinary investment standards, filtered or not** — they sit in the same range as a conservative bond allocation, without a bond's own liquidity and volatility profile.

## 6. How much of the gross edge is consumed by transaction costs (statistical evidence)

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| Gross P&L (pre-cost) | $7,013.00 | $11,370.84 | $8,850.17 | $15,303.22 |
| Cost consumed | $1,377.00 | $4,224.00 | $3,760.37 | $8,062.37 |
| **% of gross consumed** | **19.6%** | 37.1% | **42.5%** | 52.7% |

**A genuinely important, previously under-emphasized fact: on the BASE (unfiltered) XAU/USD candidate, real transaction costs consume over half of the entire gross edge.** Filtering improves this meaningfully for both candidates (MNQ: 37%→20% consumed; XAU: 53%→43%) — again, the filters are doing real, quantifiable work, but even the filtered versions are giving up a fifth (MNQ) to nearly half (XAU) of their own gross edge to costs before any slippage beyond the disclosed assumptions is considered.

## 7. Sensitivity to realistic cost/slippage changes (statistical evidence)

**MNQ_CAA1 filtered** — round-turn cost swept from 0 to 4 points (the current disclosed assumption is 1.5pt):

| Cost | 0.0pt | 0.5pt | 1.0pt | **1.5pt (current)** | 2.0pt | 3.0pt | 4.0pt |
|---|---|---|---|---|---|---|---|
| Total net P&L | $7,013 | $6,554 | $6,095 | **$5,636** | $5,177 | $4,259 | $3,341 |

Breakeven round-turn cost (where mean net expectancy hits exactly zero): **7.64 points** — the current 1.5-point assumption sits at only 19.6% of that breakeven, meaningfully more headroom than the base candidate's own already-published 3.98-point breakeven (v22.35), a direct benefit of the filter's own improved per-trade edge.

**XAUUSD_ARLB1 filtered** — additional slippage swept from $0 to $1.00/trade, layered on top of the real historical spread already charged:

| Added slippage | $0.00 (current) | $0.10 | $0.20 | $0.30 | $0.50 | $0.75 | $1.00 |
|---|---|---|---|---|---|---|---|
| Total net P&L | **$5,090** | $4,229 | $3,368 | $2,507 | $785 | −$1,368 | −$3,520 |

**This candidate is fragile to execution quality specifically**: only $0.75 of added slippage per trade (on a $22,460-implied-account, ~130-trade/year strategy) is enough to flip the entire multi-year record net-negative. Since the "current" cost basis is the corpus's own real historical spread — not a guaranteed live fill — any live deployment's own actual slippage above that spread is the single most consequential unknown for this candidate's own economic viability, more consequential than any other input tested in this whole analysis.

## 8. Is the historical edge concentrated in a small number of periods or trades? (statistical evidence — yes, substantially)

| | MNQ_CAA1 filtered | MNQ_CAA1 base | XAUUSD_ARLB1 filtered | XAUUSD_ARLB1 base |
|---|---|---|---|---|
| Top 5% of trades' own share of total net P&L | **89.9%** | 246.6%* | **138.9%*** | 147.2%* |
| Top 10 single trades' own share | 54.7% | 74.8% | 61.7% | 31.9% |
| Best single YEAR's own share of total | 34.9% | 29.7% | 37.9% | **50.6%** |
| Best single MONTH's own share of total | 19.9% | 19.5% | 17.3% | 17.6% |

*A share over 100% means the remaining 95% of trades, taken together, were net LOSING — the entire multi-year positive result rests on the best 5% of occurrences carrying the whole book. This is true for MNQ_CAA1 base, and for BOTH XAU_ARLB1 runs.

**This is the single most important honest caveat in this entire analysis.** For three of the four runs, the majority-to-entirety of the multi-year net profit is attributable to a small handful of outsized trades, and for `XAUUSD_ARLB1 base`, over half of the ENTIRE six-year total came from 2025 alone. `MNQ_CAA1 filtered` is the one run where the top-5%-of-trades share (89.9%, not >100%) implies the remaining 95% of trades were still net-positive as a group, albeit only barely — the most balanced of the four, though still far from a broad-based, evenly-distributed edge. **A strategy whose own multi-year record depends this heavily on a small number of outlier occurrences is inherently more fragile to regime change than a smoother one, even when every statistical test it has passed remains valid** — this is a genuine tension between "statistically real, replicated edge" (established) and "an edge broad and reliable enough to plan on" (not established by this finding).

## 9. Theoretical scaling — does it help, or just magnify the same modest edge? (statistical evidence + explicit mechanical explanation)

| Units | Implied capital (MNQ filtered) | Annualized P&L | Annualized ROI |
|---|---|---|---|
| 1 | $35,700 | $939.33 | 2.63% |
| 5 | $178,500 | $4,696.67 | 2.63% |
| 10 | $357,000 | $9,393.33 | 2.63% |
| 50 | $1,785,000 | $46,966.67 | 2.63% |

| Units | Implied capital (XAU filtered) | Annualized P&L | Annualized ROI |
|---|---|---|---|
| 1 | $22,460 | $771.18 | 3.43% |
| 5 | $112,300 | $3,855.91 | 3.43% |
| 10 | $224,600 | $7,711.82 | 3.43% |
| 50 | $1,123,000 | $38,559.09 | 3.43% |

**Direct answer: scaling does not, and mathematically cannot, improve the economics — it only magnifies the same modest percentage return to larger absolute dollar figures.** Under the project's own 1%-risk-against-worst-case-loss sizing convention, required capital and expected dollar P&L both scale by the exact same multiple, so the ROI percentage is a scale-invariant property of the strategy itself (its own win rate, payoff ratio, and cost structure), not of position size. The dollar figures get larger and more "meaningful-looking" with more capital, but the strategy is exactly as good, or as modest, at $1.1M as it is at $22,460 — turning a $770/year result into a $39,000/year result changes nothing about whether the underlying 3.4%/year return is an attractive use of that capital.

## 10. Capacity and liquidity for meaningful scaling (reasonable hypothesis, disclosed as engineering judgment — not independently tested)

Neither this project's own historical data nor this research environment contains real fill-quality, market-depth, or execution data at size — this section is a reasoned judgment, not a tested claim, exactly as already disclosed in `XAUUSD_ARLB1_FINAL_CONSOLIDATED_REPORT.md` §8.

- **Trade frequency is low for both candidates** (459–861 filtered trades over 6+ years, at most 2/day) — there is no intraday signal-density constraint on scaling up position size per signal.
- **Per-trade notional is small relative to either market's own depth**: 1 MNQ Micro contract (~$2/point, roughly $30–45k notional depending on the index level) and 1 XAU/USD mini lot (10oz, ~$20k notional at typical gold prices) are both trivial relative to MNQ futures' own daily volume (hundreds of thousands of contracts) and spot gold's own daily turnover (tens of billions of dollars).
- **Even the 50-unit row above** (50 MNQ Micro contracts, 50 XAU mini lots — equivalent to 5 standard 100oz lots) implies per-trade notional in the low millions, still small relative to either market's own typical depth at the moment of a signal.
- **The genuine, disclosed unknown is fill quality at the moment of entry** (§7's own slippage-sensitivity finding is the concrete version of this concern) — not aggregate market capacity. A live pilot at modest size is the only way to actually observe this, not something further backtesting can resolve.

**Conclusion: capacity/liquidity is very unlikely to be the binding constraint on scaling either candidate to the sizes shown in §9** — the binding constraint is squarely the modest underlying ROI itself (§5) and, for XAU/USD specifically, its own sensitivity to execution slippage (§7).

## 11. Overall synthesis

Nothing in this analysis contradicts any of this program's own prior statistical findings — both candidates remain genuinely validated, replicated, causally-verified, live-code-ready edges. What this analysis adds is the economic-materiality layer the owner asked for, and the honest answer is:

1. **The annualized return on the capital either candidate's own risk convention implies is small** (2.6–5.4%/year across the four runs), and scaling cannot change that ratio.
2. **A meaningful share of each multi-year record rests on a small number of trades and, in three of four runs, one standout year** — a real, disclosed fragility, not a reason to distrust the underlying statistical finding, but a reason not to expect the historical average to repeat evenly.
3. **`XAUUSD_ARLB1` is specifically vulnerable to execution slippage** in a way `MNQ_CAA1` is not — its own economics reverse entirely under a slippage level well within plausible real-world variation.
4. **Filtering is a genuine, quantifiable improvement in trade quality for both candidates** (profit factor, cost-headroom, and for MNQ drawdown too) but is not a free upgrade — it costs XAU/USD its own capital-efficiency (ROI) specifically, even though it does not meaningfully help XAU/USD's own monthly consistency either (already noted in the prior finalization work).

This does not, on its own, answer whether either candidate is worth deploying — that remains the owner's own Stage 3 decision (Part II §II.9), now made with a materially more complete economic picture than the calendarized view alone provided.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — economic/scaling analysis on already-registered trials, not a new hypothesis test.
