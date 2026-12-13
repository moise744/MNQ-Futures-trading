"""FX & XAU/USD track -- ONE-SHOT HOLDOUT TEST, Hypothesis I execution
design, Variant C (OCO straddle + symmetric mechanism-derived stop-loss).

THIS SCRIPT SPENDS THIS TRACK'S OWN RESERVED 2025-PRESENT ONE-SHOT
HOLDOUT (RESEARCH_RULES.md 0.8). It can be run meaningfully only ONCE, ever, for
this entire track. Owner-authorized 2026-08-23 after the design was fully
finalized: 3 independently-motivated execution variants tested (A: hold
to next-day-close, p=0.0972 pooled; B: same-day exit, p=0.0876 pooled;
C: symmetric stop-loss added to A, p=0.0616 pooled -- the strongest), and
Variant C's own pooled near-miss was robustness-checked via a
leave-one-meeting-out jackknife (67/67 folds, 100% correctly signed,
tight LOO range -- matching this track's own "genuinely stable" tier, not
the fragile tier a different, unrelated family showed). No further
budget-free due diligence remained; this is the natural final step.

CONSTRUCTION: reuses phase7_hypothesis_i_oco_straddle_with_stop.py's own
run_block() function VERBATIM -- breakout=0.5xATR(20), the straddle's own
opposite-trigger stop-loss, spread-aware bid/ask-crossing costs, next-
day-close base exit -- IDENTICAL to what was tested on the dev+validation+
extension blocks. NOTHING is changed for this run. This is the entire
point of a one-shot holdout: the design was frozen before this data was
ever touched.

WINDOW: 2025-01-01 through present (today; the corpus's own most recent
available data). 6 SEP FOMC meetings fall in this window (2025-03-19,
2025-06-18, 2025-09-17, 2025-12-10, 2026-03-18, 2026-06-17) -- a small
sample, honestly disclosed as such, not grown or shrunk after seeing any
result.

Whatever this script reports is the final word on Variant C's own
holdout performance. It is not to be re-run with different parameters if
the result is disappointing (RESEARCH_RULES.md 0.7) -- report it exactly as it
comes out.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

from engine.features.significance import block_bootstrap_mean
from phase7_hypothesis_i_oco_straddle_with_stop import run_block

HOLDOUT_START, HOLDOUT_END = "2025-01-01", "2026-08-16"  # end date bounded by actual corpus coverage (verified)
PAIRS = ["usdjpy", "eurusd", "gbpusd"]


def main():
    print("=" * 78)
    print("ONE-SHOT HOLDOUT TEST -- Hypothesis I, Variant C (OCO straddle + stop-loss)")
    print("FX & XAU/USD track's reserved 2025-present holdout, RESEARCH_RULES.md 0.8")
    print("=" * 78)
    print(f"Window: {HOLDOUT_START} to {HOLDOUT_END} (bounded by actual corpus coverage)")
    print("Construction: IDENTICAL and UNCHANGED from the already-tested Variant C design.\n")

    all_traded = []
    for pair in PAIRS:
        import phase7_hypothesis_i_oco_straddle_with_stop as mod
        mod.SYMBOL = pair
        traded = run_block(HOLDOUT_START, HOLDOUT_END, f"{pair.upper()} HOLDOUT")
        traded = traded.copy()
        traded["pair"] = pair
        all_traded.append(traded)

    pooled = pd.concat(all_traded, ignore_index=True).sort_values("meeting_date").reset_index(drop=True)

    print("\n" + "=" * 78)
    print("HOLDOUT RESULT -- POOLED ACROSS ALL 3 PAIRS")
    print("=" * 78)
    for pair in PAIRS:
        sub = pooled[pooled["pair"] == pair]
        n_stopped = sub["outcome"].str.endswith("_stopped").sum() if len(sub) else 0
        print(f"  {pair.upper()}: n={len(sub)}, stopped={n_stopped}, "
              f"mean={sub['net_ret'].mean() if len(sub) else float('nan'):+.5f}, "
              f"win_rate={(sub['net_ret'] > 0).mean() if len(sub) else float('nan'):.1%}")

    n = len(pooled)
    if n == 0:
        print("\n  NO TRADES TRIGGERED IN THE HOLDOUT WINDOW.")
        return

    n_stopped_total = pooled["outcome"].str.endswith("_stopped").sum()
    mean_ret = pooled["net_ret"].mean()
    win_rate = (pooled["net_ret"] > 0).mean()
    print(f"\n  Pooled n={n}, stopped early={n_stopped_total} ({n_stopped_total/n:.1%}), "
          f"mean net log-return={mean_ret:+.5f} ({mean_ret*100:+.3f}%), win rate={win_rate:.1%}")

    if n >= 2:
        res = block_bootstrap_mean(pooled["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
        print(f"  block_bootstrap_mean: point={res.point_estimate:+.5f}, "
              f"CI=[{res.ci_low:+.5f},{res.ci_high:+.5f}], p={res.p_value:.4f}")
        print(f"  Significant at alpha=0.05? {res.p_value < 0.05}")
    else:
        print("  n<2, significance test not meaningful.")

    print("\n" + "=" * 78)
    print("COMPARISON TO THE DEV+VALIDATION+EXTENSION RESULT (2008-2024)")
    print("=" * 78)
    print("  Dev+Val+Ext (already tested): n=191, mean=+0.00145 (+0.145%), p=0.0616")
    print(f"  Holdout (2025-present, THIS RUN): n={n}, mean={mean_ret:+.5f} ({mean_ret*100:+.3f}%), "
          f"win_rate={win_rate:.1%}")

    print("\n" + "=" * 78)
    print("COMBINED (2008-present, all data now used)")
    print("=" * 78)
    import phase7_hypothesis_i_oco_straddle_with_stop as mod2
    all_dev_val_ext = []
    for pair in PAIRS:
        mod2.SYMBOL = pair
        dev = run_block(mod2.DEV_START, mod2.DEV_END, f"{pair.upper()} Dev")
        val = run_block(mod2.VAL_START, mod2.VAL_END, f"{pair.upper()} Val")
        ext = run_block(mod2.EXT_START, mod2.EXT_END, f"{pair.upper()} Ext")
        for d in (dev, val, ext):
            d = d.copy()
            d["pair"] = pair
            all_dev_val_ext.append(d)
    prior = pd.concat(all_dev_val_ext, ignore_index=True)
    full_combined = pd.concat([prior, pooled], ignore_index=True)
    full_res = block_bootstrap_mean(full_combined["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print(f"  n={len(full_combined)}, mean={full_res.point_estimate:+.5f} "
          f"({full_res.point_estimate*100:+.3f}%), p={full_res.p_value:.4f}, "
          f"CI=[{full_res.ci_low:+.5f},{full_res.ci_high:+.5f}]")
    print(f"  Significant at alpha=0.05? {full_res.p_value < 0.05}")


if __name__ == "__main__":
    main()
