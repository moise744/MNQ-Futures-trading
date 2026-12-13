"""Extracts a clean, causal daily MNQ calendar-spread (front minus next
quarterly contract) closing-price series for 2020-2023, using Databento's
own directly-quoted spread instruments (raw symbols like "MNQH0-MNQM0"),
not a synthetic front-minus-next computed from two separately-timed
outright quotes.

Reuses the already-built, cached front-month schedule
(`reports/ohlcv_front_month_schedule.json`, produced by
`scripts/build_ohlcv_front_month_schedule.py`) for the front-month symbol
on each day (RESEARCH_RULES.md 0.11 -- reuse, don't rebuild). The "next" quarterly
contract is deterministic from the standard MNQ cycle (H=March, M=June,
U=September, Z=December).

Genuinely new data resource for this project: `engine.instruments`'s own
docstring already documents that spread instruments exist in the raw
corpus (flagged there as something "anything that treats price as an
absolute level must filter... first" -- i.e. excluded from the outright
continuous series, never separately extracted and used before now).

Verified via boundary case before trusting: this project's own
`engine/instruments.py` docstring cites a real observed spread value
("spread prices as low as 14.7 index points") from this same corpus,
providing an independent order-of-magnitude sanity check.
"""
from __future__ import annotations

import json
from pathlib import Path

import databento as db
import pandas as pd

RAW_DIR = Path("data/ohlcv-1m")
SCHEDULE_PATH = Path("reports/ohlcv_front_month_schedule.json")
OUT_PATH = Path("data/mnq_calendar_spread_2020_2023.csv")

QUARTERLY_CYCLE = ["H", "M", "U", "Z"]  # March, June, September, December


def next_quarterly_symbol(front_symbol: str) -> str:
    """e.g. 'MNQH0' -> 'MNQM0'; 'MNQZ0' -> 'MNQH1' (next year)."""
    letter, year_digit = front_symbol[3], front_symbol[4]
    idx = QUARTERLY_CYCLE.index(letter)
    if idx == len(QUARTERLY_CYCLE) - 1:
        next_letter = QUARTERLY_CYCLE[0]
        next_year = str((int(year_digit) + 1) % 10)
    else:
        next_letter = QUARTERLY_CYCLE[idx + 1]
        next_year = year_digit
    return f"MNQ{next_letter}{next_year}"


def main():
    with open(SCHEDULE_PATH) as f:
        schedule = json.load(f)
    schedule = {d: s for d, s in schedule.items() if "2020-01-01" <= d <= "2023-12-31"}
    print(f"{len(schedule)} scheduled days, 2020-2023")

    files = sorted(RAW_DIR.glob("*2020*.dbn*")) + sorted(RAW_DIR.glob("*2021*.dbn*")) + \
        sorted(RAW_DIR.glob("*2022*.dbn*")) + sorted(RAW_DIR.glob("*2023*.dbn*"))
    print(f"{len(files)} monthly raw files to scan\n")

    records = []
    for fpath in files:
        data = db.DBNStore.from_file(fpath)
        df = data.to_df()
        spread_df = df[df["symbol"].str.contains("-", regex=False)]
        if spread_df.empty:
            continue
        # Daily last-close per spread symbol.
        spread_df = spread_df.copy()
        spread_df["date_only"] = spread_df.index.date
        daily_close = spread_df.groupby(["date_only", "symbol"])["close"].last()

        for date_only in daily_close.index.get_level_values(0).unique():
            date_str = date_only.isoformat()
            if date_str not in schedule:
                continue
            front = schedule[date_str]
            next_sym = next_quarterly_symbol(front)
            spread_symbol = f"{front}-{next_sym}"
            if (date_only, spread_symbol) in daily_close.index:
                records.append({
                    "date_only": date_str, "front": front, "next": next_sym,
                    "spread_symbol": spread_symbol, "spread_close": daily_close.loc[(date_only, spread_symbol)],
                })

    out = pd.DataFrame(records).sort_values("date_only").reset_index(drop=True)
    print(f"{len(out)} days with a valid, schedule-matched calendar-spread close extracted")
    print(f"\nSpread value distribution (boundary-case sanity check -- should be small, order of magnitude "
          f"consistent with the ~14.7-point example already cited in engine/instruments.py):")
    print(out["spread_close"].describe().round(2).to_string())

    out.to_csv(OUT_PATH, index=False)
    print(f"\nWritten to {OUT_PATH}")


if __name__ == "__main__":
    main()
