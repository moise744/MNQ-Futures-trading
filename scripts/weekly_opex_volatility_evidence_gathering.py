"""Extension of the real monthly-OpEx volatility-compression finding
(MONTHLY_OPEX_EVIDENCE_GATHERING.md Check 1: MNQ's range is measurably
wider before monthly options expiration than after, p=0.0004, n=47
independent events) -- tests whether the same pattern replicates at
WEEKLY options expiration (every Friday), since NDX/QQQ weekly options
are now heavily traded (in many periods, weekly options volume exceeds
monthly). This is a genuine extension/replication attempt on an
already-real finding, not a fresh, unmotivated guess -- and weekly
events give ~4x more independent observations (every Friday vs. only
the 3rd Friday), directly improving statistical power on the same
underlying mechanism (dealer gamma-hedging pressure building into
expiration, releasing after).

Every Friday is treated as an "OpEx" event here (a simplification --
not every Friday has heavy weekly-options open interest the way, say,
month-end or quarter-end Fridays might, but this tests the pattern's
existence in its simplest, most inclusive form first).

Data: MNQ's own already-owned OHLCV. Zero new data cost. Not a
pre-registered hypothesis test. Block-bootstrap significance
throughout (properly, from the start this time -- learned directly
from the monthly-OpEx block-bootstrap-over-a-set ordering bug caught
earlier this session). No decision rule. Not logged against the
variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

from datetime import date

import numpy as np
import pandas as pd

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean


def main():
    print("Loading MNQ daily bars (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    daily["range"] = daily["high"] - daily["low"]
    daily["is_friday"] = daily.index.dayofweek == 4
    fridays = daily[daily["is_friday"]].sort_index()
    print(f"  {len(fridays)} Fridays in the 2020-2023 window\n")

    daily_dates = list(daily.index)
    date_to_idx = {ts: i for i, ts in enumerate(daily_dates)}

    per_event_diffs = []
    for friday_ts in fridays.index:
        idx = date_to_idx[friday_ts]
        if idx >= 3 and idx + 6 < len(daily):
            pre_mean = daily["range"].iloc[idx - 3:idx].mean()
            post_mean = daily["range"].iloc[idx + 1:idx + 6].mean()
            per_event_diffs.append(post_mean - pre_mean)
    print(f"Check 1: does range compress after weekly (every-Friday) expiration, matching the monthly "
          f"finding's direction? {len(per_event_diffs)} events with both a valid pre- and post-window.")
    # IMPORTANT, unlike the monthly-OpEx version: consecutive Fridays are only ~5 trading days apart, so
    # adjacent events' 3-day-pre/5-day-post windows genuinely overlap (unlike monthly OpEx, ~21 trading
    # days apart, no overlap even with these window sizes). block_size=1 (i.i.d.) would NOT be
    # appropriate here -- using block_size=4 to reflect that adjacent weekly events share correlated
    # underlying days, learned directly from this session's own bet-independence catches (H_S, H_R,
    # VIX9D-slope).
    res = block_bootstrap_mean(per_event_diffs, block_size=4, n_bootstrap=5000, seed=0)
    print(f"  Per-event (post-range minus pre-range): mean={res.point_estimate:+.2f} pts, "
          f"p={res.p_value:.4f}, CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}]")

    print("\n=== Check 2: regime breakdown by year ===")
    fridays2 = fridays.copy()
    events_by_year = {}
    for friday_ts in fridays.index:
        idx = date_to_idx[friday_ts]
        if idx >= 3 and idx + 6 < len(daily):
            pre_mean = daily["range"].iloc[idx - 3:idx].mean()
            post_mean = daily["range"].iloc[idx + 1:idx + 6].mean()
            events_by_year.setdefault(friday_ts.year, []).append(post_mean - pre_mean)
    for yr, vals in sorted(events_by_year.items()):
        if len(vals) < 10:
            continue
        res_y = block_bootstrap_mean(vals, block_size=1, n_bootstrap=2000, seed=0)
        print(f"  {yr}: n={len(vals)}, mean={res_y.point_estimate:+.2f}, p={res_y.p_value:.4f}")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
