"""Formal PSR computation for XAUUSD_SMBR1 (the cross-instrument
replication of MNQ's own streak monotonic-body reversal, v22.78) --
designed specifically as the SECOND formal trial on the XAU/USD-OHLC
ledger, in service of making XAUUSD_ARLB1's own DSR calculation
meaningful, per the owner's own explicit instruction to close that gap
without modifying ARLB1's own registered hypothesis.

This candidate was already extensively Discovery-tested (v22.78): the
CLEANEST year-by-year replication this program has ever produced on
ANY candidate, on either instrument (6 of 6 individual years, EVERY
ONE at p=0.0000). Its own net-of-real-spread-cost picture is honestly
weaker than ARLB1's own (development essentially breakeven, p=0.756;
validation clears significance, p=0.026) -- disclosed here, not
smoothed over. The construction is frozen exactly as already tested,
unmodified.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.xauusd_corpus import load_range
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session
from xauusd_streak_monotonic_body_reversal_evidence_gathering import build_streak_events

HORIZON = 15
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def pooled_events(marked: pd.DataFrame) -> pd.DataFrame:
    return marked[(marked["streak_dir"] != 0) & (marked["streak_shape"].isin(["accelerating", "decelerating"]))]


def point_returns_net(ny: pd.DataFrame, start: str, end: str) -> np.ndarray:
    block = ny[(ny.index >= pd.Timestamp(start, tz=ny.index.tz)) & (ny.index <= pd.Timestamp(end, tz=ny.index.tz))]
    marked = build_streak_events(block)
    events = pooled_events(marked)

    high, low, close, spread = block["high"], block["low"], block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)

    out = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        entry_price = close.iloc[pos]
        entry_spread = spread.iloc[pos]
        fade_dir = -row["streak_dir"]
        exit_price = close.iloc[pos + HORIZON]
        net = (exit_price - entry_price) * fade_dir - entry_spread
        out.append(net)
    return np.array(out)


def report(label, net):
    sr_net = sharpe_ratio(net.tolist())
    psr_net = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"\n{label} (n={len(net)}):")
    print(f"  NET (real spread): per-bet Sharpe={sr_net:.4f}, skew={psr_net.skewness:.3f}, "
          f"kurt(excess)={psr_net.kurtosis:.3f}, PSR(vs 0)={psr_net.psr:.4f}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED (reference)")]:
        net = point_returns_net(ny, start, end)
        report(label, net)


if __name__ == "__main__":
    main()
