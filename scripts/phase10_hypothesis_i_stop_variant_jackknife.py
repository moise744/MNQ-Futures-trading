"""FX & XAU/USD track, Stage 2 -- budget-free Phase 10 robustness diagnostic
on the Hypothesis I OCO-straddle-with-stop-loss (Variant C) execution
design's own pooled result (n=191, mean +0.145%, p=0.0616 -- the closest
of three tested execution variants to conventional significance).

Before any consideration of spending this track's own reserved
2025-present one-shot holdout (RESEARCH_RULES.md 0.8) on this design, apply the
SAME budget-free robustness-diagnostic standard this track has already
applied to every other "not quite significant" pooled result before
treating it as meaningful (CFNAI/RSAFS/FOMC-decision-vs-minutes families
all received a leave-one-out jackknife check; the DFII10 family's own
CPCV check revealed it was fragile despite looking similar on its face).
Hypothesis I's own execution design has not yet received this treatment.

Since all three pairs share the IDENTICAL 67 FOMC meeting dates (the same
disclosed pooled-calendar caveat already stated throughout this thread's
own reports), the correct robustness unit is the MEETING, not the
individual trade -- removing one meeting removes that meeting's own
entries from all three pairs simultaneously, exactly matching the design
already used for the FOMC decision-vs-minutes family's own
leave-one-meeting-out jackknife (phase10_fxgold_fomc_s_m_m_jackknife.py).

Diagnostic only, NOT logged against any variant budget, NOT a
re-specification of Variant C's own already-frozen construction (RESEARCH_RULES.md
0.7) -- this characterizes the existing result, it does not change it.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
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

    pooled = pd.concat(all_traded, ignore_index=True).sort_values("meeting_date").reset_index(drop=True)
    unique_meetings = sorted(pooled["meeting_date"].unique())
    n_meetings = len(unique_meetings)

    full_res = block_bootstrap_mean(pooled["net_ret"].tolist(), block_size=1, n_bootstrap=5000, seed=0)
    print("\n" + "=" * 78)
    print(f"FULL POOLED RESULT (n={len(pooled)} trades across {n_meetings} unique FOMC SEP meetings)")
    print("=" * 78)
    print(f"  mean={full_res.point_estimate:+.5f} ({full_res.point_estimate*100:+.3f}%), "
          f"p={full_res.p_value:.4f}, CI=[{full_res.ci_low:+.5f},{full_res.ci_high:+.5f}]")

    print("\n" + "=" * 78)
    print(f"LEAVE-ONE-MEETING-OUT JACKKNIFE ({n_meetings} folds, each removing 1 meeting's trades from ALL 3 pairs)")
    print("=" * 78)

    loo_means, loo_pvals = [], []
    for meeting in unique_meetings:
        subset = pooled[pooled["meeting_date"] != meeting]
        res_i = block_bootstrap_mean(subset["net_ret"].tolist(), block_size=1, n_bootstrap=500, seed=0)
        loo_means.append(res_i.point_estimate)
        loo_pvals.append(res_i.p_value)

    loo_means = np.array(loo_means)
    loo_pvals = np.array(loo_pvals)
    n_positive = int(np.sum(loo_means > 0))
    n_sig_and_positive = int(np.sum((loo_means > 0) & (loo_pvals < 0.05)))

    print(f"  LOO mean range: [{loo_means.min():+.5f}, {loo_means.max():+.5f}] "
          f"(full-sample mean: {full_res.point_estimate:+.5f})")
    print(f"  LOO mean std dev across {n_meetings} folds: {loo_means.std():.5f}")
    print(f"  Folds with positive (correctly-signed) mean: {n_positive}/{n_meetings} ({n_positive/n_meetings:.1%})")
    print(f"  Folds both positive AND independently significant (p<0.05): "
          f"{n_sig_and_positive}/{n_meetings} ({n_sig_and_positive/n_meetings:.1%})")

    # Identify which single meeting, if any, is most load-bearing for the result.
    idx_min = int(np.argmin(loo_means))
    idx_max = int(np.argmax(loo_means))
    print(f"\n  Most result-DECREASING meeting to remove: {unique_meetings[idx_min]} "
          f"(removing it drops the mean to {loo_means[idx_min]:+.5f})")
    print(f"  Most result-INCREASING meeting to remove: {unique_meetings[idx_max]} "
          f"(removing it raises the mean to {loo_means[idx_max]:+.5f})")


if __name__ == "__main__":
    main()
