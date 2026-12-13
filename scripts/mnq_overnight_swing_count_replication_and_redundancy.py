"""Follow-up diligence on the overnight swing-point-density -> forward
RTH-range magnitude finding (v22.372, two-gate pass): (1) year-by-year
replication (Part I Sec 11), (2) a redundancy check against the already-
validated overnight-RANGE magnitude classifier (v22.185), which might
mechanically correlate with swing density (a choppier overnight session
could simply also have a wider high-low range)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_difference
from mnq_overnight_swing_count_rth_evidence_gathering import build_daily


def main():
    print("Loading MNQ continuous front-month OHLCV corpus (cached after first load)...")
    full = load_continuous_front_month(roll_adjust=True)
    print("Building daily panel with overnight K=3 swing-point counts...")
    daily = build_daily(full)
    daily["year"] = [d.year for d in daily.index]

    print(f"\n{'=' * 90}\nYear-by-year replication (Question A: swing density -> forward RTH range)\n{'=' * 90}")
    for yr in sorted(daily["year"].unique()):
        sub = daily[daily["year"] == yr]
        if len(sub) < 60:
            print(f"  {yr}: too few obs ({len(sub)}), skipping")
            continue
        terciles = sub["swing_density"].quantile([1 / 3, 2 / 3])
        low = sub[sub["swing_density"] <= terciles.iloc[0]]
        high = sub[sub["swing_density"] > terciles.iloc[1]]
        if len(low) < 15 or len(high) < 15:
            print(f"  {yr}: too few per-tercile obs, skipping")
            continue
        res = block_bootstrap_difference(high["rth_range"].tolist(), low["rth_range"].tolist(), block_size_a=5, block_size_b=5, n_bootstrap=3000, seed=0)
        sig = "SIGNIFICANT" if res.p_value < 0.05 else "ns"
        print(f"  {yr}: n_low={len(low)}, n_high={len(high)}, LOW_mean={low['rth_range'].mean():.1f}pt, "
              f"HIGH_mean={high['rth_range'].mean():.1f}pt, diff={res.point_estimate:+.2f}, p={res.p_value:.4f} [{sig}]")

    # Redundancy check against the already-validated overnight-range magnitude classifier (v22.185)
    print(f"\n{'=' * 90}\nRedundancy check: swing_density vs. overnight RANGE (v22.185's own classifier)\n{'=' * 90}")
    idx_ny = full.index.tz_convert("America/New_York")
    full2 = full.copy()
    full2.index = idx_ny
    full2["date"] = full2.index.date
    full2 = full2.sort_index()
    rth_start_time, rth_end_time = pd.Timestamp("09:30").time(), pd.Timestamp("16:00").time()
    trading_dates = sorted(daily.index)
    overnight_range = {}
    for i in range(1, len(trading_dates)):
        today = trading_dates[i]
        prior_day = trading_dates[i - 1]
        start_ts = pd.Timestamp.combine(prior_day, rth_end_time).tz_localize("America/New_York")
        end_ts = pd.Timestamp.combine(today, rth_start_time).tz_localize("America/New_York")
        window = full2.loc[start_ts:end_ts]
        window = window[(window.index > start_ts) & (window.index < end_ts)]
        if len(window) == 0:
            continue
        overnight_range[today] = window["high"].max() - window["low"].min()
    daily["overnight_range"] = pd.Series(overnight_range)
    valid = daily.dropna(subset=["overnight_range", "swing_density"])
    r = np.corrcoef(valid["swing_density"], valid["overnight_range"])[0, 1]
    print(f"  n={len(valid):,}, Pearson r(swing_density, overnight_range) = {r:.4f}, r^2 = {r**2:.4f}")


if __name__ == "__main__":
    main()
