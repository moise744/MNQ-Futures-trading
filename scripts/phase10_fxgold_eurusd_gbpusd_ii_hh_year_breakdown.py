"""FX & XAU/USD track, EUR/USD + GBP/USD Phase 10 -- year-by-year
breakdown diagnostic on Hypotheses II/HH's own striking, nearly-identical
validation-block (2022-2024) CPI-magnitude passes.

Diagnostic, NOT logged against the variant budget. EUR/USD-II and
GBP/USD-HH both showed a strong, independently significant validation-
block CPI-magnitude effect (p=0.0004, p=0.0008) while USD/JPY-GG showed
nothing -- this diagnostic checks whether that 3-year validation-block
effect is spread evenly across 2022/2023/2024 or concentrated in a
narrower window, matching this project's own established practice
(the dollar-momentum family's own year-breakdown diagnostics).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample

BLOCK_SIZE = 5
CPI_CSV = "data/external_macro/cpi_release_dates.csv"


def build_daily(symbol: str, start: str, end: str) -> pd.DataFrame:
    minute = load_range(symbol, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_abs_reaction(daily: pd.DataFrame, event_dates: pd.Series) -> tuple[list, list]:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    event_set = set(pd.to_datetime(event_dates).dt.normalize())
    event_vals, ordinary_vals = [], []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        reaction = abs(np.log(closes[i + 2]) - np.log(opens[i]))
        if d0 in event_set:
            event_vals.append(reaction)
        else:
            ordinary_vals.append(reaction)
    return event_vals, ordinary_vals


def run_year(symbol: str, year: int, cpi: pd.DataFrame):
    start, end = f"{year}-01-01", f"{year}-12-31"
    daily = build_daily(symbol, start, end)
    year_cpi = cpi[(cpi["release_date"] >= start) & (cpi["release_date"] <= end)]["release_date"]
    event_vals, ordinary_vals = two_day_abs_reaction(daily, year_cpi)
    if len(event_vals) < 3:
        return None
    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    return {
        "year": year, "n_cpi": len(event_vals), "n_ord": len(ordinary_vals),
        "mean_cpi": np.mean(event_vals), "mean_ord": np.mean(ordinary_vals),
        "diff": res.point_estimate, "p": res.p_value,
    }


def main():
    cpi = pd.read_csv(CPI_CSV)
    cpi["release_date"] = pd.to_datetime(cpi["release_date"])

    for symbol, label in [("eurusd", "EUR/USD-II"), ("gbpusd", "GBP/USD-HH")]:
        print("\n" + "=" * 78)
        print(f"{label}: CPI |2-day reaction| year-by-year breakdown, 2022-2024")
        print("=" * 78)
        print(f"{'Year':<6}{'n_CPI':>7}{'n_ord':>7}{'mean_CPI':>12}{'mean_ord':>12}{'diff':>10}{'p':>9}")
        for year in [2022, 2023, 2024]:
            row = run_year(symbol, year, cpi)
            if row is None:
                print(f"{year:<6}  (insufficient CPI events)")
                continue
            flag = " *" if row["p"] < 0.10 else ""
            print(f"{row['year']:<6}{row['n_cpi']:>7}{row['n_ord']:>7}{row['mean_cpi']:>12.6f}"
                  f"{row['mean_ord']:>12.6f}{row['diff']:>+10.6f}{row['p']:>9.4f}{flag}")


if __name__ == "__main__":
    main()
