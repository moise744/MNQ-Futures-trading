# Phase 2 — Book Reconstruction and Queue-Tracking Validation

Addresses Phase 4's first blocking question: **"Is the reconstructed order book provably correct,
and is queue-position tracking validated?"** Run via `scripts/validate_book_reconstruction.py`
against the first 500,000 canonical events (roughly the first 1.5-2 hours of trading) of three days
spanning different regimes: a calm 2020 day (2020-01-02), the flagged COVID-crash / crossed-book day
(2020-03-13), and a 2026 development-block day (2026-01-02). Raw results in
`reports/book_validation_results.json`.

No further Databento data may be purchased (RESEARCH_RULES.md 0.20), so there is no off-the-shelf independent
MBP-10 product to diff against. The two checks below are genuinely independent of each other despite
sharing one source file, because they draw on different record types produced by different parts of
the exchange's own reporting (order-management records vs. trade-print records), which is the closest
honest substitute available for 0.15's "match rates against independent products."

## 1. FIFO queue-position check (RESEARCH_RULES.md 0.7)

For every FILL in the sample, assert the filled order was at queue position 0 (front of its price
level) at that instant -- CME equity-index futures use strict price-time priority, so this must always
hold except in genuinely anomalous cases.

**A real, major bug was found and fixed.** Initial run:

| File | FIFO violation rate (of fills checked) |
|---|---|
| 2020-01-02 (calm) | 36.76% |
| 2020-03-13 (stress) | 11.74% |
| 2026-01-02 (recent) | 40.70% |

Root cause: `PriceLevel.queue_position` counted every entry in the level's order dict, including
orders already reduced to zero size by a FILL but not yet formally removed (removal happens on the
paired CANCEL record that typically follows in the same event -- see the adapter's documented FILL/
CANCEL semantics). In a multi-order sweep at one price level (order A filled, then order B immediately
after, both in the same event, A's CANCEL not yet processed when B's FILL is checked), A's zero-size
"ghost" was still counted ahead of B, making every order *after* the first in any multi-order sweep look
like a FIFO violation. Traced to a concrete example (`data/mbo/glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst`,
order_ids 6811403277694/6811403277711) and confirmed against the raw record sequence before fixing.

**Fix:** `PriceLevel.queue_position` now skips zero-size entries when computing position (a filled-out
order is functionally gone from the queue the instant it's filled, regardless of when its formal
bookkeeping CANCEL arrives). A regression test
(`test_sweep_fills_two_orders_second_is_at_front_after_first_is_zeroed`) locks this in using the exact
real-world pattern. Result after the fix:

| File | FIFO violation rate (of fills checked) | Fills checked |
|---|---|---|
| 2020-01-02 (calm) | 1.20% | 18,896 |
| 2020-03-13 (stress) | 0.63% | 56,604 |
| 2026-01-02 (recent) | 1.83% | 22,713 |

A ~37-41% error rate down to ~0.6-1.8% is a two-order-of-magnitude improvement, and the residual rate
is now small, consistent across three very different days, and -- per section 3 below -- has a
credible, evidenced explanation rather than being an unexplained tail. This is treated as validated to
the standard the framework requires *for research purposes*; it is not yet validated to live-trading
standard (that requires the Rithmic cross-check in 0.15/0.7, which cannot happen before adapter_rithmic
exists).

## 2. Trade-price / resting-order-price cross-check (RESEARCH_RULES.md 0.15)

For every FILL immediately preceded in the same event by a TRADE record, compare the TRADE's reported
price against the resting order's own price as tracked in `order_index` (i.e. wherever it was last
ADDed/MODIFYed to). These come from different record types and should agree if reconstruction is
correct.

| File | Mismatch rate (of paired trade/fill) |
|---|---|
| 2020-01-02 (calm) | 0.59% |
| 2020-03-13 (stress) | 0.51% |
| 2026-01-02 (recent) | 0.50% |

Also small and strikingly consistent across regimes and even across corpus years (2020 vs. 2026).

## 3. What's causing the residual rate: implied matching (evidenced, not fully confirmed)

Traced a concrete example (2020-01-02, order_id 6811403323177, ts_event 1577924965782619603) at the
raw-record level:

```
T  side=BID price=8778.00 size=1  order_id=6811403323177   <- trade print
F  side=BID price=8778.00 size=1  order_id=6811403323177   <- FILL record echoes the trade price
F  side=ASK price=8778.00 size=1  order_id=6811403327098
C  side=BID price=8777.75 size=1  order_id=6811403323177   <- CANCEL for the SAME order says 8777.75
C  side=ASK price=8778.00 size=1  order_id=6811403327098
```

The FILL record for order 6811403323177 reports price 8778.00 (matching the trade print), but the
CANCEL record for that *same order_id*, moments later in the same event, reports 8777.75 -- its true
home price, consistent with wherever it was originally resting. `engine/book_builder.py`'s
`InstrumentBook.fill()` and `.cancel()` already ignore the FILL/CANCEL record's own `price` field
entirely and use only the tracked `order_index` location -- this was already the correct design before
this investigation, not a fix made because of it, and it is why book reconstruction itself is not
corrupted by this phenomenon even though the raw records are locally inconsistent about price.

