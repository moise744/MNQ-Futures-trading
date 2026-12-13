"""Pooled 3-pair significance check for the stop-loss variant
(phase7_hypothesis_i_oco_straddle_with_stop.py), head-to-head against the
already-tested Variant A (no stop, next-day close, pooled p=0.0972) and
Variant B (same-day exit, pooled p=0.0876). Stage 2 engineering, not
logged against any variant budget.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from phase7_hypothesis_i_oco_straddle_with_stop import (
    DEV_END, DEV_START, EXT_END, EXT_START, VAL_END, VAL_START, run_block,
)

PAIRS = ["usdjpy", "eurusd", "gbpusd"]


def main():
    all_traded = []
    for pair in PAIRS:
        import phase7_hypothesis_i_oco_straddle_with_stop as mod
        mod.SYMBOL = pair
        dev = run_block(DEV_START, DEV_END, f"{pair.upper()} Development")
        val = run_block(VAL_START, VAL_END, f"{pair.upper()} Validation")
        ext = run_block(EXT_START, EXT_END, f"{pair.upper()} Extension")
        combined = pd.concat([dev, val, ext], ignore_index=True)
        combined["pair"] = pair
        all_traded.append(combined)

    pooled = pd.concat(all_traded, ignore_index=True).sort_values("meeting_date")
    print("\n" + "=" * 78)
    print("WITH-STOP VARIANT -- POOLED ACROSS ALL 3 PAIRS")
    print("=" * 78)
    for pair in PAIRS:
        sub = pooled[pooled["pair"] == pair]
        n_stopped = sub["outcome"].str.endswith("_stopped").sum()
        print(f"  {pair.upper()}: n={len(sub)}, stopped={n_stopped}, mean={sub['net_ret'].mean():+.5f}, "
              f"win_rate={(sub['net_ret'] > 0).mean():.1%}")

    n_stopped_total = pooled["outcome"].str.endswith("_stopped").sum()
    print(f"\n  Pooled n={len(pooled)}, stopped early={n_stopped_total} "
          f"({n_stopped_total/len(pooled):.1%}), mean net log-return={pooled['net_ret'].mean():+.5f} "
          f"({pooled['net_ret'].mean()*100:+.3f}%), win rate={(pooled['net_ret'] > 0).mean():.1%}")
    res = block_bootstrap_mean(pooled["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
          f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
    print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")

    print("\n" + "=" * 78)
    print("HEAD-TO-HEAD: all three execution variants (identical entry, different exit/risk management)")
    print("=" * 78)
    print("  Variant A (no stop, next-day-close):  pooled n=191, mean=+0.00143 (+0.143%), p=0.0972")
    print("  Variant B (no stop, same-day exit):   pooled n=191, mean=+0.00092 (+0.092%), p=0.0876")
    print(f"  Variant C (with symmetric stop-loss): pooled n={len(pooled)}, mean={pooled['net_ret'].mean():+.5f} "
          f"({pooled['net_ret'].mean()*100:+.3f}%), p={res.p_value:.4f}")


if __name__ == "__main__":
    main()
