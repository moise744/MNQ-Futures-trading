"""Hand-built boundary cases for engine.ml (RESEARCH_RULES.md §35: verify new analytical code first)."""
import numpy as np

from engine.ml.cv import cpcv, purged_kfold
from engine.ml.labels import STOP, TARGET, TIME, _label_one, label_events


def _day(c, spread=0.0):
    c = np.asarray(c, float); o = np.r_[c[0], c[:-1]]
    return o, np.maximum(o, c) + spread, np.minimum(o, c) - spread, c


def test_target_hit_long():
    # entry 100 at bar 1 open; stop 1% (100 bp) -> 99, target 2R -> 102; price climbs 0.5 per bar
    c = np.r_[100, np.arange(100.5, 110, 0.5)]
    o, h, l, c = _day(c)
    R, j, why = _label_one(o, h, l, c, 1, 1.0, 100.0, 2.0, len(c) - 1)
    assert why == TARGET and abs(R - 2.0) < 1e-12 and j == 4      # 102 reached at the close of bar 4


def test_stop_first_when_bar_touches_both():
    o = np.array([100., 100., 100.]); c = np.array([100., 100., 100.])
    h = np.array([100., 103., 100.]); l = np.array([100., 98., 100.])
    R, j, why = _label_one(o, h, l, c, 1, 1.0, 100.0, 2.0, 2)
    assert why == STOP and R == -1.0 and j == 1


def test_short_mirror_and_gap_fill():
    # short from 100: stop at 101; bar 2 gaps up to open 103 -> fill at 103 = -3R
    o = np.array([100., 100., 103.]); c = np.array([100., 100., 103.])
    h = np.array([100., 100.5, 103.]); l = np.array([100., 99.6, 103.])
    R, j, why = _label_one(o, h, l, c, 1, -1.0, 100.0, 2.0, 2)
    assert why == STOP and abs(R + 3.0) < 1e-12 and j == 2


def test_time_exit_and_cost():
    o, h, l, c = _day([100, 100, 100.3, 100.2])
    R, j, why = _label_one(o, h, l, c, 1, 1.0, 100.0, 2.0, 3)
    assert why == TIME and abs(R - 0.2) < 1e-9
    g, n, xb, w = label_events({'d': np.vstack([o, h, l, c])}, [('d', 1, 1.0)], 100.0, 2.0, 30.0, end=3)
    assert abs(n[0] - (0.2 - 0.3)) < 1e-9


def test_purged_kfold_removes_overlap_and_embargo():
    t0 = np.arange(10.0); t1 = t0 + 1.5            # each label overlaps the next one
    for tr, te in purged_kfold(t0, t1, n_splits=5, embargo=1.0):
        lo, hi = t0[te].min(), t1[te].max()
        assert not np.any((t0[tr] <= hi) & (t1[tr] >= lo))
        assert not np.any((t0[tr] > hi) & (t0[tr] <= hi + 1.0))
        assert len(set(tr) & set(te)) == 0


def test_cpcv_counts():
    t0 = np.arange(60.0); t1 = t0
    splits = list(cpcv(t0, t1, n_groups=6, k_test=2))
    assert len(splits) == 15
    for tr, te, _ in splits:
        assert len(set(tr) & set(te)) == 0 and len(te) == 20
