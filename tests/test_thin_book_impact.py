from engine.book_builder import BookBuilder
from engine.canonical import CanonicalAction, CanonicalEvent, CanonicalSide, Mutation
from engine.features.thin_book_impact import ThinBookImpactClassifier

INSTRUMENT = 1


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


def apply(b: BookBuilder, clf: ThinBookImpactClassifier, e: CanonicalEvent) -> None:
    b.apply_event(e, on_before_mutation=clf.on_before_mutation)
    clf.on_event(b, e)


def test_thin_trade_classified_using_pre_consumption_depth():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))  # displayed size = 5 (thin)
    # TRADE fires BEFORE the paired FILL, matching the corpus's own event
    # ordering (verified in engine/adapters/databento_pre.py) -- the depth
    # read must reflect 5 (pre-fill), not 4 (post-fill)
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    assert clf.n_thin == 1
    assert clf.n_thick == 0
    assert clf.n_excluded_middle == 0
    assert len(clf.thin.completed) + len(clf.thin._pending) == 1
    obs = (clf.thin.completed + clf.thin._pending)[0]
    assert obs.side == CanonicalSide.ASK  # aggressor: TRADE.side=BID (resting) hit -> aggressor=ASK
    assert obs.fill_price == 100.0


def test_thick_trade_classified():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 20, 1, 1, 0)))  # displayed size = 20 (thick)
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.ASK, 102.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 1, 1, 3, 100),
    ))
    assert clf.n_thick == 1
    assert clf.n_thin == 0
    obs = (clf.thick.completed + clf.thick._pending)[0]
    assert obs.side == CanonicalSide.BID  # aggressor: TRADE.side=ASK (resting) hit -> aggressor=BID


def test_excluded_middle_depth_recorded_in_neither_bucket():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 10, 1, 1, 0)))  # displayed size = 10 (middle)
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    assert clf.n_thin == 0
    assert clf.n_thick == 0
    assert clf.n_excluded_middle == 1


def test_non_matching_trade_size_ignored_entirely():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))
    # a 3-lot trade -- doesn't match trade_size_filter=1
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 3, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 3, 1, 3, 100),
    ))
    assert clf.n_thin == 0
    assert clf.n_thick == 0
    assert clf.n_excluded_middle == 0


def test_depth_resolved_via_order_index_even_when_trade_price_differs_from_resting_price():
    # regression test for the bug found during self-review: a real
    # corpus TRADE record's own `price` field does not reliably match
    # the resting order's true price in the reconstructed book (checked
    # empirically: 40/40 sampled misses on 2020-01-02, off by 0.25-0.75
    # index points -- the same "don't trust a trade/fill record's own
    # price field" lesson already documented for FILL records). The
    # depth lookup must go through the paired FILL's order_index entry,
    # not `book.bids.get(trade.price)` -- this test uses a TRADE price
    # that does NOT match any resting book level at all, and still
    # expects correct classification via order_index.
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 5, 1, 1, 0)))  # true resting price 100.0, size 5 (thin)
    apply(b, clf, event(
        # TRADE reports a DIFFERENT price (100.25) than the true resting level (100.0)
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.25, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.25, 1, 1, 3, 100),  # order_id=1 -> order_index resolves true price 100.0
    ))
    assert clf.n_thin == 1
    assert clf.n_unresolved == 0


def test_post_touch_window_none_leaves_behavior_unchanged():
    # backward-compatibility: default (post_touch_window_ns=None) leaves
    # every existing observable byte-identical, and the new trackers absent.
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 20, 1, 1, 0)))
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.ASK, 102.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 1, 1, 3, 100),
    ))
    assert clf.n_thick == 1
    assert clf.thick_held is None
    assert clf.thick_pulled is None
    assert clf.thick_ambiguous is None


