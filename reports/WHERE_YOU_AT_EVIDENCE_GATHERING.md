# Evidence-Gathering: Kevin Davey's Entry #18 "Where You At?" — Decisive, Large-Sample Rejection

**Not a pre-registered hypothesis test. No variant-budget cost.** Sourced from `books/entry-and-exit-
confessions-of-a-champion-trader-...pdf`, Entry #18, extracted verbatim (p.74). The author's own explicit,
above-average-confidence endorsement: *"It works well in stocks and stock indices, because it basically is a
mean reverting type entry (buy weakness, sell strength)."* `thresh=0.5`, a normalized close-position within a
2-bar high/low range: fade toward the midpoint whenever the close sits in the upper or lower half.

## Result

`scripts/where_you_at_evidence_gathering.py`, self-tested. Dev block 2020-2023: **n=127,151 trades — the
largest sample this entire session has produced**, by a wide margin. Mean=**-0.41pt**, **p=0.0000**, win rate
38.4% (well below even the 50% a coin flip at 1:1 R:R would need) — decisively, consistently WRONG-signed
across both directions and every one of the four dev years individually (p=0.0000 throughout).

## Interpretation

This is one of the most decisive, best-powered rejections this project has produced for any construction, on
either track. The author's own explicit claim that this mean-reversion logic transfers well to stocks/stock
indices does not hold on MNQ's own 1-minute data — the extreme, uniform consistency (every year, both
directions) suggests this is a genuine structural mismatch, not sampling noise. Not flipped to test the
opposite (continuation) interpretation in this same round — that would functionally retread already-closed
momentum/continuation ground (rocket/dumpster-fire, Entry #37's own momentum direction), not a fresh,
independently-motivated question.

## Disposition

Closed, decisively. **MNQ variant budget unaffected: 190 of 205 used, 15 remaining.**
