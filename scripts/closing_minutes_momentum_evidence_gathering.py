"""Evidence-gathering (Discovery phase, RESEARCH_RULES.md 0.15/0.20, budget-free,
not a pre-registered hypothesis): does MNQ's own final 5 minutes of RTH
(15:55-16:00 ET, a proxy for market-on-close / closing-auction-adjacent
order flow) predict the following day's own opening 30-minute window
direction?

Genuinely distinct from every already-closed construction: every prior
cross-day predictor this session used either the FULL day's own net move
(AR1, H_XXXXX's streak), the day's own VWAP-relative close (H_WWWWW), or
the day's own overnight gap (H_NN, H_YYYYY) -- none isolates specifically
the LAST FEW MINUTES of the RTH session, the window closest in time and
institutional relevance to index-fund/ETF market-on-close rebalancing
flows, a real, well-documented institutional mechanism (S&P 500 and
Nasdaq-100 index reconstitution/rebalancing trades are executed
specifically at the closing print via MOC orders) distinct from the day's
own broader net direction.

Mechanism (0.6): institutional closing-auction-adjacent flow (index fund
rebalancing, MOC-benchmarked execution algorithms) is disproportionately
concentrated in the final minutes of the session and reflects large,
information-aware order flow -- persistent buying or selling pressure
specifically into the close is more likely to reflect genuine institutional
positioning than the day's own broader intraday chop, and that positioning
plausibly carries forward into the next session's own opening minutes.
Named loser: a participant ignoring the specific character of closing-
minute order flow, treating it as no different from any other 5-minute
window during the day.
"""
from __future__ import annotations

import sys
from datetime import date, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import numpy as np
import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched
CLOSING_WINDOW_START = time(15, 55)
OPENING_END = time(10, 0)


def build_daily_panel(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_index()
        closing = day_bars[day_bars["ny_time"] >= CLOSING_WINDOW_START]
        opening = day_bars[day_bars["ny_time"] < OPENING_END]
        if len(closing) < 3 or len(opening) < 15:
            continue
        rows.append({
            "date": d,
            "closing_move": closing["close"].iloc[-1] - closing["open"].iloc[0],
            "next_opening_move": opening["close"].iloc[-1] - opening["open"].iloc[0],
        })
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def build_panel(daily: pd.DataFrame) -> pd.DataFrame:
    """Lag closing_move by 1 trading day -- day D-1's own closing-minutes move predicts day D's own
    opening window move."""
    daily = daily.sort_values("date").reset_index(drop=True)
    daily["prior_closing_move"] = daily["closing_move"].shift(1)
    panel = daily.dropna(subset=["prior_closing_move"]).reset_index(drop=True)
    return panel[["date", "prior_closing_move", "next_opening_move"]]


def _self_test():
    # 20 opening bars (09:30-09:49, clears the >=15 guard) + 3 closing bars (15:56-15:59), per day.
    n_open = 20
    open_times = [time(9, 30 + i) for i in range(n_open)]
    times = open_times + [time(15, 56), time(15, 58), time(15, 59)]

    day1_opens = list(np.linspace(100.0, 101.9, n_open)) + [108.0, 109.0, 109.5]
    day1_closes = list(np.linspace(100.2, 102.0, n_open)) + [109.0, 109.5, 110.0]
    day2_opens = list(np.linspace(110.0, 111.9, n_open)) + [111.0, 112.0, 113.0]
    day2_closes = list(np.linspace(110.2, 112.0, n_open)) + [112.0, 113.0, 113.5]

    idx = pd.to_datetime(["2023-01-02"] * len(times) + ["2023-01-03"] * len(times))
    rth = pd.DataFrame({
        "trading_date": [date(2023, 1, 2)] * len(times) + [date(2023, 1, 3)] * len(times),
        "ny_time": times * 2,
        "open": day1_opens + day2_opens,
        "close": day1_closes + day2_closes,
        "high": [max(o, c) + 0.2 for o, c in zip(day1_opens + day2_opens, day1_closes + day2_closes)],
        "low": [min(o, c) - 0.2 for o, c in zip(day1_opens + day2_opens, day1_closes + day2_closes)],
        "volume": [100] * (2 * len(times)),
    }, index=idx)
    daily = build_daily_panel(rth)
    assert len(daily) == 2, daily
    row1 = daily[daily["date"] == date(2023, 1, 2)].iloc[0]
    # closing window bars for Jan-2 (last 3): open=108.0, close=110.0 -> move=+2.0
    assert abs(row1["closing_move"] - 2.0) < 1e-9, row1["closing_move"]

    panel = build_panel(daily)
    assert len(panel) == 1, panel
    row2 = panel.iloc[0]
    assert row2["date"] == date(2023, 1, 3)
    assert abs(row2["prior_closing_move"] - row1["closing_move"]) < 1e-9

    print("Self-test passed (closing-minutes window and next-day opening-move lag verified structurally).")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily_panel(rth)
    print(f"  n = {len(daily)} trading days")

    panel = build_panel(daily)
    print(f"  n = {len(panel)} paired days after one-day lag")

    print(f"\n{'='*90}\nUnconditioned (FULL SAMPLE): prior_closing_move -> next_opening_move (predicted POSITIVE, continuation)\n{'='*90}")
    r_all, p_all = stats.pearsonr(panel["prior_closing_move"], panel["next_opening_move"])
    print(f"  r={r_all:+.4f}  p={p_all:.4f}  n={len(panel)}")

    print(f"\n{'='*90}\nYear-by-year robustness check (learned from H_WWWWW -- checking BEFORE any decision to pre-register)\n{'='*90}")
    panel2 = panel.copy()
    panel2["year"] = pd.to_datetime(panel2["date"]).dt.year
    for yr, grp in panel2.groupby("year"):
        r_y, p_y = stats.pearsonr(grp["prior_closing_move"], grp["next_opening_move"])
        print(f"  {yr}: n={len(grp)}  r={r_y:+.4f}  p={p_y:.4f}")


if __name__ == "__main__":
    main()
