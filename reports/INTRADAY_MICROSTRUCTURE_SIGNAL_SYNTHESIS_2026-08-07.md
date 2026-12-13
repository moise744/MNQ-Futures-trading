# Synthesis: Intraday Microstructure/Event Signals — A Second Structural Null Pattern

**PARTIAL SNAPSHOT, SUPERSEDED (flagged 2026-08-10):** written mid-session, when this template had 6
candidates. It grew to **17** by the end of the same session (including the lunch effect, later formally
tested post-closure as Hypothesis T — `reports/PHASE5_HYPOTHESIS_T_RESULTS.md`). For the complete, current,
authoritative Template B roster, see `EDGE_HUNTING_SESSION_CONSOLIDATED_SYNTHESIS_2026-08-07.md`'s own
Template B table — not this document.

**Not a new hypothesis test.** Same purpose as `CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md`
— after six independent, genuinely different candidates in this hunting round all closed null, the consistency
across them is itself information worth naming, so the next candidate search is redirected rather than
repeating this shape a seventh time.

## 1. The six candidates and their shared shape

| # | Candidate | Signal type | Result |
|---|---|---|---|
| 1 | IB extension + volume confirmation | Intraday range-breakout, Market Profile | Clean null, even the basic premise |
| 2 | Volume spike price-impact persistence | Intraday order-flow anomaly | Clean null, extreme subset didn't strengthen |
| 3 | CS-spread illiquidity reversal | Intraday liquidity/spread proxy | Looked like the session's strongest result — was a lookahead bug; corrected to null |
| 4 | Calendar spread (roll yield/basis) | Daily, MNQ's own futures curve | Clean null pooled; unstable year-by-year like the cross-asset signals |
| 5 | Weekend gap reversion | Weekly-cadence event | Real only in the 2 most volatile years — volatility-clustering, not a genuine mechanism |
| 6 | POC migration | Intraday, Market Profile fair-value reversion | Clean null |

**Four of six were genuinely intraday, same-session, short-horizon (minutes) signals — and all four failed.**
This is a distinct pattern from the earlier cross-asset-signal synthesis (which was about *daily external
time series*, not MNQ's own intraday price action) — a different mechanism layer, same qualitative outcome.

## 2. What's now reasonably well-explored, stated plainly

- **Daily external/cross-asset signals → forward MNQ return**: 10 candidates tested (VIX, SKEW, VRP×2, BTC,
  Treasury auctions, DXY, COT×2, calendar spread), all null or unstable.
- **Intraday, same-session, short-horizon MNQ-own-data signals**: 4 candidates tested (IB extension, volume
  spike, CS-spread, POC migration), all null.
- **Market Profile family specifically**: 3 of 4 tested claims failed (IB extension, POC migration, and the
  originally-joint 1-day arm of Hypothesis R); only the specific 5-day Value-Area-breakdown-rejection claim
  (Hypothesis S) survived. This is itself informative — Market Profile as a *framework* is not a blanket
  source of edges; one specific claim within it, at one specific horizon, is.

## 3. What remains comparatively unexplored

- **Multi-day, MNQ's-own-price-action mechanisms, distinct from Value Area breakdown.** H_S itself lives here
  (daily session comparison, multi-day hold) — this bucket has exactly one tested success and is not
  exhausted. A concrete, not-yet-tried candidate: Market Profile's own **day-type classification** (trend day
  vs. normal day vs. neutral day, a standard taxonomy distinct from anything tested here) as a *regime
  classifier* conditioning whether trend-following or mean-reversion performs better on subsequent days —
  genuinely different from H_S's specific breakdown-rejection claim, and from every failed intraday candidate.
- **Longer (weekly+) horizons with a real, specific mechanism** — the weekend-gap attempt had a plausible
  story but turned out to be volatility-clustering in disguise; a genuinely different weekly-cadence claim,
  stated with a specific mechanism in advance, has not been tried.
- **The two prior-cycle microstructure books** (Harris, Lehalle & Laruelle) — mined under the old v14.0 MBO
  cycle for MBO-specific mechanisms, not re-read with this cycle's OHLCV-first, mechanism-broadened lens per
  RESEARCH_RULES.md §0.15. A genuinely under-explored source, not a repeat of anything already tried.

## 4. Disposition

No candidate reopened, no category declared closed (RESEARCH_RULES.md §0.7). This redirects the next round of hunting
toward multi-day own-price-action mechanisms (starting with Market Profile day-type classification) rather
than another intraday microstructure variant or another daily external signal — both of those specific shapes
have now shown a repeated, low hit rate across ten and four independent tries respectively.
