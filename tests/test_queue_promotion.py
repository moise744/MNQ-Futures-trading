from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.queue_promotion import QueuePromotionClassifier, is_round_number

INSTRUMENT = 1


def test_is_round_number():
    assert is_round_number(8800.0)
    assert is_round_number(8810.0)
    assert not is_round_number(8805.0)
    assert not is_round_number(8802.25)
    # custom increment
    assert is_round_number(8825.0, increment=25.0)
    assert not is_round_number(8810.0, increment=25.0)


def mut(action, side, price, size, order_id, seq, ts_event, instrument_id=INSTRUMENT):
    return Mutation(
        action=action,
        side=side,
        price=price,
        size=size,
        order_id=order_id,
        instrument_id=instrument_id,
        channel_id=1,
        ts_event=ts_event,
        sequence=seq,
        source_vendor="test",
        raw_action=action.value,
        raw_flags=0,
    )


def event(*mutations: Mutation) -> CanonicalEvent:
    return CanonicalEvent(
        mutations=tuple(mutations),
        ts_event=mutations[-1].ts_event,
        is_complete=True,
        source_vendor="test",
        first_sequence=mutations[0].sequence,
        last_sequence=mutations[-1].sequence,
    )


def apply(b: BookBuilder, clf: QueuePromotionClassifier, e: CanonicalEvent) -> None:
    b.apply_event(e, on_before_mutation=clf.on_before_mutation)
    clf.on_event(b, e)


def test_clear_does_not_register_the_post_rebuild_best_price_as_a_promotion():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    assert clf.n_promotions == 0
    # book resets (e.g. a resync), then rebuilds at a totally different price
    apply(b, clf, event(mut(CanonicalAction.CLEAR, CanonicalSide.NONE, None, None, 0, 3, 100)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 50.0, 5, 10, 4, 100)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 52.0, 5, 11, 5, 100)))
    # the first ADD after CLEAR must not be treated as a "promotion" from
    # the stale pre-clear price (100.0 -> 50.0 would otherwise look like a
    # huge, spurious promotion)
    assert clf.n_promotions == 0


def test_promotion_detected_when_best_bid_ticks_down():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000)
    # seed a two-sided book: best bid 100, best ask 102
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 3, 3, 3, 0)))
    assert clf.n_promotions == 0  # no promotion yet -- 100 is still best bid
    # fully cancel the best bid (100) -> best bid becomes 99 -> a promotion (price fell)
    e = event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 100))
    apply(b, clf, e)
    assert clf.n_promotions == 1
    tp = clf._tracked[0]
    assert tp.side == CanonicalSide.BID
    assert tp.price == 99.0
    assert tp.direction == CanonicalSide.ASK  # price moved DOWN -- continuation direction is "further down" = ASK convention


def test_sticky_classification_when_fills_exceed_cancels_at_promoted_level():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion: new best bid = 99
    assert clf.n_promotions == 1
    # promoted level (BID, 99.0) absorbs fills (sticky) -- order 3 gets filled for 8, only 2 cancelled
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 99.0, 8, 3, 5, 500)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 2, 3, 6, 500)))
    # advance past the classification window
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))
    assert clf.n_sticky == 1
    assert clf.n_pulled == 0
    # classified promotions are retained (not just counted) for later
    # slicing by attributes other than sticky/pulled/ambiguous, e.g.
    # idea #7's round-number tag
    assert len(clf.classified) == 1
    assert clf.classified[0].price == 99.0
    assert clf.classified[0].classification == "sticky"
    assert clf.classified[0].initial_size == 10


def test_pulled_classification_when_cancels_exceed_fills_at_promoted_level():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion
    # promoted level mostly cancelled away (pulled), little fill
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 9, 3, 5, 500)))
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 99.0, 1, 3, 6, 500)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))
    assert clf.n_pulled == 1
    assert clf.n_sticky == 0


def test_ambiguous_classification_when_no_activity_at_promoted_level():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion
    # nothing happens at the promoted level -- just advance time
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))
    assert clf.n_ambiguous == 1


def test_forward_response_sign_convention_continuation_vs_reversion():
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0, response_horizons_ns={"1s": 1_000_000_000}
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # price fell: 100 -> 99
    # pulled classification (cancels dominate)
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 9, 3, 5, 500)))
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 99.0, 1, 3, 6, 500)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 1500)))  # window closes, classified "pulled"
    assert clf.n_pulled == 1

    # price CONTINUES falling further (consistent with "pulled -> continuation").
    # order 3 was fully consumed by the cancel+fill above, so establish the
    # new lower market with fresh orders rather than repricing a dead one.
    e = event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 5, 900, 8, 2_000_000_000),
        mut(CanonicalAction.ADD, CanonicalSide.ASK, 97.0, 5, 901, 9, 2_000_000_000),
    )
    b.apply_event(e, on_before_mutation=clf.on_before_mutation)
    clf.on_event(b, e)
    clf.flush()
    curve = clf.curve("pulled")
    assert curve["1s"] is not None
    assert curve["1s"] > 0  # price fell further after a "pulled" promotion -> continuation -> positive by convention


