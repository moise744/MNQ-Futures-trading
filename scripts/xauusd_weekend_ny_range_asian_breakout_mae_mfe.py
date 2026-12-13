"""Follow-up to xauusd_weekend_ny_range_asian_breakout_evidence_gathering.py
(RESEARCH_RULES.md v22.246, MARGINAL) -- per this program's own established
diligence pattern for a close, sign-consistent near-miss (MNQ_CAA1's own
v22.8/9 precedent, XAUUSD_ARLB1's own v22.67-69 precedent): a real
-price-unit MAE/MFE trade-level analysis with a realistic-cost check
(Part I Sec 15/17), using the corpus's own real bid/ask spread, exactly
matching XAUUSD_ARLB1's own already-established cost-realism convention.

Reuses the identical frozen construction from the parent script
verbatim -- not a re-specification, no results have been seen yet for
this check.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from xauusd_weekend_ny_range_asian_breakout_evidence_gathering import build_labeled, find_weekend_breakouts

HORIZON_MIN = 60  # matches XAUUSD_ARLB1's own registered horizon; the strongest cell found for this candidate
BLOCK_SIZE = 10


def mae_mfe(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label} -- real-price-unit MAE/MFE, fade entry, {HORIZON_MIN}-bar horizon\n{'=' * 90}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_weekend_breakouts(block)
    events = marked[marked["break_dir"] != 0].copy()

    high = block["high"].to_numpy()
    low = block["low"].to_numpy()
    close = block["close"].to_numpy()
    spread = block["spread"].to_numpy()
    idx = block.index
    pos = {t: i for i, t in enumerate(idx)}

    maes, mfes, net_rets, net_rets_cost, entry_spreads = [], [], [], [], []
    for ts, row in events.iterrows():
        i = pos[ts]
        if i + HORIZON_MIN >= len(idx):
            continue
        entry_price = close[i]
        entry_spread = spread[i]
        fade_dir = -row["break_dir"]
        window_hi = high[i + 1:i + 1 + HORIZON_MIN]
        window_lo = low[i + 1:i + 1 + HORIZON_MIN]
        exit_price = close[i + HORIZON_MIN]
        if fade_dir == 1:
            mfe = (window_hi.max() - entry_price)
            mae = (entry_price - window_lo.min())
            net = (exit_price - entry_price)
        else:
            mfe = (entry_price - window_lo.min())
            mae = (window_hi.max() - entry_price)
            net = (entry_price - exit_price)
        maes.append(mae)
        mfes.append(mfe)
        net_rets.append(net)
        net_rets_cost.append(net - entry_spread)
        entry_spreads.append(entry_spread)

    maes, mfes, net_rets = np.array(maes), np.array(mfes), np.array(net_rets)
    net_rets_cost, entry_spreads = np.array(net_rets_cost), np.array(entry_spreads)
    if len(maes) < 5:
        print("  too few trades, skipping")
        return
    ratio = mfes.mean() / maes.mean() if maes.mean() > 0 else float("nan")
    print(f"  n trades: {len(maes):,}")
    print(f"  mean MAE: {maes.mean():.4f}, mean MFE: {mfes.mean():.4f}, MFE/MAE ratio: {ratio:.3f}")
    print(f"  mean net return (close-to-close, fade direction): {net_rets.mean():+.4f}")
    print(f"  win rate (net>0): {(net_rets > 0).mean():.1%}")
    print(f"  mean entry-bar spread (real, from data): {entry_spreads.mean():.4f} (median {np.median(entry_spreads):.4f})")
    res = block_bootstrap_mean(net_rets_cost.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
    sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
    print(f"  NET-OF-COST return (one round-turn spread crossing): mean={res.point_estimate:+.4f}, "
          f"p={res.p_value:.4f} [{sig}]")
    print(f"  NET-OF-COST win rate (net-of-cost>0): {(net_rets_cost > 0).mean():.1%}")


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    labeled = build_labeled(full)

    mae_mfe(labeled, "2020-01-01", "2022-12-31", "DEVELOPMENT block (2020-01-01..2022-12-31)")
    mae_mfe(labeled, "2023-01-01", "2025-12-31", "VALIDATION block (2023-01-01..2025-12-31)")


if __name__ == "__main__":
    main()
