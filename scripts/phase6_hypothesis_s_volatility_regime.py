"""Phase 6 -- Regime/condition discovery on Hypothesis S: does REALIZED
VOLATILITY (distinct from directional trend, already disconfirmed in
`PHASE6_HYPOTHESIS_S_REGIME_CONDITIONING.md`) explain H1 2022's weak
point? Diagnostic, exploratory (RESEARCH_RULES.md 0.20) -- not logged against
the variant budget, matching how this project has always treated
regime-discovery work on an already-validated result. Uses the current,
FULLY CORRECTED n=141 signal construction (the prior trend-regime check
used the stale n=171 sample, predating the Sunday-bug fix).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean
from scripts.phase8_hypothesis_s_full_correction_retest import build_fully_corrected_profile
from scripts.phase8_hypothesis_s_intraday_characterization import build_signal_events

VOL_WINDOW = 20  # trading days, causal trailing realized vol


def main():
    print("Loading MNQ 1-minute continuous front-month, 2020-2023 (corrected construction)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    profile = build_fully_corrected_profile(minute)
    eff = build_signal_events(profile)
    print(f"Effective bets (matches Hypothesis S's own n=141): {len(eff)}\n")

    closes = profile["close"].to_numpy()
    n = len(closes)

    # Causal trailing realized volatility: 20-day rolling std of daily point changes,
    # computed as of the day BEFORE the signal day (no lookahead -- known before entry).
    daily_changes = np.r_[np.nan, np.diff(closes)]
    realized_vol = pd.Series(daily_changes).rolling(VOL_WINDOW).std().to_numpy()
    causal_vol = np.r_[np.nan, realized_vol[:-1]]  # shift by 1: prior day's own trailing vol

    # 5-day forward return, matching H_S's own established construction.
    fwd_ret_5d = np.r_[closes[5:] - closes[:-5], [np.nan] * 5]

    idx = eff["signal_row_idx"].to_numpy()
    eff["causal_vol"] = [causal_vol[i] if i < n else np.nan for i in idx]
    eff["fwd_ret_5d"] = [fwd_ret_5d[i] if i < n else np.nan for i in idx]
    eff["year"] = pd.to_datetime(eff["date_only"]).dt.year
    eff["is_h1_2022"] = (pd.to_datetime(eff["date_only"]) >= pd.Timestamp("2021-12-29")) & \
                         (pd.to_datetime(eff["date_only"]) <= pd.Timestamp("2022-06-22"))
    eff = eff.dropna(subset=["causal_vol", "fwd_ret_5d"]).reset_index(drop=True)
    print(f"Bets with valid causal vol + fwd_ret_5d: {len(eff)}\n")

    print("=" * 70)
    print("CROSS-CHECK: was H1 2022 actually a high-realized-vol outlier period?")
    print("=" * 70)
    h1_2022 = eff[eff["is_h1_2022"]]
    rest = eff[~eff["is_h1_2022"]]
    print(f"H1 2022 bets: n={len(h1_2022)}, mean causal_vol={h1_2022['causal_vol'].mean():.2f}")
    print(f"All other bets: n={len(rest)}, mean causal_vol={rest['causal_vol'].mean():.2f}")
    print(f"H1 2022 vol percentile within full sample: "
          f"{(eff['causal_vol'] < h1_2022['causal_vol'].mean()).mean()*100:.1f}th percentile\n")

    print("=" * 70)
    print("MEDIAN SPLIT: high-vol vs low-vol regime, reversion effect comparison")
    print("=" * 70)
    median_vol = eff["causal_vol"].median()
    high_vol = eff[eff["causal_vol"] >= median_vol]
    low_vol = eff[eff["causal_vol"] < median_vol]

    for label, grp in [("HIGH vol (>= median)", high_vol), ("LOW vol (< median)", low_vol)]:
        res = block_bootstrap_mean(grp["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {label}: n={len(grp)}, mean 5d fwd return={res.point_estimate:+.2f}pt, p={res.p_value:.4f}")

    diff = high_vol["fwd_ret_5d"].mean() - low_vol["fwd_ret_5d"].mean()
    combined = high_vol["fwd_ret_5d"].tolist() + [-x for x in low_vol["fwd_ret_5d"].tolist()]
    diff_res = block_bootstrap_mean(combined, block_size=1, n_bootstrap=2000, seed=0)
    print(f"\n  Difference (high-vol - low-vol): {diff:+.2f}pt, "
          f"p={diff_res.p_value:.4f} (bootstrap on the paired-sign-flip construction)")

    print("\n" + "=" * 70)
    print("YEAR-BY-YEAR: mean causal_vol and mean 5d fwd return")
    print("=" * 70)
    for yr, grp in eff.groupby("year"):
        res = block_bootstrap_mean(grp["fwd_ret_5d"].tolist(), block_size=1, n_bootstrap=2000, seed=0) if len(grp) >= 5 else None
        p_str = f"{res.p_value:.4f}" if res else "n/a"
        print(f"  {yr}: n={len(grp)}, mean_vol={grp['causal_vol'].mean():.2f}, "
              f"mean_5d_fwd={grp['fwd_ret_5d'].mean():+.2f}pt, p={p_str}")

    print("\nDiagnostic Phase 6 regime-discovery work on an already-SUPPORTED (marginal) hypothesis. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
