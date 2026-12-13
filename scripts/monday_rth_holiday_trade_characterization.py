"""Phase 10 -- Monday-RTH Effect: characterizing the 29 holiday-Monday trades
recovered by the v17.304/v17.305 correctness fix, to directly test (not merely
assert) the plausible explanation offered in
`reports/PHASE10_MONDAY_RTH_CORRECTED_FULL_VALIDATION.md` for why DSR/CPCV
weakened on the corrected sample despite a higher mean P&L: that the 29
recovered trades carry a lower win rate and fatter left tail than the rest.

Also directly answers the natural follow-up question -- if the 29 holiday
trades are excluded and DSR/CPCV recomputed on the remaining 280 (now
correctly captured via the SAME fixed fill-timing convention, not the
"documented" convention's own different fill timing), does the near-miss
shrink back toward the original figures, confirming these specific trades
are the driver rather than some other change?

Budget-free Stage 2/Phase 10 diagnostic work -- not logged against the
(already exhausted) MNQ variant budget.
"""
from __future__ import annotations

import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats as sstats

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import deflated_sharpe_ratio, probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_replay_validation import replay_bar_by_bar
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER
from scripts.phase10_monday_rth_corrected_full_validation import load_thread_trial_series

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)
N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 2.0


def describe(net: np.ndarray, label: str) -> None:
    n = len(net)
    win_rate = (net > 0).mean()
    mean = net.mean()
    std = net.std(ddof=1) if n > 1 else float("nan")
    skew = sstats.skew(net) if n > 2 else float("nan")
    kurt = sstats.kurtosis(net) if n > 3 else float("nan")
    print(f"  {label:<28} n={n:<5} win%={win_rate:6.1%}  mean={mean:+8.3f}pt  "
          f"std={std:7.2f}  skew={skew:+.3f}  ex.kurt={kurt:+.3f}  "
          f"min={net.min():+8.2f}  max={net.max():+8.2f}")


