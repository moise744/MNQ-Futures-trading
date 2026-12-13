# MNQ — Phase 10 — Monday-RTH Effect: RTH-Open/Exit Slippage Analysis (Closing a Disclosed Cost-Model Gap)

**Date:** 2026-08-23
**Status:** Budget-free Stage 2/Phase 10 diagnostic work (RESEARCH_RULES.md 0.14's own Operational Deployment
Readiness / execution-quality dimension) — not a new Stage 1 hypothesis, not logged against the (already
exhausted) MNQ variant budget.

---

## 1. The gap this closes

`STRATEGY_DETAILS.md` §4 has, since this strategy's own original documentation, explicitly disclosed: "Slippage
specifically at the Monday RTH open (a plausible thin-liquidity moment right at the session bell) has not been
separately modeled — a disclosed limitation, not resolved here." This report addresses that gap directly.

**Honest limitation stated up front**: this project's MNQ corpus has no bid/ask data — there is no quoted
spread to measure directly, for this or any prior MNQ strategy. The approach here is a **disclosed proxy**:
compare the entry (09:30 ET) and exit (first bar ≥16:00 ET) bars' own intra-bar range and gap-from-prior-close
against the same measures computed on a large population of ordinary RTH 1-minute bars over the identical
2020-2025 sample. If the entry/exit bars show materially larger range/gap than an ordinary bar, that is real,
quantified evidence the flat LOW/MEDIUM/HIGH cost convention may understate true execution friction
specifically at those moments — the size of the gap, if any, is then stress-tested against actual net
profitability.

## 2. Method

