"""Discovery-phase evidence-gathering: leveraged ETF (TQQQ/SQQQ, QLD/QID)
daily rebalancing flow -- a genuinely new candidate found via a real
academic literature search this session (Cheng & Madhavan 2009 and
related leveraged/inverse-ETF rebalancing literature), confirmed via grep
to be untested in this project (a DIFFERENT mechanism from the already-
checked and irrelevant "Nasdaq-100 quarterly reconstitution" -- this is
about daily leverage-ratio maintenance, a much higher-frequency,
mechanical phenomenon).

Mechanism: 2x/3x leveraged AND inverse Nasdaq-100 ETFs (TQQQ, QLD long;
SQQQ, QID short) must rebalance their notional exposure daily to
maintain a constant leverage multiple. If Nasdaq-100 rises today, TQQQ
must BUY more underlying/futures/swap exposure near the close to restore
3x leverage for tomorrow -- AND SQQQ (short 3x) must also BUY (to cover
some of its short, since its notional short exposure grew too large in
dollar terms relative to a shrinking equity base as the fund lost value).
Both leveraged products' rebalancing needs point the SAME direction as
that day's own price move, reinforcing it. This is a real, mechanical,
institutionally-documented flow, not a hypothetical -- and does not
require ETF flow/AUM data to test the DIRECTIONAL claim, since the
rebalancing requirement is derivable from the day's own realized return
alone. Rebalancing is industry-documented to concentrate in the final
15-30 minutes before the 4pm ET close. Named loser: participants trading
the final 30 minutes of a large-move day without accounting for
mechanical, price-insensitive leveraged-fund rebalancing flow.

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

CLOSE_WINDOW_MIN = 30  # last 30 minutes before the 4pm ET close, per industry-documented rebalancing timing


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    minute = minute.copy()
    minute_et = minute.tz_convert("America/New_York")
    minute["et_time"] = minute_et.index.time
    minute["date_only"] = minute_et.index.date

    print(f"Computing each day's return BEFORE the final {CLOSE_WINDOW_MIN}-minute window (the "
          "'day's own move' that drives that day's rebalancing need), and the final-window return itself...")
    records = []
    for day, g in minute.groupby("date_only"):
        g = g.sort_index()
        # Find the bar closest to 15:30 ET (start of the closing rebalancing window) and 16:00 ET (close).
        pre_close_window = g[g["et_time"] >= pd.Timestamp("15:30").time()]
        if pre_close_window.empty or len(g) < 60:
            continue
        window_open_price = pre_close_window["open"].iloc[0]
        session_open_price = g["open"].iloc[0]
        day_close = g["close"].iloc[-1]
        day_return_before_window = window_open_price - session_open_price
        final_window_return = day_close - window_open_price
        records.append({
            "date_only": day, "day_return_before_window": day_return_before_window,
            "final_window_return": final_window_return, "day_close": day_close,
        })
    profile = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    print(f"  {len(profile)} sessions with a valid pre-window/final-window split\n")

    # markout: does the final window's own return align with (amplify) the day's prior return direction?
    profile["day_dir"] = np.sign(profile["day_return_before_window"])
    profile["final_window_aligned"] = profile["final_window_return"] * profile["day_dir"]

    print("=== Check 1 (premise): does the final 30-min window show amplification (positive = "
          "same direction as the day's own prior move) on average, vs. zero? ===")
    valid = profile[profile["day_dir"] != 0].dropna(subset=["final_window_aligned"])
    res_all = block_bootstrap_mean(valid["final_window_aligned"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={len(valid)}, mean={res_all.point_estimate:+.3f} pts, p={res_all.p_value:.4f}, "
          f"CI=[{res_all.ci_low:+.3f},{res_all.ci_high:+.3f}]")

    print("\n=== Check 2 (the actual claim): does amplification STRENGTHEN on large-move days "
          "(where rebalancing need is greater)? Top tercile |day_return_before_window| vs bottom tercile ===")
    q33, q67 = valid["day_return_before_window"].abs().quantile([1/3, 2/3])
    small_move = valid[valid["day_return_before_window"].abs() <= q33]
    large_move = valid[valid["day_return_before_window"].abs() >= q67]
    for name, sub in [("Small-move days", small_move), ("Large-move days", large_move)]:
        res = block_bootstrap_mean(sub["final_window_aligned"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
        print(f"  {name}: n={len(sub)}, mean={res.point_estimate:+.3f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: most extreme move days only (top decile) -- should show the STRONGEST "
          "amplification if the mechanism is real ===")
    q90 = valid["day_return_before_window"].abs().quantile(0.90)
    extreme = valid[valid["day_return_before_window"].abs() >= q90]
    res_extreme = block_bootstrap_mean(extreme["final_window_aligned"].tolist(), block_size=5, n_bootstrap=5000, seed=0)
    print(f"  n={len(extreme)}, mean={res_extreme.point_estimate:+.3f} pts, p={res_extreme.p_value:.4f}")

    print("\n=== Check 4: regime breakdown by year, extreme-move days ===")
    extreme2 = extreme.copy()
    extreme2["year"] = pd.to_datetime(extreme2["date_only"]).dt.year
    for yr in sorted(extreme2["year"].unique()):
        sub = extreme2[extreme2["year"] == yr]
        if len(sub) < 15:
            continue
        t, p = stats.ttest_1samp(sub["final_window_aligned"], 0)
        print(f"  {yr}: n={len(sub)}, naive mean={sub['final_window_aligned'].mean():+.3f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
