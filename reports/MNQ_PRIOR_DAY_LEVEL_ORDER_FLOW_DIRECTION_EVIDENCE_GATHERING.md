# MNQ Prior-Day-Level Test — Real Order-Flow Direction (OHLC+MBO) — Evidence Gathering

**Program:** Technical & Microstructure Edge Discovery Program (RESEARCH_RULES.md v22.325+)
**Status:** Track B, continuing the owner-authorized MBO reopening. Budget-free Discovery-phase, no variant budget consumed. **NULL — 2020-only, single-period.**

## 1. Motivation

A genuinely fresh combination directly targeting `MNQ_CAA1`'s own mechanism with better data: does the **direction** of real aggressor order flow (buying vs. selling) during a heavy test of the prior RTH day's own high/low predict the outcome — distinct from `MNQ_CAA1`'s own frozen specification (entirely untouched throughout), which uses a pure volume-**magnitude** proxy (a causal volume-ratio tercile) and cannot see which side is actually trading. **AGGRESSOR-CONFIRMS** (real buying at resistance / selling at support favors eventual continuation, matching `MNQ_CAA1`'s own already-validated direction) vs. **AGGRESSOR-CONTRADICTS** (net-opposite flow reflects genuine two-sided defense, favoring the fade) tested with equal seriousness.

## 2. Construction

`scripts/mnq_prior_day_level_order_flow_direction_evidence_gathering.py`. Reuses `MNQ_CAA1`'s own tolerance-based level-test definition (10% of the prior day's own range, v22.6) and the already-cached, already-verified 2020 real order-flow extraction. **2020-only** (the single MBO period with both real order flow and genuine OHLCV-derived level construction) — explicitly disclosed as single-period Discovery-phase research, not a two-gate test.

## 3. Result

| Subset | n | 5m | 10m | 15m |
|---|---|---|---|---|
| AGGRESSOR-CONFIRMS | 93 | p=0.62 (fade) | p=0.59 (fade) | p=0.63 (fade) |
| AGGRESSOR-CONTRADICTS | 145 | p=0.25 (continuation) | p=0.75 (fade) | p=0.49 (fade) |

No cell significant in either subset. Notably, the AGGRESSOR-CONFIRMS subset leans **away** from its own predicted direction (fade, not continuation) at all 3 horizons, though not significantly — a mild, non-significant contradiction rather than support. AGGRESSOR-CONTRADICTS is internally inconsistent (leans continuation at 5m, fade thereafter). At n=93–145 this is a genuine, disclosed power limitation on a single year of data, not a decisive rejection.

## 4. Classification

**NULL**, with an explicit power caveat. Real order-flow direction at the level test does not show a detectable directional discrimination on the one available year with both data types. Consistent with the level-generalization findings already established for `MNQ_CAA1` (v22.23/24, v22.244, v22.261/262) that its own edge is specific to the prior-day level's own particular salience via the volume-magnitude mechanism as registered, not something a richer order-flow-direction view sharpens further at this sample size.

Full pytest suite reconfirmed 274 passed. Not logged against any variant budget — Discovery-phase throughout (MNQ-OHLC ledger, 3/60 used). `MNQ_CAA1`/`XAUUSD_ARLB1` entirely untouched.
