# Evidence-Gathering: Kevin Davey's Entry #34 "Breakdown Dead Ahead" — A Self-Caught Sign Bug, Then a Decisive Rejection

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf`, Entry #34, extracted verbatim (p.131). TradeStation code:
`momen=10; mult=2; myrange=truerange; If close>close[momen] then sellshort next bar at close-
mult*average(myrange,3) stop; If close<close[momen] then buy next bar at close+mult*average(myrange,3) stop.`

## Construction

A resting STOP-order fade (not a market-order fade like every other candidate this session): if momentum
(close vs. close 10 bars ago) is positive, place a sell-stop `mult × 3-bar-average-true-range` BELOW the
current close, betting on a confirmed momentum breakdown; mirror for negative momentum. Genuinely distinct
from every already-tested fade this session (Where You At's immediate market-order fade, Percent Ranker's
percentile-threshold continuation) — this requires price to move meaningfully AGAINST the prevailing momentum
before it even triggers.

## A self-caught bug, disclosed before trusting the first result

The first working version produced an unbelievably clean result — n=3,970, mean=+15.36pt, win rate **98.8%**,
p=0.0000. This extreme cleanliness was itself the red flag (matching this session's own established "verify
before trusting an unusually clean number" discipline). Diagnosed immediately: the stop/target level formulas
had their signs **exactly swapped** — `stop_price` was placed on the FAVORABLE side of entry and
`target_price` on the ADVERSE side, meaning every position's own "stop" check (`bar_low <= stop_price` for a
long) was satisfied almost trivially on the very next bar, exiting at a fictitious favorable price without
price genuinely needing to move there — a pure artifact, not an edge. Fixed (`stop_price = entry_price -
direction*dist`, `target_price = entry_price + direction*dist`) before drawing any conclusion.

## Corrected result

`scripts/breakdown_dead_ahead_evidence_gathering.py`, self-tested. Dev block 2020-2023: n=3,790 genuinely
sequential trades, mean=**-0.79pt**, **p=0.0074** — decisively WRONG-signed (the corrected, realistic exit
mix — 1,921 stop / 1,747 target — confirms the stop/target logic is now sane), win rate 47.6%. All 4 dev
years lean the same wrong direction, 2023 individually significant (p=0.0001).

## Interpretation

A genuine, decisive rejection of the confirmed-momentum-breakdown fade construction on MNQ's 1-minute data —
requiring price to move against momentum by a meaningful ATR-scaled distance before entering does not produce
a real edge here; if anything the opposite (continuation) direction shows a small, statistically real lean.
Per RESEARCH_RULES.md 0.7, not flipped into a same-round continuation test — that would require its own fresh,
independently pre-registered hypothesis.

## Disposition

Closed, decisively. **MNQ variant budget unaffected: 191 of 205 used, 14 remaining.**
