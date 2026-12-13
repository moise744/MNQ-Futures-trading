"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): does MNQ's own afternoon-session (12:00-16:00 ET)
directional move predict NEXT-DAY reversal, not continuation -- Kathy Lien
Research Foundation corpus seed #52 (a specific, quantified, thinly-sourced
third-party claim: ~35% next-day follow-through vs. ~60% next-day reversal),
inspiration only per RESEARCH_RULES.md 0.25.

Genuinely distinct from every already-closed MNQ cross-session construction:
- H_JJJJJJ (morning 09:30-14:00 -> SAME-day last hour 15:00-close,
  confirmation predicted) is same-day, not cross-day, and predicts the
  opposite direction (continuation).
- H_WWWWW (prior-day close relative to its OWN VWAP -> next-day direction)
  uses a mean-reversion-style LEVEL measure (close vs. VWAP), not a raw
  directional MOVE over a specific sub-window -- and was already checked,
  during its own novelty screen, against the simpler whole-day AR(1)
  baseline (found real but subsumed by the VWAP measure). This hypothesis
  isolates the LATTER HALF of the day specifically, a materially different
  measurement window from either the whole day (AR1) or a VWAP-relative
  level (WWWWW).
No prior MNQ hypothesis tests an afternoon-only sub-window's own directional
move against the following day.

Mechanism (RESEARCH_RULES.md 0.6): a directional move concentrated in the afternoon
session, after the morning's own informational content has already been
digested, plausibly reflects late, less-informed positioning (day-trader
momentum-chasing, late index-fund rebalancing flow) rather than fresh
information -- a population more likely to be partially unwound the
following session than one reflecting genuine new information. Named loser:
a trader who sees a strong afternoon move and extrapolates it into the next
session, fighting a next-day unwind of late-session, less-informed
positioning.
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
AFTERNOON_START = time(12, 0)


def build_panel(rth: pd.DataFrame) -> pd.DataFrame:
    """afternoon_move[d] = session close - price at (first bar >= 12:00 ET);
    next_day_move[d] = next trading day's own RTH close - RTH open. Both
    strictly realized, sequential, no lookahead -- next_day_move uses only
    the NEXT trading day's own already-known sequence position, not any
    future information beyond it."""
    daily_rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        afternoon_start_bar = day_bars[day_bars["ny_time"] >= AFTERNOON_START]
        if afternoon_start_bar.empty:
            continue
        afternoon_open = afternoon_start_bar.iloc[0]["open"]
        session_close = day_bars.iloc[-1]["close"]
        session_open = day_bars.iloc[0]["open"]
        daily_rows.append({
            "date": d, "afternoon_move": session_close - afternoon_open,
            "own_day_move": session_close - session_open,
        })
    daily = pd.DataFrame(daily_rows).sort_values("date").reset_index(drop=True)
    daily["next_day_move"] = daily["own_day_move"].shift(-1)
    daily = daily.dropna(subset=["next_day_move"])
    return daily


def _self_test():
    """Synthetic boundary case: day 1 has a strong afternoon rally (+10pt
    from 12:00 to close), day 2 (the very next entry) has a clean net
    decline (-5pt) -- confirms both legs are measured independently and
    correctly, and that next_day_move is correctly pulled from the
    immediately following row, not an arbitrary later one."""
    rows = []
    d1 = date(2024, 1, 2)
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        if m < 12 * 60:
            price = 100.0
        else:
            price = 100.0 + (m - 12 * 60) * (10.0 / (16 * 60 - 12 * 60))
        rows.append({"trading_date": d1, "ny_time": t, "open": price, "high": price + 0.5,
                     "low": price - 0.5, "close": price})
    d2 = date(2024, 1, 3)
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        t = time(hh, mm)
        price = 110.0 - (m - (9 * 60 + 30)) * (5.0 / (16 * 60 - (9 * 60 + 30)))
        rows.append({"trading_date": d2, "ny_time": t, "open": price, "high": price + 0.5,
                     "low": price - 0.5, "close": price})
    rth = pd.DataFrame(rows)
    panel = build_panel(rth)
    assert len(panel) == 1, f"expected exactly 1 resolvable day, got {len(panel)}\n{panel}"
    row = panel.iloc[0]
    assert row["date"] == d1, row["date"]
    assert abs(row["afternoon_move"] - 10.0) < 0.6, row["afternoon_move"]
    assert abs(row["next_day_move"] - (-5.0)) < 0.6, row["next_day_move"]
    print("Self-test passed: afternoon move and next-day move both measured correctly and correctly paired.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    panel = build_panel(rth)
    print(f"  n = {len(panel)} day-pairs with a resolvable next trading day")

    print(f"\n{'='*90}\nUnconditioned: does the afternoon move predict NEXT-DAY reversal?\n{'='*90}")
    r, p = stats.pearsonr(panel["afternoon_move"], panel["next_day_move"])
    print(f"  corr(afternoon_move, next_day_move) = {r:+.4f}  p={p:.4f}  n={len(panel)}")
    print(f"  (reversal predicts NEGATIVE correlation)")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    panel["year"] = pd.to_datetime(panel["date"]).dt.year
    for yr, grp in panel.groupby("year"):
        r, p = stats.pearsonr(grp["afternoon_move"], grp["next_day_move"])
        print(f"  {yr}: n={len(grp)}  corr={r:+.4f}  p={p:.4f}")

    print(f"\n{'='*90}\nBy magnitude of the afternoon move (does a LARGER move reverse more?)\n{'='*90}")
    import numpy as np
    panel["abs_afternoon"] = panel["afternoon_move"].abs()
    terciles = pd.qcut(panel["abs_afternoon"], 3, labels=["small", "medium", "large"])
    for label in ["small", "medium", "large"]:
        grp = panel[terciles == label]
        aligned = -np.sign(grp["afternoon_move"]) * grp["next_day_move"]
        t, p = stats.ttest_1samp(aligned, 0)
        print(f"  {label:>7} (n={len(grp)}): mean reversal-aligned next_day_move={aligned.mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
