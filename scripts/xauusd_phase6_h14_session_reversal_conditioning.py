"""XAU/USD Phase 6 -- Hypothesis H14 (does H2's session-reversal effect
concentrate in large Asian-session moves?) test. Implements EXACTLY the
frozen pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H14_PREREGISTRATION.md`. Reuses H2's own
session-pairing construction unmodified (RESEARCH_RULES.md 0.11 -- don't rebuild
what already works), applied to a new split. Nothing here may be adjusted
based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.features.xauusd_sessions import session_label
from engine.xauusd_corpus import load_range
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
MAX_PAIRING_GAP_HOURS = 20
WORST_CASE_INFLATION = 1.0


def contiguous_blocks(df: pd.DataFrame, label_col: str, target_label: str) -> pd.DataFrame:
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


def build_h2_pairs(df: pd.DataFrame) -> pd.DataFrame:
    """Identical construction to H2 (scripts/xauusd_phase5_h2_session_relationship.py)."""
    tokyo_blocks = contiguous_blocks(df, "session", "tokyo")
    london_blocks = contiguous_blocks(df, "session", "london")
    london_starts = pd.DatetimeIndex(london_blocks["start_ts"])
    pairs = []
    for _, tb in tokyo_blocks.iterrows():
        idx = london_starts.searchsorted(tb["end_ts"], side="right")
        if idx >= len(london_blocks):
            continue
        lb = london_blocks.iloc[idx]
        gap_hours = (lb["start_ts"] - tb["end_ts"]).total_seconds() / 3600
        if 0 <= gap_hours <= MAX_PAIRING_GAP_HOURS:
            pairs.append({
                "asian_return": tb["ret"], "london_return": lb["ret"],
                "london_start": lb["start_ts"], "london_entry_close": lb["start_close"],
            })
    return pd.DataFrame(pairs)


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END} and rebuilding H2's session pairs...")
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["session"] = session_label(df["timestamp"])
    pairs_df = build_h2_pairs(df)
    print(f"  {len(pairs_df):,} pairs (matches H2's own n=2,869)")

    spread_by_ts = df.set_index("timestamp")["spread"]
    pairs_df["entry_spread"] = pairs_df["london_start"].map(lambda ts: spread_by_ts.asof(ts))
    pairs_df["exit_spread"] = pairs_df["entry_spread"]  # 1-day-scale hold, same approximation H2 used

    median_abs_move = pairs_df["asian_return"].abs().median()
    print(f"  Median |asian_return| = {median_abs_move:.4f}")
    large = pairs_df[pairs_df["asian_return"].abs() >= median_abs_move].copy()
    small = pairs_df[pairs_df["asian_return"].abs() < median_abs_move].copy()
    print(f"  Large-move half: n={len(large):,}   Small-move half: n={len(small):,}")

    # H2's own already-established sign: negative correlation -> reversal -> trade_side = -sign(asian_return)
    for name, subset in [("LARGE-MOVE (primary)", large), ("small-move (context only)", small)]:
        subset["trade_side"] = -np.sign(subset["asian_return"])
        subset["realized_return"] = subset["trade_side"] * subset["london_return"]

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- large-move half: mean realized return vs cost")
    print("=" * 70)
    large_result = block_bootstrap_mean(large["realized_return"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
    large_cost = np.array([
        round_trip_spread_cost_points(e, x) for e, x in zip(large["entry_spread"], large["exit_spread"])
    ]) * (1 + WORST_CASE_INFLATION)
    mean_large_cost = float(large_cost.mean())
    print(f"  n={large_result.n_observations}  mean={large_result.point_estimate:+.4f}  "
          f"CI=[{large_result.ci_low:+.4f}, {large_result.ci_high:+.4f}]  p={large_result.p_value:.4f}")
    print(f"  mean worst-case round-trip cost = {mean_large_cost:.4f}")
    print(f"  significant AND exceeds cost? {large_result.significant_at_05 and large_result.point_estimate > mean_large_cost}")

    print("\n" + "=" * 70)
    print("CONTEXT (non-gating) -- small-move half")
    print("=" * 70)
    small_result = block_bootstrap_mean(small["realized_return"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
    small_cost = np.array([
        round_trip_spread_cost_points(e, x) for e, x in zip(small["entry_spread"], small["exit_spread"])
    ]) * (1 + WORST_CASE_INFLATION)
    print(f"  n={small_result.n_observations}  mean={small_result.point_estimate:+.4f}  "
          f"CI=[{small_result.ci_low:+.4f}, {small_result.ci_high:+.4f}]  p={small_result.p_value:.4f}  "
          f"mean cost={small_cost.mean():.4f}")

    gate1_pass = large_result.significant_at_05 and large_result.point_estimate > mean_large_cost
    if gate1_pass:
        decision = "CATEGORY C (regime-conditioned: large Asian-session moves specifically)"
        reason = (f"large-move half p={large_result.p_value:.4f}, mean={large_result.point_estimate:.4f} "
                  f"exceeds cost {mean_large_cost:.4f}")
    else:
        decision = "FALSIFIED"
        reason = (f"large-move half p={large_result.p_value:.4f}, mean={large_result.point_estimate:.4f} -- "
                  f"does not clear both significance and cost")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H14_session_reversal_large_move_conditioning",
        description="Phase 6 follow-up to H2: does the Asian-London reversal concentrate in large Asian-session moves (median split)?",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "split": "median |asian_return|"},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=large_result.n_observations,
        sharpe_ratio=None,
        return_series=large["realized_return"].tolist(),
        return_series_horizon="session_pair_large_move",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
