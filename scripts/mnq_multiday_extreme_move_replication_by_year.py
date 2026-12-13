"""Year-by-year replication check on the MNQ multi-day extreme-move
reversal screen (mnq_multiday_extreme_move_reversal_evidence_gathering.py)
-- warranted given the unusually large gross magnitude found (dev
~-0.004 log-return, roughly 60-75 MNQ points per trade) and the real,
significant development-block effect at both horizons, per this
program's own established practice of checking a genuinely promising
result year-by-year before further work (Part I Sec 10/11).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import to_rth
from mnq_multiday_extreme_move_reversal_evidence_gathering import build_daily_closes, build_signal, EXTREME_DECILE, BLOCK_SIZE

HORIZON = 5


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    daily_close = build_daily_closes(rth)
    signal = build_signal(daily_close)
    log_close = np.log(signal["close"])
    fwd = log_close.shift(-HORIZON) - log_close

    print(f"\n{'=' * 78}\nYear-by-year replication, 5-day horizon\n{'=' * 78}")
    for year in range(2020, 2026):
        yr_mask = signal.index.year == year
        valid = signal.loc[yr_mask].dropna(subset=["z"])
        if len(valid) < 30:
            print(f"  {year}: too few observations, skipped")
            continue
        lo = valid["z"].quantile(EXTREME_DECILE)
        hi = valid["z"].quantile(1 - EXTREME_DECILE)
        events = valid[(valid["z"] <= lo) | (valid["z"] >= hi)].copy()
        events["direction"] = np.sign(events["z"])
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = (sub_fwd * e["direction"]).tolist()
        if len(signed) < 10:
            print(f"  {year}: n={len(signed)} (too few, skipped)")
            continue
        res = block_bootstrap_mean(signed, block_size=BLOCK_SIZE, n_bootstrap=2000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"
        lean = "continuation" if res.point_estimate > 0 else "reversal"
        mean_pts = res.point_estimate * valid["close"].mean()
        print(f"  {year}: n={len(signed)}, mean={res.point_estimate:+.6f} (~{mean_pts:+.1f}pt), "
              f"p={res.p_value:.4f} [{sig}] ({lean})")


if __name__ == "__main__":
    main()
