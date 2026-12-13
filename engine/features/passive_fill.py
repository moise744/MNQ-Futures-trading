"""Idea #8 (queue-aware fill-quality) infrastructure, and idea #10
(order-book imbalance repurposed as a passive fill-quality input).

Pre-registration:
reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_PREREGISTRATION.md
(written before this module's output was inspected).

RESEARCH_RULES.md 0.7.1: *"queue evolution, with both optimistic and
pessimistic cancel-provenance bounds reported on every fill-dependent
result... missed fills, recorded with what would have happened,
producing a missed-opportunity distribution."* No test this cycle has
built this before -- see reports/PHASE4_MIDCYCLE_STOCKTAKE.md's
finding that no mechanism has reached Phase 5 Step 8 (passive-fill
realizability) yet, and that building this infrastructure now means it
is ready the moment one does.

Mechanism, operationalized:
1. **Simulated join**: a hypothetical passive order joins the back of
   the queue at every promotion (reusing the identical best-price-
   change detection used throughout this cycle -- one simulated order
   per side, superseded whenever the price changes again).
2. **Two cancel-provenance bounds**, defined causally (no look-ahead,
   no unobservable participant-identity heuristics -- MBO carries no
   account field): **optimistic** trusts both FILL and CANCEL of an
   ahead-of-us order as genuine queue progress; **pessimistic** trusts
   only FILL (a cancellation's contribution to real queue position is
   not assumed durable). Each bound is tracked and resolved
   independently.
3. **Resolution**: once all originally-ahead orders are consumed (per
   a given bound), the simulated order is "at the front" for that
   bound; the next FILL at that price resolves it as filled. If the
   level depletes (a promotion supersedes it) or `max_tracking_ns`
   elapses first, it resolves as missed -- RESEARCH_RULES.md 0.7.1's
   missed-opportunity case, given the same forward-response treatment
   as a real fill so the two can be compared directly.

Session 24, Phase 5 Step 8 for the post-touch-replenishment candidate
(reports/PHASE5_H1_POST_TOUCH_STEP8_PREREGISTRATION.md): the automatic
"join at every promotion" trigger above assumes the entry condition
*is* a promotion event. Some candidate mechanisms' entry condition is a
delayed confirmation unrelated to a price change (e.g. "the touched
level's post-touch order flow is confirmed cancellation-dominant 2s
after the touch" -- engine.features.thin_book_impact's `on_thick_pulled`
callback). `auto_join=False` disables the automatic per-promotion join
(byte-identical resolution/markout/bound logic otherwise) so an external
caller can trigger a join explicitly via `request_join()` at the exact
moment its own signal fires. Default `auto_join=True` leaves every
existing caller unaffected.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.markout import MarkoutTracker

Outcome = str  # "filled" | "missed_depleted" | "missed_timeout"


@dataclass
class SimulatedPassiveOrder:
    side: CanonicalSide
    price: float
    joined_at_ts: int
    join_imbalance: float  # same_side_size / (same_side_size + opposite_side_size) at join time
    remaining_optimistic: dict = field(default_factory=dict)  # order_id -> remaining size
    remaining_pessimistic: dict = field(default_factory=dict)
    reached_front_optimistic: bool = False
    reached_front_pessimistic: bool = False
    resolved_optimistic: bool = False
    resolved_pessimistic: bool = False
    fill_ts_optimistic: int | None = None
    fill_ts_pessimistic: int | None = None
    outcome_optimistic: Outcome | None = None
    outcome_pessimistic: Outcome | None = None
    added_to_completed: bool = False


class PassiveFillSimulator:
    """Feed it via the same two-hook pattern as every other Phase 5
    tool this cycle: `book_builder.apply_event(event,
    on_before_mutation=simulator.on_before_mutation)`, then
    `simulator.on_event(book_builder, event)` afterward.
    """

    def __init__(
        self,
        instrument_id: int,
        max_tracking_ns: int,
        response_horizons_ns: dict[str, int] | None = None,
        imbalance_favorable_threshold: float | None = None,
        imbalance_unfavorable_threshold: float | None = None,
        price_filter: "Callable[[float], bool] | None" = None,
        auto_join: bool = True,
    ) -> None:
        self.instrument_id = instrument_id
        self.max_tracking_ns = max_tracking_ns
        # Session 24 (reports/PHASE5_H1_POST_TOUCH_STEP8_PREREGISTRATION.md):
        # when False, disables the automatic per-promotion join below so an
        # external signal can trigger one instead, via request_join(). True
        # (default) is byte-identical to every existing caller.
        self.auto_join = auto_join
        # Phase 5 Step 8 (reports/PHASE5_H7_STEP8_PASSIVE_REALIZABILITY_
        # PREREGISTRATION.md): general-purpose, opt-in restriction on which
        # promotions actually trigger a simulated join -- e.g. only
        # round-number prices for idea #7's realizability test. None
        # (default) means every promotion joins, exactly as every existing
        # caller (idea #8/#10's own test) already relies on.
        self.price_filter = price_filter
        self._last_best: dict[str, float] = {}
        self._active: dict[str, SimulatedPassiveOrder] = {}
        self.filled_optimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.filled_pessimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.missed_optimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.missed_pessimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.completed: list[SimulatedPassiveOrder] = []
        # Idea #10 (reports/PHASE3_H8_H10_PASSIVE_FILL_SIMULATOR_
        # PREREGISTRATION.md): an orthogonal tag on the same resolved
        # observations, by join-time book imbalance, feeding dedicated
        # trackers so filled-only post-fill markout can be compared
        # between favorable/unfavorable imbalance without an impossible
        # post-hoc join (MarkoutTracker retains no back-reference to
        # which SimulatedPassiveOrder produced an entry). Opt-in only --
        # both thresholds None (default) leaves every existing caller
        # byte-identical.
        self.imbalance_favorable_threshold = imbalance_favorable_threshold
        self.imbalance_unfavorable_threshold = imbalance_unfavorable_threshold
        self._imbalance_tagging_enabled = (
            imbalance_favorable_threshold is not None and imbalance_unfavorable_threshold is not None
        )
        if self._imbalance_tagging_enabled:
            self.filled_favorable_optimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.filled_unfavorable_optimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.filled_favorable_pessimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.filled_unfavorable_pessimistic = MarkoutTracker(horizons_ns=response_horizons_ns)
        else:
            self.filled_favorable_optimistic = None
            self.filled_unfavorable_optimistic = None
            self.filled_favorable_pessimistic = None
            self.filled_unfavorable_pessimistic = None

    def _imbalance_tracker(self, active: "SimulatedPassiveOrder", bound: str) -> MarkoutTracker | None:
        if not self._imbalance_tagging_enabled:
            return None
        if active.join_imbalance >= self.imbalance_favorable_threshold:
            return self.filled_favorable_optimistic if bound == "optimistic" else self.filled_favorable_pessimistic
        if active.join_imbalance <= self.imbalance_unfavorable_threshold:
            return self.filled_unfavorable_optimistic if bound == "optimistic" else self.filled_unfavorable_pessimistic
        return None

    def on_before_mutation(self, book_builder: BookBuilder, mutation: Mutation) -> None:
        if mutation.instrument_id != self.instrument_id:
            return
        if mutation.action not in (CanonicalAction.FILL, CanonicalAction.CANCEL):
            return
        book = book_builder.books.get(self.instrument_id)
        if book is None:
            return
        loc = book.order_index.get(mutation.order_id)
        if loc is None:
            return
        side, price = loc
        label = "BID" if side == CanonicalSide.BID else "ASK"
        active = self._active.get(label)
        if active is None or active.price != price:
            return
        size = mutation.size or 0
        order_id = mutation.order_id

        # optimistic bound: both FILL and CANCEL of an ahead order count as queue progress
        if not active.resolved_optimistic:
            if order_id in active.remaining_optimistic:
                active.remaining_optimistic[order_id] -= size
                if active.remaining_optimistic[order_id] <= 0:
                    del active.remaining_optimistic[order_id]
                if not active.remaining_optimistic:
                    active.reached_front_optimistic = True
            elif mutation.action == CanonicalAction.FILL and active.reached_front_optimistic:
                active.resolved_optimistic = True
                active.fill_ts_optimistic = mutation.ts_event
                active.outcome_optimistic = "filled"
                self.filled_optimistic.record_fill(
                    ts_event=mutation.ts_event, price=active.price, side=active.side, instrument_id=self.instrument_id
                )
                tag_tracker = self._imbalance_tracker(active, "optimistic")
                if tag_tracker is not None:
                    tag_tracker.record_fill(
                        ts_event=mutation.ts_event, price=active.price, side=active.side, instrument_id=self.instrument_id
                    )
                self._maybe_complete(active)

        # pessimistic bound: only FILL of an ahead order counts as queue progress
        if not active.resolved_pessimistic and mutation.action == CanonicalAction.FILL:
            if order_id in active.remaining_pessimistic:
                active.remaining_pessimistic[order_id] -= size
                if active.remaining_pessimistic[order_id] <= 0:
                    del active.remaining_pessimistic[order_id]
                if not active.remaining_pessimistic:
                    active.reached_front_pessimistic = True
            elif active.reached_front_pessimistic:
                active.resolved_pessimistic = True
                active.fill_ts_pessimistic = mutation.ts_event
                active.outcome_pessimistic = "filled"
                self.filled_pessimistic.record_fill(
                    ts_event=mutation.ts_event, price=active.price, side=active.side, instrument_id=self.instrument_id
                )
                tag_tracker = self._imbalance_tracker(active, "pessimistic")
                if tag_tracker is not None:
                    tag_tracker.record_fill(
                        ts_event=mutation.ts_event, price=active.price, side=active.side, instrument_id=self.instrument_id
                    )
                self._maybe_complete(active)

    @staticmethod
    def _make_order(book, side_enum: CanonicalSide, price: float, now: int, levels, opp_levels) -> SimulatedPassiveOrder:
        level = levels.get(price)
        ahead_ids = dict(level.orders) if level is not None else {}
        same_size = sum(ahead_ids.values())
        opp_price = book.best_ask() if side_enum == CanonicalSide.BID else book.best_bid()
        opp_level = opp_levels.get(opp_price) if opp_price is not None else None
        opp_size = opp_level.total_size if opp_level is not None else 0
        denom = same_size + opp_size
        join_imbalance = (same_size / denom) if denom > 0 else 0.5
        new_active = SimulatedPassiveOrder(
            side=side_enum,
            price=price,
            joined_at_ts=now,
            join_imbalance=join_imbalance,
            remaining_optimistic=dict(ahead_ids),
            remaining_pessimistic=dict(ahead_ids),
        )
        if not ahead_ids:
            new_active.reached_front_optimistic = True
            new_active.reached_front_pessimistic = True
        return new_active

    def request_join(self, book_builder: BookBuilder, side: CanonicalSide, ts_event: int) -> bool:
        """External trigger for a simulated join (session 24, Phase 5 Step
        8 for signals whose entry condition is not itself a promotion
        event). Joins at the book's CURRENT best price for `side`. No-op
        (returns False) if a simulated order is already active for this
        side -- a caller wanting to replace one should resolve/ignore it
        first, mirroring the automatic path's one-active-order-per-side
        invariant. Meaningful only when `auto_join=False`; with
        `auto_join=True` the automatic path may immediately supersede
        whatever this creates, which is why the two modes are not mixed
        in practice.
        """
        label = "BID" if side == CanonicalSide.BID else "ASK"
        if self._active.get(label) is not None:
            return False
        book = book_builder.books.get(self.instrument_id)
        if book is None:
            return False
        current = book.best_bid() if side == CanonicalSide.BID else book.best_ask()
        if current is None:
            return False
        levels = book.bids if side == CanonicalSide.BID else book.asks
        opp_levels = book.asks if side == CanonicalSide.BID else book.bids
        self._active[label] = self._make_order(book, side, current, ts_event, levels, opp_levels)
        self._last_best[label] = current
        return True

    def _finalize_missed(self, active: SimulatedPassiveOrder, now: int, reason: Outcome) -> None:
        if not active.resolved_optimistic:
            active.resolved_optimistic = True
            active.outcome_optimistic = reason
            self.missed_optimistic.record_fill(
                ts_event=now, price=active.price, side=active.side, instrument_id=self.instrument_id
            )
        if not active.resolved_pessimistic:
            active.resolved_pessimistic = True
            active.outcome_pessimistic = reason
            self.missed_pessimistic.record_fill(
                ts_event=now, price=active.price, side=active.side, instrument_id=self.instrument_id
            )

    def _maybe_complete(self, active: SimulatedPassiveOrder) -> None:
        if active.resolved_optimistic and active.resolved_pessimistic and not active.added_to_completed:
            active.added_to_completed = True
            self.completed.append(active)

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        now = event.ts_event
        if any(
            m.action == CanonicalAction.CLEAR and m.instrument_id == self.instrument_id
            for m in event.mutations
        ):
            # RESEARCH_RULES.md 0.15: CLEAR is an unconditional book reset -- abandon
            # in-flight simulated orders without a forced resolution (there
            # is no real "the level depleted" story across a book rebuild).
            self._active.clear()
            self._last_best.clear()

        book = book_builder.books.get(self.instrument_id)
        if book is not None:
            for label, side_enum, best_fn, levels, opp_levels in (
                ("BID", CanonicalSide.BID, book.best_bid, book.bids, book.asks),
                ("ASK", CanonicalSide.ASK, book.best_ask, book.asks, book.bids),
            ):
                current = best_fn()
                active = self._active.get(label)

                # timeout check on the currently active order, before
                # possibly being superseded below
                if active is not None and not (active.resolved_optimistic and active.resolved_pessimistic):
                    if (now - active.joined_at_ts) >= self.max_tracking_ns:
                        self._finalize_missed(active, now, "missed_timeout")
                        self._maybe_complete(active)

                if current is not None and (active is None or current != active.price):
                    if active is not None:
                        self._finalize_missed(active, now, "missed_depleted")
                        self._maybe_complete(active)
                    if not self.auto_join:
                        # external-trigger mode (session 24): no automatic
                        # replacement join -- request_join() is the only way
                        # a new simulated order gets created.
                        self._active[label] = None
                    elif self.price_filter is not None and not self.price_filter(current):
                        # not a qualifying price -- don't track a simulated
                        # join here at all (Phase 5 Step 8 restriction)
                        self._active[label] = None
                    else:
                        self._active[label] = self._make_order(book, side_enum, current, now, levels, opp_levels)
                if current is not None:
                    self._last_best[label] = current

        self.filled_optimistic.on_event(book_builder, event)
        self.filled_pessimistic.on_event(book_builder, event)
        self.missed_optimistic.on_event(book_builder, event)
        self.missed_pessimistic.on_event(book_builder, event)
        if self._imbalance_tagging_enabled:
            self.filled_favorable_optimistic.on_event(book_builder, event)
            self.filled_unfavorable_optimistic.on_event(book_builder, event)
            self.filled_favorable_pessimistic.on_event(book_builder, event)
            self.filled_unfavorable_pessimistic.on_event(book_builder, event)

    def flush(self) -> None:
        self.filled_optimistic.flush()
        self.filled_pessimistic.flush()
        self.missed_optimistic.flush()
        self.missed_pessimistic.flush()
        if self._imbalance_tagging_enabled:
            self.filled_favorable_optimistic.flush()
            self.filled_unfavorable_optimistic.flush()
            self.filled_favorable_pessimistic.flush()
            self.filled_unfavorable_pessimistic.flush()

    @property
    def n_filled_optimistic(self) -> int:
        return sum(1 for o in self.completed if o.outcome_optimistic == "filled")

    @property
    def n_missed_optimistic(self) -> int:
        return sum(1 for o in self.completed if o.outcome_optimistic in ("missed_depleted", "missed_timeout"))

    @property
    def n_filled_pessimistic(self) -> int:
        return sum(1 for o in self.completed if o.outcome_pessimistic == "filled")

    @property
    def n_missed_pessimistic(self) -> int:
        return sum(1 for o in self.completed if o.outcome_pessimistic in ("missed_depleted", "missed_timeout"))
