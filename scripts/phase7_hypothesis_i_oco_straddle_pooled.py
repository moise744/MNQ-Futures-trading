"""FX & XAU/USD track, Stage 2 (Strategy Engineering) -- pooled 3-pair
significance check for the Hypothesis I OCO-straddle execution design
(phase7_hypothesis_i_oco_straddle_execution.py), reusing that script's own
unmodified functions for all three pairs, then testing the POOLED trade
series (n=USD/JPY + EUR/USD + GBP/USD) for significance -- a single,
better-powered test of whether this identical, unmodified execution
design nets a real edge across major USD pairs, rather than three
separate underpowered per-pair reads.

Not a re-specification of the design tested per-pair (RESEARCH_RULES.md 0.7) --
the breakout multiplier (0.5xATR), reference price, and cost model are
all identical and unchanged; only the STATISTICAL AGGREGATION is new.
Stage 2 engineering, not logged against any pair's variant budget.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from phase7_hypothesis_i_oco_straddle_execution import (
    DEV_END, DEV_START, EXT_END, EXT_START, VAL_END, VAL_START, run_block,
)

PAIRS = ["usdjpy", "eurusd", "gbpusd"]


def main():
    all_traded = []
    for pair in PAIRS:
        import phase7_hypothesis_i_oco_straddle_execution as mod
        mod.SYMBOL = pair
        dev_df = run_block(DEV_START, DEV_END, f"{pair.upper()} Development")
        val_df = run_block(VAL_START, VAL_END, f"{pair.upper()} Validation")
        ext_df = run_block(EXT_START, EXT_END, f"{pair.upper()} Extension (2021-2024)")
        combined = pd.concat([dev_df, val_df, ext_df], ignore_index=True)
        traded = combined[combined["net_ret"].notna()].copy()
        traded["pair"] = pair
        all_traded.append(traded)

    pooled = pd.concat(all_traded, ignore_index=True).sort_values("meeting_date")
    print("\n" + "=" * 78)
    print("POOLED ACROSS ALL 3 PAIRS")
    print("=" * 78)
    for pair in PAIRS:
        sub = pooled[pooled["pair"] == pair]
        print(f"  {pair.upper()}: n={len(sub)}, mean={sub['net_ret'].mean():+.5f}, "
              f"win_rate={(sub['net_ret'] > 0).mean():.1%}")

    print(f"\n  Pooled n={len(pooled)}, mean net log-return={pooled['net_ret'].mean():+.5f} "
          f"({pooled['net_ret'].mean()*100:+.3f}%), win rate={(pooled['net_ret'] > 0).mean():.1%}, "
          f"total={pooled['net_ret'].sum():+.5f}")

    res = block_bootstrap_mean(pooled["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
          f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
    print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")


if __name__ == "__main__":
    main()
