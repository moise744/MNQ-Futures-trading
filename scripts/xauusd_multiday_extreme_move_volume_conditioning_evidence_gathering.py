"""XAU/USD track (RESEARCH_RULES.md v22.135+) -- the volume-conditioning
refinement that turned MNQ's own multi-day extreme-move reversal
candidate into this program's own strongest MARGINAL lead (v22.133-135:
HIGH accompanying volume marks genuine capitulation, decisively the
best subset in both blocks, 10/10 CPCV paths correctly signed),
applied fresh to XAU/USD -- even though the UNCONDITIONED base
construction was already tested and found NULL on gold (v22.130). This
is a genuinely fresh question: does volume discriminate a real subset
even where the pooled/unconditioned effect showed nothing? Built
independently, not assumed to transfer, per Part I Sec 2/22's own
cross-asset-independence requirement.

Disclosed data-quality note: XAU/USD's own volume is broker-specific
(Dukascopy tick-count), not a consolidated tape (Part I Sec 3) -- used
here for exploratory conditioning only, as already established practice
elsewhere in this program.

Construction: identical logic to the MNQ version. Causal 3-day-window
z-scored extreme return (top/bottom decile); causal 3-day cumulative
volume, z-scored against a trailing 60-day distribution; events split
into within-pooled-sample volume terciles; fade-direction net P&L and
MAE/MFE compared at a 3-day hold (matching MNQ's own now-preferred
holding period, v22.132).

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis. Uses the full pooled 2020-2025 sample
directly (matching the MNQ version's own CPCV-style pooled-sample
convention, appropriate given the expected small per-tercile n).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, WINDOW_DAYS, ZSCORE_TRAILING_DAYS, build_signal
from xauusd_continuation_after_absorption_evidence_gathering import build_ny_session

HOLD_DAYS = 3
ROUND_TURN_COST = 0.0  # gross only in this first pass; net-of-real-spread is a natural follow-up
BLOCK_SIZE = 5


def build_daily(ny: pd.DataFrame) -> pd.DataFrame:
    daily = ny.groupby("trade_date").agg(close=("close", "last"), high=("high", "max"),
                                          low=("low", "min"), volume=("volume", "sum"))
    daily.index = pd.to_datetime(daily.index)
    return daily.sort_index()


def build_volume_zscore(daily_volume: pd.Series) -> pd.Series:
    window_sum = daily_volume.rolling(WINDOW_DAYS).sum()
    trailing_mean = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean().shift(1)
    trailing_std = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    return (window_sum - trailing_mean) / trailing_std


def main():
    print("Loading XAU/USD Dukascopy corpus (2020-2025)...")
    full = load_range("2020-01-01", "2025-12-31")
    ny = build_ny_session(full)
    daily = build_daily(ny)
    signal = build_signal(daily["close"])
    vol_z = build_volume_zscore(daily["volume"])

    valid = signal.dropna(subset=["z"])
    lo, hi = valid["z"].quantile(EXTREME_DECILE), valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    print(f"n extreme events (pooled 2020-2025): {len(events):,}")

    vol_lo, vol_hi = events["vol_z"].quantile(1 / 3), events["vol_z"].quantile(2 / 3)
    idx_pos = {ts: i for i, ts in enumerate(daily.index)}
    n = len(daily)

    for name, mask in [("LOW volume", events["vol_z"] <= vol_lo),
                        ("MID volume", (events["vol_z"] > vol_lo) & (events["vol_z"] < vol_hi)),
                        ("HIGH volume", events["vol_z"] >= vol_hi)]:
        sub = events.loc[mask]
        mae_list, mfe_list, pnl_list = [], [], []
        for ts, row in sub.iterrows():
            pos = idx_pos.get(ts)
            if pos is None or pos + HOLD_DAYS >= n:
                continue
            fade_dir = -row["direction"]
            entry_price = daily["close"].iloc[pos]
            window = daily.iloc[pos + 1:pos + 1 + HOLD_DAYS]
            if len(window) == 0:
                continue
            if fade_dir == 1:
                mfe = window["high"].max() - entry_price
                mae = entry_price - window["low"].min()
            else:
                mfe = entry_price - window["low"].min()
                mae = window["high"].max() - entry_price
            exit_price = window["close"].iloc[-1]
            pnl_list.append((exit_price - entry_price) * fade_dir)
            mae_list.append(max(mae, 0.0))
            mfe_list.append(max(mfe, 0.0))
        if len(pnl_list) < 10:
            print(f"  {name}: n={len(pnl_list)} (too few, skipped)")
            continue
        pnl_arr, mae_arr, mfe_arr = np.array(pnl_list), np.array(mae_list), np.array(mfe_list)
        ratio = mfe_arr.mean() / mae_arr.mean() if mae_arr.mean() > 0 else float("nan")
        res = block_bootstrap_mean(pnl_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        print(f"  {name}: n={len(pnl_arr)}, MFE/MAE={ratio:.3f}, mean gross P&L={pnl_arr.mean():+.3f} "
              f"(p={res.p_value:.4f}), win_rate={(pnl_arr>0).mean():.1%}")

    print("\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("Tests whether volume-conditioning rescues the multi-day extreme-move reversal on XAU/USD,")
    print("even though the unconditioned base construction was already NULL (v22.130).")


if __name__ == "__main__":
    main()
