"""XAU/USD Phase 5 -- Hypothesis H4 (large-move reversion, price-magnitude
based) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H4_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.bar_markout import compute_bar_markouts
from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
BASELINE_WINDOW = 60
MOVE_MULTIPLIER = 4.0
PRIMARY_HORIZON = 5
SECONDARY_HORIZONS = [15, 30, 60]
WORST_CASE_INFLATION = 1.0


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df = df.set_index("timestamp")
    print(f"  {len(df):,} bars loaded")

    close = df["close"]
    spread = df["spread"]

    # --- Step 1: 1-min log return + causal trailing baseline std ---
    logret = np.log(close / close.shift(1))
    baseline_std = logret.shift(1).rolling(BASELINE_WINDOW, min_periods=BASELINE_WINDOW).std()

    # --- Step 2: large-move events ---
    is_large_move = (logret.abs() >= MOVE_MULTIPLIER * baseline_std) & baseline_std.notna()
    n_raw = int(is_large_move.sum())
    print(f"\n  Raw large-move bars (|logret| >= {MOVE_MULTIPLIER}x trailing {BASELINE_WINDOW}min std): {n_raw:,}")

    # --- Step 3: side = contrarian; logret != 0 guaranteed for a qualifying large move ---
    candidate_side = -np.sign(logret)
    move_positions = np.where(is_large_move.to_numpy())[0]
    print(f"  Usable candidates: {len(move_positions):,}")

    # --- Step 4: bet-independence enforcement ---
    accepted_positions = []
    last_accepted = -10**9
    for pos in move_positions:
        if pos - last_accepted > PRIMARY_HORIZON:
            accepted_positions.append(pos)
            last_accepted = pos
    n_bets = len(accepted_positions)
    print(f"  Independent bets after overlap removal: {n_bets:,} ({len(move_positions) - n_bets:,} dropped as overlapping)")

    accepted_index = close.index[accepted_positions]
    side_series = pd.Series(candidate_side.to_numpy()[accepted_positions], index=accepted_index).astype(int)

    # --- Step 5: markouts at all horizons ---
    horizons = {f"h{PRIMARY_HORIZON}": PRIMARY_HORIZON, **{f"h{h}": h for h in SECONDARY_HORIZONS}}
    markouts = compute_bar_markouts(accepted_index, side_series, close, horizons)

    print("\n" + "=" * 70)
    print("RESULTS -- all horizons (only the primary horizon determines the decision rule)")
    print("=" * 70)
    horizon_results = {}
    for label in horizons:
        vals = [m.results[label] for m in markouts if m.results[label] is not None]
        res = block_bootstrap_mean(vals, block_size=5, n_bootstrap=2000, seed=0)
        horizon_results[label] = res
        marker = " <== PRIMARY (decision-determining)" if label == f"h{PRIMARY_HORIZON}" else ""
        print(f"  {label}: n={res.n_observations:5d}  mean={res.point_estimate:+.4f}  "
              f"CI=[{res.ci_low:+.4f}, {res.ci_high:+.4f}]  p={res.p_value:.4f}  "
              f"significant={res.significant_at_05}{marker}")

    primary_result = horizon_results[f"h{PRIMARY_HORIZON}"]
    decision = "FALSIFIED"
    reason = f"primary-horizon p={primary_result.p_value:.4f} >= 0.05"
    mean_worst_case_cost = None

    if primary_result.significant_at_05:
        print("\n" + "=" * 70)
        print("COST-NET CHECK (primary horizon)")
        print("=" * 70)
        entry_spreads = spread.to_numpy()[accepted_positions]
        exit_positions = [p + PRIMARY_HORIZON for p in accepted_positions if p + PRIMARY_HORIZON < len(spread)]
        exit_spreads = spread.to_numpy()[exit_positions]
        entry_spreads = entry_spreads[: len(exit_spreads)]
        best_case_costs = np.array([round_trip_spread_cost_points(e, x) for e, x in zip(entry_spreads, exit_spreads)])
        worst_case_costs = best_case_costs * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case_costs.mean())
        print(f"  n={len(best_case_costs):,}  mean worst-case round-trip cost={mean_worst_case_cost:.4f} points")
        print(f"  Primary-horizon mean markout: {primary_result.point_estimate:+.4f} points")
        print(f"  Exceeds cost? {primary_result.point_estimate > mean_worst_case_cost}")

        if primary_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = (f"p={primary_result.p_value:.4f}, mean {primary_result.point_estimate:.4f} "
                      f"exceeds cost {mean_worst_case_cost:.4f}")
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = (f"p={primary_result.p_value:.4f}, mean {primary_result.point_estimate:.4f} "
                      f"does not exceed cost {mean_worst_case_cost:.4f}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H4_large_move_reversion",
        description="Contrarian reversion after a large 1-min return (|logret| >= 4x trailing 60min std)",
        parameters={
            "sample_start": SAMPLE_START, "sample_end": SAMPLE_END,
            "baseline_window": BASELINE_WINDOW, "move_multiplier": MOVE_MULTIPLIER,
            "primary_horizon": PRIMARY_HORIZON,
        },
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=primary_result.n_observations,
        sharpe_ratio=None,
        return_series=[m.results[f"h{PRIMARY_HORIZON}"] for m in markouts if m.results[f"h{PRIMARY_HORIZON}"] is not None],
        return_series_horizon=f"h{PRIMARY_HORIZON}",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
