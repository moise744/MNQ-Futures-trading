"""Phase 2 book-reconstruction and queue-tracking validation (RESEARCH_RULES.md
0.15, 0.7). Blocking per Phase 4 Q1: "Is the reconstructed order book
provably correct, and is queue-position tracking validated?"

No further Databento data may be purchased (0.20), so there is no
off-the-shelf independent MBP-10 product to diff against for this pass.
Instead this script runs two checks that are genuinely independent of
each other even though they share one source file, because they draw on
different record types produced by different parts of the exchange's own
reporting:

1. **FIFO queue-position check** (0.7's literal instruction: "place
   virtual orders, follow them through cancels and trades, confirm the
   position estimate matches what the message stream implies" -- applied
   here to every *real* resting order in the corpus rather than a
   synthetic one). CME futures use strict price-time priority, so at the
   instant any order is FILLed, our tracker must show it at queue
   position 0 (the front of its price level). A violation means either a
   book-building bug, or a genuine non-FIFO matching event (e.g. an
   implied fill from the calendar-spread matching engine that never
   passed through the outright's own resting-order queue).

2. **Trade-price/book-price cross-check.** Every TRADE record is paired
   in the same canonical event with the FILL(s) it caused. The TRADE
   record's price comes from the exchange's trade-print reporting; the
   resting order's own price comes from the ADD/MODIFY stream that built
   our book. These are two different record streams describing the same
   instant -- if our book is right, they must agree exactly.

Both checks are run in `strict=False` mode so a known-unresolved
integrity violation (see the 2020-03-13 finding in project memory) does
not abort the whole day's validation; the violation itself is one of the
things being measured.
"""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.book_builder import BookBuilder, Mutation
from engine.canonical import CanonicalAction
from engine.adapters.databento_pre import iter_canonical_events

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"


@dataclass
class DayValidation:
    file: str
    events_applied: int = 0
    mutations_applied: int = 0
    fills_checked: int = 0
    fifo_violations: int = 0
    fifo_violation_examples: list[dict] = field(default_factory=list)
    trades_paired_with_fill: int = 0
    trade_price_mismatches: int = 0
    trade_price_mismatch_examples: list[dict] = field(default_factory=list)
    integrity_violations: int = 0
    integrity_violation_examples: list[dict] = field(default_factory=list)


def validate_file(path: Path, max_events: int | None = None) -> DayValidation:
    result = DayValidation(file=str(path.name))
    builder = BookBuilder(strict=False)

    # per-instrument "last trade price seen in this event", reset at each
    # event boundary -- a TRADE mutation sets it, the paired FILL(s)
    # immediately after (same event) consume it for comparison.
    pending_trade_price: dict[int, float] = {}

    def on_before_mutation(b: BookBuilder, m: Mutation) -> None:
        if m.action == CanonicalAction.TRADE and m.price is not None:
            pending_trade_price[m.instrument_id] = m.price
        elif m.action == CanonicalAction.FILL:
            result.fills_checked += 1
            try:
                pos = b.queue_position(m.instrument_id, m.order_id)
                if pos != 0:
                    result.fifo_violations += 1
                    if len(result.fifo_violation_examples) < 10:
                        result.fifo_violation_examples.append(
                            {
                                "instrument_id": m.instrument_id,
                                "order_id": m.order_id,
                                "queue_position": pos,
                                "ts_event": m.ts_event,
                                "sequence": m.sequence,
                            }
                        )
            except KeyError:
                pass  # unknown order -- already counted as an integrity violation below

            expected_price = pending_trade_price.get(m.instrument_id)
            if expected_price is not None:
                book = b.books.get(m.instrument_id)
                loc = book.order_index.get(m.order_id) if book else None
                if loc is not None:
                    _, resting_price = loc
                    result.trades_paired_with_fill += 1
                    if abs(resting_price - expected_price) > 1e-9:
                        result.trade_price_mismatches += 1
                        if len(result.trade_price_mismatch_examples) < 10:
                            result.trade_price_mismatch_examples.append(
                                {
                                    "instrument_id": m.instrument_id,
                                    "order_id": m.order_id,
                                    "trade_price": expected_price,
                                    "resting_order_price": resting_price,
                                    "ts_event": m.ts_event,
                                }
                            )

    events = iter_canonical_events(path)
    n = 0
    for event in events:
        pending_trade_price.clear()  # a TRADE only pairs with FILLs in its OWN event
        builder.apply_event(event, on_before_mutation=on_before_mutation)
        n += 1
        if max_events is not None and n >= max_events:
            break

    result.events_applied = builder.stats.events_applied
    result.mutations_applied = builder.stats.mutations_applied
    result.integrity_violations = len(builder.stats.integrity_violations)
    for v in builder.stats.integrity_violations[:10]:
        result.integrity_violation_examples.append(
            {
                "action": v.mutation.action.value,
                "order_id": v.mutation.order_id,
                "instrument_id": v.mutation.instrument_id,
                "error": v.error,
            }
        )
    return result


def main():
    max_events = 500_000
    targets = [
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",  # calm day
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",  # stress / flagged day
        DATA_DIR / "glbx-mdp3-mnq-mbo-2026-01-02.dbn.zst",  # recent-regime day
    ]

    results = []
    for path in targets:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        print(f"Validating {path.name} (up to {max_events} events)...")
        r = validate_file(path, max_events=max_events)
        results.append(r)
        fifo_rate = r.fifo_violations / max(r.fills_checked, 1)
        price_rate = r.trade_price_mismatches / max(r.trades_paired_with_fill, 1)
        integrity_rate = r.integrity_violations / max(r.mutations_applied, 1)
        print(
            f"  events={r.events_applied} mutations={r.mutations_applied} "
            f"fills_checked={r.fills_checked} fifo_violation_rate={fifo_rate:.4%} "
            f"trade_price_mismatch_rate={price_rate:.4%} "
            f"integrity_violation_rate={integrity_rate:.4%}"
        )

    REPORTS_DIR.mkdir(exist_ok=True)
    with open(REPORTS_DIR / "book_validation_results.json", "w", encoding="utf-8") as f:
        json.dump([r.__dict__ for r in results], f, indent=2)
    print("\nWrote reports/book_validation_results.json")


if __name__ == "__main__":
    main()
