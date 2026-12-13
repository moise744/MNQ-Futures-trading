"""Year-by-year replication check on the continuation-after-absorption
candidate (v22.7, PROMISING/EXPLORATORY), per the project's own recurring
discipline (Part I Sec 10/Sec 11): a pooled two-block pass is checked
against a finer per-year split before being trusted further, since
passing one split does not immunize against a finer one (see
`feedback_check_split_sample_before_trusting_pooled_result.md` and the
v20.9 split-boundary placebo diagnostic's own lesson).

Scope, deliberately narrow: the 15-minute horizon only (the one horizon
that cleared significance in both the parent screen's own dev and
validation blocks), one cell per year, 2020-2025. This is explicitly NOT
a re-test of v22.7's own two-block result, which stands unchanged
regardless of what this check finds -- and it is explicitly not a rescue
of v22.6's own REJECTED fade hypothesis, which stays closed.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from mnq_absorption_near_objective_level_evidence_gathering import (
    HIGH_VOLUME_TERCILE,
    compute_vol_ratio,
    find_absorption_tests,
)
from mnq_continuation_after_absorption_evidence_gathering import (
    compute_mae_mfe_continuation,
)
from mnq_liquidity_sweep_failure_reclaim_evidence_gathering import (
    build_prior_day_levels,
    to_rth,
)
import numpy as np

HORIZON = 15
BLOCK_SIZE = 30
YEARS = range(2020, 2026)


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    rth = to_rth(full)
    rth["trade_date"] = rth.index.date
    rth = build_prior_day_levels(rth)
    rth = compute_vol_ratio(rth)

    print(f"\nYear-by-year replication, continuation direction, horizon={HORIZON}m only\n")
    log_close = np.log(rth["close"])

    for year in YEARS:
        yr_raw = rth[rth.index.year == year]
        vol_thresh = yr_raw["vol_ratio"].dropna().quantile(HIGH_VOLUME_TERCILE)
        yr = find_absorption_tests(yr_raw, vol_thresh)
        events = yr[yr["test_dir"] != 0]
        if len(events) < 50:
            print(f"  {year}: too few events (n={len(events)}), skipping")
            continue

        fwd = log_close.shift(-HORIZON) - log_close
        sub_fwd = fwd.reindex(events.index).dropna()
        e = events.loc[sub_fwd.index]
        signed = sub_fwd * e["test_dir"]  # continuation direction
        res = block_bootstrap_mean(signed.tolist(), block_size=BLOCK_SIZE, n_bootstrap=3000, seed=0)
        sig_flag = "SIGNIFICANT" if res.p_value < 0.05 else "not significant"

        events_mae_mfe = compute_mae_mfe_continuation(rth, events).dropna(subset=["mfe_points", "mae_points"])
        mfe_mean, mae_mean = events_mae_mfe["mfe_points"].mean(), events_mae_mfe["mae_points"].mean()
        ratio = mfe_mean / mae_mean if mae_mean > 0 else float("nan")

        print(f"  {year}: n_events={len(events):,}, n_valid_fwd={len(signed):,}, "
              f"mean_signed_ret={res.point_estimate:+.6f}, p={res.p_value:.4f} [{sig_flag}], "
              f"MAE/MFE ratio={ratio:.3f}")

    print("\nInterpretation note: printed here, not computed -- read the per-year signs/significance/ratios")
    print("above directly; no aggregate summary statistic is computed to avoid a second layer of undisclosed")
    print("post-hoc selection.")


if __name__ == "__main__":
    main()
