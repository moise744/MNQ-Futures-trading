# Evidence-Gathering: Kevin Davey's Entry #41 "Filtered Entry" (Daily, Volatility-Contraction Breakout) — Ambiguous, Likely Drift-Confounded

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf`, Entry #41, extracted verbatim (p.156). Tested at DAILY resolution
(the source's own `highd`/`lowd` functions are explicitly daily-scale) — a legitimate, disclosed different
mechanism timeframe from this session's mostly-intraday work.

## Construction

`barsback=25`. Filter: yesterday's daily range < the day-before-yesterday's daily range (a volatility-
contraction precondition — the opposite filter direction from this same book's own Entry #8, an already-
logged unresolved internal tension, candidate #140). If the filter holds and today's close equals the highest
(lowest) close of the last 25 days, go long (short) at the next day's open. No exit is specified by the
source (its own modular Entry/Exit design) — tested as a raw 5-trading-day forward return.

## Result

`scripts/filtered_entry_evidence_gathering.py`, self-tested. Dev block 2020-2023 (daily, n=148 qualifying
signals): pooled aligned mean=+34.28pt, p=0.2375 — not significant. **A striking directional asymmetry**:
long signals (close at a 25-day high) show +74.49pt/62.9% win rate (n=105); short signals (close at a 25-day
low) show **-63.92pt/41.9% win rate** (n=43) — the opposite sign from the long side. This exact asymmetry
pattern (long-only breakout signals looking favorable, short signals unfavorable) matches MNQ's own already-
documented structural long-term upward drift over this sample period (the same pattern already seen in this
round's own Bounce fade-at-extreme test) far more plausibly than a genuine, symmetric volatility-contraction-
breakout edge. Only 2023 is individually significant (p=0.024), itself a strong up-year for Nasdaq, consistent
with drift contamination rather than the filter's own contribution.

## Disposition

Not escalated — a genuinely ambiguous result more likely explained by MNQ's own drift than by this specific
construction, and the pooled test is not significant regardless. A future, properly drift-adjusted or
detrended version is a legitimate distinct candidate, not built here. **MNQ variant budget unaffected: 190 of
205 used, 15 remaining.**
