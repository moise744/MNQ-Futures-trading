"""Discovery-phase evidence-gathering: US Dollar Index (DXY) as a cross-asset
USD-funding-conditions signal for MNQ -- a genuinely new mechanism family,
confirmed by grep to be untouched anywhere in this project's prior research
history (not implied-vol-based, not COT-positioning-based, not a calendar
event, not a technical price pattern).

Mechanism (full statement in build_dxy_dataset.py): Nasdaq-100 constituents
carry meaningful foreign-revenue exposure, and a rapidly strengthening
dollar is a well-documented signature of tightening global USD liquidity /
deleveraging pressure (BIS literature on USD as a global risk-appetite
barometer). Named loser: participants trading MNQ without reference to the
prevailing global USD liquidity regime. Two testable forms, both checked:
(1) does DXY's own trailing change predict forward MNQ returns (a leading
cross-asset signal)? (2) is the well-known SAME-period negative DXY-equity
correlation present in MNQ specifically (the premise/co-movement check,
analogous to the BTC spillover test's Check 1)?

Data: DXY (Yahoo Finance daily, this session, boundary-verified against the
documented 2021 low / 2022 high) + MNQ's own already-owned 1-minute OHLCV.
Not a pre-registered hypothesis test. Block-bootstrap significance
throughout (standing discipline this session). No decision rule. Not
logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation

DXY_PATH = "data/dxy/dxy_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading DXY daily closes...")
    dxy = pd.read_csv(DXY_PATH)
    dxy["date_only"] = pd.to_datetime(dxy["date"], utc=True).dt.date
    print(f"  {len(dxy)} DXY daily observations")

    print("\nLoading MNQ daily closes (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date
    print(f"  {len(daily)} MNQ trading days")

    panel = daily[["date_only", "close"]].merge(dxy[["date_only", "dxy_close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched calendar days")

    panel["dxy_log_ret"] = np.r_[np.nan, np.diff(np.log(panel["dxy_close"].to_numpy()))]
    panel["mnq_ret"] = np.r_[np.nan, np.diff(panel["close"].to_numpy())]

    print("\n=== Check 1 (premise): does DXY's SAME-day return correlate NEGATIVELY with MNQ's "
          "SAME-day return? (expected per documented USD-risk-asset literature) ===")
    valid_same = panel.dropna(subset=["dxy_log_ret", "mnq_ret"])
    res_same = block_bootstrap_correlation(valid_same["dxy_log_ret"].tolist(), valid_same["mnq_ret"].tolist(),
                                            block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}, "
          f"CI=[{res_same.ci_low:+.4f},{res_same.ci_high:+.4f}]")

    close_arr = panel["close"].to_numpy()
    dxy_ret_arr = panel["dxy_log_ret"].to_numpy()
    print("\n=== Check 2 (the leading claim): does DXY's trailing change predict MNQ's FORWARD "
          "return at multiple horizons? (causal trailing DXY change vs. forward MNQ return) ===")
    for label, h in HORIZONS.items():
        trailing_dxy_chg = np.r_[[np.nan] * h, np.log(panel["dxy_close"].to_numpy()[h:]) - np.log(panel["dxy_close"].to_numpy()[:-h])]
        fwd_mnq_ret = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]
        sub = pd.DataFrame({"dxy_chg": trailing_dxy_chg, "fwd_ret": fwd_mnq_ret}).dropna()
        res = block_bootstrap_correlation(sub["dxy_chg"].tolist(), sub["fwd_ret"].tolist(), block_size=h, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 3: extreme DXY-strengthening days only (top decile of 5-day DXY change) -- "
          "does the forward MNQ effect strengthen when dollar strength is unusually sharp "
          "(the 'funding stress' story should be strongest here, not in typical days)? ===")
    h = 5
    trailing_dxy_chg = np.r_[[np.nan] * h, np.log(panel["dxy_close"].to_numpy()[h:]) - np.log(panel["dxy_close"].to_numpy()[:-h])]
    fwd_mnq_ret = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]
    sub = pd.DataFrame({"date_only": panel["date_only"], "dxy_chg": trailing_dxy_chg, "fwd_ret": fwd_mnq_ret}).dropna()
    threshold = sub["dxy_chg"].quantile(0.90)
    extreme = sub[sub["dxy_chg"] >= threshold]
    print(f"  threshold (90th pct 5d DXY log-change)={threshold:.4f}, n_extreme={len(extreme)}")
    res_extreme = block_bootstrap_correlation(extreme["dxy_chg"].tolist(), extreme["fwd_ret"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  r={res_extreme.point_estimate:+.4f}, p={res_extreme.p_value:.4f}, mean fwd MNQ ret={extreme['fwd_ret'].mean():+.2f}")
    baseline_mean = sub["fwd_ret"].mean()
    print(f"  (baseline unconditional mean 5d fwd MNQ ret={baseline_mean:+.2f}, for comparison)")

    print("\n=== Check 4: regime breakdown by year, at 20d horizon ===")
    h = 20
    trailing_dxy_chg = np.r_[[np.nan] * h, np.log(panel["dxy_close"].to_numpy()[h:]) - np.log(panel["dxy_close"].to_numpy()[:-h])]
    fwd_mnq_ret = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]
    sub2 = pd.DataFrame({"date_only": panel["date_only"], "dxy_chg": trailing_dxy_chg, "fwd_ret": fwd_mnq_ret}).dropna()
    sub2["year"] = pd.to_datetime(sub2["date_only"]).dt.year
    for yr in sorted(sub2["year"].unique()):
        s = sub2[sub2["year"] == yr]
        if len(s) < 20:
            continue
        r, p = stats.pearsonr(s["dxy_chg"], s["fwd_ret"])
        print(f"  {yr}: n={len(s)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
