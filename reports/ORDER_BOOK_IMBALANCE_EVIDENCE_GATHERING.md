# Evidence-Gathering: Order-Book (Resting Depth) Imbalance — Free Screen, Null, Not Escalated

**Not a pre-registered hypothesis test. No variant-budget cost.** Investigated per the owner's own "identify
genuinely unexplored mechanisms" direction. Confirmed via full report search that resting order-book depth
imbalance (as opposed to trade-flow imbalance, already tested and closed as Hypothesis UUU) was never actually
tested on this project's own data — it was pre-screened out during the archived v14.0 MBO-microstructure cycle
on a citation alone (`reports/PHASE4_MIDCYCLE_STOCKTAKE.md` row 10: "Order-book imbalance | Already DOWNGRADED
pre-cycle | Lehalle's sub-tick finding not yet directly re-confirmed on this corpus this cycle"), never with a
real result on this corpus.

## Mechanism

(bid_depth − ask_depth) / (bid_depth + ask_depth) at the best bid/ask, reconstructed from real MBO order-book
data via this project's own existing `engine/book_builder.py`/`engine/canonical.py`/`engine/adapters/
databento_pre.py` stack (built for the archived v14.0 cycle, reused here per RESEARCH_RULES.md 0.11). Standard
short-horizon microstructure claim (Cont-Kukanov-Stoikov 2014): a depth imbalance reflects immediate
supply/demand pressure and price tends to move toward the thinner side.

## Construction and result

`scripts/order_book_imbalance_evidence_gathering.py`. Six 2020 dev-block days spread across the year
(2020-01-02, 03-13, 05-15, 07-15, 09-15, 11-16), RTH-only, OBI sampled on a 30-second calendar-time grid at
the dominant outright instrument's own top of book, forward return measured at 30s/1min/2min/5min horizons.
Boundary-checked on one day before the full run (778 RTH samples on 2020-01-02, matching the ~780 expected at
30s resolution over a 6.5-hour session; OBI range [-0.93, +0.93], mean ≈0 — sane).

**Result, pooled across all 6 days (n=2,353-2,362 depending on horizon)**:

| Horizon | n | r | p | mean fwd return |
|---|---|---|---|---|
| 30s | 2362 | -0.0168 | 0.4132 | +1.33pt |
| 1min | 2361 | -0.0117 | 0.5692 | +2.65pt |
| 2min | 2359 | -0.0012 | 0.9517 | +5.31pt |
| 5min | 2353 | -0.0092 | 0.6568 | +13.32pt |

**A clean, decisive null at every horizon** — essentially exactly zero correlation, not a near-miss, on a
reasonably well-powered pooled sample spanning ordinary days and the extreme 2020-03-13 COVID-crash session.

## Disclosed limitation

Several busier days hit the script's own `MAX_EVENTS=6,000,000` safety cap before their RTH session fully
completed (e.g. 2020-03-13 yielded 369 of an expected ~780 samples), so the pooled sample over-represents
earlier-session price action on high-volume days. Given the pooled correlation is this close to zero across
every horizon, this is not judged likely to be hiding a materially different result, but is disclosed rather
than glossed over.

## Disposition — closed at Discovery, owner-directed pivot away from MBO

A single further, more literature-faithful refinement (event/trade-time sampling rather than a fixed
calendar-time grid, directly motivated by the pre-existing "sub-tick" concern already on record before this
screen was run, not a post-hoc reaction to its null result) was drafted but **not run** — the owner explicitly
directed moving away from MBO data entirely and back to OHLCV-based research for this line of work. The draft
script was removed rather than left as unused, unrun code. **OBI is closed at Discovery, no variant-budget
trial spent, and MBO is deprioritized as a data source for further MNQ directional-mechanism hunting per the
owner's own explicit direction — not because the underlying idea is disproven at every possible resolution,
but because the free screen's own result gave no reason to invest further MBO-processing effort, and the
owner's stated preference is to concentrate on the already-owned, faster-to-iterate OHLCV corpus instead.**

## MNQ variant budget

Unaffected. **189 of 205 used, 16 remaining.**
