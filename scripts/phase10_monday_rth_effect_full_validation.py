"""Phase 10 -- Monday-RTH Effect: PSR/DSR/CPCV/PBO on the assembled V1
strategy, now that the 2025 one-shot holdout has confirmed the raw effect
(`reports/MONDAY_RTH_STRATEGY_2025_HOLDOUT_RESULTS.md`). Fills the
explicitly-disclosed gap in `strategies/monday_rth_effect_mnq/
STRATEGY_DETAILS.md` ("no full PSR/DSR/PBO/CPCV pass has been run on
this assembled strategy").

Diagnostic / Stage-2 strategy-validation work on an ALREADY-ASSEMBLED
strategy -- not a new hypothesis test, not logged against the MNQ variant
budget (same convention as every other Phase 10 CPCV/PBO diagnostic this
project has run, e.g. phase10_hypothesis_s_cpcv_corrected.py,
xauusd_phase10_h47_assembled_pbo.py).

DSR scope, stated explicitly: the project-wide aggregate DSR benchmark
(`phase5_aggregate_dsr_analysis.py`, used for H_S) is not reused here
because it has become stale since v17.4/17.8 -- its YEARS_BY_SPLIT dict
does not cover several fold_or_split strings used by trials logged since
(e.g. "2020-2024 combined (dev+validation)", the FFF-LLL family's
"dev_2020_2023_then_validation_2024"), so running it fresh would either
crash or silently misclassify newer trials. Fully modernizing that shared
script is a separate maintenance task, out of scope here to avoid scope
creep on a focused Monday-RTH validation pass. Instead, a THREAD-LEVEL DSR
is computed: the trial population is the four hypotheses that actually
built this effect (PP, QQ, RR, UU) plus the three stop-design variants
compared head-to-head in strategy assembly (V1/V2/V3) -- seven genuinely
distinct "looks" en route to this specific design. This is a narrower,
fully self-contained, and arguably MORE directly relevant DSR question
than the whole-project benchmark ("was this design's apparent quality a
product of how many ways THIS THREAD could slice the data" rather than
"does it beat 89 unrelated project-wide hypotheses") -- explicitly
disclosed as a scope choice, not presented as equivalent to H_S's own
project-wide figure.
"""
from __future__ import annotations

