"""Follow-up to xauusd_asian_range_london_breakout_evidence_gathering.py
(RESEARCH_RULES.md v22.67) -- the first genuine two-gate directional PASS this
program has found on XAU/USD (all 6 cells significant, same sign, effect
strengthening with horizon). Per this program's own established
diligence pattern for any two-gate-passing candidate (MNQ_CAA1's own
v22.8/v22.9 precedent): a year-by-year sign-consistency check and a
real-price-unit MAE/MFE trade-level analysis (Part I Sec 15), BEFORE any
classification stronger than a bare two-gate pass is reported.

Reuses the identical frozen construction from the parent script
verbatim -- not a re-specification, no results have been seen yet for
these two new checks.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from xauusd_asian_range_london_breakout_evidence_gathering import build_labeled, find_breakouts
from engine.xauusd_corpus import load_range

HORIZON_MIN = 60  # the strongest, most decisive horizon from the parent screen
BLOCK_SIZE = 30


def year_by_year(full: pd.DataFrame):
    print(f"\n{'=' * 78}\nPer-year replication check (60-minute horizon)\n{'=' * 78}")
    log_close = np.log(full["close"])
    fwd = log_close.shift(-HORIZON_MIN) - log_close
    for year in range(2020, 2026):
        yr = full[full.index.year == year]
        marked = find_breakouts(yr)
        events = marked[marked["break_dir"] != 0]
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["break_dir"]).tolist()
        if len(signed) < 10:
            print(f"  {year}: too few events ({len(signed)}), skipping")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIG" if res.p_value < 0.05 else "n.s."
        lean = "FADE" if res.point_estimate < 0 else "CONTINUATION"
        print(f"  {year}: n={len(signed):,}, mean={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig}] ({lean})")


def mae_mfe(full: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 78}\n{label} -- real-price-unit MAE/MFE, fade entry, {HORIZON_MIN}-bar horizon\n{'=' * 78}")
    block = full[(full.index >= pd.Timestamp(start, tz="UTC")) & (full.index <= pd.Timestamp(end, tz="UTC"))]
    marked = find_breakouts(block)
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
        fade_dir = -row["break_dir"]  # fade entry: opposite the breakout's own direction
        window_hi = high[i + 1:i + 1 + HORIZON_MIN]
        window_lo = low[i + 1:i + 1 + HORIZON_MIN]
        exit_price = close[i + HORIZON_MIN]
        if fade_dir == 1:  # faded into a long
            mfe = (window_hi.max() - entry_price)
            mae = (entry_price - window_lo.min())
            net = (exit_price - entry_price)
        else:  # faded into a short
            mfe = (entry_price - window_lo.min())
            mae = (window_hi.max() - entry_price)
            net = (entry_price - exit_price)
        maes.append(mae)
        mfes.append(mfe)
        net_rets.append(net)
        # net-of-cost: bid-close-to-bid-close return minus one round-turn spread
        # crossing (buy at ask/sell at bid on entry, the reverse on exit is already
        # reflected since both entry and exit use the same bid-primary series) --
        # a disclosed, single-spread-crossing approximation, not a two-crossing one.
        net_rets_cost.append(net - entry_spread)
        entry_spreads.append(entry_spread)

    maes, mfes, net_rets = np.array(maes), np.array(mfes), np.array(net_rets)
    net_rets_cost, entry_spreads = np.array(net_rets_cost), np.array(entry_spreads)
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

    year_by_year(labeled)
    mae_mfe(labeled, "2020-01-01", "2022-12-31", "DEVELOPMENT block (2020-01-01..2022-12-31)")
    mae_mfe(labeled, "2023-01-01", "2025-12-31", "VALIDATION block (2023-01-01..2025-12-31)")


if __name__ == "__main__":
    main()
