"""Discovery-phase evidence-gathering: Nasdaq-100 cap-weighted vs.
equal-weight divergence (market breadth/concentration) as a forward-return
signal for MNQ -- a genuinely new candidate, confirmed via grep to be
untested anywhere in this project's history. Distinct from every prior
cross-asset candidate: this compares two different WEIGHTINGS of the SAME
underlying 100-stock universe, not an external market.

Mechanism: MNQ tracks the Nasdaq-100 CAP-weighted (concentrated in a
handful of mega-caps). QQQE tracks the SAME 100 stocks EQUAL-weighted.
The "breadth spread" = MNQ's own daily return minus QQQE's own daily
return -- a positive spread means the cap-weighted index outperformed the
equal-weight version that day, i.e. the move was concentrated in mega-caps
rather than broad-based. Real, documented market-breadth literature: narrow
(mega-cap-driven) rallies are considered less durable than broad ones.
Named loser: participants who chase a cap-weighted move without checking
whether it was broad-based or narrowly concentrated.

Data: QQQE (Yahoo Finance, this session) + MNQ's own already-owned OHLCV.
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
from engine.features.significance import block_bootstrap_mean, block_bootstrap_correlation

QQQE_PATH = "data/qqqe/qqqe_daily_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading QQQE and MNQ daily closes...")
    qqqe = pd.read_csv(QQQE_PATH)
    qqqe["date_only"] = pd.to_datetime(qqqe["date"], utc=True).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = qqqe.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["mnq_ret_pct"] = 100 * panel["close"].pct_change()
    panel["qqqe_ret_pct"] = 100 * panel["qqqe_close"].pct_change()
    panel["breadth_spread"] = panel["mnq_ret_pct"] - panel["qqqe_ret_pct"]

    print("\n=== Data-integrity check (doubles as the actual premise): does QQQE correlate strongly "
          "with MNQ's own SAME-day return? (expected: yes, strongly positive, both track Nasdaq-100) ===")
    valid_same = panel.dropna(subset=["mnq_ret_pct", "qqqe_ret_pct"])
    res_same = block_bootstrap_correlation(valid_same["mnq_ret_pct"].tolist(), valid_same["qqqe_ret_pct"].tolist(),
                                            block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={res_same.n_observations}, r={res_same.point_estimate:+.4f}, p={res_same.p_value:.4f}")

    print(f"\nBreadth spread (cap-weighted minus equal-weight daily %) distribution:\n"
          f"{panel['breadth_spread'].describe().round(3).to_string()}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does a NARROW (cap-weighted-led) day predict WEAKER forward returns "
          "(the 'narrow rallies are fragile' claim)? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "breadth_spread"])
        res = block_bootstrap_correlation(sub["breadth_spread"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: does a TRAILING 5-day accumulated breadth spread predict forward returns? "
          "(sustained narrowness, not a single day) ===")
    panel["breadth_spread_5d_sum"] = panel["breadth_spread"].rolling(5).sum().shift(1)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "breadth_spread_5d_sum"])
        res = block_bootstrap_correlation(sub["breadth_spread_5d_sum"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: extreme narrow days only (top decile of 5d accumulated breadth spread) -- "
          "should show the clearest fragility if the mechanism is real ===")
    threshold = panel["breadth_spread_5d_sum"].quantile(0.90)
    extreme = panel[panel["breadth_spread_5d_sum"] >= threshold].dropna(subset=["fwd_ret_20d"])
    res_extreme = block_bootstrap_mean(extreme["fwd_ret_20d"].tolist(), block_size=20, n_bootstrap=5000, seed=0)
    baseline = panel.dropna(subset=["fwd_ret_20d"])["fwd_ret_20d"].mean()
    print(f"  n={len(extreme)}, mean 20d fwd ret={res_extreme.point_estimate:+.2f} (baseline={baseline:+.2f}), "
          f"p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, 20d horizon, breadth_spread_5d_sum ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "breadth_spread_5d_sum"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["breadth_spread_5d_sum"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
