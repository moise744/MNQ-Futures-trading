"""Post-fill markout computation (RESEARCH_RULES.md 0.7.1, Phase 3's execution-
quality tooling, Phase 5 Step 8).

> "Adverse selection measured as post-fill markouts at multiple
> horizons -- the single most diagnostic number for any passive
> strategy." (0.7.1)

A markout answers: after a resting order gets filled, does the market
move in the filled side's favor (good outcome for the passive side) or
against it (adverse selection -- the fill happened because someone
better-informed wanted the other side)? Measured against mid-price at
several horizons after the fill, signed so **positive always means
favorable to whichever side got filled**.

Forward-only discipline (RESEARCH_RULES.md 0.13): a markout at horizon h is only
finalized once replay has actually advanced to fill_ts + h. Nothing here
inspects book state beyond the current replay position at the moment any
value is produced -- it waits, exactly as a live system observing the
market in real time would have to. This is a *post-hoc diagnostic*
computed after the fact on completed historical data, not a forward-
looking input to any decision -- the standard, non-leaky construction
for this kind of analysis.
"""
from __future__ import annotations

import statistics
from dataclasses import dataclass, field

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalEvent, CanonicalSide

# Horizons chosen to span from just past the noise floor (Phase 1's
# "signature plot" concern -- very short horizons are contaminated by
# microstructure noise, per the hypothesis register's own methodology
# section) up to a duration where slower mechanisms' markouts should have
# largely played out. Not yet tuned against a measured noise floor
# (that requires the signature-plot analysis called for in the hypothesis
# register, Q43) -- these are reasonable starting points, not a finding.
DEFAULT_HORIZONS_NS: dict[str, int] = {
    "100ms": 100_000_000,
    "500ms": 500_000_000,
    "1s": 1_000_000_000,
    "5s": 5_000_000_000,
    "30s": 30_000_000_000,
}


@dataclass
class PendingMarkout:
    fill_ts: int
    fill_price: float
    side: CanonicalSide  # the side of the order that got filled
    instrument_id: int
    results: dict[str, float | None] = field(default_factory=dict)

    def is_resolved(self, horizons: dict[str, int]) -> bool:
        return all(self.results.get(label) is not None for label in horizons)


def mean_by_horizon(
    pool: list[PendingMarkout], horizons: dict[str, int], last_n: int | None = None
) -> dict[str, float | None]:
    """Mean resolved markout per horizon over a pool of completed
    `PendingMarkout`s (most recent `last_n` if given, else all). Shared by
    every regime/response tool that reports a markout-shaped curve
    (`engine.features.regime.PriceResponseEstimator`,
    `engine.features.flow_persistence.BurstConditionedResponse`), so the
    "average per horizon" computation is written once (RESEARCH_RULES.md 0.13)."""
    sample = pool[-last_n:] if last_n else pool
    out: dict[str, float | None] = {}
    for label in horizons:
        values = [pm.results[label] for pm in sample if pm.results.get(label) is not None]
        out[label] = statistics.mean(values) if values else None
    return out


def count_by_horizon(pool: list[PendingMarkout], horizons: dict[str, int], last_n: int | None = None) -> dict[str, int]:
    """Companion to `mean_by_horizon`: how many observations actually
    *resolved* at each horizon. Longer horizons are right-censored by
    replay length -- an observation near the end of a bounded replay
    window may never reach a 30s horizon before the sample cuts off, so
    its count can be much smaller than the total number of fills tracked.
    Reporting this alongside any mean is required to judge whether a
    longer-horizon number is trustworthy or noise-dominated (RESEARCH_RULES.md's
    effective-sample-size discipline)."""
    sample = pool[-last_n:] if last_n else pool
    return {label: sum(1 for pm in sample if pm.results.get(label) is not None) for label in horizons}


class MarkoutTracker:
    """Feed it real fills (`record_fill`) and every canonical event as
    replay proceeds (`on_event`, called *after* the event's mutations
    have been applied to `book_builder`); read `self.completed` for
    finished results.

    `max_lookahead_ns` bounds how long an unresolved markout (e.g. one
    stuck because the book briefly has no two-sided market) is kept
    pending before being given up on -- without this, a single
    never-resolving entry would leak memory over a full day's replay.
    """

    def __init__(
        self,
        horizons_ns: dict[str, int] | None = None,
        max_lookahead_ns: int | None = None,
    ) -> None:
        self.horizons_ns = dict(horizons_ns) if horizons_ns is not None else dict(DEFAULT_HORIZONS_NS)
        self.max_lookahead_ns = (
            max_lookahead_ns if max_lookahead_ns is not None else max(self.horizons_ns.values()) * 2
        )
        self._pending: list[PendingMarkout] = []
        self.completed: list[PendingMarkout] = []

    def record_fill(self, *, ts_event: int, price: float, side: CanonicalSide, instrument_id: int) -> None:
        self._pending.append(
            PendingMarkout(fill_ts=ts_event, fill_price=price, side=side, instrument_id=instrument_id)
        )

    @staticmethod
    def _mid_price(book_builder: BookBuilder, instrument_id: int) -> float | None:
        book = book_builder.books.get(instrument_id)
        if book is None:
            return None
        bb, ba = book.best_bid(), book.best_ask()
        if bb is None or ba is None:
            return None
        return (bb + ba) / 2.0

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        now = event.ts_event
        still_pending: list[PendingMarkout] = []
        for pm in self._pending:
            mid = self._mid_price(book_builder, pm.instrument_id)
            for label, horizon in self.horizons_ns.items():
                if pm.results.get(label) is not None:
                    continue
                if now >= pm.fill_ts + horizon and mid is not None:
                    raw = mid - pm.fill_price
                    pm.results[label] = raw if pm.side == CanonicalSide.BID else -raw
            if pm.is_resolved(self.horizons_ns) or (now - pm.fill_ts) > self.max_lookahead_ns:
                self.completed.append(pm)
            else:
                still_pending.append(pm)
        self._pending = still_pending

    def flush(self) -> None:
        """Call at end of replay: whatever is still pending (unresolved or
        not) moves to `completed` as-is, so no fill silently vanishes."""
        self.completed.extend(self._pending)
        self._pending = []
