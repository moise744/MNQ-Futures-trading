"""XAU/USD Phase 6 -- Hypothesis H23 (weekly-trend-conditioned large-move
continuation) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H23_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import deflated_sharpe_ratio, sharpe_ratio
from engine.features.significance import block_bootstrap_difference, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, resample
from engine.xauusd_variant_budget import load_all_trials, log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
BASELINE_WINDOW = 60
MOVE_MULTIPLIER = 4.0
REGIME_LOOKBACK_WEEKS = 12
PRIMARY_HORIZON = 5
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)

    # --- Weekly trend regime, causal (week-end-labeled, merge_asof backward) ---
    weekly = resample(df, "W")[["timestamp", "close"]].rename(columns={"close": "week_close"})
    weekly["trend_regime"] = np.sign(weekly["week_close"] - weekly["week_close"].shift(REGIME_LOOKBACK_WEEKS))
    weekly = weekly.dropna(subset=["trend_regime"])
    print(f"  {len(weekly):,} weekly regime observations (after {REGIME_LOOKBACK_WEEKS}-week burn-in)")

    df = df.set_index("timestamp")
    close = df["close"]
    spread = df["spread"]

    # --- Large-move detection, identical to H4 ---
    logret = np.log(close / close.shift(1))
    baseline_std = logret.shift(1).rolling(BASELINE_WINDOW, min_periods=BASELINE_WINDOW).std()
    is_large_move = (logret.abs() >= MOVE_MULTIPLIER * baseline_std) & baseline_std.notna()
    move_positions = np.where(is_large_move.to_numpy())[0]
    print(f"  Raw large-move bars: {len(move_positions):,}")

    # bet-independence enforcement, identical discipline to H1/H4
    accepted_positions = []
    last_accepted = -10**9
    for pos in move_positions:
        if pos - last_accepted > PRIMARY_HORIZON:
            accepted_positions.append(pos)
            last_accepted = pos
    print(f"  Independent bets after overlap removal: {len(accepted_positions):,}")

    accepted_index = close.index[accepted_positions]
    move_side = np.sign(logret.to_numpy()[accepted_positions])

    # --- Map each event's timestamp to its causal weekly trend regime ---
    events = pd.DataFrame({"timestamp": accepted_index, "move_side": move_side})
    events = pd.merge_asof(events.sort_values("timestamp"), weekly[["timestamp", "trend_regime"]],
                            on="timestamp", direction="backward")
    events = events.dropna(subset=["trend_regime"]).reset_index(drop=True)
    print(f"  Events with a valid causal weekly regime: {len(events):,}")

    fwd_close = close.shift(-PRIMARY_HORIZON)
    exit_spread = spread.shift(-PRIMARY_HORIZON)
    events["signed_continuation"] = events["move_side"] * (
        fwd_close.reindex(events["timestamp"]).to_numpy() - close.reindex(events["timestamp"]).to_numpy()
    )
    events["entry_spread"] = spread.reindex(events["timestamp"]).to_numpy()
    events["exit_spread"] = exit_spread.reindex(events["timestamp"]).to_numpy()
    events = events.dropna(subset=["signed_continuation", "exit_spread"]).reset_index(drop=True)

    events["with_trend"] = events["move_side"] == events["trend_regime"]
    with_trend = events[events["with_trend"]]
    against_trend = events[~events["with_trend"]]
    print(f"  With-trend events: {len(with_trend):,}   Against-trend events: {len(against_trend):,}")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- difference(with-trend continuation, against-trend continuation) -- requires p<0.05 AND positive")
    print("=" * 70)
    diff_result = block_bootstrap_difference(
        with_trend["signed_continuation"].tolist(), against_trend["signed_continuation"].tolist(),
        block_size_a=5, block_size_b=5, n_bootstrap=2000, seed=0,
    )
    print(f"  mean with-trend={with_trend['signed_continuation'].mean():+.4f}  "
          f"mean against-trend={against_trend['signed_continuation'].mean():+.4f}")
    print(f"  diff={diff_result.point_estimate:+.4f}  CI=[{diff_result.ci_low:+.4f}, {diff_result.ci_high:+.4f}]  "
          f"p={diff_result.p_value:.4f}")

    gate1_pass = diff_result.significant_at_05 and diff_result.point_estimate > 0
    if not diff_result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={diff_result.p_value:.4f} >= 0.05"
    elif diff_result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={diff_result.p_value:.4f} < 0.05 but diff is NOT positive"
    else:
        print("\n" + "=" * 70)
        print("GATE 2 -- with-trend group cost-net check")
        print("=" * 70)
        gate2_result = block_bootstrap_mean(with_trend["signed_continuation"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  p={gate2_result.p_value:.4f}")

        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(with_trend["entry_spread"], with_trend["exit_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_cost}")

        if gate2_result.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={diff_result.p_value:.4f}, with-trend mean {gate2_result.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={diff_result.p_value:.4f}, with-trend mean {gate2_result.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H23_weekly_trend_conditioned_large_move",
        description="Large-move (H4 construction) continuation, with-trend vs against-trend (12-week weekly regime), directionally gated",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "regime_lookback_weeks": REGIME_LOOKBACK_WEEKS,
                     "move_multiplier": MOVE_MULTIPLIER, "primary_horizon": PRIMARY_HORIZON},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=diff_result.n_observations,
        sharpe_ratio=None,
        return_series=with_trend["signed_continuation"].tolist(),
        return_series_horizon="h5_with_trend",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")

    print("\n" + "=" * 70)
    print("DSR CHECK (mandatory per standing requirement)")
    print("=" * 70)
    trials = load_all_trials()
    trial_sharpes = [sharpe_ratio(t.return_series) for t in trials if t.return_series and len(t.return_series) >= 3]
    n_trials = len(trials)
    h23_series = with_trend["signed_continuation"].tolist()
    if len(h23_series) >= 3 and np.std(h23_series) > 0:
        dsr = deflated_sharpe_ratio(h23_series, trial_sharpes, n_trials=n_trials)
        print(f"  H23 with-trend Sharpe = {dsr.sharpe_ratio:+.5f}")
        print(f"  Naive PSR (vs SR=0) = {dsr.psr_result.psr:.4f}")
        print(f"  Expected max SR under null (N={n_trials}) = {dsr.expected_max_sharpe_under_null:+.5f}")
        print(f"  DSR = {dsr.dsr:.4f}")
    else:
        print("  Series too degenerate for a meaningful Sharpe/DSR computation.")


if __name__ == "__main__":
    main()
