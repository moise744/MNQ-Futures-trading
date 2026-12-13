"""Discovery-phase evidence-gathering: Nasdaq-100 (MNQ) vs. S&P 500 (SPY)
relative strength ("tech leadership" rotation) predicting MNQ forward
returns. Genuinely new to this project (confirmed via grep) -- distinct
from the already-tested QQQE (internal cap-vs-equal-weight) and SMH
(single-sector) candidates.

Mechanism (0.6): a widely-discussed institutional rotation concept --
periods of tech/growth outperformance are framed as either self-
reinforcing (capital chasing momentum) or stretched/due for reversion.
Tested honestly for both directions.

Data: SPY (Yahoo Finance, this session) + MNQ's own already-owned OHLCV.
Not a pre-registered hypothesis test. Block-bootstrap significance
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

SPY_PATH = "data/spy/spy_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}
N_BOOTSTRAP = 5000


def main():
    print("Loading SPY and MNQ daily closes...")
    spy = pd.read_csv(SPY_PATH)
    spy["date_only"] = pd.to_datetime(spy["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = spy.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()
    panel["spy_ret_pct"] = 100 * panel["spy_close"].pct_change()
    panel["rel_strength"] = panel["mnq_ret_pct"] - panel["spy_ret_pct"]  # NQ minus SPX, same-day

    print("\n=== Data-integrity check: same-day rel_strength distribution (sanity, not the actual test) ===")
    print(f"  {panel['rel_strength'].describe().round(3).to_string()}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does a single day's rel_strength predict MNQ's FORWARD return? ===")
    panel["rel_strength_lag1"] = panel["rel_strength"].shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "rel_strength_lag1"])
        res = block_bootstrap_correlation(sub["rel_strength_lag1"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: trailing 20d accumulated relative strength (sustained leadership/laggard trend) ===")
    panel["rel_strength_20d"] = panel["rel_strength"].rolling(20).sum().shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "rel_strength_20d"])
        res = block_bootstrap_correlation(sub["rel_strength_20d"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: extreme leadership days only (top decile of 20d rel_strength), 20d forward -- "
          "should show the clearest 'stretched leadership' signal if the mechanism is real ===")
    threshold = panel["rel_strength_20d"].quantile(0.90)
    extreme = panel[panel["rel_strength_20d"] >= threshold].dropna(subset=["fwd_ret_20d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=N_BOOTSTRAP, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_20d"])["fwd_ret_20d"].mean()
    print(f"  n={len(extreme)}, mean 20d fwd ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon, rel_strength_20d ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "rel_strength_20d"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub["rel_strength_20d"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\n=== Check 5: Check 3's marginal 'hit' (p=0.0416) vs. Check 4's strongly NEGATIVE 2021 -- "
          "clustering + decile gradient before trusting it ===")
    extreme_dates = pd.to_datetime(extreme["date_only"]).sort_values().reset_index(drop=True)
    gaps = extreme_dates.diff().dt.days
    n_episodes = 1 + int((gaps > 5).sum())
    print(f"  Raw n={len(extreme)} 'extreme' days, {n_episodes} distinct episodes "
          f"(contiguous runs separated by >5 calendar days)")
    print(f"  Year distribution: {pd.to_datetime(extreme['date_only']).dt.year.value_counts().sort_index().to_dict()}")

    panel3 = panel.dropna(subset=["fwd_ret_20d", "rel_strength_20d"]).copy()
    panel3["decile"] = pd.qcut(panel3["rel_strength_20d"], 10, labels=False, duplicates="drop")
    print("  Decile gradient (decile 9 = strongest NQ-vs-SPX leadership):")
    for d in sorted(panel3["decile"].unique()):
        sub = panel3[panel3["decile"] == d]
        print(f"    decile {int(d)}: n={len(sub)}, mean fwd_20d={sub['fwd_ret_20d'].mean():+.2f}, "
              f"median={sub['fwd_ret_20d'].median():+.2f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
