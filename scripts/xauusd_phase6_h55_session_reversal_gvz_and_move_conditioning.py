"""XAU/USD Phase 6 -- Hypothesis H55: does H2's Asian->London session
reversal effect concentrate when BOTH a large Asian-session move (H14's
own conditioning) AND elevated priced gold-volatility (GVZ, H50's own
predictor) are present? Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE6_HYPOTHESIS_H55_PREREGISTRATION.md`, using H2's own
exact worst-case cost methodology (WORST_CASE_INFLATION=1.0, i.e.
worst_case = best_case * 2). Nothing here may be adjusted based on the
result (RESEARCH_RULES.md 0.20).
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
from scripts.xauusd_phase5_h2_session_relationship import (
    contiguous_blocks, SAMPLE_START, SAMPLE_END, MAX_PAIRING_GAP_HOURS, WORST_CASE_INFLATION,
)

GVZ_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_gvzcls.csv"


def build_pairs_with_gvz() -> pd.DataFrame:
    df = load_range(SAMPLE_START, SAMPLE_END)
    df["session"] = session_label(df["timestamp"])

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
            pairs.append({"tokyo_start": tb["start_ts"], "tokyo_end": tb["end_ts"],
                          "asian_return": tb["ret"], "london_start": lb["start_ts"],
                          "london_return": lb["ret"]})
    pairs_df = pd.DataFrame(pairs)

    gvz = pd.read_csv(GVZ_PATH).dropna(subset=["GVZCLS"])
    gvz["date"] = pd.to_datetime(gvz["observation_date"])
    gvz = gvz.sort_values("date").set_index("date")["GVZCLS"]

    gvz_vals = []
    for _, row in pairs_df.iterrows():
        cutoff = row["tokyo_start"].tz_localize(None).normalize()
        prior = gvz[gvz.index < cutoff]
        gvz_vals.append(prior.iloc[-1] if len(prior) else np.nan)
    pairs_df["gvz"] = gvz_vals

    return df, pairs_df.dropna(subset=["gvz"]).reset_index(drop=True)


def worst_case_cost(df: pd.DataFrame, subset: pd.DataFrame) -> float:
    """Identical methodology to H2's own script: best-case round-trip
    spread cost at each pair's own London-entry spread, doubled."""
    entry_spread = df.set_index("timestamp")["spread"].reindex(subset["london_start"])
    spread_by_ts = df.set_index("timestamp")["spread"]
    exit_spreads = [spread_by_ts.asof(ts) for ts in subset["london_start"]]
    best_case = np.array([round_trip_spread_cost_points(e, x)
                           for e, x in zip(entry_spread.tolist(), exit_spreads)])
    worst_case = best_case * (1 + WORST_CASE_INFLATION)
    return float(worst_case.mean())


def _self_test():
    """Boundary-case check: the combined (large-move AND high-GVZ) filter
    must select exactly the pairs meeting BOTH conditions, never either
    alone -- verified on a small synthetic panel before touching real
    logic-dependent real-data thresholds."""
    synth = pd.DataFrame({
        "asian_return": [10.0, -10.0, 2.0, -2.0],   # abs: 10,10,2,2 -> median=6.0
        "gvz": [30.0, 5.0, 30.0, 5.0],               # median=17.5
    })
    med_move = synth["asian_return"].abs().median()
    med_gvz = synth["gvz"].median()
    combined = synth[(synth["asian_return"].abs() >= med_move) & (synth["gvz"] >= med_gvz)]
    # only row 0 (|10|>=6 AND 30>=17.5) qualifies; row1 fails GVZ, row2 fails move, row3 fails both
    assert len(combined) == 1, len(combined)
    assert combined.iloc[0]["asian_return"] == 10.0
    print("Self-test passed: combined AND-filter selects only pairs meeting BOTH conditions.")


def main():
    _self_test()

    print(f"\nBuilding H2's own session pairs with joined prior-known GVZ, {SAMPLE_START} -> {SAMPLE_END}...")
    df, pairs_df = build_pairs_with_gvz()
    print(f"  Pairs with known prior GVZ: {len(pairs_df):,}")

    pairs_df["trade_side"] = -np.sign(pairs_df["asian_return"])
    pairs_df["realized"] = pairs_df["trade_side"] * pairs_df["london_return"]

    median_move = pairs_df["asian_return"].abs().median()
    median_gvz = pairs_df["gvz"].median()
    print(f"  Frozen medians: |asian_return|={median_move:.4f}  gvz={median_gvz:.4f}")

    large_move = pairs_df["asian_return"].abs() >= median_move
    high_gvz = pairs_df["gvz"] >= median_gvz
    combined = pairs_df[large_move & high_gvz]
    neither = pairs_df[~large_move & ~high_gvz]

    print(f"\n{'='*70}\nCONTEXT (non-gating): single-variable and 'neither' subsets\n{'='*70}")
    for label, sub in [("Large-move only (H14's own conditioning)", pairs_df[large_move]),
                       ("High-GVZ only", pairs_df[high_gvz]),
                       ("Neither condition met", neither)]:
        if len(sub) >= 10:
            r = block_bootstrap_mean(sub["realized"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
            print(f"  {label}: n={r.n_observations}  mean={r.point_estimate:+.4f}pt  p={r.p_value:.4f}")

    print(f"\n{'='*70}\nGATE 1 -- COMBINED SUBSET (large-move AND high-GVZ)\n{'='*70}")
    print(f"  n = {len(combined)}")
    result = block_bootstrap_mean(combined["realized"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
    cost = worst_case_cost(df, combined)
    print(f"  mean={result.point_estimate:+.4f}pt  CI=[{result.ci_low:+.4f},{result.ci_high:+.4f}]  "
          f"p={result.p_value:.4f}")
    print(f"  mean worst-case round-trip cost = {cost:.4f}pt")
    print(f"  Exceeds cost? {result.point_estimate > cost}")

    significant = result.p_value < 0.05
    exceeds_cost = result.point_estimate > cost
    if significant and exceeds_cost:
        decision = "CATEGORY C (statistically real AND cost-net tradable)"
    else:
        decision = "FALSIFIED"
    print(f"\n{'='*70}\nDECISION: {decision}\n{'='*70}")
    print(f"  Reason: significant={significant} (p={result.p_value:.4f}), exceeds_cost={exceeds_cost} "
          f"(mean={result.point_estimate:.4f} vs cost={cost:.4f})")

    log_trial(
        hypothesis_id="XAU_H55_session_reversal_gvz_and_move_conditioning",
        description="Does H2's Asian->London reversal effect concentrate when BOTH a large Asian-session "
                    "move (H14's own conditioning) AND elevated priced gold-volatility (GVZ) are present? "
                    "A combined, mechanism-motivated regime-conditioning follow-up to H2/H14.",
        parameters={"median_move": float(median_move), "median_gvz": float(median_gvz),
                    "decision": decision, "significant": bool(significant), "exceeds_cost": bool(exceeds_cost)},
        fold_or_split="development_2008_2018",
        phase="6",
        n_bets=len(combined),
        sharpe_ratio=None,
        return_series=combined["realized"].tolist(),
        return_series_horizon="session_pair",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
