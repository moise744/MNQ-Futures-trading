"""Hypothesis register idea #1 (thin-book impact amplification), Group
E (structural/conditioning): *"measure impact per unit aggressive
volume conditional on book size (queue depth at best)... same
aggressor size -> larger tick-step impact when book size is small."*

Pre-registration: reports/PHASE5_H1_THIN_BOOK_IMPACT_PREREGISTRATION.md
(written before any of this module's output was inspected).

Distinct from every Group A/B/E tool built earlier this cycle: this
one conditions the ALREADY-VALIDATED aggressor-impact measurement
(engine.features.regime.PriceResponseEstimator) on the touched level's
displayed depth at the moment of the trade, rather than reimplementing
forward-response measurement from scratch. Size is controlled by
restricting to 1-lot trades (the source text's "same aggressor size"),
not by dividing by size -- MarkoutTracker carries no trade-size field
to normalize by after the fact, and a ratio introduces its own noise.

Book depth is read causally, no look-ahead -- and via the paired
FILL's `order_index` lookup, not the TRADE record's own `price` field.
**Found and fixed during self-review, before any real-data result was
computed or reported (0 observations classified on every day with the
original approach):** an earlier version of this module looked up
`book.bids.get(trade.price)` directly, on the (wrong) assumption that a
TRADE's execution price always matches a currently-resting price level
in the reconstructed book. Empirically it very often does not (checked
directly: 40/40 sampled 1-lot trades missed by 0.25-0.75 index points
on 2020-01-02) -- the same "implied-matching, don't trust a trade/fill
record's own price field" lesson already documented for FILL records in
`reports/PHASE2_BOOK_AND_QUEUE_VALIDATION.md` and used throughout
`engine/features/queue_promotion.py`, just newly surfaced here because
this is the first tool this cycle to use a raw price field as a *book
dict key* rather than only as a markout reference price (which remains
correct and unchanged -- `PriceResponseEstimator` has always used
`TRADE.price` this way, validated across many sessions). The fix:
resolve the touched level via the paired FILL's `order_index` entry,
exactly the pattern already proven correct elsewhere in this project.

H1-refined (opt-in via `post_touch_window_ns`, session 24;
reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_PREREGISTRATION.md): idea
#1's own STRUCTURAL reasoning (books/market microstructure in practice
second edition/MNQ-MES_Microstructure_Testing_Framework_TWO-BOOK_FINAL.
md, Group E) bundles two mechanisms -- "small book size -> more impact
per unit, AND inventory-driven cancellation thins it further (a hit
triggers providers to pull adjacent quotes)." Only the first (static
pre-touch depth) was tested above, and it was REJECTED (thick showed
*more* impact than thin). The second -- whether the touched level is
subsequently defended/replenished or pulled -- was never operationalized.
This extension watches each THICK-classified touch's exact (side, price)
going forward for `post_touch_window_ns`, classifying it "held" or
"pulled" using the identical fill/cancel accounting logic already
validated in `engine.features.queue_promotion.QueuePromotionClassifier`
(order's true resting location via `order_index`, not a mutation's own
price field), to test whether this disaggregation recovers the
originally-expected relationship within the thick cohort.

Session 24 replication (reports/PHASE5_H1_POST_TOUCH_REPLICATION_
RESULTS.md) found this pattern REPLICATES cleanly across 6 additional
2020 days (28 of 30 usable day-horizon cells), upgrading it from
single-day exploratory to a genuinely replicated regularity and a
candidate fade-family entry hypothesis: fade the aggressor once a
touched thick level's post-touch order flow is confirmed cancellation-
dominant. The optional `on_thick_pulled` callback below exists to let
external code (Phase 5 Step 8 realizability testing) react at the exact
moment a touch resolves "pulled" (called with the touch and the current
event's ts_event, since classification may resolve a little after
window_end_ts depending on event spacing), to trigger a passive-fill
simulation entry -- this is a purely additive, opt-in hook; omitted
(default None) it leaves every existing caller byte-identical.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.markout import MarkoutTracker
from engine.features.order_flow import aggressor_side

Classification = str  # "held" | "pulled" | "ambiguous"


@dataclass
class TrackedThickTouch:
    side: CanonicalSide
    price: float
    touched_at_ts: int
    window_end_ts: int
    fill_volume: int = 0
    cancel_volume: int = 0
    classification: Classification | None = None


class ThinBookImpactClassifier:
    """Feed it via the same two-hook pattern as every other Phase 5
    tool this cycle: `book_builder.apply_event(event,
    on_before_mutation=classifier.on_before_mutation)`, then
    `classifier.on_event(book_builder, event)` afterward.
    `on_before_mutation` sees a qualifying TRADE first (stashes its
    identity, no book lookup yet -- order_id isn't known from a TRADE
    record), then its paired FILL (resolves the true touched level via
    `order_index`, before that FILL is applied); `on_event` drives the
    forward markout-horizon resolution for the thin/thick buckets.
    """

    def __init__(
        self,
        instrument_id: int,
        thin_threshold: int,
        thick_threshold: int,
        trade_size_filter: int = 1,
        response_horizons_ns: dict[str, int] | None = None,
        post_touch_window_ns: int | None = None,
        post_touch_sticky_ratio: float = 1.0,
        on_thick_pulled: "Callable[[TrackedThickTouch, int], None] | None" = None,
    ) -> None:
        self.instrument_id = instrument_id
        self.thin_threshold = thin_threshold
        self.thick_threshold = thick_threshold
        self.trade_size_filter = trade_size_filter
        self._awaiting_fill = False  # a qualifying TRADE was just seen, its paired FILL hasn't arrived yet
        self._pending_depth: int | None = None  # touched level's pre-fill total_size, resolved once the paired FILL arrives
        self._pending_side: CanonicalSide | None = None  # touched level's true resting side, via order_index
        self._pending_price: float | None = None  # touched level's true resting price, via order_index
        self.thin = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.thick = MarkoutTracker(horizons_ns=response_horizons_ns)
        self.n_thin = 0
        self.n_thick = 0
        self.n_excluded_middle = 0
        self.n_unresolved = 0  # qualifying trade whose paired FILL's order_id wasn't in order_index (shouldn't normally happen)
        # H1-refined (opt-in, session 24; reports/PHASE5_H1_POST_TOUCH_
        # REPLENISHMENT_PREREGISTRATION.md). Backward-compatible: when
        # post_touch_window_ns is None (default), every existing caller sees
        # byte-identical behavior.
        self.post_touch_window_ns = post_touch_window_ns
        self.post_touch_sticky_ratio = post_touch_sticky_ratio
        self.on_thick_pulled = on_thick_pulled
        self._tracked_thick: list[TrackedThickTouch] = []
        self._post_touch_counts: dict[Classification, int] = {"held": 0, "pulled": 0, "ambiguous": 0}
        if post_touch_window_ns is not None:
            self.thick_held = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.thick_pulled = MarkoutTracker(horizons_ns=response_horizons_ns)
            self.thick_ambiguous = MarkoutTracker(horizons_ns=response_horizons_ns)
        else:
            self.thick_held = self.thick_pulled = self.thick_ambiguous = None

    def on_before_mutation(self, book_builder: BookBuilder, mutation: Mutation) -> None:
        if mutation.instrument_id != self.instrument_id:
            return

        # H1-refined post-touch tracking (opt-in): accumulate fill/cancel
        # volume at every already-thick-classified touched level, using the
        # order's true resting location -- independent of, and unaffected
        # by, the awaiting-fill state machine below.
        if self.post_touch_window_ns is not None and mutation.action in (CanonicalAction.FILL, CanonicalAction.CANCEL):
            book_now = book_builder.books.get(self.instrument_id)
            if book_now is not None:
                loc_now = book_now.order_index.get(mutation.order_id)
                if loc_now is not None:
                    watched_side, watched_price = loc_now
                    size_now = mutation.size or 0
                    for tt in self._tracked_thick:
                        if tt.classification is None and tt.side == watched_side and tt.price == watched_price:
                            if mutation.action == CanonicalAction.FILL:
                                tt.fill_volume += size_now
                            else:
                                tt.cancel_volume += size_now

        if mutation.action == CanonicalAction.TRADE:
            self._awaiting_fill = (mutation.price is not None) and ((mutation.size or 0) == self.trade_size_filter)
            self._pending_depth = None
            self._pending_side = None
            self._pending_price = None
            return
        if mutation.action == CanonicalAction.FILL and self._awaiting_fill:
            self._awaiting_fill = False  # consume at most once, whether or not it resolves
            book = book_builder.books.get(self.instrument_id)
            if book is None:
                return
            loc = book.order_index.get(mutation.order_id)
            if loc is None:
                return
            side, true_price = loc
            level = book.bids.get(true_price) if side == CanonicalSide.BID else book.asks.get(true_price)
            self._pending_depth = level.total_size if level is not None else None
            self._pending_side = side
            self._pending_price = true_price
            return
        # any other action while awaiting a fill (e.g. a CANCEL arriving
        # first) means this trade doesn't have the simple TRADE->FILL
        # pairing assumed here -- give up on it rather than mis-pair.
        self._awaiting_fill = False

    def on_event(self, book_builder: BookBuilder, event: CanonicalEvent) -> None:
        for m in event.mutations:
            if m.action != CanonicalAction.TRADE or m.instrument_id != self.instrument_id or m.price is None:
                continue
            if (m.size or 0) != self.trade_size_filter:
                continue
            depth = self._pending_depth
            true_side, true_price = self._pending_side, self._pending_price
            self._pending_depth = None
            self._pending_side = None
            self._pending_price = None
            if depth is None:
                self.n_unresolved += 1
                continue
            side = aggressor_side(m.side)
            if side not in (CanonicalSide.BID, CanonicalSide.ASK):
                continue
            if depth <= self.thin_threshold:
                self.n_thin += 1
                self.thin.record_fill(ts_event=m.ts_event, price=m.price, side=side, instrument_id=self.instrument_id)
            elif depth >= self.thick_threshold:
                self.n_thick += 1
                self.thick.record_fill(ts_event=m.ts_event, price=m.price, side=side, instrument_id=self.instrument_id)
                if self.post_touch_window_ns is not None and true_side is not None and true_price is not None:
                    self._tracked_thick.append(
                        TrackedThickTouch(
                            side=true_side,
                            price=true_price,
                            touched_at_ts=m.ts_event,
                            window_end_ts=m.ts_event + self.post_touch_window_ns,
                        )
                    )
            else:
                self.n_excluded_middle += 1

        if self.post_touch_window_ns is not None:
            now = event.ts_event
            still_tracking: list[TrackedThickTouch] = []
            for tt in self._tracked_thick:
                if tt.classification is None and now >= tt.window_end_ts:
                    tt.classification = self._classify_post_touch(tt)
                    self._post_touch_counts[tt.classification] += 1
                    if tt.classification == "pulled" and self.on_thick_pulled is not None:
                        self.on_thick_pulled(tt, now)
                    # recorded from the ORIGINAL touch instant (not window-end)
                    # so magnitudes are directly comparable to self.thick above.
                    # Markout side convention must match self.thick's: that
                    # tracker records with the AGGRESSOR side, but tt.side is
                    # the RESTING side of the touched level -- flip it.
                    aggressor = aggressor_side(tt.side)
                    bucket = {
                        "held": self.thick_held, "pulled": self.thick_pulled, "ambiguous": self.thick_ambiguous,
                    }[tt.classification]
                    bucket.record_fill(
                        ts_event=tt.touched_at_ts, price=tt.price, side=aggressor, instrument_id=self.instrument_id
                    )
                if tt.classification is None:
                    still_tracking.append(tt)
            self._tracked_thick = still_tracking
            self.thick_held.on_event(book_builder, event)
            self.thick_pulled.on_event(book_builder, event)
            self.thick_ambiguous.on_event(book_builder, event)

        self.thin.on_event(book_builder, event)
        self.thick.on_event(book_builder, event)

    def _classify_post_touch(self, tt: TrackedThickTouch) -> Classification:
        if tt.fill_volume == 0 and tt.cancel_volume == 0:
            return "ambiguous"
        if tt.fill_volume > tt.cancel_volume * self.post_touch_sticky_ratio:
            return "held"
        if tt.cancel_volume > tt.fill_volume * self.post_touch_sticky_ratio:
            return "pulled"
        return "ambiguous"

    @property
    def n_thick_held(self) -> int:
        return self._post_touch_counts["held"]

    @property
    def n_thick_pulled(self) -> int:
        return self._post_touch_counts["pulled"]

    @property
    def n_thick_ambiguous(self) -> int:
        return self._post_touch_counts["ambiguous"]

    def flush(self) -> None:
        self.thin.flush()
        self.thick.flush()
        if self.post_touch_window_ns is not None:
            self.thick_held.flush()
            self.thick_pulled.flush()
            self.thick_ambiguous.flush()
