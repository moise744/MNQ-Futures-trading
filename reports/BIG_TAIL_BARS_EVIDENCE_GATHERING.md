# Evidence-Gathering: Kevin Davey's Entry #36 "Big Tail Bars" — Genuinely Underpowered at 1-Minute Resolution

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf` (Kevin J. Davey), Entry #36, extracted verbatim from the book's own
TradeStation code (p.138). Genuinely distinct from the already-closed Hypothesis YYY (a single bar's own
dominant wick, decisively wrong-signed) — this counts BullBarTail/BearBarTail occurrences (a specific
candle-plus-wick-plus-new-extreme pattern) over a rolling `Period=10` window, requiring the count to exceed
`thresh=5`, both the book's own default parameters.

## Result

`scripts/big_tail_bars_evidence_gathering.py`, self-tested. Dev block 2020-2023: **n=20 trades** — requiring
6+ of the last 10 bars to satisfy a specific tail-bar pattern is essentially never met on MNQ's own 1-minute
data. Mean=-1.09pt, p=0.55 — with a sample this thin, no statistical conclusion can honestly be drawn either
way, matching the same genuinely-underpowered category already documented for the archived Hypothesis H4
(iceberg absorption).

## Interpretation

The book's own default parameters (`Period=10`, `thresh=5`) were most plausibly calibrated by the author for
DAILY bars in his own strategy-development context, not 1-minute intraday data — a threshold requiring over
half of a 10-observation window to satisfy a directionally-persistent multi-condition pattern is inherently
much rarer at 1-minute noise levels than at daily resolution. This is a genuine parameter-timeframe mismatch
(RESEARCH_RULES.md 0.12's non-transfer principle, applied within the SAME instrument across timeframes, not just
across instruments) rather than a clean disconfirmation of the underlying idea. A resampled (5-minute or
hourly) re-test, closer to the book's own likely original design horizon, is a legitimate, distinct future
candidate — not pursued here given the modest a priori promise of this specific construction.

## Disposition

Genuinely underpowered, not escalated, not treated as either confirming or falsifying. **MNQ variant budget
unaffected: 190 of 205 used, 15 remaining.**
