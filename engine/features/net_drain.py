"""Hypothesis register idea #15 (best-level net order flow, the
large-tick adverse-selection / imminent-tick-step signal), Group A:
*"on a tick-locked book the spread can't widen to signal adverse
selection, so the signal is the best-queue draining without refill,
ending in a discrete tick step."*

Pre-registration: reports/PHASE5_H15_NET_DRAIN_PREREGISTRATION.md
(written before any of this module's output was inspected).

Distinct from every other Phase 5 tool built this cycle: those all
characterize forward price response *after* a promotion (or other
detected event). This one asks whether the best queue's own trailing
net order flow, measured *before* a promotion, looks different from a
typical moment -- the one leading-indicator candidate tested so far.

Reused, not reinvented: the identical best-price-change ("promotion")
detection pattern already used and tested in
engine/features/queue_promotion.py and
engine/features/iceberg_absorption.py -- an episode is the tenure of
one exact (side, price) as best price. Net drain here is a pure
point-in-time book-state read (`InstrumentBook.total_size`), not a
fill/cancel attribution -- no order_index lookups needed, simpler than
every other tool built this cycle.
"""
from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide


@dataclass
class DrainObservation:
    ts_event: int
    side: CanonicalSide
    price: float
    drain: float  # total_size_now - total_size_~1_window_ago; negative = depleting


@dataclass
class _EpisodeState:
    price: float
    episode_start_ts: int
    snapshots: deque = field(default_factory=deque)  # (ts, total_size), oldest first


class NetDrainTracker:
    """Feed it via `book_builder.apply_event(event)` first (no
    on_before_mutation hook needed -- this tracker only reads
    post-application book state), then `tracker.on_event(book_builder,
    event)`. Read `.cases` and `.controls` after replay for the raw
    observation lists.
    """

    def __init__(
        self,
        instrument_id: int,
        drain_window_ns: int,
        control_sample_every_n: int = 20,
    ) -> None:
        self.instrument_id = instrument_id
        self.drain_window_ns = drain_window_ns
        self.control_sample_every_n = control_sample_every_n
        self._episodes: dict[str, _EpisodeState] = {}  # "BID"/"ASK" -> current episode
        self._warm_event_count: dict[str, int] = {"BID": 0, "ASK": 0}
        self.cases: list[DrainObservation] = []
        self.controls: list[DrainObservation] = []

    def _is_warm(self, ep: _EpisodeState, now: int) -> bool:
        return (now - ep.episode_start_ts) >= self.drain_window_ns

    def _current_drain(self, ep: _EpisodeState, now: int) -> float | None:
        if not self._is_warm(ep, now):
            return None
        cutoff = now - self.drain_window_ns
        while len(ep.snapshots) > 1 and ep.snapshots[0][0] < cutoff:
            ep.snapshots.popleft()
        if not ep.snapshots:
            return None
        oldest_ts, oldest_size = ep.snapshots[0]
        _, newest_size = ep.snapshots[-1]
        return float(newest_size - oldest_size)

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        now = event.ts_event
        if any(
            m.action == CanonicalAction.CLEAR and m.instrument_id == self.instrument_id
            for m in event.mutations
        ):
            # RESEARCH_RULES.md 0.15: CLEAR is an unconditional book reset -- abandon
            # in-flight episodes, same reasoning as every other tool this
            # cycle (no spurious promotion/episode-break across a rebuild).
            self._episodes.clear()

        book = book_builder.books.get(self.instrument_id)
        if book is None:
            return

        for label, side_enum, best_fn, levels in (
            ("BID", CanonicalSide.BID, book.best_bid, book.bids),
            ("ASK", CanonicalSide.ASK, book.best_ask, book.asks),
        ):
            current = best_fn()
            ep = self._episodes.get(label)

            if current is not None and (ep is None or current != ep.price):
                # promotion (or first-ever best price for this side): the
                # OUTGOING episode, if warm, contributes one CASE observation
                # using its drain measured just before this break -- pure
                # history, no forward dependency.
                if ep is not None:
                    drain = self._current_drain(ep, now)
                    if drain is not None:
                        self.cases.append(
                            DrainObservation(ts_event=now, side=side_enum, price=ep.price, drain=drain)
                        )
                level = levels.get(current)
                initial_size = level.total_size if level is not None else 0
                ep = _EpisodeState(price=current, episode_start_ts=now, snapshots=deque([(now, initial_size)]))
                self._episodes[label] = ep
            elif current is not None and ep is not None:
                level = levels.get(current)
                total_size = level.total_size if level is not None else 0
                ep.snapshots.append((now, total_size))

            if ep is not None and current is not None:
                if self._is_warm(ep, now):
                    self._warm_event_count[label] += 1
                    if self._warm_event_count[label] % self.control_sample_every_n == 0:
                        drain = self._current_drain(ep, now)
                        if drain is not None:
                            self.controls.append(
                                DrainObservation(ts_event=now, side=side_enum, price=ep.price, drain=drain)
                            )

    @property
    def n_cases(self) -> int:
        return len(self.cases)

    @property
    def n_controls(self) -> int:
        return len(self.controls)
