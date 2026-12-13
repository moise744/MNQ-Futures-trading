"""Phase 10 -- Monday-RTH Effect: PSR/DSR/CPCV re-validation on the
CORRECTED trade construction (`monday_rth_replay_validation.py`'s own
"pine_precise" convention: process_orders_on_close-equivalent fills AND the
robust nyHour>=16 exit condition), following the two real bugs found and
fixed in `reports/PHASE10_MONDAY_RTH_REPLAY_VALIDATION.md`.

The original `phase10_monday_rth_effect_full_validation.py` (2026-08-14)
ran this exact same methodology on the KNOWN-BUGGY 280/306-trade
construction (documented entry-open/exit-close convention, which the
deployed script never actually achieves, and which silently drops 29
holiday Mondays as stuck-forever positions). This script reuses the
IDENTICAL methodology -- same N_GROUPS, same ALPHA, same thread-level DSR
trial population (PP/QQ/RR/UU raw-edge hypotheses + V1/V2/V3 stop-design
comparison, unchanged -- this fix does not touch stop DESIGN, only
entry/exit TIMING) -- applied to the corrected 309-trade series.

SCOPE, disclosed explicitly: this script re-validates PSR, thread-level
DSR, and CPCV on the corrected ASSEMBLED strategy. It does NOT re-run the
PBO stop-variant comparison (V1 vs V2 vs V3) -- that check specifically
targets STOP-DESIGN robustness, uses V2/V3's own trade logs (not yet
re-derived under this same fill-timing/exit-condition fix), and is left
as a legitimate, separate future step rather than silently mixed with
corrected V1 data. The ALREADY-published PBO=0.5429 figure stands,
disclosed as still referring to the pre-fix construction.

Budget-free Stage 2/Phase 10 validation work -- not logged against the
(already exhausted) MNQ variant budget.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.deflated_sharpe import deflated_sharpe_ratio, probabilistic_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from scripts.monday_rth_replay_validation import replay_bar_by_bar
from scripts.monday_rth_strategy_backtest import COST_TIERS_PT, PRIMARY_COST_TIER

LOG_PATH = Path(__file__).resolve().parent.parent / "reports" / "variant_budget_log.jsonl"
THREAD_HYPOTHESIS_IDS = {
    "H_PP_monday_weekend_effect",
    "H_QQ_reverse_monday_effect_2024_validation",
    "H_RR_monday_effect_decomposition",
    "H_UU_monday_premarket_vs_rth",
}
N_GROUPS = 8
ALPHA = 0.05
MATERIALITY_FLOOR = 2.0
SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2025, 12, 31)


def build_corrected_v1_series() -> pd.DataFrame:
    """Reuses the already-verified replay engine (RESEARCH_RULES.md 0.11) to
    produce the corrected 'pine_precise' trade series, with the same
    net_pts_MEDIUM-style columns the original validation script expects."""
    minute = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    result = replay_bar_by_bar(minute)
    trades = result["pine_precise"].copy()
    cost_pt = COST_TIERS_PT[PRIMARY_COST_TIER]
    trades["net_pts_MEDIUM"] = trades["gross_pts"] - cost_pt
    return trades.sort_values("date").reset_index(drop=True)


def load_thread_trial_series() -> dict[str, list[float]]:
    series_by_hid = {}
    with open(LOG_PATH, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if d["hypothesis_id"] in THREAD_HYPOTHESIS_IDS:
                series_by_hid[d["hypothesis_id"]] = [v for v in (d.get("return_series") or []) if v is not None]
    missing = THREAD_HYPOTHESIS_IDS - set(series_by_hid)
    if missing:
        raise RuntimeError(f"Could not find logged return_series for: {missing}")
    return series_by_hid


def main():
    print("Building CORRECTED V1 trade series (pine_precise convention: process_orders_on_close-equivalent "
          "fills + robust nyHour>=16 exit)...")
    assembled = build_corrected_v1_series()
    net = assembled["net_pts_MEDIUM"].to_numpy(dtype=float)
    n = len(net)
    print(f"Corrected assembled Monday-RTH strategy, 2020-2025: n={n} trades "
          f"(vs. 306 previously reported on the known-buggy construction)\n")

    # ------------------------------------------------------------------
    # 1. PSR
    # ------------------------------------------------------------------
    print("=" * 78)
    print("1. PROBABILISTIC SHARPE RATIO (PSR vs. benchmark 0) -- CORRECTED SERIES")
    print("=" * 78)
    psr = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"  Per-trade Sharpe: {psr.sharpe_ratio:.4f}   n={psr.n_observations}   "
          f"skew={psr.skewness:+.3f}   excess kurtosis={psr.kurtosis:+.3f}")
    years_span = 6.0
    bets_per_year = n / years_span
    sr_ann = sharpe_ratio(net.tolist(), periods_per_year=bets_per_year)
    print(f"  Bets/year: {bets_per_year:.2f}   Annualized Sharpe: {sr_ann:.4f}")
    print(f"  PSR(0): {psr.psr:.4f}  ({'clears' if psr.psr > 0.95 else 'does NOT clear'} the conventional 0.95 bar)")

    # ------------------------------------------------------------------
    # 2. Thread-level DSR -- SAME trial population as the original pass (this fix is about
    #    entry/exit TIMING, not about how many "looks" were taken during discovery/stop-design)
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("2. THREAD-LEVEL DEFLATED SHARPE RATIO -- CORRECTED CANDIDATE, SAME TRIAL POPULATION")
    print("=" * 78)
    thread_series = load_thread_trial_series()
    v1_orig = pd.read_csv("reports/monday_rth_strategy_trade_log.csv")
    v2_trades = pd.read_csv("reports/monday_rth_strategy_v2_trade_log.csv")
    v3_trades = pd.read_csv("reports/monday_rth_strategy_v3_trade_log.csv")

    trial_sharpes = {}
    for hid, s in thread_series.items():
        trial_sharpes[hid] = sharpe_ratio(s)
    trial_sharpes["V1_strategy_design (ORIGINAL construction, dev+val only)"] = \
        sharpe_ratio(v1_orig["net_pts_MEDIUM"].tolist())
    trial_sharpes["V2_strategy_design (RTH-only ATR stop)"] = sharpe_ratio(v2_trades["net_pts_MEDIUM"].tolist())
    trial_sharpes["V3_strategy_design (fixed 2x-mean stop)"] = sharpe_ratio(v3_trades["net_pts_MEDIUM"].tolist())

    print("  Thread trial population (7 looks, unchanged from the original pass):")
    for hid, sr in trial_sharpes.items():
        print(f"    {hid:<55} SR={sr:+.4f}")

    dsr_result = deflated_sharpe_ratio(
        candidate_returns=net.tolist(),
        trial_sharpe_ratios=list(trial_sharpes.values()),
        n_trials=len(trial_sharpes),
    )
    print(f"\n  Expected max Sharpe under null ({dsr_result.n_trials} trials): "
          f"{dsr_result.expected_max_sharpe_under_null:.4f}")
    print(f"  Candidate (CORRECTED V1, full 2020-2025) per-trade Sharpe: {dsr_result.sharpe_ratio:.4f}")
    print(f"  Thread-level DSR: {dsr_result.dsr:.4f}  "
          f"({'clears' if dsr_result.dsr > 0.95 else 'does NOT clear'} the conventional 0.95 bar)")

    # ------------------------------------------------------------------
    # 3. CPCV path-stability on the corrected series
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print(f"3. CPCV PATH-STABILITY -- {N_GROUPS} chronological groups, C({N_GROUPS},2) combinatorial 2-group paths")
    print("=" * 78)
    group_ids = np.array_split(np.arange(n), N_GROUPS)
    group_of = np.empty(n, dtype=int)
    for g, idx in enumerate(group_ids):
        group_of[idx] = g

    results = []
    for test_groups in combinations(range(N_GROUPS), 2):
        idx = np.concatenate([group_ids[g] for g in test_groups])
        path_net = net[idx]
        if len(path_net) < 10:
            continue
        res = block_bootstrap_mean(path_net.tolist(), block_size=1, n_bootstrap=2000, seed=0)
        significant = res.p_value < ALPHA and res.point_estimate > 0
        material = res.point_estimate > MATERIALITY_FLOOR
        results.append({"test_groups": test_groups, "n": len(path_net),
                         "mean": res.point_estimate, "p": res.p_value,
                         "significant": significant, "material": material})

    results_df = pd.DataFrame(results)
    print(f"  {len(results_df)} combinatorial paths (of C({N_GROUPS},2)={N_GROUPS*(N_GROUPS-1)//2} possible)")
    print(f"  Mean of path means: {results_df['mean'].mean():+.2f} pts "
          f"(full-sample single-estimate: {net.mean():+.2f} pts)")
    print(f"  Std of path means: {results_df['mean'].std():.2f} pts")
    print(f"  Min/Max path mean: {results_df['mean'].min():+.2f} / {results_df['mean'].max():+.2f} pts")
    print(f"  Fraction of paths with mean > 0: {(results_df['mean'] > 0).mean():.1%}")
    print(f"  Fraction of paths individually significant (p<{ALPHA}): {results_df['significant'].mean():.1%}")
    print(f"  Fraction of paths meeting BOTH significant+material: "
          f"{(results_df['significant'] & results_df['material']).mean():.1%}")

    print("\n" + "=" * 78)
    print("SCOPE NOTE: PBO (stop-variant selection) NOT re-run here")
    print("=" * 78)
    print("  The original PBO=0.5429 figure (V1 vs V2 vs V3 stop-design comparison) is NOT re-derived in")
    print("  this pass -- it targets STOP-DESIGN robustness specifically, using V2/V3's own trade logs,")
    print("  which have not yet been re-built under this same fill-timing/exit-condition fix. Left as a")
    print("  disclosed, legitimate future step, not silently mixed with corrected V1 data here.")

    print("\nBudget-free Phase 10 re-validation on the corrected trade construction. Not logged against "
          "the MNQ variant budget.")


if __name__ == "__main__":
    main()