def main():
    print("Loading corrected trade series (pine_precise convention) and the pre-fix reference (documented)...")
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    result = replay_bar_by_bar(minute)
    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]

    fixed = result["pine_precise"].copy()
    fixed["net_pts_MEDIUM"] = fixed["gross_pts"] - cost_pt
    documented = result["documented"].copy()
    documented["net_pts_MEDIUM"] = documented["gross_pts"] - cost_pt

    fixed_dates = set(pd.to_datetime(fixed["date"]).dt.date)
    documented_dates = set(pd.to_datetime(documented["date"]).dt.date)
    recovered_dates = fixed_dates - documented_dates
    print(f"\nFixed sample: n={len(fixed)}   Documented (pre-fix) sample: n={len(documented)}")
    print(f"Recovered (previously-stuck) dates: n={len(recovered_dates)}")

    fixed["date_only"] = pd.to_datetime(fixed["date"]).dt.date
    holiday_mask = fixed["date_only"].isin(recovered_dates)
    holiday = fixed[holiday_mask].sort_values("date_only")
    normal = fixed[~holiday_mask]

    print("\n" + "=" * 100)
    print("1. DIRECT CHARACTERIZATION -- holiday-Monday (recovered) trades vs. the rest")
    print("=" * 100)
    describe(holiday["net_pts_MEDIUM"].to_numpy(), "Holiday Mondays (recovered)")
    describe(normal["net_pts_MEDIUM"].to_numpy(), "Normal Mondays")
    describe(fixed["net_pts_MEDIUM"].to_numpy(), "Full corrected sample")

    print("\n  Holiday Monday dates and outcomes:")
    for _, row in holiday.iterrows():
        print(f"    {row['date_only']}   net={row['net_pts_MEDIUM']:+8.2f}pt   "
              f"{'WIN' if row['net_pts_MEDIUM'] > 0 else 'loss'}")

    hol_net = holiday["net_pts_MEDIUM"].to_numpy()
    norm_net = normal["net_pts_MEDIUM"].to_numpy()
    # Two-sample bootstrap test of the difference in means.
    rng = np.random.default_rng(0)
    n_boot = 5000
    diffs = np.empty(n_boot)
    for i in range(n_boot):
        h = rng.choice(hol_net, size=len(hol_net), replace=True)
        nz = rng.choice(norm_net, size=len(norm_net), replace=True)
        diffs[i] = h.mean() - nz.mean()
    p_two_sided = 2 * min((diffs > 0).mean(), (diffs < 0).mean())
    print(f"\n  Mean(holiday) - Mean(normal) = {hol_net.mean() - norm_net.mean():+.2f}pt   "
          f"bootstrap two-sided p={p_two_sided:.4f}   "
          f"win-rate gap = {(hol_net > 0).mean() - (norm_net > 0).mean():+.1%}")

    print("\n" + "=" * 100)
    print("2. DSR/CPCV WITH HOLIDAY TRADES EXCLUDED (n=280, same fixed fill-timing convention throughout)")
    print("=" * 100)
    net_excl = normal["net_pts_MEDIUM"].to_numpy(dtype=float)
    n = len(net_excl)

    psr = probabilistic_sharpe_ratio(net_excl.tolist(), benchmark_sharpe=0.0)
    print(f"  PSR(0): {psr.psr:.4f}   per-trade Sharpe: {psr.sharpe_ratio:.4f}")

    thread_series = load_thread_trial_series()
    v1_orig = pd.read_csv("reports/monday_rth_strategy_trade_log.csv")
    v2_trades = pd.read_csv("reports/monday_rth_strategy_v2_trade_log.csv")
    v3_trades = pd.read_csv("reports/monday_rth_strategy_v3_trade_log.csv")
    trial_sharpes = {hid: sharpe_ratio(s) for hid, s in thread_series.items()}
    trial_sharpes["V1_strategy_design (ORIGINAL construction)"] = sharpe_ratio(v1_orig["net_pts_MEDIUM"].tolist())
    trial_sharpes["V2_strategy_design"] = sharpe_ratio(v2_trades["net_pts_MEDIUM"].tolist())
    trial_sharpes["V3_strategy_design"] = sharpe_ratio(v3_trades["net_pts_MEDIUM"].tolist())
    dsr_result = deflated_sharpe_ratio(candidate_returns=net_excl.tolist(),
                                        trial_sharpe_ratios=list(trial_sharpes.values()),
                                        n_trials=len(trial_sharpes))
    print(f"  Thread-level DSR (holiday trades excluded): {dsr_result.dsr:.4f}")

    group_ids = np.array_split(np.arange(n), N_GROUPS)
    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        path_net = net_excl[idx]
        if len(path_net) < 10:
            continue
        res = block_bootstrap_mean(path_net.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        results.append({"mean": res.point_estimate, "significant": significant, "material": material})
    results_df = pd.DataFrame(results)
    print(f"  CPCV: fraction of paths mean>0: {(results_df['mean'] > 0).mean():.1%}   "
          f"fraction significant+material: {(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\n" + "=" * 100)
    print("3. SUMMARY TABLE -- all three scopes side by side")
    print("=" * 100)
    print(f"  {'Scope':<40}{'n':>6}{'PSR':>10}{'DSR':>10}{'CPCV pos%':>12}")
    print(f"  {'Original (documented, pre-fix)':<40}{280:>6}{'0.9970':>10}{'0.9378':>10}{'96.4%':>12}")
    print(f"  {'Corrected (pine_precise, all 309)':<40}{309:>6}{'0.9946':>10}{'0.9071':>10}{'92.9%':>12}")
    print(f"  {'Corrected, holiday trades EXCLUDED':<40}{n:>6}{psr.psr:>10.4f}{dsr_result.dsr:>10.4f}"
          f"{(results_df['mean'] > 0).mean():>12.1%}")

    print("\nBudget-free Phase 10 diagnostic. Not logged against the MNQ variant budget.")


if __name__ == "__main__":
    main()
