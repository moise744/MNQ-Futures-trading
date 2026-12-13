"""Discovery-phase evidence-gathering: "Dr. Copper" -- copper price as a
leading indicator of industrial/economic activity, predicting MNQ forward
returns. Real, well-known macro heuristic, genuinely untested this project
(confirmed via grep).

Mechanism (0.6): copper demand leads industrial/economic activity
(construction, manufacturing, electronics all consume copper ahead of
broader economic data); a rising/falling copper price should lead broader
risk-asset sentiment. Named loser: equity participants not monitoring
industrial-commodity demand signals that price in economic conditions
before equity markets fully reflect them.

Data: copper futures (Yahoo Finance, this session, `build_copper_dataset.
py`) + MNQ's own already-owned OHLCV. Not a pre-registered hypothesis
test. Block-bootstrap significance throughout. No decision rule. Not
logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_correlation, block_bootstrap_mean

COPPER_PATH = "data/copper/copper_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}
N_BOOTSTRAP = 5000


def main():
    print("Loading copper and MNQ daily closes...")
    copper = pd.read_csv(COPPER_PATH)
    copper["date_only"] = pd.to_datetime(copper["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = copper.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()
    panel["copper_ret_pct"] = 100 * panel["copper_close"].pct_change()

    print("\n=== Data-integrity check: same-day copper vs. MNQ correlation (expected positive if copper "
          "genuinely tracks broad risk sentiment; not required to be strong for the LEAD claim to hold) ===")
    valid_same = panel.dropna(subset=["mnq_ret_pct", "copper_ret_pct"])
    res_same = block_bootstrap_correlation(valid_same["copper_ret_pct"].tolist(), valid_same["mnq_ret_pct"].tolist(),
                                            block_size=5, n_bootstrap=N_BOOTSTRAP, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does copper's PAST return (1d lag) predict MNQ's FORWARD return (the lead claim)? ===")
    panel["copper_ret_lag1"] = panel["copper_ret_pct"].shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "copper_ret_lag1"])
        res = block_bootstrap_correlation(sub["copper_ret_lag1"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: trailing 20d accumulated copper trend (sustained industrial-demand signal) ===")
    panel["copper_trend_20d"] = panel["copper_ret_pct"].rolling(20).sum().shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "copper_trend_20d"])
        res = block_bootstrap_correlation(sub["copper_trend_20d"].tolist(), sub[col].tolist(), block_size=max(h, 1),
                                           n_bootstrap=N_BOOTSTRAP, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: extreme copper-weakness days only (bottom decile of 20d trend), 60d forward -- "
          "should show the clearest 'copper leads a downturn' signal if the mechanism is real ===")
    threshold = panel["copper_trend_20d"].quantile(0.10)
    extreme = panel[panel["copper_trend_20d"] <= threshold].dropna(subset=["fwd_ret_60d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_60d"].tolist(), block_size=60, n_bootstrap=N_BOOTSTRAP, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_60d"])["fwd_ret_60d"].mean()
    print(f"  n={len(extreme)}, mean 60d fwd ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 60d horizon, copper_trend_20d ===")
    panel2 = panel.dropna(subset=["fwd_ret_60d", "copper_trend_20d"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 30:
            continue
        r, p = stats.pearsonr(sub["copper_trend_20d"], sub["fwd_ret_60d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
