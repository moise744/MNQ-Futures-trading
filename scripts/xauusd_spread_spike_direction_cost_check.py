"""Immediate realistic-cost follow-up on the XAU/USD spread-spike direction
screen (xauusd_spread_spike_direction_evidence_gathering.py) -- a
decisive gross two-gate pass (p=0.0000 both blocks, all 3 horizons).
Given this program's own repeated experience that a decisively
significant GROSS effect can still be wiped out by realistic costs
(e.g. the hourly-mark reversal, v22.57-60; Three Soldiers/Crows on
XAU/USD, v22.122), this checks net-of-the-corpus's-own-REAL-spread
profitability before any further robustness work, per Part I Sec 17.

Construction: identical spread-spike event population and REVERSION
direction (fade the spike bar's own direction); net point-value return
= (exit_price - entry_price) * fade_dir - entry_spread (one round-turn
spread crossing, the real spread on the entry bar, matching this
program's own established XAU/USD cost convention, e.g. v22.67-69).

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12) --
NOT a pre-registered hypothesis, no variant budget consumed (XAU/USD-
OHLC ledger, 1/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_spread_spike_direction_evidence_gathering import (
    EXTREME_DECILE, ZSCORE_WINDOW, build_signal,
)

HORIZON = 5
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def run_block(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    valid = block.dropna(subset=["spread_z"])
    threshold = valid["spread_z"].quantile(EXTREME_DECILE)
    events = valid[(valid["spread_z"] >= threshold) & (valid["bar_dir"] != 0)]

    close, spread = block["close"], block["spread"]
    idx_pos = {ts: i for i, ts in enumerate(block.index)}
    n = len(block)

    net = []
    for ts, row in events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HORIZON >= n:
            continue
        entry_price, entry_spread = close.iloc[pos], spread.iloc[pos]
        fade_dir = -row["bar_dir"]  # REVERSION: fade the spike bar's own direction
        exit_price = close.iloc[pos + HORIZON]
        net.append((exit_price - entry_price) * fade_dir - entry_spread)

    arr = np.array(net)
    res = block_bootstrap_mean(arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  n={len(arr):,}, gross+net mean={arr.mean():+.4f} (price units), p={res.p_value:.4f} [{sig}], "
          f"win_rate={(arr>0).mean():.1%}")
    print(f"  mean real spread at entry: {spread.reindex(events.index).mean():.4f}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    full = build_signal(full)

    run_block(full, DEV_START, DEV_END, f"DEVELOPMENT block ({DEV_START}..{DEV_END}), horizon={HORIZON}m")
    run_block(full, VAL_START, VAL_END, f"VALIDATION block ({VAL_START}..{VAL_END}), horizon={HORIZON}m")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Realistic-cost check (net of the corpus's own real bid/ask spread) on the spread-spike")
    print("reversion candidate, per Part I Sec 17 -- run immediately given the decisive gross result.")


if __name__ == "__main__":
    main()
