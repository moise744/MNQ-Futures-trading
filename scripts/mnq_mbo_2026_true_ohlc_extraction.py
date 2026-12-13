"""Re-extraction of TRUE per-minute OHLC (open/high/low/close, not just
last-traded-price) from the 2026 MBO trade tape, plus aggressor-side buy/
sell volume -- built specifically to replicate the swing-break order-flow
screen (mnq_mbo_swing_break_order_flow_evidence_gathering.py, 2020-only)
on a second, disjoint period.

Why this is needed: the original v20.1 intraday-OFI screen's own 2026 block
used a degraded price proxy (last-trade-per-minute, forward-filled) because
the separate MNQ OHLCV corpus does not cover 2026. That proxy is close-only
and has no real intrabar high/low, so it cannot be used for fractal swing-
point detection (which depends on genuine intrabar highs/lows meaning the
same thing they did in the original 2020-2025 OHLCV-based Phase B screen).
This script re-extracts real OHLC directly from the MBO trade tape itself
(open = first trade price in the minute, high = max trade price, low = min
trade price, close = last trade price) -- a proper reconstruction, not the
close-only approximation used previously.

Reuses the same checkpointed/resumable Parquet-cache pattern established in
the v20.1 screen (lost ~90 min of work once to output buffering; python -u,
no intermediate pipe, checkpoint every 5 files).
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from scripts.mbo_order_flow_imbalance_evidence_gathering import (
    dominant_outright_instrument,
    extract_trade_tape_with_side,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
CACHE_DIR = Path(__file__).resolve().parent.parent / "reports" / "_mbo_cache"
CACHE_NAME = "flow_2026_true_ohlc"


def per_minute_true_ohlc(path: Path) -> pd.DataFrame:
    instrument_id = dominant_outright_instrument(path)
    trades = extract_trade_tape_with_side(path, instrument_id)
    if not trades:
        return pd.DataFrame(columns=["minute", "open", "high", "low", "close", "buy_vol", "sell_vol"])
    df = pd.DataFrame(trades, columns=["ts_event", "price", "size", "side"])
    df["ts"] = pd.to_datetime(df["ts_event"], unit="ns", utc=True).dt.tz_convert("America/New_York")
    df["minute"] = df["ts"].dt.floor("min")
    df["buy_vol"] = np.where(df["side"] == "ASK", df["size"], 0)
    df["sell_vol"] = np.where(df["side"] == "BID", df["size"], 0)
    grouped = df.groupby("minute", as_index=False).agg(
        open=("price", "first"), high=("price", "max"), low=("price", "min"), close=("price", "last"),
        buy_vol=("buy_vol", "sum"), sell_vol=("sell_vol", "sum"),
    )
    return grouped


def main():
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cache_path = CACHE_DIR / f"{CACHE_NAME}.parquet"
    done_days: set[str] = set()
    cached_frames = []
    if cache_path.exists():
        existing = pd.read_parquet(cache_path)
        cached_frames.append(existing)
        done_days = set(existing["source_day"].unique())
        print(f"Resuming: {len(done_days)} days already cached", flush=True)

    files = sorted(DATA_DIR.glob("glbx-mdp3-mnq-mbo-2026-*.dbn.zst"))
    todo = [f for f in files if f.stem not in done_days]
    print(f"{len(files)} files total, {len(todo)} remaining to process", flush=True)

    t0 = time.time()
    for i, f in enumerate(todo):
        try:
            day_df = per_minute_true_ohlc(f)
            day_df["source_day"] = f.stem
            cached_frames.append(day_df)
            if (i + 1) % 5 == 0 or (i + 1) == len(todo):
                pd.concat(cached_frames, ignore_index=True).to_parquet(cache_path)
        except Exception as e:
            print(f"  {f.name}: ERROR ({e}), skipped", flush=True)
        elapsed = time.time() - t0
        print(f"  ...{i+1}/{len(todo)} files done ({elapsed:.0f}s elapsed, {elapsed/(i+1):.2f}s/file avg)", flush=True)

    print(f"Done, {len(todo)} new files in {time.time()-t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