`scripts/monday_rth_open_slippage_analysis.py`. Loaded the full 2020-2025 1-minute corpus, computed each RTH
1-minute bar's own `high - low` range and its `open - prior_close` gap, then compared four populations: the
exact 309 entry bars (09:30 ET, one per Monday), the exact 313 exit bars (first bar at or after 16:00 ET on
each Monday, matching the deployed script's own fixed exit condition), all ordinary (non-09:30) Monday RTH
bars (n=114,968), and all ordinary RTH bars across every weekday (n=593,836, the largest reference population).

## 3. Result — a real, material, quantified effect at entry; smaller but present at exit

| Population | n | Mean range (pt) | Median range (pt) | p90 | p99 |
|---|---|---|---|---|---|
| **Entry bar (09:30 ET)** | 309 | **25.79** | 24.25 | 41.70 | 67.59 |
| **Exit bar (first ≥16:00 ET)** | 313 | **16.32** | 13.50 | 27.20 | 55.51 |
| Ordinary Monday RTH bar | 114,968 | 10.73 | 8.50 | 20.00 | 42.25 |
| Ordinary bar, all weekdays | 593,836 | 11.50 | 9.25 | 21.25 | 42.75 |

**The entry bar's own mean range (25.79pt) runs ~2.24× the all-weekday ordinary-bar mean (11.50pt), and ~2.40×
the Monday-specific ordinary-bar mean (10.73pt).** The exit bar's own mean range (16.32pt) runs ~1.42×
ordinary. This is a genuine, decisively confirmed effect, not noise — the 09:30 ET bar (the exact moment the
week's first RTH trading begins, immediately following the weekend/pre-market session) is a materially more
volatile minute than a typical one, exactly the kind of thin-liquidity/price-discovery moment the original
disclosed caveat anticipated. The gap-from-prior-close measure tells a consistent, complementary story: entry
bar mean gap (1.04pt) is ~3.7× the ordinary-bar mean (0.28pt), though the *median* gap is nearly identical
(0.25pt both) — the elevated mean is driven by a fat right tail of occasional large weekend-news gaps, not a
uniformly wider gap on every single Monday.

**One sub-analysis (fraction of bar range exceeding the assumed half-cost per leg) turned out uninformative,
disclosed rather than silently dropped**: essentially every 1-minute MNQ bar, entry or ordinary, has a range
exceeding even the HIGH tier's 1.00pt half-cost threshold (>99% of the time in every population) — MNQ's own
typical intraday volatility is simply much larger than the assumed cost tiers regardless of timing, so this
particular framing doesn't discriminate the entry-specific effect. The direct range/gap comparison above is
the informative result.

## 4. Does this actually threaten the strategy's own profitability? Stress-tested directly, not assumed

If realistic execution friction scales roughly proportionally with intra-bar volatility (a standard, reasonable
assumption, though a proxy — not a literal market-impact model), the entry leg's own cost might reasonably run
~2.24× the ordinary-bar-calibrated MEDIUM half-cost (0.5pt → ~1.12pt), and the exit leg ~1.42× (0.5pt → ~0.71pt)
— a combined, volatility-proportional round-trip estimate of **~1.83pt**, which sits comfortably *within* this
project's own already-established HIGH cost tier (2.0pt RT).

Recomputed net profitability on the corrected 309-trade sample (`scripts/monday_rth_replay_validation.py`'s own
`pine_fixed` convention) at this volatility-adjusted tier, the existing HIGH tier, and a further stress tier:

| Cost tier | Mean net pt/trade | Total net $ | Win% | p(mean>0), block-bootstrap |
|---|---|---|---|---|
| LOW (0.5pt) | +23.101 | $14,276.50 | 58.9% | 0.0053 |
| MEDIUM (1.0pt, primary) | +22.601 | $13,967.50 | 58.6% | 0.0073 |
| **Volatility-adjusted (~1.83pt, derived above)** | **+21.771** | **$13,454.56** | 57.9% | **0.0093** |
| HIGH (2.0pt) | +21.601 | $13,349.50 | 57.9% | 0.0100 |
| Stress test (3.0pt — well beyond the proxy-implied level) | +20.601 | $12,731.50 | 57.6% | 0.0160 |

**The strategy remains comfortably, significantly profitable even under the volatility-proportional
entry/exit-adjusted cost estimate, and even under a further stress test well beyond what the proxy analysis
implies.** The mean edge (+20-23pt/trade across every tier tested) is an order of magnitude larger than the
cost differences involved (0.5–3.0pt) — cost, including a realistically entry/exit-adjusted estimate, is not
and does not become the binding constraint for this strategy, consistent with (and now extending, with a
timing-specific adjustment) the already-established `PHASE7_MONDAY_RTH_EFFECT_COST_VIABILITY.md` finding.

## 5. What this means, and what remains honestly unresolved

**Closes the disclosed §4 gap with real evidence**: the entry/exit-timing-specific volatility effect is real
and quantified, not merely a plausible-sounding caveat — but it is not large enough, even under a reasonable
proportional-scaling estimate, to threaten the strategy's own net profitability at any tested cost tier.

**What remains genuinely unresolved, disclosed honestly**: this is a volatility-based *proxy* for slippage, not
a direct measurement — this project's data has no bid/ask, so the true entry/exit cost could differ from the
proportional estimate in either direction (MNQ's own centralized, highly liquid CME order book may absorb the
entry-bar's own larger range with less market impact than the proxy assumes, or the reverse). A live paper-
trading phase (RESEARCH_RULES.md §4's own Phase 12) remains the only way to directly observe realized entry/exit
slippage rather than proxy it — named here as the natural, already-expected next validation layer, not
performed in this report.

## 6. What was and was not changed

**Done**: the entry/exit-specific volatility effect quantified and stress-tested against net profitability,
closing the disclosed §4 gap with real evidence rather than leaving it as an open caveat indefinitely.
`STRATEGY_DETAILS.md` §4 updated to cite this report and its own conclusion.

**Not changed**: no cost-tier convention, entry rule, or exit rule was modified — this is a diagnostic
confirming the existing convention's own robustness, not a design change. No hypothesis reopened (RESEARCH_RULES.md
0.7/0.22).
