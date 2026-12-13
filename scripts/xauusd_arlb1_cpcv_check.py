"""CPCV diagnostic (Part II Sec II.5) for XAUUSD_ARLB1 (Asian-range/
London-breakout fade), matching the precedent established for MNQ_CAA1
(v22.12) and MNQ_SMBR1 (v22.81). Pooled 2020-2025 sample split into 8
chronological groups; all C(8,2)=28 combinatorial 2-group paths tested,
net of the corpus's own real bar-level bid/ask spread, unmodified from
the registered construction (v22.67-v22.69, Trial #1).
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_arlb1_formal_psr import HORIZON, point_returns_net
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts

N_GROUPS = 8
BLOCK_SIZE = 30


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    marked = find_breakouts(labeled)
    events = marked[marked["break_dir"] != 0].copy()
    close, spread = labeled["close"].to_numpy(), labeled["spread"].to_numpy()
    idx = labeled.index
    pos = {t: i for i, t in enumerate(idx)}

    rows = []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON >= len(idx):
            continue
        entry_price, entry_spread = close[i], spread[i]
        fade_dir = -row["break_dir"]
        exit_price = close[i + HORIZON]
        net = (exit_price - entry_price) * fade_dir - entry_spread
        rows.append({"timestamp": ts, "net": net})
    df = pd.DataFrame(rows).set_index("timestamp").sort_index()

    n = len(df)
    print(f"Pooled 2020-2025 events: n={n:,}")
    group_edges = np.linspace(0, n, N_GROUPS + 1, dtype=int)
    group_ids = np.zeros(n, dtype=int)
    for g in range(N_GROUPS):
        group_ids[group_edges[g]:group_edges[g + 1]] = g
    df["group"] = group_ids

    paths = list(combinations(range(N_GROUPS), 2))
    print(f"Testing all C({N_GROUPS},2)={len(paths)} combinatorial 2-group paths...\n")

    correct_sign, correct_and_sig = 0, 0
    worst_path, worst_mean = None, float("inf")
    best_path, best_mean = None, -float("inf")
    for g1, g2 in paths:
        sub = df[df["group"].isin([g1, g2])]
        signed = sub["net"].tolist()
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=1000, seed=0)
        is_correct = res.point_estimate < 0  # fade-consistent (net returns are already signed in fade direction, so a "win" is positive net; correct sign for edge = positive mean)
        is_correct = res.point_estimate > 0
        is_sig = res.p_value < 0.05
        if is_correct:
            correct_sign += 1
        if is_correct and is_sig:
            correct_and_sig += 1
        if res.point_estimate < worst_mean:
            worst_mean, worst_path = res.point_estimate, (g1, g2)
        if res.point_estimate > best_mean:
            best_mean, best_path = res.point_estimate, (g1, g2)

    print(f"Correctly signed (positive net, fade-consistent): {correct_sign}/{len(paths)} ({correct_sign/len(paths):.1%})")
    print(f"Correctly signed AND individually significant: {correct_and_sig}/{len(paths)} ({correct_and_sig/len(paths):.1%})")
    print(f"Worst path: groups{worst_path}, mean={worst_mean:+.4f}")
    print(f"Best path: groups{best_path}, mean={best_mean:+.4f}")


if __name__ == "__main__":
    main()
