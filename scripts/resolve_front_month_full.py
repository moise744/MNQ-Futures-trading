"""Full-corpus front-month resolution (RESEARCH_RULES.md's standing "front-month
resolver still same-day hindsight" gap -- see
`reports/PHASE2_FRONT_MONTH_RESOLVER.md` for the mechanism and a 4-day
proof of concept). This script runs it across every file in the owned
corpus and reports every roll transition found, so at least one real
roll can be inspected directly rather than only a stable mid-contract
window.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from engine.instruments import compute_daily_outright_volume, resolve_front_month_schedule

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "mbo"
REPORTS_DIR = Path(__file__).resolve().parent.parent / "reports"


def main():
    files = sorted(DATA_DIR.glob("*.dbn.zst"))
    print(f"Computing daily outright volume for {len(files)} files...")
    t0 = time.time()
    daily = []
    for i, path in enumerate(files):
        daily.append(compute_daily_outright_volume(path))
        if (i + 1) % 50 == 0:
            elapsed = time.time() - t0
            print(f"  [{i+1}/{len(files)}] elapsed={elapsed:.0f}s "
                  f"eta={elapsed/(i+1)*(len(files)-i-1):.0f}s", flush=True)

    schedule = resolve_front_month_schedule(daily)

    # find roll transitions: consecutive days where the assigned instrument_id changes
    by_iid_symbol: dict[int, str] = {}
    for d in daily:
        by_iid_symbol.update(d.raw_symbols)

    dates_sorted = sorted(schedule.keys())
    transitions = []
    prev_iid = None
    for date in dates_sorted:
        iid = schedule[date]
        if prev_iid is not None and iid != prev_iid:
            transitions.append(
                {
                    "date": date,
                    "from_instrument_id": prev_iid,
                    "from_symbol": by_iid_symbol.get(prev_iid),
                    "to_instrument_id": iid,
                    "to_symbol": by_iid_symbol.get(iid),
                }
            )
        prev_iid = iid

    REPORTS_DIR.mkdir(exist_ok=True)
    out = {
        "schedule": {date: {"instrument_id": iid, "symbol": by_iid_symbol.get(iid) if iid else None}
                     for date, iid in schedule.items()},
        "transitions": transitions,
    }
    with open(REPORTS_DIR / "front_month_schedule.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)

    print(f"\n{len(transitions)} roll transitions found:")
    for t in transitions:
        print(f"  {t['date']}: {t['from_symbol']} -> {t['to_symbol']}")
    print(f"\nDone in {time.time()-t0:.0f}s. Wrote reports/front_month_schedule.json")


if __name__ == "__main__":
    main()
