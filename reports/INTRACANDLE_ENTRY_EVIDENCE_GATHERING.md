# Evidence-Gathering: Intra-Candle (Pre-Close) Entry Timing — MBO-Based Direct Test

**Not a pre-registered hypothesis test.** Directly prompted by the owner's own re-read of the `video_transcripts/` catalog (WSGTA), which describes entering "inside the candle while forming" rather than waiting for close confirmation — RESEARCH_RULES.md §0.18's explicitly flagged, sanctioned research question. Uses the project's owned 2020 MBO trade tape (the only data type that can see intrabar sequence — 1-minute OHLCV cannot, RESEARCH_RULES.md §0.4) across the same 20 regime-diverse 2020 days already established for Tension #1 (`scripts/tension1_bar_construction_test.py`), reused deliberately rather than hand-picked fresh, to avoid introducing a new selection decision.

## Method

For each 1-minute bar (>=6 trades), the trade at the bar's temporal midpoint (by trade count, an un-tuned median split) gives `mid_price`; `dir_mid = sign(mid_price - open)` is what an intrabar trader could see and act on *before* the bar closes. `dir_close = sign(close - open)` is what a close-confirmed trader (every already-tested hypothesis in this project, incl. Hypothesis O) waits for. Both a CLOSE strategy (enters at bar_close, betting `dir_close`) and an INTRABAR strategy (enters at mid_price, betting `dir_mid`) are evaluated against the same forward 1/3/5-minute closes from the audited continuous OHLCV corpus.

**Total usable bars: 25918** across 20 days (4 regimes: calm-Jan, COVID-crash-March, recovery-April, calm-September 2020).

## False-start rate: 19.0%

This is the direct, honest cost of entering early: the fraction of bars where the direction visible at the midpoint **disagrees** with the bar's own eventual close direction — a trade the INTRABAR strategy takes that a CLOSE-confirmed strategy would never take in that (wrong) direction at all.

## Forward P&L comparison (points, MNQ)

| Horizon | CLOSE mean P&L | INTRABAR mean P&L (all) | INTRABAR mean P&L (no false start) | CLOSE win rate | INTRABAR win rate (all) |
|---|---|---|---|---|---|
| 1m | -0.01 (p=0.836) | -0.32 (p=0.000) | +0.70 | 48.1% | 46.7% |
| 3m | +0.07 (p=0.421) | -0.26 (p=0.008) | +0.81 | 48.6% | 47.6% |
| 5m | +0.07 (p=0.551) | -0.20 (p=0.085) | +0.84 | 48.9% | 48.0% |

## Interpretation

At the 1-minute horizon, INTRABAR's raw mean P&L including false starts (-0.32pts) vs CLOSE's (-0.01pts): a difference of -0.31pts. INTRABAR does NOT outperform CLOSE once false starts are included -- the early-entry timing advantage is offset or reversed by the cost of entering bars that go on to reverse before close.

Restricted to bars where the midpoint direction agreed with the eventual close direction (no false start), INTRABAR's mean P&L (+0.70pts) isolates the pure timing benefit of entering earlier, with the false-start risk removed by construction (look-ahead: this subset is only knowable in hindsight, so this number is a ceiling on the timing benefit, not a tradeable rule by itself) -- compare to CLOSE's -0.01pts.

## Disposition

**Discovery-phase evidence-gathering, not a pre-registered trial.** No variant-budget cost. If this shows a genuine, false-start-adjusted timing edge, the next step (per RESEARCH_RULES.md §0.7) is to pre-register a specific, falsifiable INTRABAR entry rule (a real, executable trigger condition -- not the hindsight median-split used here to characterize the phenomenon) and test it as a formal Phase 5 hypothesis, reusing this same 20-day regime-diverse sample only as a Discovery input, never as the Validation-phase test set itself (RESEARCH_RULES.md §0.20 requires a hypothesis to be tested on data distinct from what motivated it wherever the corpus allows).