"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): "Turnaround Tuesday" -- Kathy Lien Research
Foundation corpus seed #85 (attributed to an unverified secondhand study,
explicitly an EQUITY-INDEX claim) -- buying a Tuesday-morning equity-index
sell-off for an afternoon rebound. MNQ (Nasdaq-100 futures) is a more
directly applicable instrument for this specific claim than the FX pairs it
was already tested on (RESEARCH_RULES.md 0.12's non-transfer principle -- that FX
result, USD/JPY-specific and non-generalizing to EUR/USD/GBP/USD, carries no
weight here either way).

Genuinely distinct from every already-closed MNQ construction: no prior MNQ
hypothesis tests a Tuesday-morning-weakness -> Tuesday-afternoon-rebound
relationship (confirmed via corpus search). Distinct from the already-closed
Monday-RTH strategy (a Monday-specific, whole-session directional finding,
unrelated to Tuesday) and from the already-closed Hypothesis Q/R family
(a Monday-to-Tuesday whole-day reversal test at daily resolution, not an
intraday morning-to-afternoon split within Tuesday itself).

Mechanism (RESEARCH_RULES.md 0.6): a Tuesday-morning continuation of Monday-style
selling pressure plausibly reflects late, momentum-driven short positioning
rather than fresh negative information (most scheduled, information-rich
events cluster later in the week or are already digested by Tuesday morning)
-- a population prone to partial unwind once initial selling pressure
exhausts itself later in the session. Named loser: a trader shorting into an
already-extended Tuesday-morning decline, fighting an afternoon short-covering
rebound this mechanism argues is more likely than continued selling.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
MORNING_END = time(12, 0)


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        morning_end_bar = day_bars[day_bars["ny_time"] >= MORNING_END]
        if morning_end_bar.empty:
            continue
        session_open = day_bars.iloc[0]["open"]
        morning_close = morning_end_bar.iloc[0]["open"]  # price AT the 12:00 boundary
        session_close = day_bars.iloc[-1]["close"]
        rows.append({
            "date": d, "weekday": pd.Timestamp(d).weekday(),
            "own_day_move": session_close - session_open,
            "morning_move": morning_close - session_open,
            "afternoon_move": session_close - morning_close,
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """For each Tuesday, look up whether the IMMEDIATELY PRECEDING trading
    day (not necessarily calendar-Monday, e.g. a holiday Monday skips to
    the next available day, but per the seed's own description we require
    it to actually BE a Monday) was a down day -- and measure Tuesday's own
    morning-down / afternoon-rebound relationship."""
    daily = daily.reset_index(drop=True)
    rows = []
    for i in range(1, len(daily)):
        row = daily.iloc[i]
        if row["weekday"] != 1:  # Tuesday
            continue
        prev = daily.iloc[i - 1]
        if prev["weekday"] != 0:  # only count it if the immediately preceding day is a genuine Monday
            continue
        rows.append({
            "date": row["date"], "monday_move": prev["own_day_move"],
            "tue_morning_move": row["morning_move"], "tue_afternoon_move": row["afternoon_move"],
        })
    return pd.DataFrame(rows)


def _self_test():
    """Synthetic boundary case: a Monday with a clean decline, followed by
    a Tuesday with a morning decline and a clean afternoon rebound --
    confirms all three legs are measured correctly and correctly paired."""
    rows = []
    d_mon = date(2024, 1, 1)  # a Monday
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        price = 100.0 - (m - (9 * 60 + 30)) * (8.0 / (16 * 60 - (9 * 60 + 30)))
        rows.append({"trading_date": d_mon, "ny_time": time(hh, mm), "open": price, "high": price + 0.3,
                     "low": price - 0.3, "close": price})
    d_tue = date(2024, 1, 2)  # the following Tuesday
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        if m < 12 * 60:
            price = 92.0 - (m - (9 * 60 + 30)) * (4.0 / (12 * 60 - (9 * 60 + 30)))
        else:
            price = 88.0 + (m - 12 * 60) * (10.0 / (16 * 60 - 12 * 60))
        rows.append({"trading_date": d_tue, "ny_time": time(hh, mm), "open": price, "high": price + 0.3,
                     "low": price - 0.3, "close": price})
    rth = pd.DataFrame(rows)
    daily = build_daily(rth)
    panel = build_panel(daily)
    assert len(panel) == 1, f"expected exactly 1 qualifying Tuesday, got {len(panel)}\n{panel}"
    row = panel.iloc[0]
    assert row["monday_move"] < 0, row["monday_move"]
    assert row["tue_morning_move"] < 0, row["tue_morning_move"]
    assert abs(row["tue_afternoon_move"] - 10.0) < 0.6, row["tue_afternoon_move"]
    print("Self-test passed: Monday decline, Tuesday-morning decline, and Tuesday-afternoon rebound all measured correctly.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily(rth)
    panel = build_panel(daily)
    print(f"  n = {len(panel)} Tuesdays with a genuine immediately-preceding Monday")

    print(f"\n{'='*90}\nCore claim: does a DOWN Tuesday morning predict an afternoon REBOUND (unconditioned on Monday)?\n{'='*90}")
    down_mornings = panel[panel["tue_morning_move"] < 0]
    print(f"  n={len(down_mornings)} down Tuesday mornings")
    t, p = stats.ttest_1samp(down_mornings["tue_afternoon_move"], 0)
    print(f"  mean afternoon_move={down_mornings['tue_afternoon_move'].mean():+.4f}pt  p={p:.4f}")

    print(f"\n{'='*90}\nFull claim: down Monday AND down Tuesday morning -> afternoon rebound\n{'='*90}")
    full_cond = panel[(panel["monday_move"] < 0) & (panel["tue_morning_move"] < 0)]
    print(f"  n={len(full_cond)} qualifying Tuesdays (down Monday + down Tuesday morning)")
    t, p = stats.ttest_1samp(full_cond["tue_afternoon_move"], 0)
    print(f"  mean afternoon_move={full_cond['tue_afternoon_move'].mean():+.4f}pt  p={p:.4f}")

    print(f"\n{'='*90}\nYear-by-year robustness (full claim)\n{'='*90}")
    full_cond = full_cond.copy()
    full_cond["year"] = pd.to_datetime(full_cond["date"]).dt.year
    for yr, grp in full_cond.groupby("year"):
        t, p = stats.ttest_1samp(grp["tue_afternoon_move"], 0)
        print(f"  {yr}: n={len(grp)}  mean={grp['tue_afternoon_move'].mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
