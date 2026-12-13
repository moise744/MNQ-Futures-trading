"""FX Macro Nowcasting Program -- Session 6 direct follow-up: the
"already priced" check (RESEARCH_RULES.md Part I Sec 5.4) for Germany's ifo
Business Climate Index release dates against EUR/USD.

Budget-free Discovery-phase evidence-gathering, NOT a pre-registered
hypothesis, NOT logged against any variant budget. Mirrors the JPY check
(Session 3 addendum) exactly, reusing the same |2-day abs log reaction|
vs. ordinary-day magnitude-comparison construction.

HONEST, DISCLOSED LIMITATION UP FRONT: unlike Japan Customs' own single
parseable press-release archive page (which yielded a full 107-release
calendar), no equivalent single archive page was found for ifo's own
English-language press releases within this session's time budget --
this calendar instead comes from targeted web searches surfacing exact
dates directly embedded in ifo's own URL pattern
(ifo.de/en/press-release/YYYY-MM-DD/...), covering only 2022, 2024, and
2025 (20 confirmed dates, NOT a full monthly series and NOT necessarily
complete even within those three years). This is a genuinely smaller,
less complete sample than the JPY check's own 107-release calendar --
treated accordingly, as a first-pass, not a definitive answer.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
BLOCK_SIZE = 5
CALENDAR_CSV = "data/eur_germany_ifo/ifo_release_dates_confirmed_partial.csv"

START, END = "2022-01-01", "2025-12-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
    daily = resample(minute, "1D")
    daily["date_only"] = pd.to_datetime(daily["timestamp"]).dt.tz_localize(None)
    daily = daily.sort_values("date_only").reset_index(drop=True)
    daily = daily.dropna(subset=["open", "close"]).reset_index(drop=True)
    return daily[["date_only", "open", "close"]]


def two_day_abs_reaction(daily: pd.DataFrame, event_dates: set) -> tuple[list, list]:
    dates = daily["date_only"].tolist()
    opens = daily["open"].to_numpy()
    closes = daily["close"].to_numpy()
    n = len(daily)
    event_vals, ordinary_vals = [], []
    for i in range(n - 2):
        d0 = pd.Timestamp(dates[i]).normalize()
        reaction = abs(np.log(closes[i + 2]) - np.log(opens[i]))
        if d0 in event_dates:
            event_vals.append(reaction)
        else:
            ordinary_vals.append(reaction)
    return event_vals, ordinary_vals


def main():
    cal = pd.read_csv(CALENDAR_CSV)
    cal["release_date"] = pd.to_datetime(cal["release_date"])
    print(f"Confirmed ifo release-date sample: {len(cal)} dates, "
          f"{cal['release_date'].min().date()} .. {cal['release_date'].max().date()}")
    print("DISCLOSED LIMITATION: this is a partial, search-derived sample (2022/2024/2025 only),")
    print("not a full, exhaustive historical calendar -- treated as a first pass, not a definitive answer.\n")

    daily = build_daily(START, END)
    trading_dates = set(daily["date_only"])
    event_dates = set(pd.Timestamp(d).normalize() for d in cal["release_date"] if pd.Timestamp(d).normalize() in trading_dates)
    missing = len(cal) - len(event_dates)
    if missing:
        print(f"WARNING: {missing} release dates did not land on a trading day in the corpus "
              f"(weekend/holiday) and were dropped rather than shifted -- disclosed, not silently fixed.")

    event_vals, ordinary_vals = two_day_abs_reaction(daily, event_dates)
    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"ifo release days: n={len(event_vals)}, mean |2d reaction|={np.mean(event_vals):.6f}")
    print(f"Ordinary days: n={len(ordinary_vals)}, mean |2d reaction|={np.mean(ordinary_vals):.6f}")
    print(f"Difference (release - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")

    print("\nInterpretation guide: a significant, elevated reaction would mean the market DOES react")
    print("measurably to this release (informative either way about whether it's a live catalyst) --")
    print("but on this small, partial sample, a null result is NOT strong evidence of no effect,")
    print("only that this specific limited sample doesn't detect one.")


if __name__ == "__main__":
    main()
