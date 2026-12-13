"""Discovery-phase evidence-gathering (RESEARCH_RULES.md 0.15/0.20, budget-free, NOT a
pre-registered hypothesis): "conditional overnight-return -> intraday
reversal" -- a real, peer-reviewed academic literature (Della Corte &
Kosowski, "Overnight-Intraday Reversal Everywhere"; NY Fed Staff Report 917,
"The Overnight Drift"; Akbas et al.), flagged in this project's own
`reports/GENUINELY_NEW_MECHANISM_FAMILIES_2026-08-07.md` (Candidate 3) as
"the strongest academic grounding of any candidate proposed," requiring no
new data, and explicitly left pending an owner/framework judgment call that
was never resolved. This is that test.

Genuinely distinct from Hypothesis Q (an UNCONDITIONAL two-sample mean-LEVEL
comparison -- is the average overnight return different from the average
intraday return; result p=0.807, inconclusive, says nothing about a
correlation structure) and from Hypothesis NN (a SHORT, 60-minute-post-open
partial-gap-fill test; NOT SUPPORTED, p=0.38, though directionally
consistent every year). This candidate tests the FULL RTH SESSION's own
open-to-close return against the immediately preceding overnight return --
the exact framing the underlying academic literature itself uses (a full-day
horizon, not an arbitrary 60-minute sub-window), a genuinely different
statistical object (correlation/regression on the full session) from both
prior tests.

Mechanism (RESEARCH_RULES.md 0.6): overnight (Globex) moves occur in thin,
retail/noise-trader-dominated liquidity relative to the regular session;
once deeper, more informed RTH liquidity returns, a meaningful fraction of
an overnight move driven by noise rather than genuine information gets
corrected over the FULL trading session, not just its first hour. Named
loser: overnight noise/retail traders whose moves are not information-driven
and get partially unwound as informed RTH participants trade against them
over the course of the day.
"""
from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
from scipy import stats

from scripts.phase5_hypothesis_sss_1min_volatility_expansion import build_rth_bars

SAMPLE_START = date(2020, 1, 1)
DEV_END = date(2023, 12, 31)  # dev block only for Discovery -- 2024 not touched


def build_daily(rth: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for d, day_bars in rth.groupby("trading_date"):
        day_bars = day_bars.sort_values("ny_time").reset_index(drop=True)
        rows.append({
            "date": d, "rth_open": day_bars.iloc[0]["open"], "rth_close": day_bars.iloc[-1]["close"],
        })
    daily = pd.DataFrame(rows).sort_values("date").reset_index(drop=True)
    daily["intraday_return"] = daily["rth_close"] - daily["rth_open"]
    daily["overnight_return"] = daily["rth_open"] - daily["rth_close"].shift(1)
    return daily.dropna(subset=["overnight_return"])


def _self_test():
    """Synthetic boundary case: day 1 closes at 100; day 2 opens at 108 (a
    +8pt overnight gap up) and closes at 103 (a -5pt intraday reversal) --
    confirms both legs are measured correctly and correctly paired, with no
    lookahead (overnight_return uses only the PRIOR day's own close)."""
    rows = []
    d1 = date(2024, 1, 2)
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        rows.append({"trading_date": d1, "ny_time": (hh, mm), "open": 100.0, "high": 100.5,
                     "low": 99.5, "close": 100.0})
    d2 = date(2024, 1, 3)
    for m in range(9 * 60 + 30, 16 * 60 + 1, 30):
        hh, mm = divmod(m, 60)
        price = 108.0 - (m - (9 * 60 + 30)) * (5.0 / (16 * 60 - (9 * 60 + 30)))
        rows.append({"trading_date": d2, "ny_time": (hh, mm), "open": price, "high": price + 0.3,
                     "low": price - 0.3, "close": price})
    rth = pd.DataFrame(rows)
    daily = build_daily(rth)
    assert len(daily) == 1, f"expected exactly 1 resolvable day, got {len(daily)}\n{daily}"
    row = daily.iloc[0]
    assert row["date"] == d2, row["date"]
    assert abs(row["overnight_return"] - 8.0) < 0.6, row["overnight_return"]
    assert abs(row["intraday_return"] - (-5.0)) < 0.6, row["intraday_return"]
    print("Self-test passed: overnight return and intraday return both measured correctly and correctly paired.")


def main():
    _self_test()

    print(f"\nLoading MNQ 1-minute RTH bars {SAMPLE_START} -> {DEV_END} (dev block only, Discovery phase)...")
    rth = build_rth_bars(SAMPLE_START, DEV_END)
    daily = build_daily(rth)
    print(f"  n = {len(daily)} trading days with a resolvable overnight return")

    print(f"\n{'='*90}\nCore claim: does the overnight return predict the FULL SESSION's own intraday reversal?\n{'='*90}")
    r, p = stats.pearsonr(daily["overnight_return"], daily["intraday_return"])
    print(f"  corr(overnight_return, intraday_return) = {r:+.4f}  p={p:.4f}  n={len(daily)}")
    print(f"  (reversal predicts NEGATIVE correlation)")

    print(f"\n{'='*90}\nYear-by-year robustness\n{'='*90}")
    daily["year"] = pd.to_datetime(daily["date"]).dt.year
    for yr, grp in daily.groupby("year"):
        r, p = stats.pearsonr(grp["overnight_return"], grp["intraday_return"])
        print(f"  {yr}: n={len(grp)}  corr={r:+.4f}  p={p:.4f}")

    print(f"\n{'='*90}\nBy magnitude of the overnight return (does a LARGER gap reverse more)?\n{'='*90}")
    import numpy as np
    daily["abs_overnight"] = daily["overnight_return"].abs()
    terciles = pd.qcut(daily["abs_overnight"], 3, labels=["small", "medium", "large"])
    for label in ["small", "medium", "large"]:
        grp = daily[terciles == label]
        aligned = -np.sign(grp["overnight_return"]) * grp["intraday_return"]
        t, p = stats.ttest_1samp(aligned, 0)
        print(f"  {label:>7} (n={len(grp)}): mean reversal-aligned intraday_return={aligned.mean():+.4f}pt  p={p:.4f}")


if __name__ == "__main__":
    main()
