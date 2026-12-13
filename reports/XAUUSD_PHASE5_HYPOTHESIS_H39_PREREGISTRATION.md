# XAU/USD Phase 5 — Hypothesis H39 Pre-Registration: NYSE Cash-Open Pre/Post Return Relationship

**Status: pre-registered, frozen before any result is computed.** Per RESEARCH_RULES.md 0.20, construction and decision
rule fixed here before `scripts/xauusd_phase5_h39_nyse_open_relationship.py` is run.

## 1. Novelty check (per the lesson from H37, this same session)

Full-text `Grep` run across `reports/XAUUSD_*.md` for "9:30 ET", "09:30 ET", "NYSE open", "cash market open"
before writing this pre-registration (not just a config-summary scan, per
`feedback_verify_novelty_via_full_search.md`). One incidental hit (H30's NFP post-window happens to end at
09:30 ET) — not a prior test of the NYSE cash-equity open as its own event. This is a genuinely new pivot time
and mechanism on this track.

## 2. Mechanism and named loser (RESEARCH_RULES.md 0.6)

Gold trades continuously, but a large share of systematic, cross-asset flow (risk-parity funds, volatility-
targeting strategies, multi-asset rebalancing programs) is mechanically triggered around the US cash-equity
market open (09:30 ET) specifically, because that is when equity positions can actually be executed at scale.
This flow can spill into gold — a common risk-parity/hedging component — independent of any gold-specific news.
Named loser: participants whose pre-open gold positioning reflects overnight/pre-market information that gets
partially overridden or reinforced once this large, mechanically-timed equity-linked flow actually executes at
09:30 ET.

**No a priori direction is presupposed** — unlike H27/H28's fixing-drift work (which had a specific, literature-
sourced predicted direction), there is no comparably specific claim in the literature for this exact pivot, so
this follows H21's own undirected two-sided correlation template rather than a directionally-gated one.

## 3. Construction, fixed in advance

- **Data**: XAU/USD 1-minute Dukascopy corpus, 2008-01-01 to 2018-12-31 (this track's established dev-block
  convention).
- **Session time**: `to_session_time(df, "America/New_York")`.
- **Pivots**: opening price of the bar at 09:00, 09:30, and 10:00 ET, each day (matching H31's own
  clock-time-pivot methodology).
- **`pre_open_ret`** = `open_0930 − open_0900`.
- **`post_open_ret`** = `open_1000 − open_0930`.

## 4. Statistical test (two-gate structure, matching H21's own undirected template)

- **Gate 1 (primary)**: `block_bootstrap_correlation(pre_open_ret, post_open_ret)`, block_size=3, n_bootstrap=2000,
  seed=0, two-sided, sign not presupposed. FALSIFIED if `p >= 0.05`.
- **Gate 2 (cost-net, only if Gate 1 passes)**: implied trading rule using the correlation's own observed sign
  (`trade_side = sign(corr) × sign(pre_open_ret)`, `signed_return = trade_side × post_open_ret`), tested via
  `block_bootstrap_mean`, then compared against mean worst-case round-trip spread cost
  (`round_trip_spread_cost_points`, `WORST_CASE_INFLATION = 1.0`). CATEGORY C if edge exceeds cost; CATEGORY B
  if not.

## 5. Timeframe/data compatibility (RESEARCH_RULES.md 0.16)

Cross-asset mechanical-flow mechanism, natural timeframe of minutes (RESEARCH_RULES.md 0.16's "execution algorithms"/
"liquidity provision" rows). No new data source needed.

## 6. Variant budget

XAU/USD trial 39 of the 50-trial budget (12 remaining before this trial; 11 after). Logged via `log_trial()`
regardless of outcome.
