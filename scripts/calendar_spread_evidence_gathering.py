"""Discovery-phase evidence-gathering: MNQ calendar-spread (roll yield /
basis) as a forward-return signal -- a genuinely new data resource for
this project (Databento's own directly-quoted spread instruments, never
previously extracted or used; `data/mnq_calendar_spread_2020_2023.csv`,
`scripts/calendar_spread_extraction.py`).

Mechanism: the calendar spread (front minus next quarterly contract price)
reflects the market's cost-of-carry -- financing rate less expected
dividend yield -- embedded in the futures curve. Real, well-documented
academic literature (Erb & Harvey 2006, "The Strategic and Tactical Value
of Commodity Futures," and the broader term-structure/roll-yield
literature) finds the LEVEL of a futures curve's backwardation/contango
predicts subsequent returns in some markets -- tested here for MNQ
specifically, not assumed. Named loser: participants who ignore the
term-structure signal embedded in the futures curve itself, a piece of
information distinct from (and structurally different in construction
from) every candidate tested in this project's cross-asset-signal
synthesis (CROSS_ASSET_SIGNAL_FORWARD_PREDICTABILITY_SYNTHESIS_2026-08-07.md)
-- this signal comes from MNQ's OWN futures curve, not an external
cross-asset time series.

Normalized as a basis (spread / front price), not the raw spread level,
since the raw level is confounded with how much the underlying moved
during that specific quarter (not a clean roll-yield measure on its own).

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
from engine.features.significance import block_bootstrap_correlation

SPREAD_PATH = "data/mnq_calendar_spread_2020_2023.csv"
HORIZONS = {"1d": 1, "5d": 5, "20d": 20, "60d": 60}


def main():
    print("Loading MNQ calendar-spread series and MNQ daily closes...")
    spread = pd.read_csv(SPREAD_PATH)
    spread["date_only"] = pd.to_datetime(spread["date_only"]).dt.date

    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    daily = daily.reset_index().rename(columns={daily.index.name or "index": "ts"})
    daily["date_only"] = daily["ts"].dt.date

    panel = spread.merge(daily[["date_only", "close"]], on="date_only", how="inner")
    panel = panel.sort_values("date_only").reset_index(drop=True)
    print(f"  {len(panel)} matched days")

    panel["basis_pct"] = 100 * panel["spread_close"] / panel["close"]
    print(f"  basis (%) distribution:\n{panel['basis_pct'].describe().round(3).to_string()}")

    close_arr = panel["close"].to_numpy()
    for label, h in HORIZONS.items():
        panel[f"fwd_ret_{label}"] = np.r_[close_arr[h:] - close_arr[:-h], [np.nan] * h]

    print("\n=== Check 1: does the basis LEVEL predict forward MNQ returns? ===")
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "basis_pct"])
        res = block_bootstrap_correlation(sub["basis_pct"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.4f},{res.ci_high:+.4f}]")

    print("\n=== Check 2: does the basis's own RECENT CHANGE (5-day) predict forward returns? ===")
    panel["basis_chg_5d"] = panel["basis_pct"].diff(5)
    for label, h in HORIZONS.items():
        col = f"fwd_ret_{label}"
        sub = panel.dropna(subset=[col, "basis_chg_5d"])
        res = block_bootstrap_correlation(sub["basis_chg_5d"].tolist(), sub[col].tolist(), block_size=h,
                                           n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(sub)}, r={res.point_estimate:+.4f}, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, basis level vs 20d forward return ===")
    panel2 = panel.dropna(subset=["fwd_ret_20d", "basis_pct"]).copy()
    panel2["year"] = pd.to_datetime(panel2["date_only"]).dt.year
    for yr in sorted(panel2["year"].unique()):
        sub = panel2[panel2["year"] == yr]
        if len(sub) < 20:
            continue
        r, p = stats.pearsonr(sub["basis_pct"], sub["fwd_ret_20d"])
        print(f"  {yr}: n={len(sub)}, naive r={r:+.4f}, p={p:.4f} (naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
