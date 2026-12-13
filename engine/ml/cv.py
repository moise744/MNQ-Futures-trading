"""Event-level purged k-fold with embargo, and combinatorial purged CV (RESEARCH_RULES.md §36.6; AFML Ch. 7, 12).

Each event i has a start t0[i] and label end t1[i] (any sortable numbers, e.g. day ordinal * 1000 + bar).
Folds are contiguous blocks of events in time order. A training event is PURGED if its interval
[t0, t1] overlaps the span of any test block, and EMBARGOED if it starts within `embargo` after a
test block ends (feature-side serial correlation).
"""
from __future__ import annotations

from itertools import combinations

import numpy as np


def _blocks(n: int, n_groups: int):
    return np.array_split(np.arange(n), n_groups)


def _train_mask(t0, t1, test_idx_blocks, embargo):
    keep = np.ones(len(t0), bool)
    for b in test_idx_blocks:
        lo, hi = t0[b].min(), t1[b].max()
        keep &= ~((t0 <= hi) & (t1 >= lo))                 # purge overlaps
        keep &= ~((t0 > hi) & (t0 <= hi + embargo))        # embargo after the block
        keep[b] = False
    return keep


def purged_kfold(t0, t1, n_splits: int = 5, embargo: float = 0.0):
    """Yields (train_idx, test_idx). Events must be sorted by t0."""
    t0 = np.asarray(t0); t1 = np.asarray(t1)
    assert np.all(np.diff(t0) >= 0), 'events must be sorted by t0'
    for b in _blocks(len(t0), n_splits):
        tr = _train_mask(t0, t1, [b], embargo)
        yield np.flatnonzero(tr), b


def cpcv(t0, t1, n_groups: int = 6, k_test: int = 2, embargo: float = 0.0):
    """Combinatorial purged CV: yields (train_idx, test_idx, test_group_ids) for every choice of k_test groups."""
    t0 = np.asarray(t0); t1 = np.asarray(t1)
    assert np.all(np.diff(t0) >= 0), 'events must be sorted by t0'
    groups = _blocks(len(t0), n_groups)
    for combo in combinations(range(n_groups), k_test):
        bl = [groups[g] for g in combo]
        tr = _train_mask(t0, t1, bl, embargo)
        yield np.flatnonzero(tr), np.concatenate(bl), combo
