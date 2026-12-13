"""CPCV (Combinatorial Purged Cross-Validation) path-stability check for
the multi-day extreme-move reversal candidate's own HIGH-volume subset
(v22.133-134, this program's own most well-rounded MARGINAL finding to
date: real existence, favorable MAE/MFE, confirmed cost-net profitability
in both blocks -- but not yet individually significant in validation,
n=52, a disclosed power limitation).

Follows this project's own established CPCV pattern (e.g.
`mnq_caa1_cpcv_check.py`), adapted for this candidate's own much smaller
pooled sample (n=100 HIGH-volume events, vs. MNQ_CAA1's own n=1,408):
N_GROUPS=5 (not the usual 8), giving C(5,2)=10 combinatorial paths of
~20 events each -- a disclosed adaptation to sample size, not a
methodology change. Diagnostic only, does not consume variant budget.
"""
from __future__ import annotations

import sys
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_highvol_cost_check import ROUND_TURN_COST_POINTS, HOLD_DAYS
from mnq_multiday_extreme_move_mae_mfe import build_daily_hilo
from mnq_multiday_extreme_move_reversal_evidence_gathering import EXTREME_DECILE, build_daily_closes, build_signal
from mnq_multiday_extreme_move_volume_conditioning_evidence_gathering import build_daily_volume, build_volume_zscore

N_GROUPS = 5
ALPHA = 0.05
BLOCK_SIZE = 5


def build_highvol_net_series(signal: pd.DataFrame, vol_z: pd.Series, daily_hilo: pd.DataFrame) -> pd.Series:
    """Pooled 2020-2025 net-of-cost return series for the HIGH-volume tercile -- terciles computed
    on the FULL pooled sample here (a CPCV robustness diagnostic on the already-published per-block
    result, not a re-derivation of the original per-block terciles)."""
    valid = signal.dropna(subset=["z"])
    lo, hi = valid["z"].quantile(EXTREME_DECILE), valid["z"].quantile(1 - EXTREME_DECILE)
    events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
    events["direction"] = np.sign(events["z"])
    events["vol_z"] = vol_z.reindex(events.index)
    events = events.dropna(subset=["vol_z"])
    vol_hi_thresh = events["vol_z"].quantile(2 / 3)
    high_events = events[events["vol_z"] >= vol_hi_thresh]

    idx_pos = {ts: i for i, ts in enumerate(daily_hilo.index)}
    n = len(daily_hilo)
    rows = []
    for ts, row in high_events.iterrows():
        pos = idx_pos.get(ts)
        if pos is None or pos + HOLD_DAYS >= n:
            continue
        fade_dir = -row["direction"]
        entry = daily_hilo["close"].iloc[pos]
        window = daily_hilo.iloc[pos + 1:pos + 1 + HOLD_DAYS]
        if len(window) == 0:
            continue
        exit_price = window["close"].iloc[-1]
        net = (exit_price - entry) * fade_dir - ROUND_TURN_COST_POINTS
        rows.append({"ts": ts, "net": net})
    return pd.DataFrame(rows).set_index("ts")["net"].sort_index()


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    daily_volume = build_daily_volume(rth)
    daily_hilo = build_daily_hilo(rth)
    signal = build_signal(daily_close)
    vol_z = build_volume_zscore(daily_volume)

    net_series = build_highvol_net_series(signal, vol_z, daily_hilo)
    print(f"Pooled HIGH-volume net-of-cost series: n={len(net_series)}")

    groups = np.array_split(net_series.values, N_GROUPS)
    print(f"Group sizes: {[len(g) for g in groups]}")

    n_signed, n_signed_and_sig = 0, 0
    total = 0
    for i, j in combinations(range(N_GROUPS), 2):
        path = np.concatenate([groups[i], groups[j]])
        res = block_bootstrap_mean(path.tolist(), block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        correctly_signed = res.point_estimate > 0
        sig = res.p_value < ALPHA
        total += 1
        n_signed += int(correctly_signed)
        n_signed_and_sig += int(correctly_signed and sig)
        print(f"  path ({i},{j}): n={len(path)}, mean={res.point_estimate:+.1f}pt, p={res.p_value:.4f} "
              f"[{'signed+sig' if correctly_signed and sig else 'signed' if correctly_signed else 'WRONG SIGN'}]")

    print(f"\n{n_signed}/{total} paths correctly signed ({100*n_signed/total:.1f}%)")
    print(f"{n_signed_and_sig}/{total} paths correctly signed AND individually significant ({100*n_signed_and_sig/total:.1f}%)")


if __name__ == "__main__":
    main()
