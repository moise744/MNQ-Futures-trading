"""Formal PSR computation for XAUUSD_ARLB1 (Asian-range/London-breakout
fade, "Judas swing"), RESEARCH_RULES.md v22.95's own formal Gate1/Gate2 pre-
registration -- owner-directed. Not a new Discovery-phase screen; reuses
the exact frozen construction from v22.67-v22.69 (fade London's own
first close beyond the Asian/Tokyo session's own high/low, 60-minute
horizon) unmodified. Per RESEARCH_RULES.md Part II Sec II.5's own "report PSR
first" standard, using real point-value, net-of-real-spread-cost returns
per event ("bet").
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import probabilistic_sharpe_ratio, sharpe_ratio
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def point_returns_net(full: pd.DataFrame, start: str, end: str) -> np.ndarray:
    """Real point-value return per event, FADE direction (opposite the breakout's own
    direction), net of the real bar-level bid/ask spread at entry (one round-turn crossing)."""
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()

    close = block["close"].to_numpy()
    spread = block["spread"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    out = []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON >= len(idx):
            continue
        entry_price = close[i]
        entry_spread = spread[i]
        fade_dir = -row["break_dir"]
        exit_price = close[i + HORIZON]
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
    labeled = build_labeled(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION"),
                               ("2020-01-01", "2025-12-31", "POOLED (reference)")]:
        net = point_returns_net(labeled, start, end)
        report(label, net)


if __name__ == "__main__":
    main()
