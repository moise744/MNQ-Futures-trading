"""Integration tests for engine/corpus.py against the REAL local OHLCV corpus.

Unlike every other test in this suite, these depend on data/ohlcv-1m/ and
reports/ohlcv_front_month_schedule.json actually being present on disk --
`engine/corpus.py` is the single most-reused module in the entire Phase 5
program (every hypothesis A-L loads through it) and, unlike the other v15
engine modules (session_vwap, purged_cv, adx, frac_diff, corwin_schultz,
roll_adjustment, bar_markout, variant_budget), it had no test coverage at
all before this file -- a real gap given how load-bearing it is.

Skipped automatically (not a failure) if the local data isn't present, so
the suite as a whole still runs cleanly in a fresh clone without the
(proprietary, not-checked-in) datasets -- see README.md's reproducibility
notes.
"""
import os
import time
from datetime import date
from pathlib import Path

import pandas as pd
import pytest

import engine.corpus as corpus
from engine.corpus import DATA_DIR, SCHEDULE_PATH, load_continuous_front_month, load_full_corpus

pytestmark = pytest.mark.skipif(
    not (DATA_DIR.exists() and any(DATA_DIR.glob("*.dbn.zst")) and SCHEDULE_PATH.exists()),
    reason="requires the local data/ohlcv-1m/ corpus and reports/ohlcv_front_month_schedule.json "
           "(not checked into the repo) -- see README.md",
)

# Known fact, verified directly against reports/ohlcv_front_month_schedule.json before writing
# these tests (per this project's "verify via boundary case" discipline): the front month
# rolls from MNQH0 to MNQM0 on 2020-03-15, the corpus's first roll.
ROLL_DATE = date(2020, 3, 15)
PRE_ROLL_SYMBOL = "MNQH0"
POST_ROLL_SYMBOL = "MNQM0"


def test_full_corpus_bundles_multiple_symbols_around_a_known_roll():
    """Confirms Phase 2's own audit finding (files bundle multiple contract
    months, not just the front month) still holds for the raw loader."""
    df = load_full_corpus(start=date(2020, 3, 10), end=date(2020, 3, 20))
    symbols = set(df["symbol"].unique())
    assert PRE_ROLL_SYMBOL in symbols
    assert POST_ROLL_SYMBOL in symbols
    assert len(symbols) > 2  # other contract months / spreads are present too


def test_continuous_front_month_selects_exactly_one_symbol_per_day_matching_the_schedule():
    df = load_continuous_front_month(start=date(2020, 3, 10), end=date(2020, 3, 20), roll_adjust=False)
    pre_roll_day = df[df.index.date == date(2020, 3, 14)]
    post_roll_day = df[df.index.date == ROLL_DATE]
    assert (pre_roll_day["symbol"] == PRE_ROLL_SYMBOL).all()
    assert (post_roll_day["symbol"] == POST_ROLL_SYMBOL).all()
    # Never both symbols on the same calendar day -- one front month per day, no ambiguity.
    for _, day_df in df.groupby(df.index.date):
        assert day_df["symbol"].nunique() == 1


def test_roll_adjustment_removes_the_price_discontinuity_exactly_at_the_roll():
    """Checks the jump AT the roll boundary specifically, not the window's global
    max jump -- an earlier version of this test compared global max jumps and
    failed, because this exact window (2020-03-10 to 2020-03-20) also contains
    the single most violent COVID-crash intraday move in the corpus
    (2020-03-16 13:45 UTC, 286.25 points -- confirmed via
    `reports/PHASE2_FFD_CORWINSCHULTZ_REGIME.md`'s own top-15 explosive-dates
    list), which is unrelated to the roll and genuinely larger than the roll
    gap itself. Verified directly before fixing: the roll-boundary jump alone
    drops from 53.25 (unadjusted) to exactly 0.0 (adjusted)."""
    unadjusted = load_continuous_front_month(start=date(2020, 3, 10), end=date(2020, 3, 20), roll_adjust=False)
    adjusted = load_continuous_front_month(start=date(2020, 3, 10), end=date(2020, 3, 20), roll_adjust=True)

    roll_ts = adjusted[adjusted.index.date == ROLL_DATE].index[0]
    roll_pos = adjusted.index.get_indexer([roll_ts])[0]

    unadjusted_roll_jump = abs(unadjusted["close"].iloc[roll_pos] - unadjusted["close"].iloc[roll_pos - 1])
    adjusted_roll_jump = abs(adjusted["close"].iloc[roll_pos] - adjusted["close"].iloc[roll_pos - 1])

    assert unadjusted_roll_jump > 0  # sanity: there really was a jump to remove
    assert adjusted_roll_jump == pytest.approx(0.0, abs=1e-9)


