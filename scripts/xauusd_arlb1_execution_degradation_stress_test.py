"""XAUUSD_ARLB1 Phase 3 (per owner instruction, RESEARCH_RULES.md v22.104+): a
combined execution-degradation stress test, distinct from the pure
spread-cost-multiple sweep already run (v22.103's own audit). That
sweep tested COST magnitude alone; this tests TIMING degradation --
does the edge survive a realistic delay between signal detection and
actual order fill, layered together with additional slippage beyond
the corpus's own real spread?

Two degradation dimensions, tested jointly:
  (1) ENTRY DELAY -- 0/1/2/3 minutes between the breakout bar's own
      close (the registered signal) and the bar whose own close is
      actually used as the entry fill price, simulating detection +
      order-routing latency.
  (2) SLIPPAGE -- an additional fixed point-cost per trade, beyond the
      corpus's own real bid/ask spread already subtracted, simulating
      adverse fill versus the intended price (0.0 / 0.10 / 0.25 / 0.50
      XAU/USD price units, i.e. 0/10/25/50 cents).

XAUUSD_ARLB1's own registered hypothesis (Trial #1) is entirely
unmodified -- this characterizes execution robustness of the SAME
frozen construction, it does not alter it.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

HORIZON = 60
BLOCK_SIZE = 30
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"
ENTRY_DELAYS = [0, 1, 2, 3]
SLIPPAGE_POINTS = [0.0, 0.10, 0.25, 0.50]


def net_returns(full: pd.DataFrame, start: str, end: str, delay: int, slippage: float) -> np.ndarray:
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()

    close, spread = block["close"].to_numpy(), block["spread"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    out = []
    for ts, row in events.iterrows():
        i = pos[ts]
        entry_i = i + delay
        exit_i = i + delay + HORIZON
        if exit_i >= len(idx):
            continue
        entry_price, entry_spread = close[entry_i], spread[entry_i]
        fade_dir = -row["break_dir"]
        exit_price = close[exit_i]
        gross = (exit_price - entry_price) * fade_dir
        out.append(gross - entry_spread - slippage)
    return np.array(out)


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
        print(f"{'delay(min)':>10} {'slippage($)':>12} {'n':>7} {'net_mean':>10} {'p':>8} {'sig?':>6}")
        for delay in ENTRY_DELAYS:
            for slip in SLIPPAGE_POINTS:
                net = net_returns(labeled, start, end, delay, slip)
                res = block_bootstrap_mean(net.tolist(), block_size=BLOCK_SIZE, n_bootstrap=1500, seed=0)
                sig = "YES" if res.p_value < 0.05 else "no"
                print(f"{delay:>10} {slip:>12.2f} {len(net):>7,} {res.point_estimate:>10.4f} "
                      f"{res.p_value:>8.4f} {sig:>6}")

    print(f"\n{'=' * 90}\nWorst-case combined scenario (3-minute delay + $0.50 slippage) vs. baseline")
    print("=" * 90)
    for start, end, label in [(DEV_START, DEV_END, "DEVELOPMENT"), (VAL_START, VAL_END, "VALIDATION")]:
        baseline = net_returns(labeled, start, end, 0, 0.0)
        worst = net_returns(labeled, start, end, 3, 0.50)
        print(f"  {label}: baseline mean={baseline.mean():+.4f} (n={len(baseline):,}) -> "
              f"worst-case mean={worst.mean():+.4f} (n={len(worst):,}), "
              f"degradation={baseline.mean() - worst.mean():+.4f} pts/trade")


if __name__ == "__main__":
    main()