def test_round_increment_none_leaves_behavior_unchanged():
    # default (round_increment=None): no round/nonround trackers exist,
    # and behavior must be byte-identical to every existing caller
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    assert clf.round is None
    assert clf.nonround is None
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion to round price 90.0
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))
    assert clf.n_promotions == 1
    assert len(clf.classified) == 1
    # round-number partition simply doesn't exist when opted out
    try:
        clf.curve("round")
        assert False, "expected KeyError when round_increment was not set"
    except KeyError:
        pass


def test_round_increment_tags_promotions_orthogonally_from_sticky_pulled():
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0,
        round_increment=10.0, response_horizons_ns={"1s": 1_000_000_000},
    )
    assert clf.round is not None and clf.nonround is not None

    # Promotion 1: lands on a round price (90.0), classified "sticky" (fill dominates)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion -> 90.0 (round)
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 90.0, 8, 3, 5, 500)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 90.0, 2, 3, 6, 500)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))  # window elapses -> classified

    # order 3 (the 90.0 level) was fully consumed by the fill(8)+cancel(2)
    # above, so book bids are now empty and best_bid() is None -- adding a
    # fresh bid below the classifier's stale last-recorded 90.0 is itself a
    # new promotion (90.0 -> 89.0), landing on a non-round price this time.
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 89.0, 10, 20, 8, 2100)))  # promotion -> 89.0 (non-round)
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 89.0, 9, 20, 9, 2200)))
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 89.0, 1, 20, 10, 2200)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 40, 11, 3200)))  # window elapses -> classified "pulled"

    clf.flush()
    assert clf.n_sticky == 1
    assert clf.n_pulled == 1
    # exactly one classified promotion landed on a round price, one didn't
    round_tagged = [tp for tp in clf.classified if is_round_number(tp.price, 10.0)]
    nonround_tagged = [tp for tp in clf.classified if not is_round_number(tp.price, 10.0)]
    assert len(round_tagged) == 1 and round_tagged[0].price == 90.0
    assert len(nonround_tagged) == 1 and nonround_tagged[0].price == 89.0
    # the round/nonround MarkoutTrackers received exactly those promotions,
    # independent of their sticky/pulled classification
    assert len(clf.round.completed) + len(clf.round._pending) == 1
    assert len(clf.nonround.completed) + len(clf.nonround._pending) == 1


def test_verification_threshold_none_leaves_behavior_unchanged():
    # default (verification_threshold=None): no verified tracker exists,
    # and n_verified is always 0
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    assert clf.verified is None
    assert clf.verified_from_promotion is None
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 90.0, 8, 3, 5, 500)))  # would verify if threshold set
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))
    assert clf.n_verified == 0
    try:
        clf.curve("verified")
        assert False, "expected KeyError when verification_threshold was not set"
    except KeyError:
        pass


def test_verification_fires_at_first_threshold_crossing_not_at_window_end():
    # idea #11 (reports/PHASE5_H11_VERIFIED_STICKINESS_PREREGISTRATION.md):
    # verification must fire the instant absorption crosses the threshold,
    # causally, well before the fixed classification window elapses --
    # not retroactively at window end like sticky/pulled/ambiguous.
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0, verification_threshold=5,
    )
    assert clf.verified is not None
    assert clf.verified_from_promotion is not None
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 10, 3, 3, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 0)))  # promotion at ts=0
    # a single fill of 5 immediately meets the threshold (fill_volume=5 >=5,
    # cancel_volume=0 < 5) -- verification should fire right here, at ts=500,
    # long before the window (ends at 0+1000=1000) elapses.
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 90.0, 5, 3, 5, 500)))
    assert clf.n_verified == 1
    # further activity after verification must not move verified_at_ts
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 90.0, 5, 3, 6, 900)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 7, 2000)))  # window elapses -> classified
    clf.flush()
    assert len(clf.classified) == 1
    tp = clf.classified[0]
    assert tp.verified_at_ts == 500  # the crossing instant, not promoted_at_ts (0) or window_end_ts (1000)
    # by window end cancel(5) == fill(5), so classification itself is
    # "ambiguous" -- deliberately different from "verified", demonstrating
    # the two are independent signals, not the same thing measured twice
    assert tp.classification == "ambiguous"
    # verified_from_promotion recorded the same promotion but anchored at
    # t_0 (promoted_at_ts=0), not t_v (verified_at_ts=500) -- the "cost of
    # waiting" diagnostic pairing
    assert len(clf.verified_from_promotion.completed) + len(clf.verified_from_promotion._pending) == 1
    all_vfp = clf.verified_from_promotion.completed + clf.verified_from_promotion._pending
    assert all_vfp[0].fill_ts == 0