import json
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import (
    deflated_sharpe_ratio,
    probabilistic_sharpe_ratio,
    sharpe_ratio,
)
from engine.features.significance import block_bootstrap_mean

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
    v1 = pd.read_csv("reports/monday_rth_strategy_trade_log.csv")
    holdout = pd.read_csv("reports/monday_rth_strategy_2025_holdout_trade_log.csv")
    assembled = pd.concat([v1, holdout], ignore_index=True).sort_values("date").reset_index(drop=True)
    net = assembled["net_pts_MEDIUM"].to_numpy(dtype=float)
    n = len(net)
    print(f"Assembled Monday-RTH strategy (V1 design, 2020-2025 incl. holdout): n={n} trades\n")

    # ------------------------------------------------------------------
    # 1. PSR -- self-contained, no cross-trial dependency
    # ------------------------------------------------------------------
    print("=" * 78)
    print("1. PROBABILISTIC SHARPE RATIO (PSR vs. benchmark 0)")
    print("=" * 78)
    psr = probabilistic_sharpe_ratio(net.tolist(), benchmark_sharpe=0.0)
    print(f"  Per-trade Sharpe: {psr.sharpe_ratio:.4f}   n={psr.n_observations}   "
          f"skew={psr.skewness:+.3f}   excess kurtosis={psr.kurtosis:+.3f}")
    years_span = 6.0  # 2020-01 through 2025-12 inclusive
    bets_per_year = n / years_span
    sr_ann = sharpe_ratio(net.tolist(), periods_per_year=bets_per_year)
    print(f"  Bets/year: {bets_per_year:.2f}   Annualized Sharpe: {sr_ann:.4f}")
    print(f"  PSR(0): {psr.psr:.4f}  ({'clears' if psr.psr > 0.95 else 'does NOT clear'} the conventional 0.95 bar)")

    # ------------------------------------------------------------------
    # 2. Thread-level DSR
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("2. THREAD-LEVEL DEFLATED SHARPE RATIO (see module docstring for scope)")
    print("=" * 78)
    thread_series = load_thread_trial_series()
    v2_trades = pd.read_csv("reports/monday_rth_strategy_v2_trade_log.csv")
    v3_trades = pd.read_csv("reports/monday_rth_strategy_v3_trade_log.csv")

    trial_sharpes = {}
    for hid, s in thread_series.items():
        trial_sharpes[hid] = sharpe_ratio(s)
    trial_sharpes["V1_strategy_design (this candidate, dev+val only)"] = sharpe_ratio(v1["net_pts_MEDIUM"].tolist())
    trial_sharpes["V2_strategy_design (RTH-only ATR stop)"] = sharpe_ratio(v2_trades["net_pts_MEDIUM"].tolist())
    trial_sharpes["V3_strategy_design (fixed 2x-mean stop)"] = sharpe_ratio(v3_trades["net_pts_MEDIUM"].tolist())

    print("  Thread trial population (7 looks):")
    for hid, sr in trial_sharpes.items():
        print(f"    {hid:<55} SR={sr:+.4f}")

    dsr_result = deflated_sharpe_ratio(
        candidate_returns=net.tolist(),
        trial_sharpe_ratios=list(trial_sharpes.values()),
        n_trials=len(trial_sharpes),
    )
    print(f"\n  Expected max Sharpe under null ({dsr_result.n_trials} trials): "
          f"{dsr_result.expected_max_sharpe_under_null:.4f}")
    print(f"  Candidate (assembled V1, full 2020-2025) per-trade Sharpe: {dsr_result.sharpe_ratio:.4f}")
    print(f"  Thread-level DSR: {dsr_result.dsr:.4f}  "
          f"({'clears' if dsr_result.dsr > 0.95 else 'does NOT clear'} the conventional 0.95 bar)")

    # ------------------------------------------------------------------
    # 3. CPCV path-stability check on the assembled series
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

    # ------------------------------------------------------------------
    # 4. PBO across the three stop-design variants (was "no binding stop" selection itself overfit?)
    # ------------------------------------------------------------------
    print("\n" + "=" * 78)
    print("4. PBO -- stop-design variant selection (V1 vs V2 vs V3), aligned on V1's common 254 dev+val dates")
    print("=" * 78)
    common_dates = set(v1["date"])
    v1a = v1[v1["date"].isin(common_dates)].sort_values("date").reset_index(drop=True)
    v2a = v2_trades[v2_trades["date"].isin(common_dates)].sort_values("date").reset_index(drop=True)
    v3a = v3_trades[v3_trades["date"].isin(common_dates)].sort_values("date").reset_index(drop=True)
    assert len(v1a) == len(v2a) == len(v3a), "variant trade counts do not align after filtering to common dates"
    m = len(v1a)
    print(f"  Aligned common sample: n={m} trades")

    variant_returns = {"V1_no_binding_stop": v1a["net_pts_MEDIUM"].to_numpy(),
                        "V2_rth_only_atr_stop": v2a["net_pts_MEDIUM"].to_numpy(),
                        "V3_fixed_2x_mean_stop": v3a["net_pts_MEDIUM"].to_numpy()}
    variant_names = list(variant_returns.keys())

    pbo_group_ids = np.array_split(np.arange(m), N_GROUPS)
    pbo_splits = list(combinations(range(N_GROUPS), N_GROUPS // 2))
    print(f"  C({N_GROUPS},{N_GROUPS//2}) = {len(pbo_splits)} combinatorial IS/OOS splits")

    def sharpe_np(x: np.ndarray) -> float:
        if len(x) < 3 or x.std() == 0:
            return 0.0
        return float(x.mean() / x.std())

    is_best_counts = {name: 0 for name in variant_names}
    logits = []
    for is_blocks in pbo_splits:
        is_idx = np.concatenate([pbo_group_ids[g] for g in is_blocks])
        oos_idx = np.concatenate([pbo_group_ids[g] for g in range(N_GROUPS) if g not in is_blocks])

        is_sharpes = {name: sharpe_np(variant_returns[name][is_idx]) for name in variant_names}
        oos_sharpes = {name: sharpe_np(variant_returns[name][oos_idx]) for name in variant_names}

        oos_ranked = sorted(variant_names, key=lambda n_: oos_sharpes[n_])
        oos_rank = {name: i + 1 for i, name in enumerate(oos_ranked)}

        is_best = max(variant_names, key=lambda n_: is_sharpes[n_])
        is_best_counts[is_best] += 1
        rank_pct = oos_rank[is_best] / (len(variant_names) + 1)
        logits.append(np.log(rank_pct / (1 - rank_pct)))

    logits = np.array(logits)
    pbo = float(np.mean(logits <= 0))
    print(f"  IS-best variant frequency: {is_best_counts}")
    print(f"  Mean logit: {logits.mean():+.4f}   Median logit: {np.median(logits):+.4f}")
    print(f"  PBO (fraction of splits with logit <= 0): {pbo:.4f}  ({int(np.sum(logits<=0))}/{len(logits)})")

    print("\nDiagnostic Phase 10 strategy-validation pass. Not logged against the MNQ variant budget "
          "(assembled-strategy validation of already-closed hypotheses, not a new hypothesis test).")


if __name__ == "__main__":
    main()
