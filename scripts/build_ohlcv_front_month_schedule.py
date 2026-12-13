"""Phase 2/3 infrastructure — build the full 2020-2025 front-month schedule
for the OHLCV-1m corpus, using engine.instruments's OHLCV-native, non-
lookahead volume-rollover resolver (see PHASE2_OHLCV_CORPUS_AUDIT.md Section
5/9). This is the concrete artifact that turns the raw, parent-symbol-bundled
`data/ohlcv-1m` files into a single, well-defined continuous front-month
series usable by Phase 3+ research code.

Writes reports/ohlcv_front_month_schedule.json (date -> front-month raw
symbol) and prints a validation summary: number of rolls, roll dates, and a
check that the roll sequence follows the expected quarterly H/M/U/Z cycle
with no repeats or out-of-order jumps.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import databento as db

from engine.instruments import (
    compute_daily_outright_volume_ohlcv,
    resolve_front_month_schedule_ohlcv,
)

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "ohlcv-1m"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"

QUARTERLY_CYCLE = ["H", "M", "U", "Z"]  # Mar, Jun, Sep, Dec -- standard index-future codes


def month_code_key(sym: str) -> tuple:
    """Sort key for MNQ symbols like 'MNQH0', 'MNQZ5' by (decade-adjusted
    year, quarter-in-cycle) so roll order can be checked chronologically."""
    m = re.match(r"MNQ([A-Z])(\d)$", sym)
    letter, digit = m.group(1), int(m.group(2))
    return (digit, QUARTERLY_CYCLE.index(letter) if letter in QUARTERLY_CYCLE else -1)


def main():
    files = sorted(DATA_DIR.glob("*.dbn.zst"))
    all_daily_volumes = []
    for p in files:
        store = db.DBNStore.from_file(str(p))
        df = store.to_df()
        all_daily_volumes.extend(compute_daily_outright_volume_ohlcv(df))
    all_daily_volumes.sort(key=lambda d: d.date)
    print(f"Computed daily outright volumes for {len(all_daily_volumes)} trading days "
          f"across {len(files)} files.")

    schedule = resolve_front_month_schedule_ohlcv(all_daily_volumes)

    REPORTS_DIR.mkdir(exist_ok=True)
    with open(REPORTS_DIR / "ohlcv_front_month_schedule.json", "w", encoding="utf-8") as f:
        json.dump(schedule, f, indent=2)

    # Validation: extract the roll sequence (distinct front months in order
    # of first appearance) and check it's monotonic under the quarterly cycle.
    dates_sorted = sorted(schedule)
    seq = []
    for d in dates_sorted:
        sym = schedule[d]
        if not seq or seq[-1][1] != sym:
            seq.append((d, sym))

    print(f"\n{len(seq)} distinct front-month segments (roll events: {len(seq)-1}):")
    non_monotonic = []
    for i, (d, sym) in enumerate(seq):
        print(f"  {d}: {sym}")
        if i > 0:
            prev_sym = seq[i-1][1]
            if sym is None or prev_sym is None:
                continue
            if month_code_key(sym) <= month_code_key(prev_sym):
                non_monotonic.append((seq[i-1], (d, sym)))

    none_days = sum(1 for v in schedule.values() if v is None)
    print(f"\nDays with no resolvable front month (no outright volume on the "
          f"resolving day, e.g. very first day in the corpus): {none_days}")
    print(f"Non-monotonic roll transitions (would indicate a resolver bug or "
          f"a genuinely anomalous liquidity event): {len(non_monotonic)}")
    for a, b in non_monotonic:
        print(f"  ANOMALY: {a} -> {b}")

    print(f"\nWrote reports/ohlcv_front_month_schedule.json "
          f"({len(schedule)} trading days resolved).")


if __name__ == "__main__":
    main()
