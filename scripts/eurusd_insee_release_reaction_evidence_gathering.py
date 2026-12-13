"""FX Macro Nowcasting Program -- Session 9 direct follow-up: the
"already priced" check (RESEARCH_RULES.md Part I Sec 5.4) for France's INSEE
Business Climate Indicator release dates against EUR/USD.

Budget-free Discovery-phase evidence-gathering, NOT a pre-registered
hypothesis, NOT logged against any variant budget. Mirrors the JPY check
(Session 3 addendum) and Germany's own ifo check (Session 6 addendum,
later expanded/corrected), reusing the same |2-day abs log reaction|
vs. ordinary-day magnitude-comparison construction.

HONEST, DISCLOSED LIMITATION: no single parseable INSEE press-release
archive page (matching Japan Customs' own 107-release calendar) was
located within this session's time budget -- this calendar instead comes
from 17 individually-verified release pages, each read directly for its
own exact "Paru le" (published on) date, spanning 2017-2026. A genuinely
smaller, less complete sample than JPY's own -- treated accordingly, as a
first pass on a second EUR-area country, not a definitive answer. Learning
directly applied from Germany's own ifo check (Session 6 addendum, which
self-caught a bug from including future/not-yet-occurred dates): every
date here was individually confirmed to be in the past relative to
today's own session date before use.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from engine.features.significance import block_bootstrap_difference
from engine.fx_corpus import load_range, resample

SYMBOL = "eurusd"
BLOCK_SIZE = 5
CALENDAR_CSV = "data/eur_france_insee/insee_release_dates_confirmed_partial.csv"

DEV_START, DEV_END = "2017-01-01", "2026-08-31"


def build_daily(start: str, end: str) -> pd.DataFrame:
    minute = load_range(SYMBOL, start, end)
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


def main():
    cal = pd.read_csv(CALENDAR_CSV)
    cal["release_date"] = pd.to_datetime(cal["release_date"])
    print(f"Confirmed INSEE release-date sample: {len(cal)} dates, "
          f"{cal['release_date'].min().date()} .. {cal['release_date'].max().date()}")
    print("DISCLOSED LIMITATION: this is a partial, individually-verified-but-not-exhaustive sample")
    print("(17 dates spanning 2017-2026), not a full historical calendar -- treated as a first pass.\n")

    daily = build_daily(DEV_START, DEV_END)
    event_vals, ordinary_vals = two_day_abs_reaction(daily, cal["release_date"])

    matched = len(event_vals)
    dropped = len(cal) - matched
    if dropped:
        print(f"WARNING: {dropped} release dates did not land on a matched trading day in the corpus "
              f"and were dropped rather than shifted -- disclosed, not silently fixed.\n")

    res = block_bootstrap_difference(
        event_vals, ordinary_vals, block_size_a=BLOCK_SIZE, block_size_b=BLOCK_SIZE, n_bootstrap=5000, seed=0,
    )
    print(f"INSEE release days: n={len(event_vals)}, mean |2d reaction|={np.mean(event_vals):.6f}")
    print(f"Ordinary days: n={len(ordinary_vals)}, mean |2d reaction|={np.mean(ordinary_vals):.6f}")
    print(f"Difference (release - ordinary): {res.point_estimate:+.6f}, p={res.p_value:.4f}, "
          f"CI=[{res.ci_low:+.6f},{res.ci_high:+.6f}]")

    print("\nInterpretation guide: a significant, elevated reaction would mean the market DOES react")
    print("measurably to this release -- but on this small, partial sample, a null result is NOT strong")
    print("evidence of no effect, only that this specific limited sample doesn't detect one.")


if __name__ == "__main__":
    main()