def test_continuous_front_month_index_is_sorted_and_unique():
    df = load_continuous_front_month(start=date(2020, 3, 1), end=date(2020, 4, 1))
    assert df.index.is_monotonic_increasing
    assert df.index.is_unique


class TestCache:
    """Added 2026-08-02 after measuring (not assuming) a real bottleneck: a full
    2020-2023 dev-block load took ~193s before this cache existed. Uses a
    temp cache directory (monkeypatched) so these tests never touch or depend
    on the real data/cache/ contents."""

    def test_cached_and_uncached_results_are_identical(self, tmp_path, monkeypatch):
        monkeypatch.setattr(corpus, "CACHE_DIR", tmp_path)
        start, end = date(2020, 3, 1), date(2020, 3, 5)

        uncached = load_continuous_front_month(start=start, end=end, use_cache=False)
        cached_miss = load_continuous_front_month(start=start, end=end, use_cache=True)   # populates cache
        cached_hit = load_continuous_front_month(start=start, end=end, use_cache=True)    # reads from cache

        pd.testing.assert_frame_equal(uncached, cached_miss)
        pd.testing.assert_frame_equal(uncached, cached_hit)

    def test_cache_hit_is_dramatically_faster_than_a_fresh_load(self, tmp_path, monkeypatch):
        monkeypatch.setattr(corpus, "CACHE_DIR", tmp_path)
        start, end = date(2020, 3, 1), date(2020, 3, 5)

        t0 = time.time()
        load_continuous_front_month(start=start, end=end, use_cache=True)  # cache miss, populates
        miss_elapsed = time.time() - t0

        t0 = time.time()
        load_continuous_front_month(start=start, end=end, use_cache=True)  # cache hit
        hit_elapsed = time.time() - t0

        assert hit_elapsed < miss_elapsed / 5  # generous margin; observed speedup in practice is >50x

    def test_a_schedule_rebuild_invalidates_previously_cached_entries(self, tmp_path, monkeypatch):
        monkeypatch.setattr(corpus, "CACHE_DIR", tmp_path)
        start, end = date(2020, 3, 1), date(2020, 3, 5)

        path_before = corpus._cache_path(start, end, True)
        load_continuous_front_month(start=start, end=end, use_cache=True)
        assert path_before.exists()

        original_mtime = SCHEDULE_PATH.stat().st_mtime
        try:
            os.utime(SCHEDULE_PATH, (original_mtime + 1, original_mtime + 1))
            path_after = corpus._cache_path(start, end, True)
            assert path_after != path_before
            assert not path_after.exists()  # the "new schedule" cache key has no entry yet -- a real miss
        finally:
            os.utime(SCHEDULE_PATH, (original_mtime, original_mtime))  # restore, don't leave mtime altered

    def test_use_cache_false_never_reads_or_writes_the_cache(self, tmp_path, monkeypatch):
        monkeypatch.setattr(corpus, "CACHE_DIR", tmp_path)
        start, end = date(2020, 3, 1), date(2020, 3, 5)

        load_continuous_front_month(start=start, end=end, use_cache=False)
        assert list(tmp_path.glob("*.pkl")) == []
