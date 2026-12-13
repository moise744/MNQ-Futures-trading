"""Canonical continuous front-month OHLCV series loader (Phase 3).

Consolidates loading/filtering/roll-adjustment logic that was written ad
hoc three separate times during Phase 2 (`scripts/ohlcv_corpus_audit.py`,
`scripts/build_ohlcv_front_month_schedule.py`,
`scripts/phase2_ffd_corwinschultz_regime_checks.py`) into one function, per
RESEARCH_RULES.md 0.10's "one feature library" requirement -- every Phase 5+
hypothesis test loads data through this module, not its own copy of the
loading logic, so research stays internally consistent and any eventual
live path has one place to keep in sync.

Built on the already-audited corpus and already-validated front-month
schedule/roll adjustment (`reports/PHASE2_OHLCV_CORPUS_AUDIT.md`,
`engine/features/roll_adjustment.py`) -- no new data assumptions introduced
here, only consolidation of already-proven logic.
"""
from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

import databento as db
import pandas as pd

from engine.features.roll_adjustment import apply_backward_adjustment, compute_roll_gaps

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "ohlcv-1m"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"
SCHEDULE_PATH = REPORTS_DIR / "ohlcv_front_month_schedule.json"

# Cache for `load_continuous_front_month`, added 2026-08-02 after measuring (not assuming) a real
# bottleneck: a full 2020-2023 dev-block load takes ~193s (single year: ~51s) -- every one of Phase 5's
# twelve hypothesis tests paid this cost at least once, and any future multi-fold methodology (PBO/CPCV,
# a materially different methodology per PHASE5_PROGRAM_CLOSING_REPORT.md Section 8) would multiply it.
# Purely a speed optimization -- does not change what any function returns, only how fast a repeat call
# with the same arguments completes. Entirely derived, regenerable data: safe to delete this directory at
# any time with no loss of anything, unlike data/ohlcv-1m/ or data/mbo/ (the owned source corpora).
CACHE_DIR = Path(__file__).resolve().parent.parent / "data" / "cache"


def _cache_path(start: date | None, end: date | None, roll_adjust: bool) -> Path:
    """Cache key includes the front-month schedule's own mtime, so a cache built before a schedule
    rebuild is never silently served as if still valid -- a schedule change invalidates every existing
    cache entry automatically, without needing any explicit cache-clearing step."""
    schedule_mtime = SCHEDULE_PATH.stat().st_mtime if SCHEDULE_PATH.exists() else 0
    key = f"{start}_{end}_{roll_adjust}_{schedule_mtime}"
    digest = hashlib.sha256(key.encode()).hexdigest()[:16]
    return CACHE_DIR / f"front_month_{digest}.pkl"


def _load_schedule() -> dict[str, str]:
    if not SCHEDULE_PATH.exists():
        raise FileNotFoundError(
            f"{SCHEDULE_PATH} not found -- run scripts/build_ohlcv_front_month_schedule.py once first."
        )
    with open(SCHEDULE_PATH) as f:
        return json.load(f)


def _files_for_range(start: date | None, end: date | None) -> list[Path]:
    files = sorted(DATA_DIR.glob("*.dbn.zst"))
    if start is None and end is None:
        return files
    out = []
    for p in files:
        y, m = (int(x) for x in p.name.replace(".dbn.zst", "").split("-")[-2:])
        file_start, file_end = date(y, m, 1), date(y, m, 28)  # coarse; exact filtering happens after concat
        if (end is None or file_start <= end) and (start is None or file_end >= start):
            out.append(p)
    return out


def load_full_corpus(start: date | None = None, end: date | None = None) -> pd.DataFrame:
    """Every symbol (outrights + calendar spreads), unfiltered. Rarely
    needed directly -- most callers want `load_continuous_front_month`."""
    dfs = []
    for p in _files_for_range(start, end):
        store = db.DBNStore.from_file(str(p))
        df = store.to_df()
        dfs.append(df[["symbol", "open", "high", "low", "close", "volume"]])
    full = pd.concat(dfs).sort_index()
    if start is not None:
        full = full[full.index.date >= start]
    if end is not None:
        full = full[full.index.date <= end]
    return full


def load_continuous_front_month(
    start: date | None = None,
    end: date | None = None,
    roll_adjust: bool = True,
    use_cache: bool = True,
) -> pd.DataFrame:
    """The canonical continuous front-month OHLCV-1m series: raw
    parent-symbol-bundled data filtered via the already-validated
    front-month schedule, with optional backward/Panama roll adjustment.

    **Roll adjustment is LOCAL to the requested [start, end] window, not
    globally anchored to "today"** -- prices are shifted only to remove
    jumps at rolls that fall *inside* the requested range, anchored to the
    range's own most recent segment. This is a deliberate efficiency choice
    (a windowed call does not need to load the full 6-year corpus just to
    compute roll gaps outside its own range) and is the correct behavior
    for research use: every significance test in this project (block
    bootstrap, purged CV) operates on returns within a single load's own
    window, never on absolute price levels compared *across* separately-
    loaded windows. Do not compare raw price levels between two different
    calls to this function with different ranges -- compare returns.

    **Cached to disk by default** (`use_cache=True`), keyed on
    (start, end, roll_adjust, schedule mtime) -- a measured, not assumed,
    bottleneck (a full 2020-2023 load took ~193s before this cache existed).
    Set `use_cache=False` to bypass entirely (e.g. to verify the cache
    reproduces identical output, or when iterating on this function itself).
    """
    if use_cache:
        cache_path = _cache_path(start, end, roll_adjust)
        if cache_path.exists():
            return pd.read_pickle(cache_path)

    schedule = _load_schedule()
    full_df = load_full_corpus(start=start, end=end)
    roll_events = compute_roll_gaps(full_df, schedule) if roll_adjust else []

    date_strs = full_df.index.date.astype(str)
    front_syms = pd.Series(date_strs).map(schedule).to_numpy()
    mask = full_df["symbol"].to_numpy() == front_syms
    front_df = full_df.loc[mask].sort_index()

    if roll_adjust and roll_events:
        for col in ("open", "high", "low", "close"):
            front_df = front_df.assign(**{col: apply_backward_adjustment(front_df[col], roll_events)})

    if use_cache:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        front_df.to_pickle(_cache_path(start, end, roll_adjust))

    return front_df
