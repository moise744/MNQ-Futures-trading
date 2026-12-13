"""Discovery-phase evidence-gathering: Market Profile day-type
classification (trend day vs. normal day) as a regime classifier for
next-day momentum persistence -- confirmed distinct from Hypothesis A
(which used a simple 2-day daily-range comparison as a filter on a 20-day
breakout signal, no intraday data, no next-day-specific prediction).

Mechanism (standard Market Profile day-type taxonomy, Steidlmayer/Dalton):
a "trend day" -- one where price extends far beyond its own Initial
Balance (first 60 minutes' range) with strong follow-through -- reflects
genuine, broad-based directional conviction; a "normal day" -- where price
stays close to its IB -- reflects two-sided, range-bound trading with no
such conviction. The claim: today's own directional move is more likely
to persist into tomorrow following a trend day (broad conviction implies
the move isn't exhausted) than following a normal day (no such
conviction, next-day direction is closer to a coin flip or may even
revert). Named loser: participants who treat every day's close-to-close
move the same way, regardless of whether that day showed the hallmarks of
genuine directional conviction or not.

Data: MNQ's own already-owned 1-minute OHLCV. Zero new data cost. Not a
pre-registered hypothesis test. Block-bootstrap significance throughout.
No decision rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

IB_MINUTES = 60


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute["date_only"] = minute.index.date

    records = []
    for day, g in minute.groupby("date_only"):
        if len(g) < IB_MINUTES + 30:
            continue
        g = g.sort_index()
        ib = g.iloc[:IB_MINUTES]
        ib_range = ib["high"].max() - ib["low"].min()
        session_range = g["high"].max() - g["low"].min()
        if ib_range <= 0:
            continue
        records.append({
            "date_only": day, "range_ratio": session_range / ib_range,
            "open": g["open"].iloc[0], "close": g["close"].iloc[-1],
        })
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    profile["day_move"] = profile["close"] - profile["open"]
    profile["day_dir"] = np.sign(profile["day_move"])
    profile["next_day_ret"] = profile["close"].shift(-1) - profile["close"]
    # markout in TODAY's own direction, realized TOMORROW
    profile["next_day_markout"] = profile["next_day_ret"] * profile["day_dir"]

    print(f"  {len(profile)} sessions with a valid day-type classification\n")
    print(f"range_ratio distribution:\n{profile['range_ratio'].describe().round(2).to_string()}")

    q_lo, q_hi = profile["range_ratio"].quantile([1/3, 2/3])
    trend_days = profile[(profile["range_ratio"] >= q_hi) & (profile["day_dir"] != 0)]
    normal_days = profile[(profile["range_ratio"] <= q_lo) & (profile["day_dir"] != 0)]
    print(f"\nTrend days (top tercile range_ratio): n={len(trend_days)}")
    print(f"Normal days (bottom tercile range_ratio): n={len(normal_days)}")

    print("\n=== Check 1: does TOMORROW's return, in TODAY's own direction, differ between "
          "trend days and normal days? ===")
    for label, sub in [("Trend days", trend_days), ("Normal days", normal_days)]:
        s = sub.dropna(subset=["next_day_markout"])
        res = block_bootstrap_mean(s["next_day_markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(s)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    all_days = profile.dropna(subset=["next_day_markout"])
    res_all = block_bootstrap_mean(all_days["next_day_markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  (unconditional baseline, all days: n={len(all_days)}, mean={res_all.point_estimate:+.2f}, "
          f"p={res_all.p_value:.4f})")

    print("\n=== Check 2: extreme trend days only (top decile range_ratio) -- should show the "
          "STRONGEST continuation if the mechanism is real ===")
    q90 = profile["range_ratio"].quantile(0.90)
    extreme = profile[(profile["range_ratio"] >= q90) & (profile["day_dir"] != 0)].dropna(subset=["next_day_markout"])
    res_extreme = block_bootstrap_mean(extreme["next_day_markout"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={len(extreme)}, mean={res_extreme.point_estimate:+.2f}, p={res_extreme.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year (trend days) ===")
    trend_days2 = trend_days.dropna(subset=["next_day_markout"]).copy()
    trend_days2["year"] = pd.to_datetime(trend_days2["date_only"]).dt.year
    for yr in sorted(trend_days2["year"].unique()):
        sub = trend_days2[trend_days2["year"] == yr]
        if len(sub) < 20:
            continue
        t, p = stats.ttest_1samp(sub["next_day_markout"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['next_day_markout'].mean():+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
