"""Phase 5 -- Hypothesis BB (secular growth in MNQ's closing-volatility
premium, 0DTE gamma-hedging flow) test. Implements EXACTLY the frozen
pre-registration in `reports/PHASE5_HYPOTHESIS_BB_PREREGISTRATION.md`.
Genuinely MNQ-native, sourced fresh via WebSearch (cited academic
literature on 0DTE index-options gamma hedging), not ported from the
XAU/USD track. Nothing here may be adjusted based on the result
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from engine.variant_budget import log_trial

SAMPLE_START = date(2020, 1, 1)
SAMPLE_END = date(2023, 12, 31)


def window_vol(df: pd.DataFrame, lo_hour: float, hi_hour: float) -> pd.Series:
    """Std of 1-minute log returns within [lo_hour, hi_hour) NY local time, per calendar day."""
    in_window = (df["ny_hour_min"] >= lo_hour) & (df["ny_hour_min"] < hi_hour)
    w = df[in_window].copy()
    w["logret"] = np.log(w["close"] / w["close"].shift(1))
    w.loc[w.groupby("ny_date").cumcount() == 0, "logret"] = np.nan
    return w.groupby("ny_date")["logret"].std()


def main():
    print(f"Loading MNQ continuous front-month {SAMPLE_START} -> {SAMPLE_END}...")
    df = load_continuous_front_month(start=SAMPLE_START, end=SAMPLE_END)
    df = df.copy()
    ny_index = df.index.tz_convert("America/New_York")
    df["ny_date"] = ny_index.date
    df["ny_hour_min"] = ny_index.hour + ny_index.minute / 60
    df["year"] = ny_index.year
    df["weekday"] = ny_index.day_name()
    print(f"  {len(df):,} minute bars loaded")

    close_vol = window_vol(df, 15.5, 16.0)   # 15:30-16:00 ET
    midday_vol = window_vol(df, 12.0, 13.0)  # 12:00-13:00 ET

    year_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["year"]
    weekday_by_date = df.drop_duplicates("ny_date").set_index("ny_date")["weekday"]
    combined = pd.DataFrame({"close_vol": close_vol, "midday_vol": midday_vol}).dropna()
    combined = combined[combined["midday_vol"] > 0]
    combined["closing_premium_ratio"] = combined["close_vol"] / combined["midday_vol"]
    combined["year"] = year_by_date.reindex(combined.index)
    combined["weekday"] = weekday_by_date.reindex(combined.index)
    combined = combined[combined["weekday"].isin(["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])]

    ratio_2020 = combined.loc[combined["year"] == 2020, "closing_premium_ratio"]
    ratio_2023 = combined.loc[combined["year"] == 2023, "closing_premium_ratio"]
    print(f"  2020 trading days: {len(ratio_2020):,}   mean closing-premium ratio: {ratio_2020.mean():.4f}")
    print(f"  2023 trading days: {len(ratio_2023):,}   mean closing-premium ratio: {ratio_2023.mean():.4f}")

    print("\n" + "=" * 70)
    print("GATE 1 -- difference: (2023 closing-premium ratio) vs (2020 closing-premium ratio)")
    print("=" * 70)
    result = block_bootstrap_difference(
        ratio_2023.tolist(), ratio_2020.tolist(),
        block_size_a=5, block_size_b=5, n_bootstrap=2000, seed=0,
    )
    print(f"  diff (2023-2020)={result.point_estimate:+.4f}  CI=[{result.ci_low:+.4f}, {result.ci_high:+.4f}]  "
          f"p={result.p_value:.4f}")

    if not result.significant_at_05:
        decision, reason = "FALSIFIED", f"p={result.p_value:.4f} >= 0.05"
    elif result.point_estimate <= 0:
        decision, reason = "FALSIFIED (wrong-signed)", \
            f"p={result.p_value:.4f} < 0.05 but diff={result.point_estimate:+.4f} is NOT positive, opposite the predicted growth direction"
    else:
        decision, reason = "SUPPORTED, DESCRIPTIVE ONLY, CORRELATIONAL (no Category B/C -- see pre-registration Section 4, no options data owned, secular trend not proven causal)", \
            f"p={result.p_value:.4f} < 0.05 and diff={result.point_estimate:+.4f} is positive, matching the predicted growth direction"

    print("\n" + "=" * 70)
    print("DECISION (frozen rule, applied exactly)")
    print("=" * 70)
    print(f"  DECISION: {decision}")
    print(f"  Reason: {reason}")

    trial = log_trial(
        hypothesis_id="H_BB_closing_vol_premium_0dte_growth",
        description="Secular growth (2020 vs 2023) in MNQ's closing-volatility premium (15:30-16:00 ET vol / "
                    "12:00-13:00 ET vol), correlational test of 0DTE gamma-hedging-flow growth, sign-gated",
        parameters={"sample_start": str(SAMPLE_START), "sample_end": str(SAMPLE_END),
                     "close_window": "15:30-16:00 ET", "reference_window": "12:00-13:00 ET"},
        fold_or_split="2020 vs 2023 (development block endpoints)",
        phase="5",
        n_bets=len(ratio_2023) + len(ratio_2020),
        sharpe_ratio=None,
        return_series=ratio_2023.tolist(),
        return_series_horizon="closing_premium_ratio_2023",
    )
    print(f"\nLogged as trial_id={trial.trial_id}")


if __name__ == "__main__":
    main()
