"""XAU/USD (Dukascopy) canonical corpus loader (Phase 2/3, XAU/USD track).

Deliberately NOT a port of `engine/corpus.py` (RESEARCH_RULES.md 0.11): that module
is MNQ-specific front-month/roll-adjustment logic over Databento DBN files,
none of which applies to spot XAU/USD (no contract, no roll -- RESEARCH_RULES.md
0.3). This is a fresh, minimal loader over the already-verified Dukascopy
compiled Parquet corpus (`xauusd-dukascopy-downloader/data/processed/`).

OHLC columns are BID-close-based; `spread` = ask_close - bid_close on the
same bar (compiler convention, documented in the downloader's own README
and in RESEARCH_RULES.md 0.3). Timestamps are bar-OPEN time, UTC, tz-aware.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

DATA_DIR = (
    Path(__file__).resolve().parent.parent
    / "xauusd-dukascopy-downloader"
    / "data"
    / "processed"
)


def load_years(start_year: int, end_year: int) -> pd.DataFrame:
    """Load and concatenate the compiled per-year Parquet files for
    [start_year, end_year] inclusive. Returns a single frame sorted by
    timestamp, index reset. Raises if any requested year's file is
    missing -- silently skipping a year would be exactly the kind of
    survivorship-flavored bug RESEARCH_RULES.md 0.7's checklist warns about."""
    frames = []
    for year in range(start_year, end_year + 1):
        path = DATA_DIR / f"xauusd_m1_{year}.parquet"
        if not path.exists():
            raise FileNotFoundError(f"Expected compiled file not found: {path}")
        frames.append(pd.read_parquet(path))
    df = pd.concat(frames, ignore_index=True)
    df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
    df = df.sort_values("timestamp").reset_index(drop=True)
    return df


def load_range(start: str, end: str) -> pd.DataFrame:
    """Load by inclusive date string range (e.g. '2020-01-01', '2020-12-31'),
    handling the year-file boundary internally and filtering to the exact
    requested window. Comparisons are tz-aware (UTC) throughout."""
    start_ts = pd.Timestamp(start, tz="UTC")
    end_ts = pd.Timestamp(end, tz="UTC") + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
    df = load_years(start_ts.year, end_ts.year)
    return df[(df["timestamp"] >= start_ts) & (df["timestamp"] <= end_ts)].reset_index(drop=True)


def load_all() -> pd.DataFrame:
    """Load the full available history. Determines the available year
    range from what's actually on disk rather than hard-coding it, so this
    stays correct as the corpus grows forward."""
    years = sorted(
        int(p.stem.split("_")[-1]) for p in DATA_DIR.glob("xauusd_m1_*.parquet")
    )
    if not years:
        raise FileNotFoundError(f"No compiled files found in {DATA_DIR}")
    return load_years(years[0], years[-1])


def resample(df: pd.DataFrame, rule: str) -> pd.DataFrame:
    """Resample the canonical M1 frame to a coarser bar interval (e.g.
    '5min', '1h', '1D'). Never a substitute for downloading a separate
    vendor dataset (RESEARCH_RULES.md 0.3) -- every non-M1 timeframe used in
    research should trace back to this function over the canonical corpus.
    OHLC resampled the standard way; volume and spread summed/averaged
    respectively (spread as a mean is a simplification -- a hypothesis
    that specifically needs spread-at-execution-time should use the M1
    `spread` column directly rather than this resampled approximation)."""
    indexed = df.set_index("timestamp")
    out = indexed.resample(rule, label="left", closed="left").agg(
        {
            "open": "first",
            "high": "max",
            "low": "min",
            "close": "last",
            "volume": "sum",
            "spread": "mean",
        }
    )
    return out.dropna(subset=["open", "high", "low", "close"]).reset_index()


def to_session_time(df: pd.DataFrame, tz: str = "America/New_York") -> pd.Series:
    """Convert the UTC `timestamp` column to the given session timezone,
    DST-aware (RESEARCH_RULES.md 0.3 -- never a hard-coded fixed UTC offset)."""
    return df["timestamp"].dt.tz_convert(tz)
