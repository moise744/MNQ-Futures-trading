"""Discovery-phase evidence-gathering: post-FOMC announcement drift/
continuation -- confirmed via grep to be untested, genuinely distinct from
the already-tested (and falsified) Hypothesis F (pre-FOMC drift, T-1
through the announcement, unconditional on direction, a risk-compensation
story). This tests whether the market's OWN initial reaction TO the
announcement continues afterward -- a documented underreaction/momentum
story (the market takes time to fully digest policy implications),
conditional on the announcement day's own direction, not unconditional.

Reuses the exact same verified FOMC_DATES list from
`scripts/phase5_hypothesis_f_test.py` (RESEARCH_RULES.md 0.11 -- reuse, don't
rebuild; these dates were independently verified against the Federal
Reserve's own published calendars before Hypothesis F's own pre-
registration).

Mechanism: FOMC announcements convey complex, multi-dimensional
information (rate decision, forward guidance, economic projections,
press-conference tone) that markets cannot fully price in within a single
session. The announcement day's own directional reaction is a signal of
the market's initial digestion; continued drift in that direction over
the following days reflects gradual, ongoing incorporation of the full
information set. Named loser: participants who assume the announcement-
day reaction is already the complete price adjustment.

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

FOMC_DATES = [
    "2020-01-29", "2020-04-29", "2020-06-10", "2020-07-29", "2020-09-16", "2020-11-05", "2020-12-16",
    "2021-01-27", "2021-03-17", "2021-04-28", "2021-06-16", "2021-07-28", "2021-09-22", "2021-11-03", "2021-12-15",
    "2022-01-26", "2022-03-16", "2022-05-04", "2022-06-15", "2022-07-27", "2022-09-21", "2022-11-02", "2022-12-14",
    "2023-02-01", "2023-03-22", "2023-05-03", "2023-06-14", "2023-07-26", "2023-09-20", "2023-11-01", "2023-12-13",
]
HORIZONS_AFTER = {"1d": 1, "3d": 3, "5d": 5}


def main():
    print("Loading MNQ daily bars (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    trading_dates = list(daily.index)
    date_to_pos = {ts.date(): i for i, ts in enumerate(trading_dates)}
    closes = daily["close"].to_numpy()

    print(f"Matching {len(FOMC_DATES)} verified FOMC dates to trading days...")
    announcement_reaction = []
    for d_str in FOMC_DATES:
        d = date.fromisoformat(d_str)
        pos = date_to_pos.get(d)
        if pos is None or pos == 0:
            continue
        reaction = closes[pos] - closes[pos - 1]  # announcement day's own close-to-close reaction
        announcement_reaction.append((pos, reaction))
    print(f"  {len(announcement_reaction)} of {len(FOMC_DATES)} matched\n")

    print("=== Check 1: does the announcement day's own reaction direction predict CONTINUATION "
          "(markout in that direction) over the following days? ===")
    for label, h in HORIZONS_AFTER.items():
        markouts, baseline_vals = [], []
        for pos, reaction in announcement_reaction:
            if reaction == 0 or pos + h >= len(closes):
                continue
            fwd = closes[pos + h] - closes[pos]
            markouts.append(fwd * np.sign(reaction))
        baseline_all = np.r_[closes[h:] - closes[:-h]]
        res = block_bootstrap_mean(markouts, block_size=1, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(markouts)}, mean markout={res.point_estimate:+.2f} pts, p={res.p_value:.4f}, "
              f"CI=[{res.ci_low:+.2f},{res.ci_high:+.2f}] (unconditional baseline mean={np.nanmean(baseline_all):+.2f})")

    print("\n=== Check 2: large announcement-day reactions only (top tercile |reaction|) -- should show "
          "the STRONGEST continuation if the mechanism is real ===")
    reactions_only = [r for _, r in announcement_reaction]
    threshold = np.quantile(np.abs(reactions_only), 2/3)
    for label, h in HORIZONS_AFTER.items():
        markouts = []
        for pos, reaction in announcement_reaction:
            if abs(reaction) < threshold or pos + h >= len(closes):
                continue
            fwd = closes[pos + h] - closes[pos]
            markouts.append(fwd * np.sign(reaction))
        if len(markouts) < 5:
            continue
        res = block_bootstrap_mean(markouts, block_size=1, n_bootstrap=5000, seed=0)
        print(f"  {label}: n={len(markouts)}, mean={res.point_estimate:+.2f} pts, p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year, 3d horizon ===")
    per_year = {}
    for pos, reaction in announcement_reaction:
        if reaction == 0 or pos + 3 >= len(closes):
            continue
        yr = trading_dates[pos].year
        v = (closes[pos + 3] - closes[pos]) * np.sign(reaction)
        per_year.setdefault(yr, []).append(v)
    for yr, vals in sorted(per_year.items()):
        if len(vals) < 5:
            continue
        t, p = stats.ttest_1samp(vals, 0)
        print(f"  {yr}: n={len(vals)}, naive mean={np.mean(vals):+.2f}, naive p={p:.4f} "
              "(naive, quick regime scan only)")

    print("\nAll checks are exploratory/descriptive (Discovery phase). No decision rule applied. "
          "Not logged against the variant budget.")


if __name__ == "__main__":
    main()
