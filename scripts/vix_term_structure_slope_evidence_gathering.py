"""Discovery-phase evidence-gathering: VIX term-structure slope (VIX9D -
VIX) as a forward-return signal for MNQ -- a genuinely new candidate,
confirmed via grep to be untested anywhere in this project's history,
distinct from the already-tested VIX LEVEL and the already-excluded
VIX-futures-roll-yield candidates.

Mechanism: VIX9D > VIX (near-term implied vol elevated relative to
medium-term, a "backwardated" near curve) signals acute, near-dated
stress specifically -- a different informational state than VIX's own
level, which conflates near- and medium-term expectations into one
number. Two testable forms: (1) does the slope's LEVEL predict forward
returns (e.g., inversion precedes continued weakness, or precedes
resolution/reversion once acute stress passes -- tested both directions,
not assumed), and (2) same-day premise check (does the slope correlate
contemporaneously with MNQ's own realized move, as a sanity check the
data behaves as expected).

Data: VIX9D (Yahoo Finance, this session, boundary-verified) + VIX
(already owned, `data/vix/vix_daily_2020_2023.csv`) + MNQ's own already-
owned OHLCV. Not a pre-registered hypothesis test. Block-bootstrap
significance throughout. No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

VIX9D_PATH = "data/vix9d/vix9d_daily_2020_2023.csv"
VIX_PATH = "data/vix/vix_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading VIX9D, VIX, and MNQ daily closes...")
    vix9d = pd.read_csv(VIX9D_PATH)
    vix9d["date_only"] = pd.to_datetime(vix9d["date"], utc=True).dt.date
    vix = pd.read_csv(VIX_PATH)
    vix["date_only"] = pd.to_datetime(vix["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = vix9d.merge(vix[["date_only", "vix_close"]], on="date_only", how="inner")
    panel = panel.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["slope"] = panel["vix9d_close"] - panel["vix_close"]
    print(f"  slope (VIX9D - VIX) distribution:\n{panel['slope'].describe().round(3).to_string()}")

    panel["mnq_ret"] = np.r_[np.nan, np.diff(panel["close"].to_numpy())]
    print("\n=== Check 1 (premise): does the slope correlate contemporaneously with MNQ's SAME-day "
          "return? (expected: negative -- inversion coincides with selloffs) ===")
    valid = panel.dropna(subset=["slope", "mnq_ret"])
    res_same = block_bootstrap_correlation(valid["slope"].tolist(), valid["mnq_ret"].tolist(), block_size=5,
                                            n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 2 (the actual claim): does the slope LEVEL predict FORWARD MNQ returns? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "slope"])
        res = block_bootstrap_correlation(sub["slope"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 3: extreme inversion days only (top decile of slope, i.e. most acute near-term "
          "stress) -- forward return, vs baseline ===")
    threshold = panel["slope"].quantile(0.90)
    extreme = panel[panel["slope"] >= threshold].dropna(subset=["fwd_ret_5d"])
    res_extreme = block_bootstrap_correlation(extreme["slope"].tolist(), extreme["fwd_ret_5d"].tolist(),
                                               block_size=5, n_bootstrap=5000, seed=0)
    baseline_mean = panel.dropna(subset=["fwd_ret_5d"])["fwd_ret_5d"].mean()
    print(f"  n={len(extreme)}, mean fwd 5d ret={extreme['fwd_ret_5d'].mean():+.2f} "
          f"(baseline={baseline_mean:+.2f}), r={res_extreme.point_estimate:+.4f}, p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "slope"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["slope"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
