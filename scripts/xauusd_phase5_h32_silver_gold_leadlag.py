"""XAU/USD Phase 5 -- Hypothesis H32 (intraday silver-to-gold lead-lag)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H32_PREREGISTRATION.md`. Reuses H20's
proven construction with the opposite (co-movement/continuation) sign
convention. Nothing here may be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import load_all_trials, log_trial
from scripts.xauusd_phase5_h7_gold_silver_ratio import load_silver_range

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
PRIMARY_K = 5
SECONDARY_KS = [1, 15]
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading gold and silver (1-minute) {SAMPLE_START} -> {SAMPLE_END}...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END).set_index("timestamp")
    silver_df = load_silver_range(SAMPLE_START, SAMPLE_END).set_index("timestamp")
    print(f"  gold: {len(gold_df):,} bars   silver: {len(silver_df):,} bars")

    common_idx = gold_df.index.intersection(silver_df.index)
    print(f"  Common 1-minute timestamps: {len(common_idx):,}")
    gold = gold_df.loc[common_idx].sort_index()
    silver = silver_df.loc[common_idx].sort_index()

    silver_return = silver["close"].diff()
    gold_close_arr = gold["close"].to_numpy()
    n = len(gold_close_arr)

    results = {}
    for k in [PRIMARY_K] + SECONDARY_KS:
        fwd = np.full(n, np.nan)
        fwd[: n - k] = gold_close_arr[k:] - gold_close_arr[: n - k]
        pair = pd.DataFrame({"silver_return": silver_return.to_numpy(), "gold_fwd": fwd}).dropna()
        res = block_bootstrap_correlation(pair["silver_return"].tolist(), pair["gold_fwd"].tolist(),
                                            block_size=10, n_bootstrap=2000, seed=0)
        results[k] = (res, pair)
        marker = " <== PRIMARY" if k == PRIMARY_K else ""
        print(f"  k={k}min: n={res.n_observations:,}  r={res.point_estimate:+.5f}  "
              f"CI=[{res.ci_low:+.5f}, {res.ci_high:+.5f}]  p={res.p_value:.4f}{marker}")

    primary_result, primary_pair = results[PRIMARY_K]

    if not primary_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={primary_result.p_value:.4f} >= 0.05"
    elif primary_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={primary_result.p_value:.4f} < 0.05 but r={primary_result.point_estimate:+.5f} is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule (5-minute horizon)")
        print("=" * 70)
        trade_side = np.sign(primary_pair["silver_return"])
        signed_return = trade_side * primary_pair["gold_fwd"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=10, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        spread_arr = gold["spread"].to_numpy()
        entry_positions = primary_pair.index.to_numpy()
        entry_spread = spread_arr[entry_positions]
        exit_spread = spread_arr[entry_positions + PRIMARY_K]
        best_case = np.array([round_trip_spread_cost_points(e, x) for e, x in zip(entry_spread, exit_spread)])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={primary_result.p_value:.4f}, mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={primary_result.p_value:.4f}, mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    logged_series = primary_pair["gold_fwd"].tolist()
    log_trial(
        hypothesis_id="XAU_H32_silver_gold_intraday_leadlag",
        description="Silver 1-min return vs gold forward return at k=1/5/15 minutes, primary k=5, sign-gated "
                    "positive (co-movement continuation, within-metals-complex information transmission)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "primary_k": PRIMARY_K, "secondary_ks": SECONDARY_KS},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=primary_result.n_observations,
        sharpe_ratio=None,
        return_series=logged_series,
        return_series_horizon="5min",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    if len(logged_series) >= 3 and np.std(logged_series) > 0:
        dsr = deflated_sharpe_ratio(logged_series, trial_sharpes, n_trials=n_trials)
        print(f"  H32 Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")


if __name__ == "__main__":
    main()
