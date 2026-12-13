"""Threshold-artifact-risk check (Part I Sec 11 / Part II Sec II.7) on the
program's own strongest MARGINAL MNQ candidate: the multi-day extreme-
move reversal, HIGH-volume-conditioned, 3-day hold (v22.128-135). Every
robustness check run on this candidate so far (the holding-period sweep,
v22.132; the CPCV path-stability check, v22.135) has varied a DIFFERENT
parameter -- this is the first check of the volume-conditioning cutoff
itself, which has so far only ever been tested at a fixed top-tercile
(33rd percentile) split. Does the finding depend on that exact cutoff,
or hold under reasonable perturbation?

Construction: reuses the identical 3-day-window extreme-event population,
z-scored 3-day accompanying volume, and 3-day hold verbatim; instead of
a fixed tercile split, sweeps the "HIGH volume" cutoff across five
reasonable thresholds (top 50%, 40%, 33% [the original], 25%, 20% of
each block's own volume-z distribution among extreme-move events) and
reports MFE/MAE, mean net P&L, and its own significance at each, pooled
across the full 2020-2025 sample (matching the pooling convention
already used for MNQ_CAA1's own 12-cell parameter grid, v22.9 -- out-of-
sample generalization is already separately established via the
dev/validation split and CPCV, v22.128/22.135; this check is specifically
about parameter sensitivity).

Budget-free Discovery-phase diagnostic (RESEARCH_RULES.md Part II Sec II.12) --
NOT a pre-registered hypothesis, no variant budget consumed (MNQ-OHLC
ledger, 2/60 used).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import (
    EXTREME_DECILE, build_daily_closes, build_signal,
)
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import (
    build_daily_volume, build_volume_zscore,
)

HOLD_DAYS = 3
BLOCK_SIZE = 5
POOLED_START, POOLED_END = "2020-01-01", "2025-12-31"
CUTOFF_TOP_FRACTIONS = [0.50, 0.40, 1 / 3, 0.25, 0.20]  # fraction of events kept as "HIGH volume"


def evaluate_cutoff(events: pd.DataFrame, daily_hilo: pd.DataFrame, top_fraction: float):
    threshold = events["vol_z"].quantile(1 - top_fraction)
    sub = events[events["vol_z"] >= threshold]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    mae_list, mfe_list, pnl_list = [], [], []
    for ts, row in sub.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry_price = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + HOLD_DAYS]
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
    return pnl_list, mae_list, mfe_list


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    block_mask = (signal.index >= pd.Timestamp(POOLED_START)) & (signal.index <= pd.Timestamp(POOLED_END))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    print(f"Total extreme-move events (pooled 2020-2025): {len(events):,}")

    print(f"\n{'=' * 90}\nVolume-cutoff robustness grid (pooled 2020-2025, {HOLD_DAYS}-day hold)\n{'=' * 90}")
    n_signed_positive = 0
    n_significant = 0
    for frac in CUTOFF_TOP_FRACTIONS:
        pnl_list, mae_list, mfe_list = evaluate_cutoff(events, daily_hilo, frac)
        if len(pnl_list) < 15:
            print(f"  top {frac:.0%}: n={len(pnl_list)} (too few, skipped)")
            continue
        pnl_arr, mae_arr, mfe_arr = np.array(pnl_list), np.array(mae_list), np.array(mfe_list)
        ratio = mfe_arr.mean() / mae_arr.mean() if mae_arr.mean() > 0 else float("nan")
        res = block_bootstrap_mean(pnl_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        if pnl_arr.mean() > 0:
            n_signed_positive += 1
        if res.p_value < 0.05:
            n_significant += 1
        print(f"  top {frac:.0%} of vol-z (n={len(pnl_arr):,}): MFE/MAE={ratio:.3f}, "
              f"mean net P&L={pnl_arr.mean():+.1f}pt, p={res.p_value:.4f} [{sig}], "
              f"win_rate={(pnl_arr>0).mean():.1%}")

    print(f"\n{n_signed_positive}/{len(CUTOFF_TOP_FRACTIONS)} cutoffs positively signed; "
          f"{n_significant}/{len(CUTOFF_TOP_FRACTIONS)} individually significant.")
    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Threshold-artifact-risk check on the HIGH-volume conditioning cutoff itself (Part I Sec 11) --")
    print("out-of-sample generalization already separately established (dev/val split, CPCV, v22.128/135).")


if __name__ == "__main__":
    main()
