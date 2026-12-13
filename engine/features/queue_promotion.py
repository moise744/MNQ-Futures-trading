"""Hypothesis register idea #14 (replenishment character) and H22
(queue-promotion reversion engine), Group B: *"after a best-queue
depletes and price ticks, the promoted queue is typically large ->
reversion-favoring imbalance (fade); continuation (follow) occurs only
on the 'reset' (participants accept the new price, promoted queue
pulled/consumed)."* And #14: *"long-horizon value providers post
large/slow/sticky quotes (-> reversion); short-horizon HFT post
small/fast/flickering quotes that get pulled under pressure (->
continuation)."*

This is a fresh implementation for the v14.0 cycle -- no conclusions or
classification thresholds are carried over from any prior session's
deleted work (see project memory: prior "queue-promotion" findings from
before the v14.0 reset are explicitly not treated as validated). Built
purely from the theory as stated in the current hypothesis register.

Mechanism, operationalized:
1. **Promotion detection**: whenever the best bid or best ask price
   changes, that is a "promotion" -- the new best-price level is watched
   going forward. Detected by comparing each event's post-application
   best price against the previous event's, not by inspecting raw CLEAR/
   depletion mechanics directly (equivalent, and simpler to reason about
   forward-only).
2. **Replenishment classification**: over a fixed window after
   promotion, accumulate FILL volume (the level absorbing aggressor flow
   -- "sticky") vs. CANCEL volume (the level being pulled -- "reset") at
   that exact (side, price), using the order's *true* resting location
   from `order_index` (captured via `on_before_mutation`), not the
   mutation's own `price` field -- the same lesson from
   `reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md` about implied-matching
   making a FILL record's own price field unreliable applies here too.
3. **Forward response**: measured with the existing `MarkoutTracker`,
   using a side convention chosen so that a **positive** result always
   means **continuation** (price kept moving the same direction as the
   promotion) and a **negative** result always means **reversion** (price
   moved back), regardless of whether the promotion itself was up or
   down -- this makes "sticky" and "pulled" cohorts directly comparable
   on one sign convention.

H22's prediction, to be tested: **sticky (absorbed) promotions should
show more negative (reversion) forward response than pulled (reset)
promotions**, which should show more positive (continuation) response.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.markout import MarkoutTracker, count_by_horizon, mean_by_horizon

Classification = str  # "sticky" | "pulled" | "ambiguous"


def is_round_number(price: float, increment: float = 10.0) -> bool:
    """Idea #7 (round-number battleground): is `price` an exact multiple
    of `increment` index points? Default 10.0, pre-registered in
    `reports/PHASE5_H7_ROUND_NUMBER_PREREGISTRATION.md` as a simple,
    mechanical convention for a psychologically salient level -- not
    tuned to this corpus. Uses a small tolerance for float representation
    error, not exact equality.
    """
    remainder = price % increment
    return remainder < 1e-6 or (increment - remainder) < 1e-6


@dataclass
class TrackedPromotion:
    side: CanonicalSide          # which side of the book promoted (BID or ASK)
    price: float                 # the new best price being watched
    promoted_at_ts: int
    initial_size: int            # resting size at (side, price) the instant it became best -- diagnostic only, not used in classification
    direction: CanonicalSide     # BID if price moved up, ASK if price moved down -- the markout-tracking convention (see module docstring)
    window_end_ts: int
    fill_volume: int = 0
    cancel_volume: int = 0
    classification: Classification | None = None
    # Idea #11 (reports/PHASE5_H11_VERIFIED_STICKINESS_PREREGISTRATION.md): the
    # instant, if any, this promotion first satisfies the causally-computable
    # "verified" condition (fill_volume >= threshold and cancel_volume <
    # fill_volume) -- None until then, set at most once.
    verified_at_ts: int | None = None
    # Idea #3 (reports/PHASE5_H3_SWEEP_DEPLETION_PREREGISTRATION.md): 1 for a
    # standalone promotion, N for the Nth consecutive same-direction
    # promotion on this side within sweep_gap_ns of the previous one.
    sweep_depth: int = 1


class QueuePromotionClassifier:
    """Feed it via the same two-hook pattern as the validation scripts:
    `book_builder.apply_event(event, on_before_mutation=classifier.
    on_before_mutation)`, then `classifier.on_event(book_builder, event)`
    afterward. `on_before_mutation` needs to see FILL/CANCEL mutations
    *before* they're applied (to read the order's still-current resting
    location from `order_index`); `on_event` needs to see the *post*-
    application best price (to detect promotions) and drives the forward
    markout-horizon resolution for each classification bucket.
    """

    def __init__(
        self,
        instrument_id: int,
        classification_window_ns: int,
        response_horizons_ns: dict[str, int] | None = None,
        sticky_ratio: float = 1.0,
        round_increment: float | None = None,
        verification_threshold: int | None = None,
        sweep_gap_ns: int | None = None,
        sweep_depth_threshold: int = 3,
    ) -> None:
        self.instrument_id = instrument_id
        self.classification_window_ns = classification_window_ns
        self.sticky_ratio = sticky_ratio
        self._last_best: dict[str, float] = {}
        self._tracked: list[TrackedPromotion] = []
        self.n_promotions = 0
        # classification counts, incremented immediately once a promotion's
        # window elapses -- deliberately NOT derived from len(tracker.completed)
        # below, since a MarkoutTracker only moves an entry to .completed once
        # ITS OWN forward-response horizons resolve, which happens later (or
        # never, if replay ends first). Classification and markout-resolution
        # are two different clocks; conflating them undercounts classifications
        # whose response hasn't fully resolved yet (found via testing).
        self._classification_counts: dict[Classification, int] = {"sticky": 0, "pulled": 0, "ambiguous": 0}
        self.sticky = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.pulled = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.ambiguous = MarkoutTracker(horizons_ns=response_horizons_ns)
        # Every classified promotion, retained (unlike `_tracked`, which
        # drops an entry once classified) so later analyses can slice by
        # attributes other than sticky/pulled/ambiguous -- e.g. idea #7's
        # round-number tag (reports/PHASE5_H7_ROUND_NUMBER_PREREGISTRATION.md)
        # -- without re-deriving promotion detection from scratch.
        self.classified: list[TrackedPromotion] = []
        # Idea #7 sub-test H7c (reports/PHASE5_H7C_ROUND_NUMBER_FORWARD_RESPONSE_
        # PREREGISTRATION.md): an orthogonal second partition of the same
        # promotions, by roundness of the landing price rather than by
        # fill/cancel attribution, feeding the same forward-response sign
        # convention. Opt-in only -- when round_increment is None (default),
        # every existing caller (idea #14/H22 tests, H7a/H7b's script) sees
        # byte-identical behavior.
        self.round_increment = round_increment
        self.round = MarkoutTracker(horizons_ns=response_horizons_ns) if round_increment is not None else None
        self.nonround = MarkoutTracker(horizons_ns=response_horizons_ns) if round_increment is not None else None
        # Idea #11 (reports/PHASE5_H11_VERIFIED_STICKINESS_PREREGISTRATION.md):
        # a causally-computable, real-time "verification" signal, distinct
        # from the window-end sticky/pulled/ambiguous classification above --
        # fires the instant absorption crosses a threshold, not after a fixed
        # wait. Opt-in only, same backward-compatibility pattern as
        # round_increment.
        self.verification_threshold = verification_threshold
        self.verified = MarkoutTracker(horizons_ns=response_horizons_ns) if verification_threshold is not None else None
        # Diagnostic companion (reports/PHASE5_H11_VERIFIED_STICKINESS_
        # PREREGISTRATION.md Sec. 2's "cost of waiting" comparison, no
        # pass/fail bar): the SAME verified promotions' response measured
        # from t_0 (promotion instant) instead of t_v (verification instant)
        # -- isolates how much of the move already happened while waiting to
        # confirm. Fed at the same moment self.verified is (verification
        # trigger), just with a different ts_event.
        self.verified_from_promotion = (
            MarkoutTracker(horizons_ns=response_horizons_ns) if verification_threshold is not None else None
        )
        # Idea #3 (reports/PHASE5_H3_SWEEP_DEPLETION_PREREGISTRATION.md): a
        # genuine multi-level sweep is a chain of consecutive same-direction
        # promotions on one side within sweep_gap_ns of each other. Per-side
        # chain state tracks depth causally, forward-only, as promotions are
        # detected -- no look-ahead. Opt-in only, same backward-compatibility
        # pattern as round_increment/verification_threshold.
        self.sweep_gap_ns = sweep_gap_ns
        self.sweep_depth_threshold = sweep_depth_threshold
        self._chain_depth: dict[str, int] = {}
        self._chain_direction: dict[str, CanonicalSide] = {}
        self._chain_last_ts: dict[str, int] = {}
        self._sweep_counts: dict[str, int] = {"sweep_sticky": 0, "sweep_pulled": 0, "single_sticky": 0, "single_pulled": 0}
        if sweep_gap_ns is not None:
            self.sweep_sticky = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.sweep_pulled = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.single_sticky = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.single_pulled = MarkoutTracker(horizons_ns=response_horizons_ns)
        else:
            self.sweep_sticky = self.sweep_pulled = self.single_sticky = self.single_pulled = None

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
        size = mutation.size or 0
        for tp in self._tracked:
            if tp.classification is None and tp.side == side and tp.price == price:
                if mutation.action == CanonicalAction.FILL:
                    tp.fill_volume += size
                else:
                    tp.cancel_volume += size
                if (
                    self.verification_threshold is not None
                    and tp.verified_at_ts is None
                    and tp.fill_volume >= self.verification_threshold
                    and tp.cancel_volume < tp.fill_volume
                ):
                    tp.verified_at_ts = mutation.ts_event
                    self.verified.record_fill(
                        ts_event=mutation.ts_event, price=tp.price, side=tp.direction, instrument_id=self.instrument_id
                    )
                    self.verified_from_promotion.record_fill(
                        ts_event=tp.promoted_at_ts, price=tp.price, side=tp.direction, instrument_id=self.instrument_id
                    )

    def _classify(self, tp: TrackedPromotion) -> Classification:
        if tp.fill_volume == 0 and tp.cancel_volume == 0:
            return "ambiguous"
        if tp.fill_volume > tp.cancel_volume * self.sticky_ratio:
            return "sticky"
        if tp.cancel_volume > tp.fill_volume * self.sticky_ratio:
            return "pulled"
        return "ambiguous"

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        now = event.ts_event
        if any(
            m.action == CanonicalAction.CLEAR and m.instrument_id == self.instrument_id
            for m in event.mutations
        ):
            # RESEARCH_RULES.md 0.15: CLEAR is an unconditional book reset. Without
            # this, the next real best price after a rebuild would compare
            # against the stale pre-clear price and register as a spurious
            # "promotion" that isn't a real market event -- same lesson as
            # the sequence-monotonicity reset in engine/book_builder.py.
            self._last_best.pop("BID", None)
            self._last_best.pop("ASK", None)
            self._chain_depth.clear()
            self._chain_direction.clear()
            self._chain_last_ts.clear()
        book = book_builder.books.get(self.instrument_id)
        if book is not None:
            for label, side_enum, best_fn in (
                ("BID", CanonicalSide.BID, book.best_bid),
                ("ASK", CanonicalSide.ASK, book.best_ask),
            ):
                current = best_fn()
                last = self._last_best.get(label)
                if current is not None and last is not None and current != last:
                    direction = CanonicalSide.BID if current > last else CanonicalSide.ASK
                    level = book.bids.get(current) if side_enum == CanonicalSide.BID else book.asks.get(current)
                    initial_size = level.total_size if level is not None else 0
                    sweep_depth = 1
                    if self.sweep_gap_ns is not None:
                        prev_dir = self._chain_direction.get(label)
                        prev_ts = self._chain_last_ts.get(label)
                        if (
                            prev_dir == direction
                            and prev_ts is not None
                            and (now - prev_ts) <= self.sweep_gap_ns
                        ):
                            sweep_depth = self._chain_depth.get(label, 1) + 1
                        self._chain_depth[label] = sweep_depth
                        self._chain_direction[label] = direction
                        self._chain_last_ts[label] = now
                    self._tracked.append(
                        TrackedPromotion(
                            side=side_enum,
                            price=current,
                            promoted_at_ts=now,
                            initial_size=initial_size,
                            direction=direction,
                            window_end_ts=now + self.classification_window_ns,
                            sweep_depth=sweep_depth,
                        )
                    )
                    self.n_promotions += 1
                if current is not None:
                    self._last_best[label] = current

        still_tracking: list[TrackedPromotion] = []
        for tp in self._tracked:
            if tp.classification is None and now >= tp.window_end_ts:
                tp.classification = self._classify(tp)
                self._classification_counts[tp.classification] += 1
                bucket = {"sticky": self.sticky, "pulled": self.pulled, "ambiguous": self.ambiguous}[tp.classification]
                bucket.record_fill(
                    ts_event=tp.promoted_at_ts, price=tp.price, side=tp.direction, instrument_id=self.instrument_id
                )
                if self.round_increment is not None:
                    tag_bucket = self.round if is_round_number(tp.price, self.round_increment) else self.nonround
                    tag_bucket.record_fill(
                        ts_event=tp.promoted_at_ts, price=tp.price, side=tp.direction, instrument_id=self.instrument_id
                    )
                if self.sweep_gap_ns is not None and tp.classification in ("sticky", "pulled"):
                    is_sweep = tp.sweep_depth >= self.sweep_depth_threshold
                    is_single = tp.sweep_depth == 1
                    sweep_key = None
                    if is_sweep:
                        sweep_key = "sweep_sticky" if tp.classification == "sticky" else "sweep_pulled"
                    elif is_single:
                        sweep_key = "single_sticky" if tp.classification == "sticky" else "single_pulled"
                    # depth == 2 (or any depth between 1 and sweep_depth_threshold)
                    # is the excluded middle ground -- neither bucket, per pre-registration Sec. 2.
                    if sweep_key is not None:
                        self._sweep_counts[sweep_key] += 1
                        getattr(self, sweep_key).record_fill(
                            ts_event=tp.promoted_at_ts, price=tp.price, side=tp.direction, instrument_id=self.instrument_id
                        )
                self.classified.append(tp)
            if tp.classification is None:
                still_tracking.append(tp)
        self._tracked = still_tracking

        self.sticky.on_event(book_builder, event)
        self.pulled.on_event(book_builder, event)
        self.ambiguous.on_event(book_builder, event)
        if self.round_increment is not None:
            self.round.on_event(book_builder, event)
            self.nonround.on_event(book_builder, event)
        if self.verification_threshold is not None:
            self.verified.on_event(book_builder, event)
            self.verified_from_promotion.on_event(book_builder, event)
        if self.sweep_gap_ns is not None:
            self.sweep_sticky.on_event(book_builder, event)
            self.sweep_pulled.on_event(book_builder, event)
            self.single_sticky.on_event(book_builder, event)
            self.single_pulled.on_event(book_builder, event)

    def flush(self) -> None:
        self.sticky.flush()
        self.pulled.flush()
        self.ambiguous.flush()
        if self.round_increment is not None:
            self.round.flush()
            self.nonround.flush()
        if self.verification_threshold is not None:
            self.verified.flush()
            self.verified_from_promotion.flush()
        if self.sweep_gap_ns is not None:
            self.sweep_sticky.flush()
            self.sweep_pulled.flush()
            self.single_sticky.flush()
            self.single_pulled.flush()

    def _tracker_for(self, classification: Classification):
        trackers = {"sticky": self.sticky, "pulled": self.pulled, "ambiguous": self.ambiguous}
        if self.round_increment is not None:
            trackers["round"] = self.round
            trackers["nonround"] = self.nonround
        if self.verification_threshold is not None:
            trackers["verified"] = self.verified
            trackers["verified_from_promotion"] = self.verified_from_promotion
        if self.sweep_gap_ns is not None:
            trackers["sweep_sticky"] = self.sweep_sticky
            trackers["sweep_pulled"] = self.sweep_pulled
            trackers["single_sticky"] = self.single_sticky
            trackers["single_pulled"] = self.single_pulled
        return trackers[classification]

    @property
    def n_verified(self) -> int:
        return sum(1 for tp in self._tracked + self.classified if tp.verified_at_ts is not None)

    def curve(self, classification: Classification, last_n: int | None = None) -> dict[str, float | None]:
        tracker = self._tracker_for(classification)
        return mean_by_horizon(tracker.completed, tracker.horizons_ns, last_n)

    def counts(self, classification: Classification, last_n: int | None = None) -> dict[str, int]:
        tracker = self._tracker_for(classification)
        return count_by_horizon(tracker.completed, tracker.horizons_ns, last_n)

    @property
    def n_sticky(self) -> int:
        return self._classification_counts["sticky"]

    @property
    def n_pulled(self) -> int:
        return self._classification_counts["pulled"]

    @property
    def n_ambiguous(self) -> int:
        return self._classification_counts["ambiguous"]

    @property
    def n_sweep_sticky(self) -> int:
        return self._sweep_counts["sweep_sticky"]

    @property
    def n_sweep_pulled(self) -> int:
        return self._sweep_counts["sweep_pulled"]

    @property
    def n_single_sticky(self) -> int:
        return self._sweep_counts["single_sticky"]

    @property
    def n_single_pulled(self) -> int:
        return self._sweep_counts["single_pulled"]
