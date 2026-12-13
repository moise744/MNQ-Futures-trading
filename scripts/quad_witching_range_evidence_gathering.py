"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): does MNQ's own realized intraday RTH range on the
quarterly "quadruple witching" Friday (3rd Friday of March/June/September/
December -- simultaneous expiration of stock options, index options, index
futures, and single-stock futures) exceed an ORDINARY Friday's own range?

Genuinely distinct from the already-corrected monthly-OpEx finding
(reports/MONTHLY_OPEX_EVIDENCE_GATHERING.md), which tested a PRE-vs-POST
range DIFFERENCE around EVERY monthly 3rd Friday and found that effect was a
day-of-week confound (every weekday shows a similar before/after pattern,
unrelated to options). This test instead compares the SAME-DAY range level,
restricted specifically to the quarterly subset with simultaneous multi-
contract expiration (a structurally larger, more concentrated event than a
routine monthly equity-options expiration), against OTHER, non-witching
Fridays only -- a clean, same-day-of-week comparison that cannot be
confounded by the already-found intra-week volatility cycle.

Never previously empirically tested with real MNQ data -- prior project
work (PHASE1_JOHNSON_DMA_KNOWLEDGE_MAP_AND_MECHANISM_CATALOG.md 2.8)
theoretically downgraded quad-witching based on academic literature
describing EQUITIES cash-market closing-auction dynamics with "no direct
MNQ analogue" -- a judgment call, not a data-driven rejection. This
project's own 0.7 staleness-gate discipline treats a well-known claim with
suspicion, not automatic rejection, until it survives actual testing.

Mechanism (RESEARCH_RULES.md 0.6): quad-witching Fridays see simultaneous, forced,
price-insensitive closing-related order flow across four contract types at
once -- a structurally larger liquidity/volatility event than an ordinary
Friday or a routine monthly OpEx. Named loser: a trader sizing a position on
one of these four specific Fridays using a volatility estimate calibrated to
an ordinary session.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import calendar
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars


def third_friday(year: int, month: int) -> date:
    """The 3rd Friday of a given month/year -- computed directly, not
    hand-typed, to avoid a calendar-arithmetic mistake."""
    cal = calendar.Calendar()
    fridays = [d for d in cal.itermonthdates(year, month)
               if d.month == month and d.weekday() == calendar.FRIDAY]
    return fridays[2]  # 0-indexed: 3rd Friday


def quad_witching_dates(years: range) -> list[date]:
    dates = []
    for yr in years:
        for month in (3, 6, 9, 12):
            dates.append(third_friday(yr, month))
    return dates


def build_daily_range(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        rows.append({
            "date": d,
            "weekday": pd.Timestamp(d).weekday(),
            "range": day_bars["high"].max() - day_bars["low"].min(),
        })
    return pd.DataFrame(rows)


def _self_test():
    """Verify third_friday() against known, independently-checkable real
    calendar facts: 2024-03-15 and 2024-06-21 are both documented,
    independently-verifiable quad-witching dates."""
    assert third_friday(2024, 3) == date(2024, 3, 15), third_friday(2024, 3)
    assert third_friday(2024, 6) == date(2024, 6, 21), third_friday(2024, 6)
    assert third_friday(2024, 9) == date(2024, 9, 20), third_friday(2024, 9)
    assert third_friday(2024, 12) == date(2024, 12, 20), third_friday(2024, 12)
    print("Self-test passed: third_friday() matches known real quad-witching dates for 2024.")


def main():
    _self_test()

    dev_start, dev_end = date(2020, 1, 1), date(2023, 12, 31)
    print(f"\nLoading MNQ 1-minute RTH bars {dev_start} -> {dev_end} (dev block only, Discovery phase)...")
    rth = build_rth_bars(dev_start, dev_end)
    daily = build_daily_range(rth)
    print(f"  n = {len(daily)} trading days")

    qw_dates = set(quad_witching_dates(range(2020, 2024)))
    print(f"\n  {len(qw_dates)} quad-witching dates in the dev window: {sorted(qw_dates)}")

    fridays = daily[daily["weekday"] == 4].copy()
    fridays["is_qw"] = fridays["date"].isin(qw_dates)
    qw = fridays[fridays["is_qw"]]
    ordinary_fri = fridays[~fridays["is_qw"]]
    print(f"\n  matched quad-witching Fridays found in data: n={len(qw)} (expected up to 16)")
    print(f"  ordinary (non-quad-witching) Fridays: n={len(ordinary_fri)}")

    print(f"\n{'='*90}\nSame-day RTH range: quad-witching Friday vs. ordinary Friday\n{'='*90}")
    t, p = stats.ttest_ind(qw["range"], ordinary_fri["range"], equal_var=False)
    print(f"  quad-witching Friday: mean range={qw['range'].mean():.2f}pt  n={len(qw)}")
    print(f"  ordinary Friday:      mean range={ordinary_fri['range'].mean():.2f}pt  n={len(ordinary_fri)}")
    print(f"  diff={qw['range'].mean() - ordinary_fri['range'].mean():+.2f}pt  t={t:+.4f}  p={p:.4f}")

    print(f"\n{'='*90}\nPer-event breakdown\n{'='*90}")
    for _, row in qw.sort_values("date").iterrows():
        print(f"  {row['date']}  range={row['range']:.2f}pt")


if __name__ == "__main__":
    main()
