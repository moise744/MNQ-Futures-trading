"""Hypothesis register idea #18 -- signed-flow persistence, "the
continuation engine": *"persistent one-sided participation is the
footprint of an ongoing metaorder; price continues while it persists
(follow) and reverts once it stops (fade)."*

Pre-registered test design and prediction:
`reports/PHASE5_H18_FLOW_PERSISTENCE_PREREGISTRATION.md` (written before
this module was run against real data).

This module answers the operationalized question directly: is the
forward price response *conditional on being inside a high-persistence
flow burst* more follow-like (flatter, less reverting) than the
*unconditional* response measured by `engine.features.regime.
PriceResponseEstimator` over the same data? Built by composing two
already-existing, already-tested pieces (`RollingSignedFlow` for burst
detection, `MarkoutTracker` for the forward-only response measurement)
rather than a new implementation, per RESEARCH_RULES.md 0.13.
"""
from __future__ import annotations

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide
from engine.features.markout import MarkoutTracker, mean_by_horizon
from engine.features.order_flow import RollingSignedFlow


class BurstConditionedResponse:
    """Records a forward price-response observation only for trades that
    occur while `RollingSignedFlow`'s rolling participation rate exceeds
    `participation_threshold` in absolute value (a "burst" of persistent
    one-sided flow), with a minimum trailing volume to avoid flagging on
    a near-empty window. The recorded side is the *burst's* direction
    (sign of the rolling participation rate), not necessarily that one
    trade's own aggressor sign, since the object of interest is "what
    happens to price while persistent flow is in progress," not any
    single trade in isolation.
    """

    def __init__(
        self,
        instrument_id: int,
        flow_window_ns: int,
        participation_threshold: float = 0.5,
        min_window_volume: int = 5,
        horizons_ns: dict[str, int] | None = None,
    ) -> None:
        self.instrument_id = instrument_id
        self.participation_threshold = participation_threshold
        self.min_window_volume = min_window_volume
        self._flow = RollingSignedFlow(instrument_id, flow_window_ns)
        self._tracker = MarkoutTracker(horizons_ns=horizons_ns)
        self.n_bursts_flagged = 0

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        snap = self._flow.on_event(event)
        if self._flow.is_warm and snap.total_volume >= self.min_window_volume and snap.participation_rate is not None:
            if abs(snap.participation_rate) >= self.participation_threshold:
                burst_side = CanonicalSide.BID if snap.participation_rate > 0 else CanonicalSide.ASK
                for m in event.mutations:
                    if m.action == CanonicalAction.TRADE and m.instrument_id == self.instrument_id and m.price is not None:
                        self._tracker.record_fill(
                            ts_event=m.ts_event, price=m.price, side=burst_side, instrument_id=m.instrument_id
                        )
                        self.n_bursts_flagged += 1
        self._tracker.on_event(book_builder, event)

    def flush(self) -> None:
        self._tracker.flush()

    def curve(self, last_n: int | None = None) -> dict[str, float | None]:
        return mean_by_horizon(self._tracker.completed, self._tracker.horizons_ns, last_n)

    @property
    def n_observations(self) -> int:
        return len(self._tracker.completed)


class AccelerationConditionedResponse:
    """Hypothesis register ideas #5/#16, combined
    (reports/PHASE5_H5_H16_CASCADE_ACCELERATION_PREREGISTRATION.md):
    *"a window where volume, signed imbalance, and price velocity all
    rise together into a thinning book... self-reinforcing (branching
    ratio -> 1)"* / *"detect F > mu with one-sided aggressor
    persistence."*

    Architecturally identical to `BurstConditionedResponse` above
    (idea #18, already tested) -- records a forward-response
    observation for every trade occurring while a qualifying condition
    holds -- but the qualifying condition is **acceleration relative to
    a longer baseline**, not plain single-window persistence: two
    `RollingSignedFlow` instances (short/long window) must both be warm,
    the short window's participation rate must exceed
    `short_threshold` in magnitude, AND exceed the long window's
    magnitude by at least `acceleration_margin` -- the specific
    ingredient idea #18's plain-persistence test did not capture.
    """

    def __init__(
        self,
        instrument_id: int,
        short_window_ns: int,
        long_window_ns: int,
        short_threshold: float = 0.5,
        acceleration_margin: float = 0.15,
        min_window_volume: int = 5,
        horizons_ns: dict[str, int] | None = None,
    ) -> None:
        self.instrument_id = instrument_id
        self.short_threshold = short_threshold
        self.acceleration_margin = acceleration_margin
        self.min_window_volume = min_window_volume
        self._short_flow = RollingSignedFlow(instrument_id, short_window_ns)
        self._long_flow = RollingSignedFlow(instrument_id, long_window_ns)
        self._tracker = MarkoutTracker(horizons_ns=horizons_ns)
        self.n_accelerating_flagged = 0

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        short_snap = self._short_flow.on_event(event)
        long_snap = self._long_flow.on_event(event)
        if (
            self._short_flow.is_warm
            and self._long_flow.is_warm
            and short_snap.total_volume >= self.min_window_volume
            and short_snap.participation_rate is not None
            and long_snap.participation_rate is not None
        ):
            sr, lr = short_snap.participation_rate, long_snap.participation_rate
            if abs(sr) >= self.short_threshold and (abs(sr) - abs(lr)) >= self.acceleration_margin:
                burst_side = CanonicalSide.BID if sr > 0 else CanonicalSide.ASK
                for m in event.mutations:
                    if m.action == CanonicalAction.TRADE and m.instrument_id == self.instrument_id and m.price is not None:
                        self._tracker.record_fill(
                            ts_event=m.ts_event, price=m.price, side=burst_side, instrument_id=m.instrument_id
                        )
                        self.n_accelerating_flagged += 1
        self._tracker.on_event(book_builder, event)

    def flush(self) -> None:
        self._tracker.flush()

    def curve(self, last_n: int | None = None) -> dict[str, float | None]:
        return mean_by_horizon(self._tracker.completed, self._tracker.horizons_ns, last_n)

    @property
    def n_observations(self) -> int:
        return len(self._tracker.completed)
