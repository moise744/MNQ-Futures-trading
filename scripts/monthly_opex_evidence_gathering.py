"""Discovery-phase evidence-gathering: monthly options expiration (3rd
Friday) pinning/unwind effect -- confirmed via grep to be untested (only
mentioned in passing as an example of a "specific recurring scheduled
event" that could motivate calendar research, never actually tested).
Distinct from the already-excluded quadruple-witching candidate (a much
larger, quarterly, simultaneous multi-product event) and from every
already-tested calendar effect (turn-of-month, day-of-week, weekend gap).

Mechanism: dealers who are net short options gamma near a monthly
expiration must hedge by trading in the SAME direction as price moves,
which tends to dampen volatility and "pin" price near high-open-interest
strikes as expiration approaches -- a well-documented, real institutional-
hedging-flow phenomenon (not a hypothetical). Once expiration passes, this
hedging pressure disappears; price is free to resume unconstrained
movement, often with a pickup in realized volatility/directional movement
in the days immediately following. Named loser: participants who assume
"normal" volatility/range conditions during the pre-expiration pinning
window, and who don't anticipate the regime shift once the pin releases.

Data: only calendar dates (3rd Friday of each month, publicly computable,
no new data) + MNQ's own already-owned OHLCV. Not a pre-registered
hypothesis test. Block-bootstrap significance throughout. No decision
rule. Not logged against the variant budget (RESEARCH_RULES.md 0.20).
"""
from __future__ import annotations

import calendar
from datetime import date, timedelta

import numpy as np
import pandas as pd
from scipy import stats

from engine.corpus import load_continuous_front_month
from engine.features.significance import block_bootstrap_mean

HORIZONS_AFTER = {"1d": 1, "5d": 5, "10d": 10}


def third_fridays(start_year: int, end_year: int) -> list[date]:
    """Returns dates in chronological order -- REQUIRED, not cosmetic: a block-bootstrap
    over these events assumes meaningful sequential order to preserve. An earlier version of
    this script iterated a `set` of these dates (no guaranteed order) while block-bootstrapping
    with block_size=10, which produced an artificially significant p=0.01 result for the 10-day
    post-OpEx directional check -- corrected to p=0.061 (not significant) once the ordering bug
    was fixed. See MONTHLY_OPEX_EVIDENCE_GATHERING.md for the full account."""
    dates = []
    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            cal = calendar.monthcalendar(year, month)
            fridays = [week[calendar.FRIDAY] for week in cal if week[calendar.FRIDAY] != 0]
            dates.append(date(year, month, fridays[2]))
    return sorted(dates)


def main():
    print("Loading MNQ 1-minute continuous front-month OHLCV (2020-2023), resampling to daily...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    daily["date_only"] = daily.index.date

    opex_dates = third_fridays(2020, 2023)  # chronologically ordered list, NOT a set -- see docstring above
    print(f"  {len(opex_dates)} monthly OpEx (3rd Friday) dates in range")

    daily_dates = list(daily["date_only"])
    date_to_idx = {d: i for i, d in enumerate(daily_dates)}

    print("\n=== Check 1: does daily RANGE compress in the days leading up to OpEx (pinning), "
          "vs. the days after (unwind)? Per-event mean, not pooled days (avoids pseudo-replication). ===")
    daily["range"] = daily["high"] - daily["low"]
    per_event_diffs = []
    for opex in opex_dates:
        if opex not in date_to_idx:
            continue
        idx = date_to_idx[opex]
        if idx >= 3 and idx + 6 < len(daily):
            pre_mean = daily["range"].iloc[idx - 3:idx].mean()
            post_mean = daily["range"].iloc[idx + 1:idx + 6].mean()
            per_event_diffs.append(post_mean - pre_mean)
    print(f"  {len(per_event_diffs)} OpEx events with both a valid pre- and post-window")
    res_range = block_bootstrap_mean(per_event_diffs, block_size=1, n_bootstrap=5000, seed=0)
    print(f"  Per-event (post-range minus pre-range): mean={res_range.point_estimate:+.2f} pts, "
          f"p={res_range.p_value:.4f}, CI=[{res_range.ci_low:+.2f},{res_range.ci_high:+.2f}]")

    print("\n=== Check 2: does MNQ show a directional forward return in the days AFTER OpEx "
          "(unwind continuation), vs. the unconditional baseline? ===")
    closes = daily["close"].to_numpy()
    for label, h in HORIZONS_AFTER.items():
        fwd = np.r_[closes[h:] - closes[:-h], [np.nan] * h]
        daily[f"fwd_ret_{label}"] = fwd

    opex_indices = [date_to_idx[d] for d in opex_dates if d in date_to_idx]
    for label, h in HORIZONS_AFTER.items():
        vals = []
        for idx in opex_indices:
            if idx + h < len(daily):
                vals.append(daily[f"fwd_ret_{label}"].iloc[idx])
        vals = [v for v in vals if not np.isnan(v)]
        # block_size=1 (i.i.d.), not h: these are independent, ~30-day-spaced events with no overlap
        # even at a 20-day horizon -- a block bootstrap with block_size=h assumes temporal adjacency
        # that doesn't apply here and previously produced an artificially significant result. See the
        # third_fridays() docstring and MONTHLY_OPEX_EVIDENCE_GATHERING.md for the full account.
        res = block_bootstrap_mean(vals, block_size=1, n_bootstrap=5000, seed=0)
        baseline = daily[f"fwd_ret_{label}"].dropna().mean()
        print(f"  {label} after OpEx: n={len(vals)}, mean={res.point_estimate:+.2f} pts "
              f"(baseline={baseline:+.2f}), p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 5d-after-OpEx ===")
    per_year = {}
    for idx in opex_indices:
        if idx + 5 >= len(daily):
            continue
        yr = pd.Timestamp(daily_dates[idx]).year
        v = daily["fwd_ret_5d"].iloc[idx]
        if not np.isnan(v):
            per_year.setdefault(yr, []).append(v)
    for yr, vals in sorted(per_year.items()):
        if len(vals) < 6:
            continue
        t, p = stats.ttest_1samp(vals, 0)
        print(f"  {yr}: n={len(vals)}, naive mean={np.mean(vals):+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
