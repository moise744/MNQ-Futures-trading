# FX & XAU/USD Track — EUR/USD Phase 5 — Hypothesis MM Pre-Registration

**Date:** 2026-08-23
**Status:** Pre-registered, NOT YET TESTED — frozen before any result is seen (RESEARCH_RULES.md 0.7).
**Trial:** 39th of EUR/USD's declared 40-trial variant budget (38/40 used before this trial; 1 remaining after — genuinely the last trial for this pair unless the owner authorizes raising the ceiling).

---

## 1. Mechanism and motivation

**CFTC Dealer/Intermediary positioning, the third and final major CFTC TFF trader classification for this track.** This track has already tested two of the three: **Leveraged Money** (hedge funds/CTAs — Hypotheses G/H/V and cross-pair replications D/U/P, all contrarian extremity/tail/flow constructions, a genuinely heterogeneous cross-pair picture, no consistently strong effect) and **Asset Manager** (pension/insurance/mutual-fund real-money — Hypothesis II and cross-pair replications, continuation constructions, mostly null with one strong-but-fragile GBP/USD near-miss on the tail-extremity variant). **Dealer/Intermediary** — bank and dealer market-makers — is the remaining classification, never yet tested on this track.

**Named loser / mechanism (RESEARCH_RULES.md 0.6)**: Dealer/Intermediary positioning is officially described by the CFTC itself as substantially a *byproduct* of client-facing business — dealers absorb client order flow (largely from Leveraged Money and Asset Manager clients) and typically hedge or lay off the resulting inventory rather than holding a discretionary directional view. This gives Dealer/Intermediary positioning a genuinely different informational character from the other two classes: rather than reflecting an active bet, extreme dealer positioning is a mechanical signature of one-sided client demand having already been absorbed. **Predicted mechanism**: dealers, having already absorbed (and are actively managing/hedging) a large one-sided inventory, mechanically continue to provide liquidity in the direction that unwinds their own exposure — a **continuation** channel, the same predicted sign as the already-tested Asset Manager family (distinguishing it from Leveraged Money's own contrarian prediction), but via a genuinely different causal story (mechanical hedging flow rather than informed real-money conviction).

**Data**: already available — `data/cftc_cot/eurusd_tff_weekly_dealer.csv`, extracted this session via `scripts/extend_cftc_dealer_corpus.py` from the raw CFTC TFF files already downloaded and used for the Leveraged Money and Asset Manager families (`Dealer_Positions_Long_All` / `Dealer_Positions_Short_All` columns, confirmed present via direct inspection before extraction). No new download (RESEARCH_RULES.md 0.11).

**Chosen pair**: EUR/USD, the natural "first test of a new construction" pair on this track since USD/JPY's own budget is exhausted.

## 2. Construction, fixed in advance

Reuses the already-established CFTC-positioning-family methodology **exactly** (identical to Leveraged Money's and Asset Manager's own already-closed constructions — RESEARCH_RULES.md 0.11 methodology reuse):

- **Predictor**: `net_dealer_position` (dealer long − dealer short), 52-week rolling z-score (`ROLL_WINDOW_WEEKS = 52`).
- **Publish lag**: 3 days (`PUBLISH_LAG_DAYS = 3`) — the CFTC's own real-world reporting lag.
- **Forward window**: 7 days (`FORWARD_WINDOW_DAYS = 7`) — 1-week forward EUR/USD log return.
- **Test**: `block_bootstrap_correlation`, block_size=4, n_bootstrap=5000, seed=0.
- **Predicted sign**: **positive** (continuation), matching Asset Manager's own predicted direction, opposite Leveraged Money's own contrarian prediction.
- **Splits**: this track's own standard dev (2011-01-01 to 2021-12-31 — the CFTC TFF report's own Asset-Manager/Dealer breakdown does not exist before 2010, and the already-established convention for this data source starts development at 2011 for a clean full-year burn-in) / validation (2022-01-01 to 2024-12-31) two-gate design, matching the already-closed CFTC-family convention exactly.
- **Holdout**: this track's own one-shot 2025-present holdout has **already been permanently spent** (on Stage 2 Hypothesis I Variant C, 2026-08-23) — not available, and not needed for this raw-edge Discovery-phase test, which uses only the dev/validation two-gate design per its own established convention (the CFTC family never used the holdout in the first place).

## 3. Decision rule

**Gate 1 (development block)**: PASS requires both `p < 0.05` and correctly signed (positive). If Gate 1 fails, NOT SUPPORTED regardless of Gate 2 (Gate 2 still reported for transparency).

**Gate 2 (validation block)**: PASS requires both `p < 0.05` and correctly signed (positive). Both gates must independently pass for SUPPORTED.

## 4. What would change this pre-registration

Nothing, once results are seen (RESEARCH_RULES.md 0.7). The predictor construction, rolling window, publish lag, forward window, test method, predicted sign, and split boundaries are all frozen as of this document.

## 5. Budget note

This is EUR/USD's **39th of 40** trials — after this, only **1 trial remains** for this pair. Given this genuine scarcity, cross-pair replication on GBP/USD (3 remaining) will be considered only if this result is a genuine near-miss or stronger — a weak, unremarkable null (matching this track's own established precedent for several recent closed families) will not be replicated reflexively.
