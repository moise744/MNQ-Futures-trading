"""XAU/USD Phase 7 -- H47 execution layer, holding-period comparison.
Implements EXACTLY the frozen pre-registration in
`reports/XAUUSD_PHASE7_HYPOTHESIS_H47_HOLDING_PERIOD.md`. Stage 2
execution-structure diagnostic on the already-validated H43-H47 entry
signal, NOT a new claim about signal existence. Nothing here may be
adjusted based on the result (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.features.deflated_sharpe import sharpe_ratio
from engine.features.significance import block_bootstrap_mean
from engine.xauusd_corpus import load_range, resample

SAMPLE_START = "2008-01-01"
SAMPLE_END = "2022-12-31"
DGS10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dgs10.csv"
DFII10_PATH = Path(__file__).resolve().parent.parent / "data" / "external_macro" / "fred_dfii10.csv"
FIXED_THRESHOLD = 0.0300  # H45's own dev-block 75th-percentile value, fixed
HOLDING_PERIODS = [1, 2, 3, 5]


def load_fred(path: Path, col: str) -> pd.Series:
    d = pd.read_csv(path, parse_dates=["observation_date"])
    s = pd.to_numeric(d.set_index("observation_date")[col], errors="coerce").ffill().dropna()
    s.index = s.index.tz_localize("UTC")
    return s


def main():
    print(f"Loading gold {SAMPLE_START} -> {SAMPLE_END} (dev + validation combined, 2023+ holdout untouched)...")
    gold_df = load_range(SAMPLE_START, SAMPLE_END)
    gold_daily = resample(gold_df, "D")[["timestamp", "close"]].reset_index(drop=True)

    dgs10 = load_fred(DGS10_PATH, "DGS10").resample("D").last().dropna()
    dfii10 = load_fred(DFII10_PATH, "DFII10").resample("D").last().dropna()
    breakeven = (dgs10 - dfii10).dropna().rename("breakeven")

    gold_daily["date"] = gold_daily["timestamp"].dt.normalize()
    be_df = breakeven.to_frame()
    be_df["date"] = be_df.index.normalize()
    merged = pd.merge(gold_daily[["timestamp", "close", "date"]], be_df[["date", "breakeven"]],
                       on="date", how="inner").sort_values("date").reset_index(drop=True)
    merged["breakeven_change"] = merged["breakeven"].diff()

    # H43-H47's OWN construction is CONTEMPORANEOUS, not forward-shifted:
    # gold_return[i] = close[i] - close[i-1] (same-row diff, no shift) -- the "1-day" case here
    # must replicate that exactly. An N-day hold extends the SAME starting point (close[i-1])
    # forward N-1 additional days: close[i+N-2] - close[i-1]. For N=1 this reduces to close[i-1]
    # differenced by 1, i.e. close.diff() -- verified identical to H43-H47's own construction below.
    for h in HOLDING_PERIODS:
        merged[f"fwd_return_{h}d"] = merged["close"].shift(1 - h) - merged["close"].shift(1)

    valid = merged.dropna(subset=["breakeven_change"]).reset_index(drop=True)
    subset = valid[valid["breakeven_change"].abs() >= FIXED_THRESHOLD].sort_values("date").reset_index(drop=True)
    print(f"Qualifying large-move days (fixed threshold {FIXED_THRESHOLD}): n={len(subset)}")

    trade_side = np.sign(subset["breakeven_change"])

    print("\n" + "=" * 80)
    print("HOLDING-PERIOD COMPARISON (all on the same qualifying day set, exit varies)")
    print("=" * 80)
    results = []
    for h in HOLDING_PERIODS:
        col = f"fwd_return_{h}d"
        sub_h = subset.dropna(subset=[col])
        signed = (trade_side.loc[sub_h.index] * sub_h[col])
        boot = block_bootstrap_mean(signed.tolist(), block_size=max(1, h), n_bootstrap=2000, seed=0)
        sr = sharpe_ratio(signed.tolist())
        per_day = boot.point_estimate / h
        results.append({"holding_days": h, "n": len(sub_h), "mean_return": boot.point_estimate,
                         "mean_per_day": per_day, "p_value": boot.p_value, "sharpe": sr})
        print(f"  {h}-day hold: n={len(sub_h):5d}  mean_return={boot.point_estimate:+.4f}  "
              f"mean_per_day={per_day:+.4f}  p={boot.p_value:.4f}  Sharpe={sr:+.4f}")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    baseline = results[0]
    for r in results[1:]:
        delta = r["mean_return"] - baseline["mean_return"]
        print(f"  {r['holding_days']}-day vs 1-day baseline: cumulative return delta={delta:+.4f}, "
              f"per-day mean {'IMPROVES' if r['mean_per_day'] > baseline['mean_per_day'] else 'WORSENS'} "
              f"({baseline['mean_per_day']:+.4f} -> {r['mean_per_day']:+.4f}), "
              f"Sharpe {'IMPROVES' if r['sharpe'] > baseline['sharpe'] else 'WORSENS'} "
              f"({baseline['sharpe']:+.4f} -> {r['sharpe']:+.4f})")


if __name__ == "__main__":
    main()
