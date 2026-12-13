"""Baseline post-fill markout diagnostic (RESEARCH_RULES.md 0.7.1, Phase 3).

Treats every real FILL against the day's dominant (by that day's own
volume -- a purely descriptive label, not a trading rule, so same-day
volume is fine to use here unlike the real front-month *trading* rule in
`engine/instruments.py`) outright contract as if it were our own
hypothetical passive fill, and measures the post-fill markout at several
horizons. This produces the market-wide *baseline* every specific
mechanism's own markout must be compared against (Phase 5 Step 4:
"Compare against baseline: random periods... without the event") -- it
is intentionally mechanism-agnostic.

Uses the resting order's true price/side from `order_index` (captured via
`on_before_mutation`, immediately before the FILL is applied), not the
FILL record's own price field -- see `reports/PHASE2_BOOK_AND_QUEUE_
VALIDATION.md` for why that field can be unreliable (implied matching).
"""
from __future__ import annotations

import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.adapters.databento_pre import compute_trade_volume_by_instrument, instrument_id_to_raw_symbol, iter_canonical_events
from engine.book_builder import BookBuilder, Mutation
from engine.canonical import CanonicalAction
from engine.features.markout import MarkoutTracker

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"


def run(path: Path, max_events: int | None = None) -> None:
    raw_symbols = instrument_id_to_raw_symbol(path)
    volumes = compute_trade_volume_by_instrument(path)
    # dominant outright by that day's own volume -- descriptive label only
    outright_volumes = {
        iid: v for iid, v in volumes.items() if "-" not in raw_symbols.get(iid, "?")
    }
    dominant = max(outright_volumes, key=outright_volumes.get)
    print(f"{path.name}: dominant outright = {raw_symbols[dominant]} (instrument_id={dominant}, "
          f"volume={outright_volumes[dominant]:,})")

    builder = BookBuilder(strict=False)
    tracker = MarkoutTracker()

    def hook(b: BookBuilder, m: Mutation) -> None:
        if m.action == CanonicalAction.FILL and m.instrument_id == dominant:
            book = b.books.get(m.instrument_id)
            loc = book.order_index.get(m.order_id) if book else None
            if loc is not None:
                side, price = loc
                tracker.record_fill(ts_event=m.ts_event, price=price, side=side, instrument_id=m.instrument_id)

    n = 0
    for event in iter_canonical_events(path):
        builder.apply_event(event, on_before_mutation=hook)
        tracker.on_event(builder, event)
        n += 1
        if max_events is not None and n >= max_events:
            break
    tracker.flush()

    print(f"  events processed: {n}, fills tracked: {len(tracker.completed)}")
    for label in tracker.horizons_ns:
        values = [pm.results[label] for pm in tracker.completed if pm.results.get(label) is not None]
        if not values:
            print(f"  {label}: no resolved observations")
            continue
        mean = statistics.mean(values)
        median = statistics.median(values)
        stdev = statistics.stdev(values) if len(values) > 1 else 0.0
        positive_share = sum(1 for v in values if v > 0) / len(values)
        print(
            f"  {label}: n={len(values)} mean={mean:+.4f} median={median:+.4f} "
            f"stdev={stdev:.4f} share_favorable={positive_share:.1%}"
        )


def main():
    targets = [
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-01-02.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2020-03-13.dbn.zst",
        DATA_DIR / "glbx-mdp3-mnq-mbo-2026-01-02.dbn.zst",
    ]
    for path in targets:
        if not path.exists():
            print(f"SKIP (missing): {path}")
            continue
        run(path, max_events=500_000)
        print()


if __name__ == "__main__":
    main()