def test_thick_touch_classified_held_when_fills_exceed_cancels_afterward():
    # H1-refined (reports/PHASE5_H1_POST_TOUCH_REPLENISHMENT_PREREGISTRATION.md):
    # a thick-classified touch whose level subsequently absorbs more fill
    # volume than it sheds to cancellation is "held".
    b = BookBuilder()
    clf = ThinBookImpactClassifier(
        INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1, post_touch_window_ns=1000,
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 20, 1, 1, 0)))  # thick: displayed 20
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.ASK, 102.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 1, 1, 3, 100),
    ))
    assert clf.n_thick == 1
    # same level (order_id=1, true resting price 102.0) absorbs further fills, few cancels
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 8, 1, 4, 300)))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.ASK, 102.0, 2, 1, 5, 300)))
    # advance past the post-touch window (touched at ts=100, window=1000 -> ends 1100)
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 1, 9, 6, 2000)))
    assert clf.n_thick_held == 1
    assert clf.n_thick_pulled == 0
    obs = (clf.thick_held.completed + clf.thick_held._pending)[0]
    assert obs.side == CanonicalSide.BID  # aggressor: touched level was ASK (resting) -> aggressor BID
    assert obs.fill_price == 102.0


def test_thick_touch_classified_pulled_when_cancels_exceed_fills_afterward():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(
        INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1, post_touch_window_ns=1000,
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 20, 1, 1, 0)))  # thick: displayed 20
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    assert clf.n_thick == 1
    # same level mostly cancelled away (pulled) afterward
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 15, 1, 4, 300)))
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 5, 300)))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 110.0, 1, 9, 6, 2000)))
    assert clf.n_thick_pulled == 1
    assert clf.n_thick_held == 0
    obs = (clf.thick_pulled.completed + clf.thick_pulled._pending)[0]
    assert obs.side == CanonicalSide.ASK  # aggressor: touched level was BID (resting) -> aggressor ASK


def test_thick_touch_classified_ambiguous_when_no_further_activity():
    b = BookBuilder()
    clf = ThinBookImpactClassifier(
        INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1, post_touch_window_ns=1000,
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 20, 1, 1, 0)))
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 110.0, 1, 9, 4, 2000)))  # advance past window, no activity
    assert clf.n_thick_ambiguous == 1
    assert clf.n_thick_held == 0
    assert clf.n_thick_pulled == 0


def test_on_thick_pulled_callback_fires_exactly_once_when_classified_pulled():
    calls = []
    b = BookBuilder()
    clf = ThinBookImpactClassifier(
        INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1, post_touch_window_ns=1000,
        on_thick_pulled=lambda tt, now: calls.append((tt.side, tt.price, now)),
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 20, 1, 1, 0)))
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    apply(b, clf, event(mut(CanonicalAction.CANCEL, CanonicalSide.BID, 100.0, 15, 1, 4, 300)))  # pulled
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 110.0, 1, 9, 5, 2000)))  # advance past window
    assert calls == [(CanonicalSide.BID, 100.0, 2000)]


def test_on_thick_pulled_callback_not_invoked_for_held_or_ambiguous():
    calls = []
    b = BookBuilder()
    clf = ThinBookImpactClassifier(
        INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1, post_touch_window_ns=1000,
        on_thick_pulled=lambda tt, now: calls.append(tt),
    )
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.ASK, 102.0, 20, 1, 1, 0)))
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.ASK, 102.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 1, 1, 3, 100),
    ))
    apply(b, clf, event(mut(CanonicalAction.FILL, CanonicalSide.ASK, 102.0, 8, 1, 4, 300)))  # held
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 90.0, 1, 9, 5, 2000)))
    assert calls == []


def test_depth_reflects_state_before_the_paired_fill_reduces_it():
    # explicit regression test for the pre-registration's core claim:
    # depth captured at a TRADE must be the level's size BEFORE its own
    # paired FILL/CANCEL, not after
    b = BookBuilder()
    clf = ThinBookImpactClassifier(INSTRUMENT, thin_threshold=5, thick_threshold=15, trade_size_filter=1)
    # exactly 6 displayed -- one above the thin threshold (5). If the
    # depth read incorrectly reflected the post-fill size (5), this would
    # misclassify as thin; correctly read pre-fill (6), it is excluded
    # middle (6-14).
    apply(b, clf, event(mut(CanonicalAction.ADD, CanonicalSide.BID, 100.0, 6, 1, 1, 0)))
    apply(b, clf, event(
        mut(CanonicalAction.TRADE, CanonicalSide.BID, 100.0, 1, 0, 2, 100),
        mut(CanonicalAction.FILL, CanonicalSide.BID, 100.0, 1, 1, 3, 100),
    ))
    assert clf.n_thin == 0
    assert clf.n_excluded_middle == 1
