"""XAU/USD Phase 5 -- Hypothesis H1 (Spread-Spike Reversion) test.

Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H1_PREREGISTRATION.md`, written and
committed before this script was run. Nothing here may be adjusted based
on the result (RESEARCH_RULES.md 0.20) -- if the result is a null, it is reported
as a null; if it clears Category B/C, that classification is reported
exactly as the frozen decision rule (Section 8 of the pre-registration)
determines it.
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
BASELINE_WINDOW = 60          # trailing minutes, causal
SPIKE_MULTIPLIER = 3.0        # frozen, pre-registered, not fit to data
PRIMARY_HORIZON = 30          # minutes
SECONDARY_HORIZONS = [5, 15, 60]
WORST_CASE_INFLATION = 1.0    # worst-case round-trip cost = best-case * (1 + this)


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END} (development block, post-2008 per Phase 2 liquidity finding)...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df = df.set_index("timestamp")
    print(f"  {len(df):,} bars loaded")

    close = df["close"]
    open_ = df["open"]
    spread = df["spread"]

    # --- Step 1: causal trailing baseline spread (strictly excludes bar t itself) ---
    baseline = spread.shift(1).rolling(BASELINE_WINDOW, min_periods=BASELINE_WINDOW).median()

    # --- Step 2: spike events ---
    is_spike = (spread >= SPIKE_MULTIPLIER * baseline) & baseline.notna()
    n_raw_spikes = int(is_spike.sum())
    print(f"\n  Raw spike bars (spread >= {SPIKE_MULTIPLIER}x trailing {BASELINE_WINDOW}min median): {n_raw_spikes:,}")

    # --- Step 3: side = contrarian to the spike bar's own move; drop flat spike bars ---
    bar_move = close - open_
    candidate_side = -np.sign(bar_move)
    spike_positions = np.where(is_spike.to_numpy() & (bar_move.to_numpy() != 0))[0]
    print(f"  Spike bars with a non-flat directional move (usable candidates): {len(spike_positions):,}")

    # --- Step 4: bet-independence enforcement -- greedy, drop events within PRIMARY_HORIZON bars of the last accepted one ---
    accepted_positions = []
    last_accepted = -10**9
    for pos in spike_positions:
        if pos - last_accepted > PRIMARY_HORIZON:
            accepted_positions.append(pos)
            last_accepted = pos
    n_bets = len(accepted_positions)
    n_dropped_overlap = len(spike_positions) - n_bets
    print(f"  Independent bets after overlap removal: {n_bets:,} ({n_dropped_overlap:,} dropped as overlapping)")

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

    # --- Step 6: cost-net check on the primary horizon's event set ---
    print("\n" + "=" * 70)
    print("COST-NET CHECK (primary horizon)")
    print("=" * 70)
    entry_spreads = spread.to_numpy()[accepted_positions]
    exit_positions = [p + PRIMARY_HORIZON for p in accepted_positions if p + PRIMARY_HORIZON < len(spread)]
    exit_spreads = spread.to_numpy()[exit_positions]
    # align entry_spreads to the same (right-censoring-trimmed) length as exit_spreads
    entry_spreads = entry_spreads[: len(exit_spreads)]

    best_case_costs = np.array([round_trip_spread_cost_points(e, x) for e, x in zip(entry_spreads, exit_spreads)])
    worst_case_costs = best_case_costs * (1 + WORST_CASE_INFLATION)
    mean_best_case_cost = float(best_case_costs.mean())
    mean_worst_case_cost = float(worst_case_costs.mean())
    print(f"  n={len(best_case_costs):,}  mean best-case round-trip cost={mean_best_case_cost:.4f} points  "
          f"mean worst-case round-trip cost={mean_worst_case_cost:.4f} points")

    primary_result = horizon_results[f"h{PRIMARY_HORIZON}"]
    print(f"  Primary-horizon mean markout: {primary_result.point_estimate:+.4f} points")
    print(f"  Exceeds worst-case round-trip cost? {primary_result.point_estimate > mean_worst_case_cost}")

    # --- Step 7: apply the FROZEN decision rule exactly as pre-registered ---
    print("\n" + "=" * 70)
    print("DECISION (per Section 8 of the pre-registration -- applied exactly, no post-hoc adjustment)")
    print("=" * 70)
    if not primary_result.significant_at_05:
        decision = "FALSIFIED"
        reason = f"primary-horizon p={primary_result.p_value:.4f} >= 0.05"
    elif primary_result.point_estimate <= mean_worst_case_cost:
        decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
        reason = (f"p={primary_result.p_value:.4f} < 0.05, but mean markout "
                  f"{primary_result.point_estimate:.4f} does not exceed mean worst-case round-trip cost "
                  f"{mean_worst_case_cost:.4f}")
    else:
        decision = "CATEGORY C (statistically real AND cost-net tradable at minimum size)"
        reason = (f"p={primary_result.p_value:.4f} < 0.05, mean markout {primary_result.point_estimate:.4f} "
                  f"exceeds mean worst-case round-trip cost {mean_worst_case_cost:.4f}")
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    # --- Step 8: log the trial (variant budget) ---
    log_trial(
        hypothesis_id="XAU_H1_spread_spike_reversion",
        description="Contrarian reversion after a spread-spike bar (spread >= 3x trailing 60min median)",
        parameters={
            "sample_start": SAMPLE_START, "sample_end": SAMPLE_END,
            "baseline_window": BASELINE_WINDOW, "spike_multiplier": SPIKE_MULTIPLIER,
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
