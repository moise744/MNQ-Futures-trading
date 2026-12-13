"""Discovery-phase evidence-gathering: HYG-vs-IEF relative performance (a
free ETF-based credit-spread PROXY, resolving the disclosed HY-credit-spread
data blocker per RESEARCH_RULES.md 0.18 -- see `build_credit_proxy_dataset.py` for
the full disclosure) as a leading indicator for MNQ forward returns.

Mechanism (0.6): Gilchrist & Zakrajsek (2012, American Economic Review) --
credit spreads lead economic activity and equity market stress; credit
market participants price deteriorating conditions before equity markets
fully react. When HYG underperforms IEF (high-yield credit weakens relative
to duration-matched Treasuries), that is consistent with widening credit
spreads. Named loser: equity participants not monitoring credit markets,
caught by a stress episode credit flagged first.

Data: HYG + IEF (Yahoo Finance, this session) + MNQ's own already-owned
OHLCV. Not a pre-registered hypothesis test. Block-bootstrap significance
throughout. No decision rule. Not logged against the variant budget
(RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

HYG_PATH = "data/credit_proxy/hyg_daily_2020_2023.csv"
IEF_PATH = "data/credit_proxy/ief_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading HYG, IEF, and MNQ daily closes...")
    hyg = pd.read_csv(HYG_PATH)
    hyg["date_only"] = pd.to_datetime(hyg["date"], utc=True).dt.date
    ief = pd.read_csv(IEF_PATH)
    ief["date_only"] = pd.to_datetime(ief["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = daily[["date_only", "close"]].merge(hyg[["date_only", "hyg_close"]], on="date_only", how="inner")
    panel = panel.merge(ief[["date_only", "ief_close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["hyg_ret_pct"] = 100 * panel["hyg_close"].pct_change()
    panel["ief_ret_pct"] = 100 * panel["ief_close"].pct_change()
    # "Credit spread proxy change": HYG's own return minus IEF's own return -- negative means credit
    # underperformed duration-matched treasuries that day (spread-widening direction).
    panel["credit_proxy_chg"] = panel["hyg_ret_pct"] - panel["ief_ret_pct"]
    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()

    print("\n=== Data-integrity check: same-day credit_proxy_chg vs. MNQ return "
          "(expected positive -- credit stress and equity stress should coincide) ===")
    valid = panel.dropna(subset=["credit_proxy_chg", "mnq_ret_pct"])
    res_same = block_bootstrap_correlation(valid["credit_proxy_chg"].tolist(), valid["mnq_ret_pct"].tolist(),
                                            block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does credit_proxy_chg (single day) predict MNQ's FORWARD return? ===")
    panel["credit_proxy_chg_lag1"] = panel["credit_proxy_chg"].shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "credit_proxy_chg_lag1"])
        res = block_bootstrap_correlation(sub["credit_proxy_chg_lag1"].tolist(), sub[col].tolist(),
                                           block_size=max(h, 1), n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: trailing 5-day accumulated credit_proxy_chg (sustained credit deterioration) ===")
    panel["credit_proxy_chg_5d"] = panel["credit_proxy_chg"].rolling(5).sum().shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "credit_proxy_chg_5d"])
        res = block_bootstrap_correlation(sub["credit_proxy_chg_5d"].tolist(), sub[col].tolist(),
                                           block_size=max(h, 1), n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: extreme credit-deterioration days only (bottom decile of 5d credit_proxy_chg), "
          "20d forward -- should show the clearest stress-anticipation signal if the mechanism is real ===")
    threshold = panel["credit_proxy_chg_5d"].quantile(0.10)
    extreme = panel[panel["credit_proxy_chg_5d"] <= threshold].dropna(subset=["fwd_ret_20d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_20d"])["fwd_ret_20d"].mean()
    print(f"  n={len(extreme)}, mean 20d fwd ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon, credit_proxy_chg_5d ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "credit_proxy_chg_5d"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["credit_proxy_chg_5d"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 5: Check 3 (extreme-decile, POSITIVE) directly contradicts Check 4's mostly-negative "
          "full-range correlation -- reconcile via bet-independence (clustering) and decile gradient. ===")
    extreme_dates = pd.to_datetime(extreme["date_only"]).sort_values().reset_index(drop=True)
    gaps = extreme_dates.diff().dt.days
    n_episodes = 1 + int((gaps > 5).sum())
    print(f"  Raw n={len(extreme)} 'extreme' days, {n_episodes} distinct episodes "
          f"(contiguous runs separated by >5 calendar days)")
    print(f"  Year distribution: {pd.to_datetime(extreme['date_only']).dt.year.value_counts().sort_index().to_dict()}")

    panel3 = panel.dropna(subset=["fwd_ret_20d", "credit_proxy_chg_5d"]).copy()
    panel3["decile"] = pd.qcut(panel3["credit_proxy_chg_5d"], 10, labels=False, duplicates="drop")
    print("  Decile gradient (decile 0 = worst credit deterioration):")
    for d in sorted(panel3["decile"].unique()):
        sub = panel3[panel3["decile"] == d]
        print(f"    decile {int(d)}: n={len(sub)}, mean fwd_20d={sub['fwd_ret_20d'].mean():+.2f}, "
              f"median={sub['fwd_ret_20d'].median():+.2f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
