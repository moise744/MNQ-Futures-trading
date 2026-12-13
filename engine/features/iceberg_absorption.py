"""Hypothesis register idea #4 (iceberg / refreshing-wall absorption),
Group E (structural-ish): *"a level that keeps absorbing far more
volume than its displayed size (hidden/iceberg liquidity)... levels
absorbing >> displayed size behave as durable support/resistance."*
Operationalize: *"executed volume / displayed size at a level; test
durability conditional on the ratio."*

Pre-registration: reports/PHASE5_H4_ICEBERG_ABSORPTION_PREREGISTRATION.md
(written before any of this module's output was inspected).

Why this is not another QueuePromotionClassifier extension: every prior
test this cycle classifies a promotion over a *fixed, short* window
(2s) after it happens. Iceberg detection needs to watch a price level
for its entire tenure as best price -- potentially far longer than 2s,
through repeated partial depletions and refreshes. This module tracks
an **episode**: the full tenure of one exact (side, price) as best
price, from the moment it becomes best until the moment a different
price becomes best (a "promotion", using the identical best-price-
change detection already used and tested in
engine/features/queue_promotion.py).

Reused, not reinvented: the on_before_mutation/on_event two-hook
pattern; order_index-based true-resting-location attribution for FILLs
(a FILL's own `price` field is unreliable under implied matching, per
reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md); CLEAR-triggered reset;
MarkoutTracker-based forward response with the existing
continuation(positive)/reversion(negative) sign convention.

Identification caveat (stated in the pre-registration, repeated here
for anyone reading only the code): public MBO cannot distinguish a
true hidden iceberg order from many independent participants naturally
re-quoting the same popular level. This module measures the aggregate
"absorbed far more than ever displayed" footprint, not the underlying
cause.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.markout import MarkoutTracker

EpisodeClassification = str  # "iceberg" | "non_iceberg" | "excluded_low_volume"


@dataclass
class LevelEpisode:
    side: CanonicalSide
    price: float
    episode_start_ts: int
    max_displayed_size: int
    cumulative_fill_volume: int = 0


@dataclass
class CompletedEpisode:
    side: CanonicalSide
    price: float
    episode_start_ts: int
    ended_at_ts: int
    duration_ns: int
    max_displayed_size: int
    cumulative_fill_volume: int
    ratio: float
    classification: EpisodeClassification
    successor_price: float
    successor_direction: CanonicalSide


class IcebergAbsorptionDetector:
    """Feed it via the same two-hook pattern as the other Phase 5 tools:
    `book_builder.apply_event(event, on_before_mutation=detector.
    on_before_mutation)`, then `detector.on_event(book_builder, event)`
    afterward.
    """

    def __init__(
        self,
        instrument_id: int,
        ratio_threshold: float,
        min_cumulative_fill: int,
        response_horizons_ns: dict[str, int] | None = None,
    ) -> None:
        self.instrument_id = instrument_id
        self.ratio_threshold = ratio_threshold
        self.min_cumulative_fill = min_cumulative_fill
        self._episodes: dict[str, LevelEpisode] = {}  # "BID"/"ASK" -> current episode on that side
        self.completed_episodes: list[CompletedEpisode] = []
        self.n_excluded_low_volume = 0
        self.iceberg = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.non_iceberg = MarkoutTracker(horizons_ns=response_horizons_ns)

    def on_before_mutation(self, book_builder: BookBuilder, mutation: Mutation) -> None:
        if mutation.instrument_id != self.instrument_id:
            return
        if mutation.action != CanonicalAction.FILL:
            return
        book = book_builder.books.get(self.instrument_id)
        if book is None:
            return
        loc = book.order_index.get(mutation.order_id)
        if loc is None:
            return
        side, price = loc
        label = "BID" if side == CanonicalSide.BID else "ASK"
        ep = self._episodes.get(label)
        if ep is not None and ep.price == price:
            ep.cumulative_fill_volume += mutation.size or 0

    def _finalize(self, label: str, ep: LevelEpisode, ended_at_ts: int, successor_price: float) -> None:
        successor_direction = CanonicalSide.BID if successor_price > ep.price else CanonicalSide.ASK
        ratio = ep.cumulative_fill_volume / max(ep.max_displayed_size, 1)
        if ep.cumulative_fill_volume < self.min_cumulative_fill:
            classification = "excluded_low_volume"
            self.n_excluded_low_volume += 1
        elif ratio >= self.ratio_threshold:
            classification = "iceberg"
        else:
            classification = "non_iceberg"

        self.completed_episodes.append(
            CompletedEpisode(
                side=ep.side,
                price=ep.price,
                episode_start_ts=ep.episode_start_ts,
                ended_at_ts=ended_at_ts,
                duration_ns=ended_at_ts - ep.episode_start_ts,
                max_displayed_size=ep.max_displayed_size,
                cumulative_fill_volume=ep.cumulative_fill_volume,
                ratio=ratio,
                classification=classification,
                successor_price=successor_price,
                successor_direction=successor_direction,
            )
        )
        if classification == "iceberg":
            self.iceberg.record_fill(
                ts_event=ended_at_ts, price=successor_price, side=successor_direction, instrument_id=self.instrument_id
            )
        elif classification == "non_iceberg":
            self.non_iceberg.record_fill(
                ts_event=ended_at_ts, price=successor_price, side=successor_direction, instrument_id=self.instrument_id
            )

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        now = event.ts_event
        if any(
            m.action == CanonicalAction.CLEAR and m.instrument_id == self.instrument_id
            for m in event.mutations
        ):
            # RESEARCH_RULES.md 0.15: CLEAR is an unconditional book reset. In-flight
            # episodes are abandoned, not finalized -- there is no real
            # "successor promotion" across a book rebuild, so emitting one
            # here would be exactly the spurious-promotion bug already fixed
            # in engine/features/queue_promotion.py for the same reason.
            self._episodes.clear()

        book = book_builder.books.get(self.instrument_id)
        if book is not None:
            for label, side_enum, best_fn, levels in (
                ("BID", CanonicalSide.BID, book.best_bid, book.bids),
                ("ASK", CanonicalSide.ASK, book.best_ask, book.asks),
            ):
                current = best_fn()
                ep = self._episodes.get(label)
                if ep is not None:
                    level = levels.get(ep.price)
                    if level is not None:
                        ep.max_displayed_size = max(ep.max_displayed_size, level.total_size)
                if current is not None and (ep is None or current != ep.price):
                    if ep is not None:
                        self._finalize(label, ep, ended_at_ts=now, successor_price=current)
                    level = levels.get(current)
                    initial_size = level.total_size if level is not None else 0
                    self._episodes[label] = LevelEpisode(
                        side=side_enum,
                        price=current,
                        episode_start_ts=now,
                        max_displayed_size=initial_size,
                    )

        self.iceberg.on_event(book_builder, event)
        self.non_iceberg.on_event(book_builder, event)

    def flush(self) -> None:
        self.iceberg.flush()
        self.non_iceberg.flush()

    @property
    def n_iceberg(self) -> int:
        return sum(1 for ep in self.completed_episodes if ep.classification == "iceberg")

    @property
    def n_non_iceberg(self) -> int:
        return sum(1 for ep in self.completed_episodes if ep.classification == "non_iceberg")
