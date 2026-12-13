"""XAU/USD Phase 5 -- Hypothesis H2 (Asian-session -> London-session return
relationship) test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H2_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
MAX_PAIRING_GAP_HOURS = 20
WORST_CASE_INFLATION = 1.0


def contiguous_blocks(df: pd.DataFrame, label_col: str, target_label: str) -> pd.DataFrame:
    """Detect contiguous runs of `target_label` in chronological order.
    Returns one row per block: start_ts, end_ts, start_close, end_close, ret."""
    is_target = df[label_col] == target_label
    block_change = (is_target != is_target.shift(1, fill_value=False))
    block_id = block_change.cumsum()
    blocks = (
        df[is_target]
        .assign(block_id=block_id[is_target])
        .groupby("block_id")
        .agg(start_ts=("timestamp", "first"), end_ts=("timestamp", "last"),
             start_close=("close", "first"), end_close=("close", "last"))
    )
    blocks["ret"] = blocks["end_close"] - blocks["start_close"]
    return blocks.reset_index(drop=True)


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    print(f"  {len(df):,} bars loaded")

    print("Labeling sessions (Asia/Tokyo, Europe/London, America/New_York; DST-aware)...")
    df["session"] = session_label(df["timestamp"])
    print(df["session"].value_counts().to_string())

    tokyo_blocks = contiguous_blocks(df, "session", "tokyo")
    london_blocks = contiguous_blocks(df, "session", "london")
    print(f"\n  Tokyo blocks: {len(tokyo_blocks):,}   London blocks: {len(london_blocks):,}")

    # --- Pair each Tokyo block with the NEXT London block starting after it, within the gap bound ---
    london_starts = pd.DatetimeIndex(london_blocks["start_ts"])
    pairs = []
    for _, tb in tokyo_blocks.iterrows():
        candidates_idx = london_starts.searchsorted(tb["end_ts"], side="right")
        if candidates_idx >= len(london_blocks):
            continue
        lb = london_blocks.iloc[candidates_idx]
        gap_hours = (lb["start_ts"] - tb["end_ts"]).total_seconds() / 3600
        if 0 <= gap_hours <= MAX_PAIRING_GAP_HOURS:
            pairs.append({
                "tokyo_end": tb["end_ts"], "asian_return": tb["ret"],
                "london_start": lb["start_ts"], "london_return": lb["ret"],
                "london_entry_close": lb["start_close"], "london_exit_close": lb["end_close"],
            })
    pairs_df = pd.DataFrame(pairs)
    print(f"  Qualifying pairs (gap <= {MAX_PAIRING_GAP_HOURS}h): {len(pairs_df):,} "
          f"({len(tokyo_blocks) - len(pairs_df):,} Tokyo blocks unpaired/dropped)")

    # --- Gate 1: correlation test ---
    print("\n" + "=" * 70)
    print("GATE 1 -- correlation(asian_return, london_return)")
    print("=" * 70)
    corr_result = block_bootstrap_correlation(
        pairs_df["asian_return"].tolist(), pairs_df["london_return"].tolist(),
        block_size=5, n_bootstrap=2000, seed=0,
    )
    print(f"  n={corr_result.n_observations}  r={corr_result.point_estimate:+.4f}  "
          f"CI=[{corr_result.ci_low:+.4f}, {corr_result.ci_high:+.4f}]  p={corr_result.p_value:.4f}  "
          f"significant={corr_result.significant_at_05}")
    if corr_result.point_estimate > 0:
        print("  Sign: POSITIVE -> would support CONTINUATION mechanism (2a)")
    else:
        print("  Sign: NEGATIVE -> would support REVERSAL mechanism (2b)")

    decision = "FALSIFIED"
    reason = f"Gate 1 p={corr_result.p_value:.4f} >= 0.05"
    gate2_result = None
    mean_worst_case_cost = None

    if corr_result.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- implied trading rule: trade_side = sign(correlation) * sign(asian_return)")
        print("=" * 70)
        corr_sign = np.sign(corr_result.point_estimate)
        trade_side = corr_sign * np.sign(pairs_df["asian_return"])
        signed_return = trade_side * pairs_df["london_return"]
        gate2_result = block_bootstrap_mean(signed_return.tolist(), block_size=5, n_bootstrap=2000, seed=0)
        print(f"  n={gate2_result.n_observations}  mean={gate2_result.point_estimate:+.4f}  "
              f"CI=[{gate2_result.ci_low:+.4f}, {gate2_result.ci_high:+.4f}]  p={gate2_result.p_value:.4f}")

        entry_spread = df.set_index("timestamp")["spread"].reindex(pairs_df["london_start"]).to_numpy()
        spread_by_ts = df.set_index("timestamp")["spread"]
        exit_spreads = []
        for _, row in pairs_df.iterrows():
            # nearest bar at/before the block's recorded end close (use asof lookup)
            exit_spreads.append(spread_by_ts.asof(row["london_start"]))
        entry_spreads_list = entry_spread.tolist()
        best_case = np.array([round_trip_spread_cost_points(e, x) for e, x in zip(entry_spreads_list, exit_spreads)])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_worst_case_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_worst_case_cost:.4f} points")
        print(f"  Exceeds cost? {gate2_result.point_estimate > mean_worst_case_cost}")

        if gate2_result.point_estimate > mean_worst_case_cost:
            decision = "CATEGORY C (statistically real AND cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} "
                      f"exceeds cost {mean_worst_case_cost:.4f}")
        else:
            decision = "CATEGORY B (statistically real, NOT cost-net tradable)"
            reason = (f"Gate 1 p={corr_result.p_value:.4f}, Gate 2 mean {gate2_result.point_estimate:.4f} "
                      f"does not exceed cost {mean_worst_case_cost:.4f}")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H2_asian_london_session_relationship",
        description="Correlation between Asian-session and next London-session return; sign not presupposed",
        parameters={
            "sample_start": SAMPLE_START, "sample_end": SAMPLE_END,
            "max_pairing_gap_hours": MAX_PAIRING_GAP_HOURS,
        },
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=corr_result.n_observations,
        sharpe_ratio=None,
        return_series=pairs_df["london_return"].tolist(),
        return_series_horizon="session_pair",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
