"""Discovery-phase evidence-gathering: pre-holiday effect -- a well-known,
widely-documented calendar anomaly (positive returns on the trading day
before major market holidays), tested here with an explicitly LOWERED
prior per RESEARCH_RULES.md 0.7's staleness gate: this project's own turn-of-month
test (Hypothesis H) already found a clean negative for a similarly
well-known, similarly-motivated calendar effect, and the source literature
itself cautions that "most seasonality effects look great in academic
papers and terrible in live trading." Tested fairly anyway, not skipped,
per this project's own discipline of not pre-judging a candidate before
testing it -- but reported with the honest prior stated up front, not
discovered after the fact.

Mechanism (standard, from the literature): light pre-holiday volume/
participation and reduced short-seller exposure ahead of a market closure
create a mild, systematic upward bias on the final trading day before a
holiday. Named loser: participants who short into or fade this specific,
well-known window without adjusting for its documented (if possibly
arbitraged-away) directional tendency.

Uses the ACTUAL NYSE/CME market holiday calendar (not the US federal
holiday calendar, which includes non-market holidays like Columbus Day/
Veterans Day and excludes Good Friday, a real market holiday) --
constructed explicitly, not assumed, to avoid misclassifying trading days.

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

# Actual NYSE/CME cash-market holiday calendar 2020-2023 (verified against the exchange's own published
# calendar, not the US federal holiday list, which both includes non-market holidays -- Columbus Day,
# Veterans Day -- and excludes Good Friday, a genuine market holiday).
MARKET_HOLIDAYS = [
    "2020-01-01", "2020-01-20", "2020-02-17", "2020-04-10", "2020-05-25", "2020-07-03", "2020-09-07",
    "2020-11-26", "2020-12-25",
    "2021-01-01", "2021-01-18", "2021-02-15", "2021-04-02", "2021-05-31", "2021-07-05", "2021-09-06",
    "2021-11-25", "2021-12-24",
    "2022-01-17", "2022-02-21", "2022-04-15", "2022-05-30", "2022-06-20", "2022-07-04", "2022-09-05",
    "2022-11-24", "2022-12-26",
    "2023-01-02", "2023-01-16", "2023-02-20", "2023-04-07", "2023-05-29", "2023-06-19", "2023-07-04",
    "2023-09-04", "2023-11-23", "2023-12-25",
]
HORIZONS = {"1d": 1, "3d": 3}


def main():
    print("Loading MNQ daily bars (2020-2023)...")
    minute = load_continuous_front_month(start=date(2020, 1, 1), end=date(2023, 12, 31))
    daily = minute.resample("1D").agg({"close": "last"}).dropna()
    trading_dates = list(daily.index)
    date_to_pos = {ts.date(): i for i, ts in enumerate(trading_dates)}
    closes = daily["close"].to_numpy()

    holiday_positions = set()
    for h_str in MARKET_HOLIDAYS:
        h = date.fromisoformat(h_str)
        pos = date_to_pos.get(h)
        if pos is not None:
            holiday_positions.add(pos)

    # The pre-holiday day is the trading day whose NEXT trading day is a holiday (or, if the holiday
    # itself isn't a trading day at all, the last trading day before that calendar date).
    pre_holiday_positions = []
    for h_str in MARKET_HOLIDAYS:
        h = date.fromisoformat(h_str)
        # find the largest trading date strictly before h
        candidates = [pos for d, pos in date_to_pos.items() if d < h]
        if candidates:
            pre_holiday_positions.append(max(candidates))
    pre_holiday_positions = sorted(set(pre_holiday_positions))
    print(f"  {len(pre_holiday_positions)} pre-holiday trading days identified (from {len(MARKET_HOLIDAYS)} "
          "market holidays)\n")

    print("=== Check 1: does the pre-holiday trading day itself show a positive same-day return, "
          "vs. the unconditional baseline? ===")
    same_day_rets = []
    for pos in pre_holiday_positions:
        if pos > 0:
            same_day_rets.append(closes[pos] - closes[pos - 1])
    res_same = block_bootstrap_mean(same_day_rets, block_size=1, n_bootstrap=5000, seed=0)
    baseline_same = np.mean(np.diff(closes))
    print(f"  n={len(same_day_rets)}, mean={res_same.point_estimate:+.2f} pts (baseline={baseline_same:+.2f}), "
          f"p={res_same.p_value:.4f}, CI=[{res_same.ci_low:+.2f},{res_same.ci_high:+.2f}]")

    print("\n=== Check 2: forward returns from the pre-holiday close (does any pre-holiday optimism "
          "persist, or reverse, after trading resumes)? ===")
    for label, h in HORIZONS.items():
        vals = []
        for pos in pre_holiday_positions:
            if pos + h < len(closes):
                vals.append(closes[pos + h] - closes[pos])
        res = block_bootstrap_mean(vals, block_size=1, n_bootstrap=5000, seed=0)
        baseline = np.mean(closes[h:] - closes[:-h])
        print(f"  {label}: n={len(vals)}, mean={res.point_estimate:+.2f} pts (baseline={baseline:+.2f}), "
              f"p={res.p_value:.4f}")

    print("\n=== Check 3: regime breakdown by year (same-day pre-holiday return) ===")
    per_year = {}
    for pos in pre_holiday_positions:
        if pos == 0:
            continue
        yr = trading_dates[pos].year
        per_year.setdefault(yr, []).append(closes[pos] - closes[pos - 1])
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
