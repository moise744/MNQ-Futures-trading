"""XAU/USD Phase 5 -- Hypothesis H17 (London-open box breakout continuation)
test. Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE5_HYPOTHESIS_H17_PREREGISTRATION.md`. Nothing here may
be adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_mean
from engine.features.xauusd_cost_model import round_trip_spread_cost_points
from engine.xauusd_corpus import load_range, to_session_time
from engine.xauusd_variant_budget import log_trial

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2018-12-31"
WORST_CASE_INFLATION = 1.0


def compute_session(df: pd.DataFrame, tz: str, open_hour: float, cont_hour: float,
                     max_breakout_wait_min: int = 60) -> pd.DataFrame:
    local = to_session_time(df, tz)
    d = df.copy()
    d["local_time"] = local
    d["local_date"] = local.dt.date
    d["local_hm"] = local.dt.hour + local.dt.minute / 60

    rows = []
    for date, day_df in d.groupby("local_date"):
        day_df = day_df.sort_values("local_time")
        box = day_df[(day_df["local_hm"] >= open_hour - 5 / 60) & (day_df["local_hm"] < open_hour)]
        if box.empty:
            continue
        box_high, box_low = box["high"].max(), box["low"].min()

        post_open = day_df[(day_df["local_hm"] >= open_hour) &
                            (day_df["local_hm"] < open_hour + max_breakout_wait_min / 60)]
        breakout = post_open[(post_open["close"] > box_high) | (post_open["close"] < box_low)]
        if breakout.empty:
            continue
        b = breakout.iloc[0]
        side = 1 if b["close"] > box_high else -1

        cont_window = day_df[(day_df["local_hm"] >= cont_hour)]
        if cont_window.empty:
            continue
        end_bar = cont_window.iloc[0]

        rows.append({
            "date": date, "side": side, "breakout_close": b["close"], "breakout_spread": b["spread"],
            "end_close": end_bar["close"], "end_spread": end_bar["spread"],
        })
    result = pd.DataFrame(rows)
    if not result.empty:
        result["signed_continuation"] = result["side"] * (result["end_close"] - result["breakout_close"])
    return result


def run_and_report(events: pd.DataFrame, label: str):
    result = block_bootstrap_mean(events["signed_continuation"].tolist(), block_size=5, n_bootstrap=2000, seed=0)
    print(f"  [{label}] n={result.n_observations}  mean={result.point_estimate:+.4f}  "
          f"CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  p={result.p_value:.4f}")
    return result


def main():
    print(f"Loading {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_range(SAMPLE_START, SAMPLE_END)

    print("\nComputing London-session box/breakout/continuation events (box: 5min before 08:00 London; "
          "breakout window: 60min; continuation to 11:00 London)...")
    london = compute_session(df, "Europe/London", open_hour=8.0, cont_hour=11.0)
    print(f"  {len(london):,} qualifying London-session events")

    print("\n" + "=" * 70)
    print("GATE 1 (PRIMARY) -- London session -- requires p<0.05 AND positive (continuation)")
    print("=" * 70)
    primary = run_and_report(london, "LONDON")

    decision = "FALSIFIED"
    reason = f"p={primary.p_value:.4f} >= 0.05"
    if primary.significant_at_05 and primary.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", f"p={primary.p_value:.4f} but mean={primary.point_estimate:+.4f} is NOT positive"
    elif primary.significant_at_05:
        print("\n" + "=" * 70)
        print("GATE 2 -- cost-net check")
        print("=" * 70)
        best_case = np.array([
            round_trip_spread_cost_points(e, x) for e, x in zip(london["breakout_spread"], london["end_spread"])
        ])
        worst_case = best_case * (1 + WORST_CASE_INFLATION)
        mean_cost = float(worst_case.mean())
        print(f"  mean worst-case round-trip cost = {mean_cost:.4f}")
        print(f"  Exceeds cost? {primary.point_estimate > mean_cost}")
        if primary.point_estimate > mean_cost:
            decision, reason = "CATEGORY C", f"p={primary.p_value:.4f}, mean {primary.point_estimate:.4f} exceeds cost {mean_cost:.4f}"
        else:
            decision, reason = "CATEGORY B", f"p={primary.p_value:.4f}, mean {primary.point_estimate:.4f} does not exceed cost {mean_cost:.4f}"

    print("\n" + "=" * 70)
    print("SECONDARY (reported, non-gating) -- New York session, same construction (source's own claimed contrast)")
    print("=" * 70)
    ny = compute_session(df, "America/New_York", open_hour=9.5, cont_hour=12.5)
    print(f"  {len(ny):,} qualifying NY-session events")
    run_and_report(ny, "NEW YORK")

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly -- based on LONDON primary test only)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    log_trial(
        hypothesis_id="XAU_H17_london_box_breakout_continuation",
        description="London 08:00-open 5min-box breakout continuation to 11:00, vs NY contrast (video_transcripts-sourced claim)",
        parameters={"sample_start": SAMPLE_START, "sample_end": SAMPLE_END, "box_window": "5min pre-open", "continuation_to": "open+3h"},
        fold_or_split="development_2008_2018",
        phase="5",
        n_bets=primary.n_observations,
        sharpe_ratio=None,
        return_series=london["signed_continuation"].tolist(),
        return_series_horizon="london_box_continuation",
    )
    print("\nTrial logged to reports/xauusd_variant_budget_log.jsonl")


if __name__ == "__main__":
    main()