def test_sweep_gap_ns_none_leaves_behavior_unchanged():
    b = BookBuilder()
    clf = QueuePromotionClassifier(INSTRUMENT, classification_window_ns=1000, sticky_ratio=1.0)
    assert clf.sweep_sticky is None and clf.sweep_pulled is None
    assert clf.single_sticky is None and clf.single_pulled is None
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 2, 2, 0)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 3, 100)))  # promotion
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 103.0, 1, 5, 4, 2000)))
    assert len(clf.classified) == 1
    # sweep_depth still recorded (defaults to 1) even when the feature isn't opted in
    assert clf.classified[0].sweep_depth == 1
    try:
        clf.curve("sweep_sticky")
        assert False, "expected KeyError when sweep_gap_ns was not set"
    except KeyError:
        pass


def test_sweep_depth_tracks_consecutive_same_direction_promotions_and_resets_on_direction_change():
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=100000, sticky_ratio=1.0, sweep_gap_ns=1000,
    )
    apply(b, clf, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 2, 2, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 98.0, 5, 3, 3, 0),
    ))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 4, 100)))  # 100->99, depth 1
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 5, 2, 5, 200)))  # 99->98, depth 2
    assert [tp.sweep_depth for tp in clf._tracked] == [1, 2]
    # now a promotion in the OPPOSITE direction (price rises) -- must reset to depth 1
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 101.0, 3, 9, 6, 300)))  # 98->101, depth resets to 1
    assert [tp.sweep_depth for tp in clf._tracked] == [1, 2, 1]
    assert clf._tracked[-1].direction == CanonicalSide.BID  # price rose


def test_sweep_depth_resets_after_gap_timeout():
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=100000, sticky_ratio=1.0, sweep_gap_ns=1000,
    )
    apply(b, clf, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 2, 2, 0),
    ))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 3, 100)))  # 100->99, depth 1
    # same direction, but the gap (5000) exceeds sweep_gap_ns (1000) -- resets to depth 1, not 2
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 95.0, 3, 9, 4, 5100)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 5, 2, 5, 5200)))  # 99->95
    assert [tp.sweep_depth for tp in clf._tracked] == [1, 1]


def test_sweep_classification_routes_sweep_and_single_correctly_excludes_middle_depth():
    # a 3-level BID sweep: promotion 1 (depth 1) classified pulled -> single_pulled;
    # promotion 2 (depth 2) classified pulled -> excluded (neither bucket);
    # promotion 3 (depth 3, meets sweep_depth_threshold) classified sticky -> sweep_sticky
    b = BookBuilder()
    clf = QueuePromotionClassifier(
        INSTRUMENT, classification_window_ns=2000, sticky_ratio=1.0,
        sweep_gap_ns=1000, sweep_depth_threshold=3,
    )
    apply(b, clf, event(
        mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 99.0, 5, 2, 2, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 98.0, 5, 3, 3, 0),
        mut(CanonicalAction.ADD, CanonicalSide.BID, 97.0, 5, 4, 4, 0),
    ))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 5, 1, 5, 100)))  # promo 1 -> 99.0, depth 1
    # cancel order2 (at the tracked level for promo 1) -- also triggers promo 2 -> 98.0, depth 2
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 99.0, 5, 2, 6, 200)))
    # cancel order3 (tracked level for promo 2) -- also triggers promo 3 -> 97.0, depth 3 (sweep!)
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 98.0, 5, 3, 7, 300)))
    assert [tp.sweep_depth for tp in clf._tracked] == [1, 2, 3]
    # promo 3's level (97.0, order4) absorbs a partial fill -> sticky (fill dominates, no offsetting cancel)
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 97.0, 4, 4, 8, 400)))
    # advance past every window (promo1 ends 2100, promo2 ends 2200, promo3 ends 2300)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 110.0, 1, 20, 9, 2500)))
    clf.flush()
    assert len(clf.classified) == 3
    depths_and_class = [(tp.sweep_depth, tp.classification) for tp in clf.classified]
    assert depths_and_class == [(1, "pulled"), (2, "pulled"), (3, "sticky")]
    assert clf.n_single_pulled == 1  # promo 1 (depth 1, pulled)
    assert clf.n_sweep_pulled == 0
    assert clf.n_single_sticky == 0
    assert clf.n_sweep_sticky == 1  # promo 3 (depth 3, sticky)
    # promo 2 (depth 2) is excluded from every bucket
    assert (
        len(clf.single_pulled.completed) + len(clf.single_pulled._pending)
        + len(clf.sweep_pulled.completed) + len(clf.sweep_pulled._pending)
        + len(clf.single_sticky.completed) + len(clf.single_sticky._pending)
        + len(clf.sweep_sticky.completed) + len(clf.sweep_sticky._pending)
    ) == 2  # only promo 1 and promo 3 landed anywhere; promo 2 landed nowhere