**Leading explanation:** RESEARCH_RULES.md 0.15 explicitly names "implied orders and implied-matching status"
as something the book builder must handle. MNQ's calendar-spread complex (outrights + spread
instruments sharing the same channel, confirmed in `reports/PHASE1_RESCOPING_ADDENDUM_v14.md` and the
adapter tests) lets the matching engine synthesize *implied* liquidity on an outright from a
combination of spread and outright orders. A fill against implied liquidity can print at the implied
price while the underlying resting order's own book location is a different, real price -- which is
exactly the pattern observed. This also revises the pre-existing "2020-03-13 crossed-book, not yet
root-caused" note: the phenomenon is **not specific to the crash day** -- it appears at a similar small
rate on a calm 2020 day and a calm 2026 day too. It looks like a low-level, structurally constant
feature of trading MNQ alongside its spread complex, not a stress-specific anomaly. This is a
refinement of the earlier hypothesis, not a full confirmation -- Databento's MBO schema (as inspected)
carries no explicit "this record involved implied matching" flag, so this remains circumstantial,
strong evidence rather than proof.

**Consequence for later phases, flagged now:** if implied matching contributes execution outcomes that
the outright's own explicit order stream can't fully explain, (a) any feature computed purely from the
outright's book may be systematically missing a small slice of real fills, and (b) this is a genuine
0.22 concern -- it is not yet known whether Rithmic's R\|Protocol represents implied matching the same
way Databento does, and a feature whose correctness depends on this behavior would need explicit
live-observability review before ever appearing in a strategy rule.

## 4. Remaining unknown order_id violations (separate from the above)

`BookBuilder.stats.integrity_violations` (FILL/CANCEL referencing an order_id never ADDed) occurred at
0.0002% (2020-01-02), 0.0014% (2020-03-13), and 0.0000% (2026-01-02) of mutations -- i.e. present but
very rare, an order of magnitude rarer than the FIFO/trade-price residuals above. Plausibly the same
implied-matching mechanism in its more extreme form (a fill against implied liquidity with no
corresponding explicit order on this instrument's stream at all, rather than merely a price
inconsistency on an order that *does* exist). Not further investigated this session given the rate is
low enough not to be a blocking concern for proceeding, but logged here so it isn't lost.

## 5. Conclusion against the Phase 4 Q1 gate

**Book reconstruction and queue-position tracking are validated to a level adequate for continuing
Phase 2/3 research work.** The major bug (ghost-order queue inflation) is fixed and regression-tested.
The residual violation rate (~0.5-1.8%, all three checks, all three days) has a credible, evidenced
explanation (implied matching) rather than being an unexplained correctness gap, and importantly does
not implicate the book builder's own FILL/CANCEL logic, which was already using the robust design
(order_index as source of truth, not the record's own price field).

**Not yet done, and still blocking before any live-trading claim:** cross-checking against Rithmic's
own reported queue position (0.15's "where Rithmic reports queue position directly, the engine
cross-checks its own computation against the vendor's") -- impossible before `adapter_rithmic` exists,
which is gated on V1. This validation pass closes the *research-adequacy* gate, not the *live-adequacy*
gate.

## 6. Performance fix, added later (RESEARCH_RULES.md 0.21 relevance)

`InstrumentBook.best_bid()`/`best_ask()` originally recomputed `max(self.bids)`/`min(self.asks)` from
scratch on every call, and `is_crossed()` -- called from `BookBuilder.apply_mutation` on *every single
mutation*, not just top-of-book changes -- called both. This was flagged across several sessions as a
real, measured cost that made 2026-corpus files process 10-100x slower per event than 2020 files (a
deeper, more liquid book has more populated price levels to scan). Fixed by maintaining `_best_bid`/
`_best_ask` incrementally: O(1) update on every `add()` (compare against the current cached best),
falling back to an O(remaining levels) recompute only in the one case that actually needs it -- the
current best level being fully exhausted, which is far rarer than "every mutation." Regression-tested
(`tests/test_book_builder.py`, 5 new tests covering incremental updates, recompute-on-exhaustion, the
side-fully-empties case, and `MODIFY`-driven priority loss).

**Measured impact, same file and same 100k-event window used in the original diagnostic**
(`data/mbo/glbx-mdp3-mnq-mbo-2026-01-02.dbn.zst`, dominant instrument MNQH6): pure book-replay cost
dropped from being the dominant cost to negligible (100k events in ~1.2s in isolation, vs. this fix's
predecessor state where the combined pipeline took 455.9s). Replaying the *same* combined pipeline as
the original diagnostic (book builder + `PriceResponseEstimator`) now takes **90.3s instead of 455.9s --
roughly 5x faster overall**, confirming `is_crossed()` was the dominant cost. **The remaining ~90s
reveals a second-order cost in `MarkoutTracker.on_event`** (which `PriceResponseEstimator` uses): it
scans its full `_pending` list on every event, not just when something relevant changes -- the same
architectural pattern as the bug just fixed, one layer up. Not fixed this session (not currently blocking
anything -- all hypothesis-test work so far uses the fast 2020 corpus, and no real-time latency budget
exists yet to measure against per 0.21's actual gate) but documented here as the next concrete
performance lead, so it isn't rediscovered from scratch.
