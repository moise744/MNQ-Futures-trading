"""Follow-up conditioning of the multi-day extreme-move reversal
candidate (v22.128-129, MARGINAL; v22.132's own holding-period sweep
identified 3-4 days as a more defensible hold than the originally-
tested 5 days): does accompanying VOLUME distinguish a genuine
capitulation/blow-off move (high volume, more likely forced/emotional
flow that exhausts and reverses) from a low-conviction drift (low
volume, more likely to continue or simply be noise)? Never tested
before on this candidate -- an independently-motivated new dimension,
not a re-run of the already-tested clustering-ratio/GEX-regime
conditioning attempts on the unrelated MNQ_CAA1 candidate.

Construction: reuses the identical 3-day-window extreme-event
population (z-scored return, top/bottom decile) at the now-preferred
3-day hold (per v22.132); adds a causal 3-day cumulative volume,
z-scored against a trailing 60-day rolling distribution of the same
3-day volume-sum series; events split into HIGH vs LOW accompanying-
volume terciles; MAE/MFE and net P&L compared across the split.

Mechanism, named loser (Part II Sec II.6): HIGH-volume extreme moves
reflect genuine capitulation/forced liquidation (or euphoric blow-off
buying) -- a finite, exhausting kind of flow, favoring a STRONGER,
cleaner reversal with less further adverse continuation (a more
favorable MAE/MFE shape). LOW-volume extreme moves may reflect thin,
low-conviction price action more prone to noise or continuation,
favoring a WEAKER or less reliable reversal. Both tested equally.

Budget-free Discovery-phase screen (RESEARCH_RULES.md Part II Sec II.12) -- NOT a
pre-registered hypothesis, no variant budget consumed (MNQ-OHLC ledger,
2/60 used). Split-sample discipline (Part I Sec 10) applied from the
first run: dev 2020-2022, validation 2023-2025.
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
    EXTREME_DECILE, ZSCORE_TRAILING_DAYS, WINDOW_DAYS, build_daily_closes, build_signal,
)

HOLD_DAYS = 3
BLOCK_SIZE = 5
DEV_START, DEV_END = "2020-01-01", "2022-12-31"
VAL_START, VAL_END = "2023-01-01", "2025-12-31"


def build_daily_volume(rth: pd.DataFrame) -> pd.Series:
    rth = rth.copy()
    rth["trade_date"] = rth.index.date
    vol = rth.groupby("trade_date")["volume"].sum()
    vol.index = pd.to_datetime(vol.index)
    return vol.sort_index()


def build_volume_zscore(daily_volume: pd.Series) -> pd.Series:
    window_sum = daily_volume.rolling(WINDOW_DAYS).sum()
    trailing_std = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).std().shift(1)
    trailing_mean = window_sum.rolling(ZSCORE_TRAILING_DAYS, min_periods=ZSCORE_TRAILING_DAYS).mean().shift(1)
    return (window_sum - trailing_mean) / trailing_std


def run_block(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame, start: str, end: str, label: str):
    print(f"\n{'=' * 90}\n{label}\n{'=' * 90}")
    block_mask = (signal.index >= pd.Timestamp(start)) & (signal.index <= pd.Timestamp(end))
    valid = signal.loc[block_mask].dropna(subset=["z"])
    lo = valid["z"].quantile(EXTREME_DECILE)
    hi = valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])

    vol_lo = events["vol_z"].quantile(1 / 3)
    vol_hi = events["vol_z"].quantile(2 / 3)

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)

    for name, mask in [("LOW volume", events["vol_z"] <= vol_lo), ("MID volume", (events["vol_z"] > vol_lo) & (events["vol_z"] < vol_hi)),
                        ("HIGH volume", events["vol_z"] >= vol_hi)]:
        sub = events.loc[mask]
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
        if len(pnl_list) < 10:
            print(f"  {name}: n={len(pnl_list)} (too few, skipped)")
            continue
        pnl_arr, mae_arr, mfe_arr = np.array(pnl_list), np.array(mae_list), np.array(mfe_list)
        ratio = mfe_arr.mean() / mae_arr.mean() if mae_arr.mean() > 0 else float("nan")
        res = block_bootstrap_mean(pnl_arr.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        print(f"  {name}: n={len(pnl_arr)}, MFE/MAE={ratio:.3f}, mean net P&L={pnl_arr.mean():+.1f}pt "
              f"(p={res.p_value:.4f}), win_rate={(pnl_arr>0).mean():.1%}")


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    run_block(signal, vol_z, daily_hilo, DEV_START, DEV_END, "DEVELOPMENT")
    run_block(signal, vol_z, daily_hilo, VAL_START, VAL_END, "VALIDATION")

    print(f"\n{'=' * 90}\nDiscovery-phase conclusion (not a formal hypothesis; no variant budget consumed)")
    print("=" * 90)
    print("Tests whether accompanying 3-day volume discriminates the multi-day extreme-move reversal's")
    print("own MAE/MFE shape -- a genuine capitulation account vs. a low-conviction-drift account.")


if __name__ == "__main__":
    main()
